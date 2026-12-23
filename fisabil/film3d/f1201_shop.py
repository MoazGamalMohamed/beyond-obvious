"""FILM 12, scene 1: a shop with a thousand umbrellas in the middle of a desert, and its first letter.

Lines: 0 B umbrellas! umbrellas for sale! | 1 Z Burghi... you are in the middle of the desert | 2 B and that is why there are no competitors! | 3 Z and how many umbrellas did you sell this year? | 4 B I sold one. Then the cactus gave it back! | (a letter comes with the wind) |
5 B this is a letter! I have a customer! | 6 Z and what does he ask for? | 7 B I want one umbrella... upside down?! | 8 Z and who wants an umbrella upside down? | 9 B there is no address. And there is no name!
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
FULL = ("s_open", "s_slap")
SOURCES = []


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_open)), dict(t0=w(1) - .3, f=live(s_middle)), dict(t0=w(2) - .3, f=live(s_cheeky)), dict(t0=w(3) - .3, f=live(s_howmany)), dict(t0=w(4) - .3, f=live(s_cactus)), dict(t0=T.we(4) + .2, f=live(s_slap)),
            dict(t0=w(5) - .3, f=live(s_letter)), dict(t0=w(6) - .3, f=live(s_what)), dict(t0=w(7) - .3, f=live(s_read)), dict(t0=w(8) - .3, f=live(s_who)), dict(t0=w(9) - .3, f=live(s_noname))]


def s_open(S, T):
    """A folded umbrella points at us; it bursts open and fills the picture with orange and cream, spins, sinks: behind it the shop, a thousand umbrellas, the seller."""
    R.light("noon", -1)
    R.sand("noon", 1)
    R.Stall((0, .9, 0), 0, 27)
    b = R.burghi()
    U = R.Um(0)
    U2 = R.Um(1)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        o = ease(seg(lt, .25, .55))
        k = ease(seg(lt, 1.05, 1.7))
        place(b, -.10, -.55, .05 * abs(math.sin(lt * 9)) * k, .12 * math.sin(lt * 3))
        C.act(t, s, look=(.1, .1), wide=.4, brow=.9, tilt=.10 * math.sin(lt * 6), arms=(2.3 + .2 * math.sin(lt * 9), 1.7), blink=lt - 2.1)
        R.hold(b, U2.E, -1, rot=(0, .2 * math.sin(lt * 5), lt * 3))
        U.set(o)
        if k < 1:
            U.E.location = (lerp(.0, .25, k), -2.35 + 1.62 * k, lerp(1.28, 1.05, k))
            U.E.rotation_euler = (lerp(PI / 2 + .02, .15, k), .1 * k, lt * 6)
            U.E.location.y += .75 * (1 - k)
        else:
            R.hold(b, U.E, 1, rot=(0, -.15, lt * 4))
        cam((lerp(.0, 1.1, ease(u)), lerp(-3.45, -5.0, k) + .5 * u, lerp(1.28, 1.35, u)), (0, 0, lerp(1.28, 1.45, k)), 24, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_middle(S, T):
    """You are in the middle of the desert. High up: nothing but dunes to the rim of the world, and in them one striped speck and two shadows."""
    R.light("noon", 1, 90)
    h = R.sand("noon", 1, (150, 130), 45, n=330)
    R.Stall((0, .9, 0), .2, 18)
    R.cactus((4.2, 2.2, 0), 1.2)
    b, z = R.burghi(), R.ziad((1.3, -.9, 0), -.8)

    def anim(t, lt, u):
        place(b, .1, -.6, 0, .9)
        C.act(t, 0, look=(.4, .1), arms=(1.2, 2.0), blink=lt - .8)
        hands(z, HANG, ((.42, -.30, 1.22, .6, .4), (-.44, -.24, 1.20, .6, .4)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=-.3, blink=lt - .9)
        S3.wear(z)
        k = ease(u)
        cam((lerp(3.4, 9.5, k), lerp(-6.5, -17, k), lerp(2.4, 10.5, k)), (lerp(.6, 0, k), lerp(0, 7, k), lerp(1.2, .4, k)), 25, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_cheeky(S, T):
    """And that is why there are no competitors! He leans on his counter between hanging crooks, a claw on his hat, proud as a king."""
    R.light("noon", -1)
    R.sand("noon", 1)
    St = R.Stall((0, .55, 0), 0, 27, back=True)
    b = R.burghi()
    U = [R.Um(i, name="uc%d" % i, loc=(x, .50, .86), rot=(0, 0, 0), o=0) for i, x in enumerate((-.85, .95))]
    d = T.we(2) - T.w(2) + .5

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, .05, 1.0, .30, .10 * math.sin(lt * 2.2))
        C.act(t, s, look=(.05, .05), wide=.2, brow=1., tilt=.14 * math.sin(lt * 2.6), nod=-.06, arms=(lerp(1.0, 3.0, ease(seg(lt, .2, .6))), 1.35), blink=lt - 1.3)
        for i, x in enumerate(U):
            k = ease(seg(lt, .5 + .25 * i, .8 + .25 * i))
            x.set(k)
            x.E.rotation_euler = (0, .15 * (i * 2 - 1), lt * 1.5)
        cam((lerp(-1.1, .6, ease(u)), lerp(-2.3, -1.9, u), lerp(1.15, 1.5, u)), (.05, .9, 1.5), 22, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_howmany(S, T):
    """And how many did you sell this year? Ziad picks a price tag from a forest of folded umbrellas and blows the dust off it."""
    R.light("noon", 1)
    R.sand("noon", 1)
    R.many([(-2.6 + .30 * (i % 18) + .1 * (i // 18), .75 + .42 * (i // 18), 2.15 - .05 * math.sin(i * 2.1), PI, .06 * math.sin(i), i * 1.7, .85) for i in range(54)], 0., cols=(0, 1, 2, 4))
    for y in (.75, 1.17, 1.59):
        K.tube("rl", [(-3.2, y, 2.24), (3.2, y, 2.24)], .018, R.GOLD())
    z = R.ziad((0, -.05, 0), .1)
    TG = K.empty("tg", (0, 0, 0))
    TG.scale = (2.4,) * 3
    K.prim("cube", "tg", R.PAPER(), TG, loc=(0, 0, -.07), scale=(.045, .003, .06), size=2, bevel=.003)
    K.tube("tg", [(0, 0, -.01), (.02, 0, .10), (0, .05, .26)], .003, R.INK(), TG)
    DU = W.Dots(60, (.90, .62, .30), .25, "dus")
    q = np.random.default_rng(2)
    Q = q.normal(0, 1, (60, 3))
    d = T.we(3) - T.w(3) + .4

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .55))
        hands(z, HANG, ((.24, -.36, 1.38, .2, .3), (-.38, -.12, 1.02, .2, .5)), k)
        K.face(z, brows=lerp(.2, .8, k), jaw=T.amp(t, "Z"), yaw=lerp(.35, -.1, ease(seg(lt, d * .55, d * .7))), pitch=.10 * (1 - seg(lt, d * .55, d * .7)), blink=lt - 1.2)
        S3.wear(z)
        bpy.context.view_layer.update()
        TG.location = z.matrix_world @ Vector((.26, -.52, 1.40))
        TG.rotation_euler = (0, .2 * math.sin(lt * 4), .2)
        g = max(0, lt - .35)
        DU.set(np.array(TG.location) + (.1, -.1, 0) + Q * .16 * (1 - math.exp(-2.5 * g)) + (.35 * (1 - math.exp(-1.5 * g)), -.1, -.05 * g), .010 * math.exp(-.9 * g) if g else 0)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.4, -2.1, u), lerp(1.3, 1.5, u)), (.05, .2, 1.40), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_cactus(S, T):
    """I sold one. Then the cactus gave it back! A cactus holds out an umbrella that is all holes; it looks away, ashamed; Burghi points with his whole arm."""
    R.light("noon", 1)
    R.sand("noon", 2)
    CA, ey = R.cactus((.75, .3, 0), .95, 1, True)
    U = R.Um(1, holes=22, seed=4)
    b = R.burghi()
    d = T.we(4) - T.w(4) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, d * .40, d * .55))
        place(b, -.62, -.25, .03 * abs(math.sin(lt * 6)), lerp(.2, .9, k))
        C.act(t, s, look=(lerp(.0, .9, k), 0), wide=.3 * k, brow=lerp(.6, -.8, k), yaw=.2 * k, arms=(1.1, lerp(1.0, 1.9, k)), blink=lt - .7)
        U.E.location, U.E.rotation_euler = (.33, .05, 1.05 + .02 * math.sin(lt * 5)), (.30, -.15 + .05 * math.sin(lt * 4), .6)
        CA.rotation_euler.y = .05 * math.sin(lt * 2.2)
        g = seg(lt, d * .72, d * .80)
        Z5.look(ey, lerp(-.9, .9, g), lerp(0, -.6, g), .075, lt - d * .74, .3)
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.4, -2.9, u), lerp(1.0, 1.35, u)), (lerp(-.1, .25, u), .1, 1.15), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_slap(S, T):
    """The wind rises; from the rim of the desert a small yellow square comes tumbling, over the dunes, past the roof, and slaps flat on his face."""
    R.light("noon", -1)
    R.sand("noon", 1)
    R.Stall((0, 1.0, 0), 0, 27)
    b = R.burghi()
    E = R.envelope(None, 1.15)
    DU = R.Shards(220, ((-6, 6), (-2.5, 8), (0, 3)), (.95, .66, .30), .15, (.01, .03), 3, "sdn", 1., .4)
    hit = 1.55
    P = [(7, 16, 3.2), (3.0, 9, 1.4), (-2.2, 4, 3.1), (-1.4, .0, 1.5), (.3, -1.7, 2.1), (.02, -.98, 1.24)]

    def anim(t, lt, u):
        DU.set(t, 5, (-.9, -.35, .02))
        h = max(0, lt - hit)
        w = math.exp(-5 * h) * math.sin(h * 30) * (h > 0)
        place(b, 0, -.55 + .10 * w, 0, .05)
        C.act(t, 0, look=(lerp(-.8, .3, u), .3), wide=.2 + .8 * (h > 0), brow=.4 if h == 0 else -1., nod=-.25 * math.exp(-4 * h) * (h > 0), arms=(1.2, 1.2) if h == 0 else (2.3 + .3 * math.sin(lt * 20), 2.3 - .3 * math.sin(lt * 20)), blink=lt - .6)
        k = seg(lt, 0, hit)
        p = W.line(P, np.array([k ** .8]))[0]
        if h == 0:
            E.location, E.rotation_euler = p, (lt * 7 * (1 - k ** 6), lt * 5 * (1 - k ** 6), .8 * math.sin(lt * 4) * (1 - k ** 6))
        else:
            E.location, E.rotation_euler = (.02, -.98 + .10 * w, 1.27 - .03 * seg(h, .4, 1)), (-.05 - .1 * w, .10 + .1 * w, .05)
        cam((lerp(.8, .1, ease(u)), lerp(-3.6, -3.1, ease(u)), lerp(1.1, 1.35, u)), (0, 0, 1.28), lerp(20, 24, ease(u)), roll=.05 * w + lerp(-.05, .03, u))
        return {}
    return anim


def s_letter(S, T):
    """This is a letter! I have a customer! He peels it off his visor, kisses it, turns round and round with it; umbrellas pop open behind him like fireworks."""
    R.light("noon", 1)
    R.sand("noon", 1)
    R.Stall((0, 1.6, 0), 0, 27)
    b = R.burghi()
    E = R.envelope(None, 1.1)
    U = [R.Um(i, name="up%d" % i) for i in range(6)]
    P = [(-1.5, .7, .9), (1.45, .6, 1.1), (-.95, .9, 1.7), (1.05, 1.0, 1.8), (-1.9, .3, 1.6), (1.95, .2, .5)]
    d = T.we(5) - T.w(5) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = seg(lt, d * .45, d * .9)
        place(b, 0, -.45, .10 * abs(math.sin(lt * 7)), .05 + 2 * PI * ease(k))
        C.act(t, s, look=(.2, .3), wide=.8, brow=.9, tilt=.10 * math.sin(lt * 8), arms=(2.1 + .2 * math.sin(lt * 10), 2.5), blink=lt - .9)
        R.hold(b, E, 1, (0, -.05, .10), (0, .2 * math.sin(lt * 9), 0))
        for i, (x, p) in enumerate(zip(U, P)):
            a = d * .40 + .12 * i
            x.set(ease(seg(lt, a, a + .16)))
            x.E.location, x.E.rotation_euler = (p[0], p[1], p[2] + .4 * ease(seg(lt, a, a + .3)) - .4), (.7, -.5 * p[0], lt * 3)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.1, -3.6, u), lerp(1.0, 1.25, u)), (0, 0, 1.28), 22, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_what(S, T):
    """And what does he ask for? Ziad reaches over Burghi's hat for the paper; the brim of the boater rises between them."""
    R.light("noon", -1)
    R.sand("noon", 3)
    R.many([(-3 + 1.0 * i, 2.6 + .5 * (i % 2), 1.1 + .5 * (i % 3), .9, .1 * i, i, 1.2) for i in range(7)], 1., cols=(4, 0, 1))
    b, z = R.burghi(), R.ziad((.42, .15, 0), -.35)
    E = R.letter(None, 1.1, False)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .6))
        place(b, -.42, -.15, 0, .35)
        C.act(t, 0, look=(-.6, -.2), wide=.4, brow=.8, yaw=-.2, arms=(2.0, lerp(1.3, 1.6, k)), blink=lt - 1.1)
        R.hold(b, E, -1, (-.04, -.08, .12), (-.2, .1 * math.sin(lt * 3), -.3))
        hands(z, HANG, ((.36, -.16, 1.02, .2, .5), (-.44, -.34, lerp(1.1, 1.42, k), .8, .3)), k)
        K.face(z, brows=.7, jaw=T.amp(t, "Z"), yaw=lerp(-.2, -.45, k), pitch=.12, blink=lt - .8)
        S3.wear(z)
        cam((lerp(.9, -.2, ease(u)), lerp(-2.7, -2.4, u), lerp(1.25, 1.55, u)), (.02, .0, 1.33), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_read(S, T):
    """The letter fills the picture: I want one umbrella - upside down. Round it his big eyes come up, read it, tilt, and the letter turns on its head with him."""
    R.light("noon", 1)
    R.sand("noon", 1)
    R.Stall((0, 2.0, 0), 0, 27)
    b = R.burghi()
    E = R.letter(None, 1.55)
    d = T.we(7) - T.w(7) + .4
    a = T.w(7, 3) - T.w(7) + .2

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, a, a + .5))
        place(b, 0, -.30, 0, 0)
        C.act(t, s, look=(.5 * math.sin(lt * 4) * (1 - k), lerp(-.7, -.2, k)), wide=.4 + .6 * k, brow=lerp(.5, -1., k), tilt=.45 * k, nod=.08, arms=(1.7, 1.7), blink=lt - 1.0)
        E.location = (0, -.98, lerp(.80, .86, k))
        E.rotation_euler = (-.22, .03 * math.sin(lt * 3) + .0 * k, 0)
        cam((lerp(.25, -.12, u), lerp(-2.25, -2.65, u), lerp(1.0, 1.15, u)), (0, -.6, lerp(.95, 1.05, u)), 24, roll=lerp(.03, -.03, u) - .20 * k)
        return {}
    return anim


def s_who(S, T):
    """And who wants an umbrella upside down? Ziad turns one over in his hands, looks into it as into a bowl; sand trickles out of the cloth."""
    R.light("noon", -1)
    R.sand("noon", 4)
    R.many([(-3.4 + .62 * i, 2.0 + .35 * (i % 3), .35 + .1 * (i % 2), 1.2, .2 * math.sin(i), i * 2., 1.) for i in range(12)], 1., cols=(1, 2, 0))
    z = R.ziad((0, .05, 0), .08)
    U = R.Um(2)
    SA = R.Drops(60, ((-.5, .5), (-.3, .3), (-.9, 0)), (.95, .66, .30), .1, (.004, .008), 1.5, 2, "sds")
    d = T.we(8) - T.w(8) + .4

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .75))
        hands(z, ((.30, -.34, 1.10, .9, .6), (-.36, -.10, 1.02, .2, .5)), ((.22, -.36, 1.28, .9, .6), (-.40, -.36, 1.24, .6, .4)), k)
        K.face(z, brows=lerp(.1, .8, k), jaw=T.amp(t, "Z"), yaw=lerp(.2, .0, k), pitch=lerp(.0, .16, k) * (1 - seg(lt, d * .7, d * .85)), blink=lt - 1.0)
        S3.wear(z)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((.22, -.42, lerp(1.10, 1.30, k)))
        U.E.location, U.E.rotation_euler = p, (lerp(.2, PI - .15, k), .12 * math.sin(lt * 2), 0)
        q = SA.pos(lt, 1.4) + np.array((p.x, p.y - .1, p.z - .35))
        SA.set(lt, P=q, k=seg(lt, .55, .8) * (1 - seg(lt, d * .7, d)))
        cam((lerp(-.8, .6, ease(u)), lerp(-2.9, -2.5, u), lerp(1.55, 1.75, u)), (.08, 0, 1.12), 22, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_noname(S, T):
    """There is no address. And there is no name! He turns the envelope over and over, holds it upside down, shakes it at our lens: only the print of a small round hand, and a few grains of sand he does not notice."""
    R.light("noon", 1)
    R.sand("noon", 1)
    R.Stall((0, 1.6, 0), 0, 27)
    b = R.burghi()
    E = R.envelope(None, 1.5)
    SA = W.Dots(26, (.98, .70, .30), .25, "sg")
    q = np.random.default_rng(5)
    A = np.stack([q.uniform(-.2, .2, 26), q.uniform(-.03, .03, 26), 0 * q.uniform(0, 1, 26)], 1)
    T0 = q.uniform(0, 1.0, 26)
    d = T.we(9) - T.w(9) + 1.0

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, d * .42, d * .56))
        sh = math.sin(lt * 26) * k * (1 - seg(lt, d * .80, d * .86))
        place(b, -.12, -.35, 0, .05)
        C.act(t, s, look=(.35, lerp(-.3, .1, k)), wide=.6, brow=-.7, tilt=-.10 * k, arms=(1.2, lerp(1.7, 2.1, k)), blink=lt - 1.6, shake=.4 * abs(sh))
        E.location = (.34, -1.02, lerp(1.02, 1.18, k) + .02 * sh)
        E.rotation_euler = (0, PI * k + .05 * sh, lerp(-2 * PI * ease(seg(lt, .1, d * .38)), -2 * PI, k) + .1)
        g = np.clip(lt - d * .56 - T0, 0, None)
        P = A + np.array((.34, -1.05, 1.0)) - np.stack([0 * g, .1 * g, 2.6 * g * g], 1)
        SA.set(P, np.where(g > 0, .0075, 0))
        cam((lerp(.75, .10, ease(u)), lerp(-3.0, -2.6, u), lerp(1.3, 1.12, u)), (.10, -.4, lerp(1.20, 1.10, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim
