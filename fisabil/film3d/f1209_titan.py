"""FILM 12, scene 9: Titan, where the rain falls in slow motion, and is cooking gas.

Lines: 0 B Ziad, why does the rain come down so slowly? | 1 Z we are on Titan, the moon of Saturn. And everything is light here | 2 B this drop is bigger than the eye of an ant! | 3 Z much bigger. And it comes down with the speed of a snow flake | 4 B then I walk between them, and do not get wet! | (he dances) |
5 B I have done it! I am the hero of the rain! | 6 Z behind you, hero | 7 B what is this? It is not water! | 8 Z it is cooking gas. It became liquid from the great cold | 9 B a rain of cooking gas?! I want a cup of tea! | 10 Z and it fills rivers and lakes too | 11 B then who swims here, lights no candle!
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
FULL = ("s_splash",)
SOURCES = [(1, 1, "NASA"), (3, 3, "Astronomy Magazine"), (8, 8, "Astronomy Magazine"), (10, 10, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_slow)), dict(t0=w(1) - .3, f=live(s_titan)), dict(t0=w(1, 5) - .3, f=live(s_light)), dict(t0=w(2) - .3, f=live(s_drop)), dict(t0=w(3) - .3, f=live(s_flake)), dict(t0=w(4) - .3, f=live(s_walk)), dict(t0=T.we(4) + .1, f=live(s_dance)),
            dict(t0=w(5) - .3, f=live(s_hero)), dict(t0=w(6) - .3, f=live(s_behind)), dict(t0=T.we(6) + .1, f=live(s_splash)), dict(t0=w(7) + .35, f=live(s_notwater)), dict(t0=w(8) - .3, f=live(s_gas)), dict(t0=w(9) - .3, f=live(s_tea)), dict(t0=w(10) - .3, f=live(s_lakes)), dict(t0=w(11) - .3, f=live(s_candle))]


def titan(k=1., seed=1, lake=False, sat=True, key=(-2.6, -3.6, 2.8), flat=3.2, sunx=.7):
    """Orange fog, dark brown dunes, round pebbles of ice, Saturn as a pale ghost in the haze."""
    K.world((.13, .065, .018), 1)
    G.H_.gradient((0, 62, -24), (330, 130), [(0, (.40, .17, .03)), (.185, (.94, .50, .12)), (.26, (.80, .38, .07)), (.45, (.52, .22, .035)), (1, (.22, .09, .018))], 1.)
    m = K.pbr("tsn", (.11, .060, .028), .85, bump=.8, bscale=7, col2=(.19, .10, .040), cscale=.4)
    h = lambda x, y: R.dune(x, y, seed, flat) * .6

    def g(x, y):
        z = h(x, y + 24)
        if lake:
            d = math.hypot((x - 1.5) / 9, (y + 24 - 9) / 5.2) + .16 * K.fbm(x * .3, y * .3, 3, 3)
            z -= 1.3 * ease(seg(1.15 - d, 0, .35))
        return z
    K.terrain("tsn", m, (110, 70), 210, g).location = (0, 24, 0)
    q = random.Random(seed)
    pm = K.pbr("peb", (.42, .27, .13), .55, bump=.3, bscale=6, coat=.3)
    P = K.prim("ico_sphere", "peb", pm, None, subdivisions=3)
    P.hide_render = True
    for i in range(70):
        o = bpy.data.objects.new("pe", P.data)
        K.link(o)
        x, y = q.uniform(-6, 6), q.uniform(-1.3, 9)
        s = q.uniform(.05, .20)
        if abs(x) < 1.3 and y < 1.0:
            x += 2.2 * (1 if x > 0 else -1)
        if lake and math.hypot((x - 1.5) / 9, (y - 9) / 5.2) < 1.2:
            y = q.uniform(-1.3, 2.4)
        o.location, o.scale = (x, y, h(x, y) + .02), (s, s * .9, s * .55)
    if sat:
        S_ = R.ball((-15, 58, 26), 6.5, lambda c: (*TB.mix((.78, .42, .12), (.95, .62, .24), seg(math.sin(c.z * 13), -1, 1)), .5), (.35, .25, 0), 1.1, 120, "sat")
        rg = K.pbr("rng", (.96, .62, .24), .8, emit=(.95, .56, .18), es=.65, alpha=.55)
        n = 90
        for a, b in ((1.35, 1.72), (1.80, 2.15)):
            K.mesh("rng", [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), 0) for i in range(n) for r in (a, b)], [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)], rg, S_)
    K.light("SUN", (0, 0, 9), 2.4 * k, (1, .72, .36), .3, None).rotation_euler = (-.65, sunx, 0)
    K.light("AREA", key, 125 * k, (1, .88, .66), 1.8, (0, 0, 1.2)).visible_glossy = False
    K.light("AREA", (2.8, 2.6, 2.2), 75 * k, (.40, .88, .78), 1.5, (0, 0, 1.2)).visible_glossy = False
    return h


class Slow:
    """Fat drops that sink like balloons and wobble. set(t, v, avoid)."""

    def __init__(self, n=46, box=((-4, 4), (-.6, 7), (-.1, 4.2)), r=(.07, .14), seed=1):
        q = np.random.default_rng(seed)
        self.n, self.box = n, np.array(box, float)
        self.P, self.r, self.ph = q.uniform(0, 1, (n, 3)), q.uniform(*r, n), q.uniform(0, 6.28, n)
        g = K.pbr("met", (.86, .66, .34), .02, coat=1., alpha=.38, emit=(.9, .55, .18), es=.12)
        p = K.prim("uv_sphere", "met", g, None, segments=48, ring_count=32)
        p.hide_render = True
        w = K.pbr("5w", (1, 1, 1), .1, emit=(1, .96, .84), es=1.6)
        s = K.prim("uv_sphere", "mes", w, None, segments=16, ring_count=10)
        s.hide_render = True
        self.O = []
        for i in range(n):
            o, h = bpy.data.objects.new("mt", p.data), bpy.data.objects.new("ms", s.data)
            K.link(o), K.link(h)
            o.visible_shadow = h.visible_shadow = False
            self.O.append((o, h))

    def put(self, i, p, r, t, sq=0.):
        o, h = self.O[i]
        w = .10 * math.sin(t * 3.2 + self.ph[i])
        o.location = p
        o.scale = (r * (1 + w + sq), r * (1 + w + sq), r * (.86 - w - sq))
        h.location = (p[0] - .42 * r, p[1] - .70 * r, p[2] + .40 * r)
        h.scale = (.15 * r, .05 * r, .11 * r)

    def set(self, t, v=.55, avoid=None, rad=.75):
        lo, hi = self.box[:, 0], self.box[:, 1]
        for i in range(self.n):
            z = (self.P[i, 2] - t * v / (hi[2] - lo[2]) * (.85 + .3 * self.P[i, 0])) % 1
            p = np.array((lo[0] + self.P[i, 0] * (hi[0] - lo[0]), lo[1] + self.P[i, 1] * (hi[1] - lo[1]), lo[2] + z * (hi[2] - lo[2])))
            if avoid is not None and p[2] < 2.1:
                d = p[:2] - np.array(avoid[:2])
                l = max(.01, np.linalg.norm(d))
                if l < rad:
                    p[:2] += d / l * (rad - l)
            self.put(i, p, self.r[i] * min(1, z * 14, (1 - z) * 14), t)


def s_slow(S, T):
    """Ziad, why does the rain come down so slowly? A fat clear drop hangs in the orange air, sinks no faster than a balloon; behind it, upside down and small in it, Burghi; he walks round it and pokes it."""
    titan()
    D = Slow(40, seed=2)
    b = R.burghi()
    U = R.Um(0)

    def anim(t, lt, u):
        D.set(t, .5, (-.2, 0))
        D.put(0, (.40 + .02 * math.sin(lt * 2), -.75, lerp(1.72, 1.12, u)), .19, t, .05 * math.sin(lt * 9) * seg(lt, 1.2, 1.3))
        s = T.amp(t, "B")
        place(b, lerp(-.55, -.30, ease(u)), 0, 0, .4)
        C.act(t, s, look=(.7, lerp(.5, -.4, u)), wide=.7, brow=.3, yaw=.15, tilt=.08 * math.sin(lt * 3), arms=(1.3, lerp(1.6, 1.95, ease(seg(lt, .9, 1.3)))), blink=lt - .9)
        R.hold(b, U.E, -1, rot=(.0, -.25, lt * .5))
        cam((lerp(1.2, .2, ease(u)), lerp(-3.2, -2.9, u), lerp(1.4, 1.2, u)), (.05, 0, 1.28), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_titan(S, T):
    """We are on Titan, the moon of Saturn. The gold planet with its rings leans over the whole sky; before it the orange ball in its thick haze; the umbrella dives into the haze."""
    R.space(1., sun=(.4, -.9))
    S_ = R.ball((-7, 40, 6), 9.5, lambda c: (*TB.mix((.62, .36, .12), (.95, .74, .40), seg(math.sin(c.z * 13 + .5 * K.fbm(c.x, c.y, c.z * 3, 3)), -1, 1)), .05 + .4 * seg(c.x * .6 - c.y * .6, -.3, .6)), (.42, .30, 0), .7, 240, "sat")
    n = 160
    for a, b, c in ((1.30, 1.62, (.62, .44, .22)), (1.66, 2.02, (.94, .74, .42)), (2.08, 2.30, (.70, .52, .28))):
        m = K.pbr("rn%.2f" % a, c, .8, emit=c, es=.22, alpha=.80)
        K.mesh("rng", [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), 0) for i in range(n) for r in (a, b)], [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)], m, S_)
    TI = R.ball((3.4, 15, 1.4), 2.3, lambda c: (*TB.mix((.72, .30, .04), (.92, .48, .10), seg(K.fbm(c.x * 2, c.y * 2, c.z * 3, 3), -.6, .6)), .10 + .5 * seg(c.x * .6 - c.y * .6, -.3, .6)), name="ti", glow=.8, air=(.95, .50, .12), thick=1.10)
    H = R.Ship((0, 0, 0), .22)

    def anim(t, lt, u):
        k = ease(u)
        H.set(t)
        H.E.location = (lerp(-1.6, 2.2, k), lerp(3, 11, k), lerp(1.6, 1.1, k))
        H.E.rotation_euler = (0, .12 * math.sin(lt * 1.6), 0)
        S_.rotation_euler.z = lt * .03
        cam((lerp(-1.8, .4, k), lerp(-3.4, -1.2, k), lerp(.8, 1.6, k)), (lerp(-.6, 1.4, k), 15, lerp(2.6, 2.2, k)), 22, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_light(S, T):
    """And everything is light here. Ziad gives a boulder of ice as big as himself a push with one finger; it lifts, turns, and floats down again as if under water."""
    titan(1., 3)
    D = Slow(26, seed=5)
    H = R.Ship((-1.0, .3, 0), canopy_=False)
    z = R.ziad((-.80, .10, 0), .30)
    o = R.rock(None, .62, 21, (.52, .36, .20), sub=5)
    o.data.materials[0] = K.pbr("ibo", (.50, .34, .18), .5, bump=.5, bscale=4, coat=.4, col2=(.72, .54, .32), cscale=2)

    def anim(t, lt, u):
        D.set(t, .5)
        H.set(t)
        k = ease(seg(lt, .25, .6))
        hands(z, HANG, ((lerp(.46, .62, k), -.40, 1.10, .0, .1), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.7, jaw=T.amp(t, "Z"), yaw=.45, pitch=-.05 * k, blink=lt - .9)
        S3.wear(z)
        g = max(0, lt - .55)
        o.location = (.72 + .32 * g, -.15 + .1 * g, .52 + 1.05 * g - .34 * g * g)
        o.rotation_euler = (g * .5, g * .8, 0)
        cam((lerp(.9, .2, ease(u)), lerp(-3.7, -3.4, u), lerp(1.0, 1.4, u)), (.15, 0, lerp(1.10, 1.35, u)), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_drop(S, T):
    """This drop is bigger than the eye of an ant! An ant with great eyes sits on his claw, and beside its head the drop, larger than the whole ant; ant and drop look at each other."""
    titan(1., 4)
    D = Slow(30, box=((-5, 5), (1.5, 8), (0, 4.2)), seed=6)
    b = R.burghi()
    A = K.empty("ant", (0, 0, 0))
    m = K.pbr("ant", (.16, .035, .012), .3, coat=.8)
    for x, r in ((0, .075), (.10, .05), (.21, .085)):
        K.prim("uv_sphere", "an", m, A, loc=(x, 0, .06), scale=(r, r * .8, r * .8), segments=36, ring_count=24)
    for i in range(3):
        for s in (-1, 1):
            K.tube("an", [(.10 + .03 * (i - 1), s * .03, .05), (.10 + .07 * (i - 1), s * .10, .08), (.10 + .10 * (i - 1), s * .13, -.02)], .006, m, A)
    for s in (-1, 1):
        K.tube("an", [(-.05, s * .02, .10), (-.10, s * .04, .19), (-.17, s * .05, .20)], .005, m, A)
    HE = K.empty("he", (-.02, 0, .07), A)
    HE.rotation_euler.z = -PI / 2 + .9
    ey = Z5.eyes(HE, .030, .034, -.060, .02)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        D.set(t, .5)
        place(b, -.42, .05, 0, .40)
        C.act(t, s, look=(.7, -.1), wide=.6, brow=.8, yaw=.20, tilt=.05 * math.sin(lt * 5), arms=(1.3, 1.9), blink=lt - 1.1)
        R.hold(b, A, 1, (.05, -.10, .06), (0, 0, .0))
        A.scale = (1.5,) * 3
        D.put(0, (A.location.x - .30, A.location.y - .08, lerp(1.62, 1.30, u)), .15, t)
        Z5.look(ey, -.5, .7, .030, lt - .8, .6)
        cam((lerp(-.6, .45, ease(u)), lerp(-2.7, -2.2, u), lerp(1.5, 1.35, u)), (.10, -.1, 1.30), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_flake(S, T):
    """Much bigger. And it comes down with the speed of a snow flake. A race in the air: on the left a great drop, on the right a six-rayed flake of snow as large; they sink side by side past Ziad's nose, dead level."""
    titan(1., 5)
    D = Slow(24, box=((-5, 5), (2.8, 8), (0, 4.2)), seed=8)
    H = R.Ship((0, .8, 0), canopy_=False)
    z = R.ziad((0, .35, 0), 0)
    F = K.empty("fk", (0, 0, 0))
    m = K.pbr("fk", (.94, .97, .92), .25, coat=.6, emit=(.8, .95, .9), es=.25)
    for i in range(6):
        A = K.empty("fa", (0, 0, 0), F)
        A.rotation_euler.y = i * PI / 3
        K.prim("cube", "fk", m, A, loc=(0, 0, .14), scale=(.012, .010, .14), size=2, bevel=.004)
        for h, l in ((.13, .07), (.20, .05)):
            for s in (-1, 1):
                K.prim("cube", "fk", m, A, loc=(s * l * .5, 0, h + l * .45), rot=(0, s * .85, 0), scale=(.009, .009, l * .7), size=2, bevel=.003)

    def anim(t, lt, u):
        D.set(t, .5)
        H.set(t)
        h = lerp(2.05, 1.02, u)
        D.put(0, (-.52, -.55, h), .22, t)
        F.location, F.rotation_euler = (.52 + .03 * math.sin(lt * 2), -.55, h), (0, lt * .6, .2 * math.sin(lt * 1.5))
        hands(z, HANG, ((.44, -.12, 1.26, 1., .7), (-.44, -.12, 1.26, 1., .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=.45 * math.sin(lt * 2.6), pitch=lerp(-.12, .12, u), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-.7, .5, ease(u)), lerp(-2.9, -2.6, u), lerp(1.55, 1.4, u)), (0, 0, lerp(1.48, 1.36, u)), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_walk(S, T):
    """Then I walk between them, and do not get wet! He throws the umbrella away over his shoulder; it needs ages to land; he rubs his claws."""
    titan(1., 6)
    D = Slow(46, seed=9)
    b = R.burghi()
    U = R.Um(0)
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        D.set(t, .5, (0, 0))
        place(b, 0, 0, 0, .12)
        g = lt - .5
        C.act(t, s, look=(.4 * math.sin(lt * 4), .2), wide=.3, brow=1., tilt=.08 * math.sin(lt * 5), arms=(1.9 + .15 * math.sin(lt * 14), 1.9 - .15 * math.sin(lt * 14)) if g > .3 else (1.2, lerp(1.8, 3.0, seg(g, -.2, .1))), blink=lt - 1.2)
        if g < 0:
            R.hold(b, U.E, 1, rot=(.0, .1, 0))
        else:
            U.E.location, U.E.rotation_euler = (.40 + .8 * g, -.1 + 1.0 * g, 1.3 + 1.0 * g - .30 * g * g), (-.9 * g, .7 * g, g)
        cam((lerp(-1.0, .3, ease(u)), lerp(-3.5, -3.1, u), lerp(.9, 1.2, u)), (.10, .2, lerp(1.35, 1.40, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def path_(k):
    """His dance between the drops."""
    return (1.25 * math.sin(k * 2.1), .7 * math.sin(k * 3.3) - .1)


def s_dance(S, T):
    """The dance: he spins, ducks, makes himself thin, slides in long low hops between the hanging drops like a skater; each bends away from him by a finger's breadth."""
    titan(1., 7)
    D = Slow(64, box=((-3.6, 3.6), (-1.0, 5), (-.1, 3.6)), seed=11)
    b = R.burghi()

    def anim(t, lt, u):
        x, y = path_(lt)
        x2, y2 = path_(lt + .05)
        hop = abs(math.sin(lt * 1.8))
        D.set(t, .45, (x, y), .62)
        place(b, x, y, .55 * hop, .5 * math.sin(lt * 2.1) + 2 * PI * ease(seg(lt, 1.2, 2.2)))
        b.rotation_euler.y = .30 * math.cos(lt * 2.1)
        C.act(t, 0, look=(.6 * math.cos(lt * 2.1), .3), wide=.3, brow=.9, tilt=.25 * math.sin(lt * 3.6), arms=(2.2 + .7 * math.sin(lt * 3.6), 2.2 - .7 * math.sin(lt * 3.6)), blink=(lt % 1.3) - .5)
        cam((lerp(-1.5, 1.2, ease(u)), lerp(-4.2, -3.6, u), lerp(1.7, 1.0, u)), (x * .55, 0, lerp(1.25, 1.45, u)), 20, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_hero(S, T):
    """I have done it! I am the hero of the rain! Arms up, chest out, slow applause of pebbles; over him, out of the fog, sinks something very big and very round."""
    titan(1., 8)
    D = Slow(30, seed=12)
    b = R.burghi()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        D.set(t, .45, (0, 0))
        D.put(0, (.10, .30, lerp(4.4, 3.05, u)), .62, t)
        place(b, 0, 0, .16 * abs(math.sin(lt * 3)), .06 * math.sin(lt * 3))
        C.act(t, s, look=(.1, .1), wide=.2, brow=1., tilt=.08 * math.sin(lt * 4), nod=-.05, arms=(2.8 + .1 * math.sin(lt * 9), 2.8 - .1 * math.sin(lt * 9)), blink=lt - 1.1)
        cam((lerp(.8, -.2, ease(u)), lerp(-3.3, -4.0, u), lerp(.7, .9, u)), (0, 0, lerp(1.35, 1.85, ease(u))), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_behind(S, T):
    """Behind you, hero. Ziad, the elbow on the rail, only lifts his eyes and one finger."""
    titan(1., 9)
    D = Slow(30, box=((-5, 5), (2.4, 8), (0, 4.2)), seed=13)
    H = R.Ship((0, 0, 0))
    z = R.ziad((-.10, -.55, 0), .15)

    def anim(t, lt, u):
        D.set(t, .45)
        H.set(t)
        k = ease(seg(lt, .15, .5))
        hands(z, HANG, ((.42, -.30, 1.52, .0, .1), (-.40, -.40, 1.02, .4, .9)), k)
        K.face(z, brows=.9 * k, jaw=T.amp(t, "Z"), yaw=.15, pitch=-.12 * k, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-.7, .3, ease(u)), lerp(-2.6, -2.4, u), lerp(1.25, 1.4, u)), (.06, -.2, 1.44), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_splash(S, T):
    """The giant drop sets itself down over him as softly as a pillow: hat, eyes, arms, all in it; for one breath he stands inside a jelly and blinks; then it bursts, slow, a crown as high as he is."""
    titan(1., 10)
    b = R.burghi()
    g_ = K.pbr("met", (.86, .66, .34), .02, coat=1., alpha=.30, emit=(.9, .55, .18), es=.15)
    J = K.prim("uv_sphere", "je", g_, None, segments=90, ring_count=60)
    SP = W.Dots(420, (1, .74, .36), .25, "spp")
    SP.o.data.materials[0] = K.pbr("mtd", (.95, .70, .34), .03, coat=1., emit=(.9, .55, .18), es=.25)
    q = np.random.default_rng(3)
    a, v, w_ = q.uniform(0, 6.28, 420), q.uniform(.5, 1.5, 420), q.uniform(1.0, 2.6, 420)
    d = T.w(7) + .35 - T.we(6) - .1
    h = d * .52

    def anim(t, lt, u):
        g = lt - h
        k = ease(seg(lt, 0, h * .7))
        place(b, 0, 0, 0, .05)
        C.act(t, 0, look=(0, lerp(.9, 0, k)), wide=1., brow=-.8, arms=(2.6 - 1.2 * k, 2.6 - 1.2 * k), blink=lt - h * .75)
        wb = .05 * math.sin(lt * 11)
        J.location = (0, 0, lerp(2.7, .92, k))
        J.scale = (.68 * (1 + wb), .62 * (1 + wb), (.62 + .34 * k) * (1 - wb)) if g < 0 else (.0001,) * 3
        gg = max(0, g)
        r = .55 + v * gg * 1.1
        z = .7 + w_ * gg - .9 * gg * gg
        SP.set(np.stack([r * np.cos(a), .85 * r * np.sin(a), np.maximum(z, .02)], 1), np.where(g > 0, .020 + .030 * (v - .5), 0))
        cam((lerp(-.8, .3, ease(u)), lerp(-3.4, -3.1, u), lerp(1.4, 1.1, u)), (0, 0, lerp(1.45, 1.15, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_notwater(S, T):
    """What is this? It is not water! He stands in a puddle, shakes himself like a dog, holds a dripping claw before his visor and smells at it with the nose he does not have."""
    titan(1., 11)
    D = Slow(22, box=((-5, 5), (1.8, 8), (0, 4.2)), seed=15)
    b = R.burghi()
    R.puddle((0, -.05, .03), 1.2, 3, (.20, .10, .03))
    DR = R.Drops(26, ((-.42, .42), (-.35, .1), (-.1, 1.4)), (.95, .70, .34), .2, (.014, .026), 1.5, 5, "mtd")

    def anim(t, lt, u):
        s = T.amp(t, "B")
        D.set(t, .45)
        DR.set(t, .7)
        k = math.sin(lt * 34) * (1 - seg(lt, .25, .45))
        place(b, 0, 0, 0, .10 + .25 * k)
        C.act(t, s, look=(.4, -.1), wide=.8, brow=-.7, tilt=.15 * k + .06, yaw=.12, arms=(1.0, lerp(1.2, 2.25, ease(seg(lt, .3, .7)))), blink=lt - 1.0)
        cam((lerp(.8, .0, ease(u)), lerp(-3.0, -2.5, u), lerp(1.2, 1.3, u)), (.05, 0, 1.20), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_gas(S, T):
    """It is cooking gas. It became liquid from the great cold. A blue gas flame on a little ring; frost runs over it from the edge; the flame shrinks, turns to a bead, and the bead drips off."""
    titan(1., 12, sat=False)
    H = R.Ship((0, 1.2, 0), canopy_=False)
    z = R.ziad((-.62, .40, 0), .42)
    ST = K.empty("sv", (.42, -.25, .62))
    K.prim("cube", "sv", K.pbr("ena", (.86, .72, .46), .3, coat=.8), ST, loc=(0, 0, -.32), scale=(.36, .28, .30), size=2, bevel=.04)
    K.prim("cylinder", "sv", R.BLACK(), ST, loc=(0, 0, .0), radius=.17, depth=.05, vertices=50, bevel=.01)
    FL = []
    fm = K.pbr("gfl", (.02, .35, .75), .5, emit=(.03, .42, .95), es=2.2, alpha=.8)
    for i in range(14):
        a = 2 * PI * i / 14
        A = K.empty("gf", (.14 * math.cos(a), .14 * math.sin(a), .03), ST)
        K.prim("cone", "gf", fm, A, loc=(0, 0, .09), radius1=.030, radius2=0, depth=.18, vertices=20)
        FL.append(A)
    K.light("POINT", (.42, -.45, .85), 7, (.2, .6, 1.), .1).visible_glossy = False
    fr = W.Dots(500, (.90, .97, .95), .25, "fr")
    q = np.random.default_rng(2)
    fx = np.stack([.42 + q.uniform(-.36, .36, 500), -.25 + q.uniform(-.28, .28, 500), np.full(500, .605)], 1)
    fd = np.abs(fx[:, 0] - .42) / .36 + np.abs(fx[:, 1] + .25) / .28
    fr_r = q.uniform(.006, .017, 500)
    BD = W.Dots(14, (.95, .70, .34), .25, "bd")
    BD.o.data.materials[0] = K.pbr("mtd", (.95, .70, .34), .03, coat=1., emit=(.9, .55, .18), es=.25)
    d = T.we(8) - T.w(8) + .4
    c = T.w(8, 3) - T.w(8) + .2

    def anim(t, lt, u):
        H.set(t)
        k = ease(seg(lt, c, c + 1.2))
        hands(z, HANG, ((.52, -.34, 1.16, .5, .5), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, .0, .4)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.40, pitch=.10, blink=lt - 1.0)
        S3.wear(z)
        for i, A in enumerate(FL):
            f = (1 + .15 * math.sin(t * 17 + i * 2)) * (1 - ease(seg(k, .3 + .03 * i, .7 + .02 * i)))
            A.scale = (max(.001, f),) * 3
        fr.set(fx, fr_r * np.clip((k * 2.6 - (2 - fd)) * 3, 0, 1))
        g = max(0, lt - c - 1.1)
        a = 2 * PI * np.arange(14) / 14
        fall = np.clip(g - .05 * np.arange(14), 0, 9)
        BD.set(np.stack([.42 + (.14 + .10 * np.clip(fall * 3, 0, 1)) * np.cos(a), -.25 + (.14 + .16 * np.clip(fall * 3, 0, 1)) * np.sin(a), .69 - .5 * fall ** 2 * .7], 1), .024 * ease(seg(k, .55, .85)))
        cam((lerp(-.5, .55, ease(u)), lerp(-2.9, -2.4, u), lerp(1.35, 1.25, u)), (.05, 0, 1.10), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tea(S, T):
    """A rain of cooking gas?! I want a cup of tea! He holds a tea pot out under the falling drops, a cup on his hat."""
    titan(1., 13)
    D = Slow(40, seed=17)
    b = R.burghi()
    TP = K.empty("tp", (0, 0, 0))
    cr = K.pbr("ena2", (.02, .30, .30), .2, coat=1.)
    V.lathe("tp", [(0, -.13), (.10, -.13), (.16, -.04), (.15, .05), (.08, .11), (.075, .12)], cr, TP, n=60)
    K.tube("tp", [(.14, 0, -.03), (.23, 0, .02), (.27, 0, .11)], .026, cr, TP, [1.3, .9, .7])
    K.tube("tp", [(-.13, 0, .06), (-.25, 0, .05), (-.24, 0, -.06), (-.13, 0, -.07)], .016, cr, TP)
    CP = K.empty("cp", (0, .02, .62), bpy.data.objects["b_head"])
    V.lathe("cp", [(0, 0), (.05, 0), (.075, .06), (.08, .11), (.072, .11), (.06, .02), (0, .015)], K.pbr("cre", R.CREAM, .3, coat=.6), CP, n=40)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        D.set(t, .5, (0, 0), .6)
        place(b, -.15, 0, 0, .25)
        C.act(t, s, look=(.5, .6), wide=.7, brow=.9, tilt=.04 * math.sin(lt * 4), arms=(1.4, 1.95), blink=lt - 1.1)
        R.hold(b, TP, 1, (.10, -.10, .10), (0, .10 * math.sin(lt * 3), 0))
        h = lerp(2.0, 1.36, seg(u, .1, .75))
        D.put(1, (TP.location.x, TP.location.y, h), .085 * (1 - ease(seg(u, .70, .80))), t)
        cam((lerp(-.9, .5, ease(u)), lerp(-3.0, -2.7, u), lerp(1.1, 1.35, u)), (.08, 0, 1.42), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_lakes(S, T):
    """And it fills rivers and lakes too. The camera runs with a black shining river between the dunes and out over a lake as smooth as glass, the ghost of the ringed planet lies in it on its head."""
    titan(1., 3, lake=True)
    w = K.pbr("mel", (.045, .022, .008), .02, coat=1., bump=.02, bscale=1.2)
    K.mesh("mel", [(-60, -2, -.42), (60, -2, -.42), (60, 60, -.42), (-60, 60, -.42)], [(0, 1, 2, 3)], w, None, False)
    D = Slow(40, box=((-5, 6), (2, 14), (-.3, 5)), seed=19)
    H = R.Ship((3.6, 9, 1.5), .5)
    RG = G.Rings(8, (1, .70, .34), .5)
    q = random.Random(4)
    P = [(q.uniform(-4, 5), q.uniform(5, 11), q.random()) for _ in range(8)]

    def anim(t, lt, u):
        D.set(t, .55)
        H.set(t)
        L = []
        for x, y, p in P:
            g = (lt * .6 + p) % 1
            L.append(((x, y, -.41), .1 + .9 * g, .012 * (1 - g), 0))
        RG.set(L)
        cam((lerp(-3.0, 1.0, ease(u)), lerp(-3.0, 2.4, u), lerp(2.2, .55, ease(u))), (lerp(.8, .2, u), 13, lerp(.6, 1.5, u)), 21, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_candle(S, T):
    """Then who swims here, lights no candle! He lies in the lake on an umbrella like in a boat, a birthday candle in his claw, looks at it, looks at the lake, blows it out in a hurry."""
    titan(1., 5, lake=True)
    w = K.pbr("mel", (.045, .022, .008), .02, coat=1., bump=.05, bscale=2.2)
    K.mesh("mel", [(-60, -2.6, .20), (60, -2.6, .20), (60, 60, .20), (-60, 60, .20)], [(0, 1, 2, 3)], w, None, False)
    b = R.burghi()
    U = R.Um(1, .95, .86, name="boa", crook=False)
    for o in U.E.children:
        if o.type == "CURVE":
            o.hide_render = True
    CN = K.empty("cn", (0, 0, 0))
    K.prim("cylinder", "cn", K.pbr("cre", R.CREAM, .5, sss=.3), CN, radius=.022, depth=.20, vertices=24)
    for i in range(4):
        K.prim("torus", "cn", K.pbr("prt", R.VERM, .5), CN, loc=(0, 0, -.07 + .05 * i), rot=(.3, 0, 0), major_radius=.0215, minor_radius=.005, major_segments=24)
    FL = K.prim("uv_sphere", "cn", K.pbr("fla", (1, .55, .10), .5, emit=(1, .48, .06), es=4.), CN, loc=(0, 0, .15), scale=(.018, .018, .042), segments=20, ring_count=16)
    L = K.light("POINT", (0, -.05, .18), 9, (1, .62, .24), .04, None, CN)
    D = Slow(24, box=((-5, 5), (2, 8), (0, 4.2)), seed=21)
    d = T.we(11) - T.w(11) + .5

    def anim(t, lt, u):
        s = T.amp(t, "B")
        D.set(t, .5)
        sw = .06 * math.sin(lt * 1.8)
        place(b, .02, 0, .22 + .03 * math.sin(lt * 1.8), .12)
        b.rotation_euler.y = sw
        k = seg(lt, d * .52, d * .62)
        off = lt > d * .72
        C.act(t, s, look=(.5 if k < .5 else -.1, lerp(.0, -.9, k * (1 - seg(lt, d * .64, d * .7)))), wide=.3 + .7 * k, brow=lerp(.8, -.9, k), nod=.10 * k, tilt=.05, arms=(1.2, 2.0), blink=lt - .9)
        R.hold(b, CN, 1, (0, -.06, .10), (0, sw, 0))
        f = 0 if off else 1 + .12 * math.sin(t * 19)
        FL.scale = (.018 * f + .0001, .018 * f + .0001, .042 * f + .0001)
        L.data.energy = 9 * f
        U.E.location, U.E.rotation_euler = (.02, 0, 1.06 + .03 * math.sin(lt * 1.8)), (PI, sw, .4)
        cam((lerp(-1.1, .4, ease(u)), lerp(-3.7, -3.1, u), lerp(1.0, 1.35, u)), (.05, 0, 1.15), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim
