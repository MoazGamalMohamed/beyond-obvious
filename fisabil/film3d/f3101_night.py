"""FILM 31, scene 1: the soup wave throws the two into a harbour cafe on the night of the liars' contest.

Lines: 0 B the soup ate the kitchen! | 1 Z hold on to the spoon! | 2 B where are we? a cafe in a harbour! | 3 Z and a big sign: the liars' night | 4 B the biggest lie wins a fish of gold! I am the host! | 5 Z and the first lie? | 6 B a captain says: I saw a wave as high as a house! | 7 Z and why do they laugh? | 8 B because he is a big liar! he will win! | 9 Z and what if he was telling the truth?"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_surf)), dict(t0=w(1) - .3, f=live(s_spoon)), dict(t0=w(2) - .5, f=live(s_land)), dict(t0=w(3) - .3, f=live(s_sign)),
            dict(t0=w(4) - .3, f=live(s_fish)), dict(t0=w(4, 6) - .1, f=live(s_host)), dict(t0=w(5) - .3, f=live(s_ask)), dict(t0=w(6) - .3, f=live(s_captain)),
            dict(t0=w(7) - .3, f=live(s_laugh)), dict(t0=w(8) - .3, f=live(s_wins)), dict(t0=w(9) - .3, f=live(s_truth))]


SOUP = lambda: K.pbr("r_sup", (.56, .050, .006), .03, coat=1., emit=(.6, .05, .005), es=.06, bump=.06, bscale=1.2, col2=(.64, .072, .008), cscale=.5)


class Bits:
    """What swims in soup: carrot rings, peas, potato cubes, oil eyes. set(t, ocean) rides on it."""

    def __init__(self, n=70, box_=((-5, 5), (1.5, 15)), s=1.):
        q = self.q = np.random.default_rng(8).random((n, 5))
        self.b, self.E = box_, []
        for i in range(n):
            e = K.empty("bit", (0, 0, 0))
            k = s * (.7 + .6 * q[i, 3])
            if i % 3 == 0:
                cyl(K.pbr("r_car", (.95, .36, .03), .5, sss=.2), e, r=.14 * k, h=.07 * k, bevel=.012)
                cyl(K.pbr("r_ca2", (1., .55, .10), .5), e, r=.07 * k, h=.074 * k, bevel=0)
            elif i % 3 == 1:
                ball(K.pbr("r_pea", (.22, .42, .05), .45, coat=.4), e, s=.075 * k)
            else:
                box(K.pbr("r_pot", (.90, .74, .36), .6, sss=.2), e, size=(.19 * k, .17 * k, .15 * k), rot=(.4, .3, i), bevel=.02)
            self.E.append(e)

    def set(self, t, o):
        (x0, x1), (y0, y1) = self.b
        for e, q in zip(self.E, self.q):
            o.ride(e, x0 + (x1 - x0) * q[0], y0 + (y1 - y0) * ((q[1] - .02 * t) % 1), 6 * q[2] + .3 * t, 1., .02)


def s_surf(S, T):
    """A sea of orange soup at night; Burghi rides down a wave of it in the copper pot like in a boat; far off the lights of a harbour."""
    P.air("har31", 1.)
    K.light("AREA", (-3, -1, 5), 260, (1, .78, .46), 1.6, (0, 5, 1)).visible_glossy = False
    o = U.Ocean(SOUP(), foam=500)
    B4 = Bits()
    p = OK.Pot((0, 0, 0), 1.7, lid=False)
    b = U.burghi()
    for i in range(9):
        ball(U.glow("r_far", (1, .55, .16), 5.), None, (-9 + 2.3 * i, 44, 1.9 + .5 * (i % 3)), .16)

    def anim(t, lt, u):
        o.set(t, .55, (3.4, lerp(13, 9.4, u), 2.2, 4.))
        B4.set(t, o)
        x, y = lerp(-1.4, .5, ease(u)), 6.4
        o.ride(p.E, x, y, .2 * math.sin(t), .8, -.18)
        p.set(t, .0, 0)
        bu(T, t, lt, b, x, y, .15, z=o.at(x, y) - .10, look=(.2, .4), wide=.9, brow=-1, tilt=.18 * math.sin(2.4 * t), arms=(2.4 + .3 * math.sin(9 * t), 2.6 + .3 * math.sin(9 * t + 1)), blink=lt - 1.4)
        dolly(u, (-1.9, .2, 1.7), (-.4, 1.1, 1.35), (-.4, 7, 1.7), (.4, 7, 1.5), 21, (-.10, .08))
        return {}
    return anim


def s_spoon(S, T):
    """Ziad hangs on to a brass spoon as long as a surf board and slides down the back of the wave; soup splashes."""
    P.air("har31", 1.)
    K.light("AREA", (-3, -1, 5), 240, (1, .78, .46), 1.6, (0, 5, 1)).visible_glossy = False
    o = U.Ocean(SOUP(), foam=0)
    B4 = Bits(60, ((-4, 4), (1.4, 11)))
    z = U.ziad((0, 0, 0), .5)
    s = P.spoon((0, 0, 0), (0, 0, 0), None, 8.)
    f = U.spray(260, 4, (.95, .42, .06))

    def anim(t, lt, u):
        o.set(t, .5, (2.6, 11, 2., 4.))
        B4.set(t, o)
        x, y = lerp(.9, -.3, ease(u)), 4.6
        h = o.at(x, y) + .24
        o.ride(s, x, y, 1.25, .3, .26)
        z.location, z.rotation_euler = (x, y, h + .02), (.10 * math.sin(3 * t), .16 * math.sin(2.3 * t), .55)
        zi(T, t, z, (.52, -.34, 1.30 + .05 * math.sin(7 * t), 0, .2), (-.55, -.20, 1.28 - .05 * math.sin(7 * t), 0, .2), 1, yaw=-.2, pitch=-.05, brows=.7, blink=lt - .7)
        f((1.1 * lt) % 1.1, (x + .5, y - .4, h), 2.6, 1.2, r=.035)
        dolly(u, (1.7, .4, 1.3), (-.9, .6, 1.8), (.4, 4.6, 1.0), (-.2, 4.6, 1.1), 21, (.10, -.08))
        return {}
    return anim


def s_land(S, T):
    """A splash through the sailcloth: Burghi lands on a small stage in front of astonished guests and looks round: lanterns, nets, a harbour."""
    c = U.Cafe("stage", crowd=5)
    b = U.burghi()
    f = U.spray(300, 5, (.95, .42, .06))
    pd = V.lathe("pud", [(0, .012), (.5, .012), (.62, .004)], SOUP(), None, n=80)
    pd.location = (0, 1.7, 0)

    def anim(t, lt, u):
        k = seg(lt, .0, .55)
        h = 1.5 * (1 - k) ** 1 * (1 - k)
        c.set(t, 0, (0, .3), .25 * (1 - seg(lt, .4, 2.)))
        pd.scale = (ease(seg(lt, .45, .9)) * 1.1 + .001, ease(seg(lt, .45, .9)) * .9 + .001, 1)
        f(lt - .45, (0, 1.7, .05), 3.2, 1.6, r=.04)
        bu(T, t, lt, b, 0, 1.7, .9 * math.sin(1.5 * max(0, lt - .9)) * (1 - seg(lt, 2.6, 3.2)), z=h, look=(.8 * math.sin(1.9 * lt), .3), wide=.9, brow=-.5, tilt=.5 * (1 - k) + .05 * math.sin(9 * lt) * (lt < 1.4), arms=(2.6 - 1.2 * k, 2.6 - 1.2 * k), blink=lt - 1.3)
        dolly(u, (-.75, -2.0, 1.75), (.35, -1.4, 1.45), (0, 1.8, 1.1), (0, 1.75, 1.05), 21, (-.07, .03))
        return {}
    return anim


def s_sign(S, T):
    """A painted board comes down on two ropes and swings: the night of the liars. Ziad reads it, one hand up."""
    c = U.Cafe("stage", tgt=(0, 1.7, 1.6))
    s = OK.sign("s31_night.png", 1.75, .575, None, (.42, 1.75, 1.75))
    for q in (-1, 1):
        K.tube("rop2", [(q * .72, 0, .30), (q * .72, 0, 2.2)], .014, U.SAFF(), s)
    z = U.ziad((-.80, 1.65, 0), .35)

    def anim(t, lt, u):
        c.set(t)
        k = seg(lt, .1, .8)
        s.location.z = 1.62 + 1.7 * (1 - k) ** 2 + .10 * math.exp(-3 * max(0, lt - .8)) * math.sin(12 * lt)
        s.rotation_euler.y = .09 * math.exp(-.8 * lt) * math.sin(3.2 * lt)
        zi(T, t, z, (.44, -.30, lerp(1.15, 1.46, ease(seg(u, .1, .35))), .1, .3), RR, 1, yaw=.45, pitch=.12, brows=.7, blink=lt - 1.2)
        dolly(u, (-.55, -1.75, 1.05), (.15, -1.45, 1.45), (.0, 1.7, 1.55), (.12, 1.7, 1.45), 21, (.05, -.03))
        return {}
    return anim


def s_fish(S, T):
    """The biggest lie wins... the cloth is pulled away: a fish of gold on a barrel, its tail wags, its eyes look at us."""
    c = U.Cafe("stage", .8, tgt=(0, 1.6, .9))
    U.barrel((0, 1.7, 0))
    f = U.Fish(1.35, (0, 1.7, .64))
    K.light("SPOT", (.4, .2, 3.4), 210, (1, .84, .52), .1, (0, 1.7, .9), angle=28, blend=.6)
    n, m = 60, 40
    a, r = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    o = K.mesh("clo", np.zeros((n * m, 3)), OK.grid(n, m), U.TERRA(), None)
    o.modifiers.new("t", "SOLIDIFY").thickness = .01

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, .10, .32))
        f.set(t, .2 + .8 * seg(u, .3, .4), (.9 * math.sin(1.6 * lt), .1), .55 + .5 * math.sin(.9 * lt))
        w = .06 * np.sin(6 * a) * r
        R_ = .40 * r + w
        z = 1.62 - 1.0 * r ** 2.6
        A.put(o, np.stack([R_ * np.cos(a) + 2.6 * k + .5 * k * r, 1.7 + R_ * np.sin(a) - .5 * k, z + 1.3 * k + .25 * k * np.sin(5 * r + 9 * lt)], -1).reshape(-1, 3))
        dolly(u, (-.9, -.85, 1.05), (.55, -.55, 1.30), (0, 1.7, 1.05), (0, 1.7, 1.06), 24, (-.05, .05))
        return {}
    return anim


def s_host(S, T):
    """I am the host! Burghi jumps to the brass microphone, turns once and bows; the spot light finds him late."""
    c = U.Cafe("stage", .8)
    U.mic((.06, 1.22, 0), .80)
    b = U.burghi()
    l = K.light("SPOT", (0, -.8, 3.6), 300, (1, .86, .58), .1, (0, 1.7, .8), angle=26, blend=.4)
    Q = W.Dots(90, (1, .66, .16), 2.2, "cnf")
    q = np.random.default_rng(2).random((90, 4))

    def anim(t, lt, u):
        c.set(t)
        k = ease(seg(u, 0, .30))
        x = lerp(-1.6, -.02, k)
        l.location.x = lerp(-1.3, 0, ease(seg(u, .15, .55)))
        j = (q[:, 1] + .30 * t) % 1
        Q.set(np.column_stack([3.2 * (q[:, 0] - .5) + .1 * np.sin(5 * t + 9 * q[:, 3]), 1.4 + 1.2 * q[:, 2], 3.1 - 3.1 * j]), .014 * (.4 + q[:, 3]) * seg(u, .25, .4))
        bu(T, t, lt, b, x, 1.70, 2 * PI * ease(seg(u, .22, .55)), z=.22 * abs(math.sin(PI * 3 * k)), look=(0, 0), wide=.3, brow=.9, nod=.30 * math.sin(PI * seg(u, .72, .95)), arms=(1.4, 1.4 + 1.2 * ease(seg(u, .4, .6))), blink=lt - 1.)
        dolly(u, (.70, -1.25, .85), (-.25, -.95, 1.15), (-.2, 1.7, 1.0), (0, 1.7, 1.0), 21, (.06, -.04))
        return {}
    return anim


def s_ask(S, T):
    """Ziad sits down at the open window with a glass of tea; behind the window the night sea and a small ship with a lamp."""
    c = U.Cafe("window", tgt=(0, 1.7, 1.2))
    z = U.ziad((-.35, 1.85, 0), .12)
    U.barrel((.55, 1.75, 0))
    P.cup((.55, 1.70, .64), 1.3)
    s = Z.Boat(.75, False)
    ball(U.glow("r_far", (1, .55, .16), 6.), s.E, (.35, 0, 2.8), .07)

    def anim(t, lt, u):
        c.set(t)
        c.sea.ride(s.E, lerp(3.4, 1.4, u), 12, .1)
        zi(T, t, z, (.44, -.26, 1.12 + .03 * math.sin(2 * t), 0, .5), RR, 1, yaw=.22, pitch=.02, tilt=.08, brows=.5, blink=lt - .6)
        dolly(u, (.65, -.75, 1.35), (.05, -1.0, 1.50), (-.05, 1.8, 1.25), (-.05, 1.8, 1.25), 21)
        return {}
    return anim


def s_captain(S, T):
    """The captain on the stage stretches his arms: so high! Behind him the curtain itself swells up like a wave as high as a house."""
    c = U.Cafe("stage", crowd=4)
    f = folk("captain", (.10, 1.85, .0), 0, .98)
    b = U.burghi()
    K.light("SPOT", (0, -.8, 3.6), 220, (1, .86, .58), .1, (.1, 1.8, 1.), angle=30, blend=.5)
    n, m = 120, 60
    a, r = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    o = K.mesh("cwv", np.zeros((n * m, 3)), OK.grid(n, m), U.TEAL(), None)

    def anim(t, lt, u):
        k = ease(seg(u, .35, .85))
        c.set(t, .3 * k)
        h = lerp(.25, 2.75, k) * np.exp(-(a * 1.5 + .25) ** 2)
        A.put(o, np.stack([3.4 * a + .22 * k * np.sin(5 * r), 2.62 - .55 * k * np.sin(PI * r * .9) * np.exp(-(a * 1.5) ** 2), r * h + .04 * np.sin(14 * a + 3 * t) * r], -1).reshape(-1, 3))
        f.pose(t, look=(0, .7 * k), wide=.6 * k, brow=.6, nod=-.15 * k, a=(.34 + .10 * k, -.20, lerp(.75, 1.62, k)), b=(-.34 - .10 * k, -.20, lerp(.75, 1.62, k)), talk=.7 * abs(math.sin(9 * t)), blink=lt - 1.1)
        bu(T, t, lt, b, -1.15, 1.50, .55, look=(.7, .3), wide=.4, brow=.8, tilt=-.08, arms=(1.3, 2.1 + .1 * math.sin(6 * t)), blink=lt - .5)
        dolly(u, (.55, -2.3, 1.55), (-.25, -1.75, 1.35), (-.1, 1.9, 1.0), (-.1, 1.9, 1.25), 21, (-.03, .06))
        return {}
    return anim


def s_laugh(S, T):
    """The guests: everybody bends with laughter, a fist on the table, a cap flies up. The camera goes along the row."""
    c = U.Cafe("hall", crowd=7)
    q = folk("officer", (0, 50, 0))
    hat = V.lathe("fcp", [(.20, 0), (.21, .04), (.19, .10), (0, .12)], U.TERRA(), None, n=50)

    def anim(t, lt, u):
        c.set(t, 1.)
        k = (lt * .9) % 1.
        hat.location, hat.rotation_euler = (.15, 2.6, 1.25 + 2.4 * k * (1 - k)), (7 * k, 3 * k, 0)
        q.R.location.y = 50
        dolly(u, (-1.5, .10, 1.10), (1.0, .0, 1.0), (-1.0, 2.7, .72), (.6, 2.7, .72), 20, (.07, -.07))
        return {}
    return anim


def s_wins(S, T):
    """A big liar, he will win! Burghi strokes the golden fish on his arm; it looks at him from the side."""
    c = U.Cafe("stage")
    b = U.burghi()
    f = U.Fish(1.05, (.47, 1.52, .62), base=False)

    def anim(t, lt, u):
        c.set(t, .0)
        s = math.sin(5 * t)
        f.E.location = (.46 + .01 * s, 1.50, .92 + .02 * s)
        f.set(t, .8, (.9, .8), .15)
        bu(T, t, lt, b, -.12, 1.70, .12, look=(.7, .0), wide=.2, brow=.9, tilt=.10, arms=(1.4, 1.95 + .1 * s), blink=lt - 1.2)
        dolly(u, (-.6, -.70, 1.25), (.25, -.45, 1.15), (.15, 1.6, 1.02), (.18, 1.6, 1.02), 23, (.05, -.05))
        return {}
    return anim


def s_truth(S, T):
    """And what if he was telling the truth? The hall is quiet. The captain stands alone at the window, his back to us; Ziad looks at him, then at us; outside the water rises slowly."""
    c = U.Cafe("window", .75, tgt=(0, 1.9, 1.2))
    f = folk("captain", (.62, 2.35, 0), PI - .25, .98)
    z = U.ziad((-.52, 1.55, 0), .15)

    def anim(t, lt, u):
        c.set(t, wind=.05)
        c.sea.set(t, .5, (lerp(.6, 3.1, ease(u)), 24, 4.5, 8.))
        f.pose(t, look=(0, 0), lean=.06, nod=.12, a=(.30, -.10, .70), b=(-.30, -.10, .70), blink=9)
        k = ease(seg(u, .45, .70))
        zi(T, t, z, RL, (-.34, -.28, lerp(.95, 1.18, k), 0, .4), 1, yaw=lerp(.85, .05, k), pitch=.02, tilt=.05, brows=.2, blink=lt - 1.6)
        dolly(u, (-.95, -1.15, 1.50), (-.15, -.75, 1.48), (.0, 2., 1.25), (.02, 2., 1.32), 21, (.02, -.02))
        return {}
    return anim
