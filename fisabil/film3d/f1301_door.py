"""FILM 13, scene 1: the door of the club of the very old.

Lines: 0 B stop! your card, please! | 1 Z Burghi, it's me | 2 B this is the club of the very old. Who is younger than a hundred years does not get in! | 3 Z and you, how old are you? | 4 B nobody asks the doorman! |
(bell) 5 B who rang the bell? I see nobody! | 6 Z take my lens. She is smaller than your finger nail | 7 B this is a child! Little one, go home! | 8 Z easy. What does her card say? | 9 B date of birth... no, that is too many! Here are ten dates! |
10 Z how can anybody be born ten times? | 11 B this card is forged! | 12 Z perhaps. Or she is the strangest guest of this night | 13 B little one, do not move until we know the truth!
"""
import math

try:
    import bpy
    import cast as C
    import club as Q
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import villa as V
    from club import bu, zi
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(6, 6, "Natural History Museum, London")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_stop)), dict(t0=w(1) - .3, f=live(s_me)), dict(t0=w(2) - .3, f=live(s_rule)), dict(t0=w(2, 3) - .3, f=live(s_queue)), dict(t0=w(3) - .3, f=live(s_you)), dict(t0=w(4) - .3, f=live(s_nobody)),
            dict(t0=T.we(4) + .35, f=live(s_bell)), dict(t0=w(6) - .3, f=live(s_lens)), dict(t0=w(7) - .3, f=live(s_child)), dict(t0=w(8) - .3, f=live(s_easy)), dict(t0=w(9) - .3, f=live(s_ten)),
            dict(t0=w(10) - .3, f=live(s_how)), dict(t0=w(11) - .3, f=live(s_forged)), dict(t0=w(12) - .3, f=live(s_strange)), dict(t0=w(13) - .3, f=live(s_stay))]


def front(open_=0., rope=True, k=1., carpet=True):
    b = Q.seabed(k, tgt=(0, 0, 1.1))
    D = Q.Door()
    D.set(open_)
    if carpet:
        Q.carpet(-7, 2.0)
    return b, D, Q.Rope() if rope else None


def tiny(loc, s=.05):
    """She, in her true smallness: a bell with a red heart."""
    J = Q.Jelly(s)
    J.E.location = loc
    L = K.light("POINT", (loc[0], loc[1] - .25, loc[2] + .2), 1.2, (.6, 1, .8), .05)
    L.visible_glossy = False
    return J


def s_stop(S, T):
    """Stop! A white glove fills the picture: a doorman's raised claw; it drops, and behind it stand the tall hat, the brass shell and the golden sign of the most exclusive club under the sea."""
    bb, D, r = front()
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        r.set(0, t)
        k = ease(seg(u, .25, .95))
        bu(T, t, lt, b, .0, -1.2, .10 * math.sin(lt * 2), look=(0, -.2), wide=1., brow=-.8, arms=(lerp(2.5, 1.3, k), .5), tilt=.05 * math.sin(lt * 5), blink=lt - 1.2)
        cam((lerp(.35, -1.6, k), lerp(-2.6, -7.2, k), lerp(1.15, 1.5, k)), (lerp(.02, 0, k), 0, lerp(1.18, 2.3, k)), lerp(26, 24, k), roll=lerp(.10, -.03, u))
        return {}
    return anim


def s_me(S, T):
    """Burghi, it's me. Ziad in a dark green dinner jacket on the red carpet, both hands open; behind him the queue: only eyes in the dark."""
    bb = Q.seabed(.9, 5., col=(.26, .25, .15))
    Q.carpet(-3, 14)
    r = Q.Rope((-.9, -.9, 0), (.9, -.9, 0))
    z = Q.ziad((.05, 0, 0), .05)
    E = []
    q = np.random.default_rng(4)
    for i in range(9):
        x, y, h, s = q.uniform(-2.8, 2.8), 3.2 + i * .55, q.uniform(.7, 2.3), q.uniform(.05, .13)
        if abs(x) < .5:
            x += .9
        e = K.empty("qe", (x, y, h))
        for s_ in (-1, 1):
            K.prim("uv_sphere", "qe", Q.mat("c_eye2", (.9, .8, .4), .3, emit=(1, .72, .22), es=.9), e, loc=(s_ * s * 1.3, 0, 0), radius=s, segments=24, ring_count=16)
            K.prim("uv_sphere", "qe", Q.BLACK(), e, loc=(s_ * s * 1.3, -s * .62, 0), radius=s * .56, segments=20, ring_count=14)
        E.append((e, i))

    def anim(t, lt, u):
        bb(t)
        r.set(0, t)
        zi(T, t, z, (.40, -.32, 1.12, -.7, .3), (-.40, -.32, 1.12, -.7, .3), ease(seg(lt, .0, .4)), brows=.8, yaw=.06 * math.sin(lt * 2), pitch=.05, blink=lt - .8)
        for e, i in E:
            e.scale.z = .08 if .6 < (lt * .8 + i * .37) % 2.2 < .72 else 1
            e.location.x += 0
        cam((lerp(-.5, .35, u), lerp(-3.0, -2.6, u), 1.45), (.03, 0, lerp(1.28, 1.36, u)), 27, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_rule(S, T):
    """This is the club of the very old. The golden sign from close below, lamps, bubbles; the camera slides down it to the proud hat under it."""
    bb, D, r = front(rope=False)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .35, 1.))
        bu(T, t, lt, b, .55, .85, -.15, z=.28, look=(0, .9 * (1 - k)), brow=.7, wide=.3, arms=(.5, lerp(2.9, 2.3, k)), blink=lt - .9)
        cam((lerp(-1.6, -.5, k), lerp(-1.1, -3.1, k), lerp(4.2, 1.7, k)), (lerp(0, .3, k), 2, lerp(4.95, 2.1, k)), 24, roll=lerp(.10, -.03, u))
        return {}
    return anim


def s_queue(S, T):
    """Who is younger than a hundred does not get in! A measuring rod like at a fairground: the mark says how many years, a small fish is far below it; Burghi's claw turns it round and off it swims."""
    bb = Q.seabed(1., 7.)
    b = Q.burghi()
    P = K.empty("rod", (.75, .1, 0))
    Q.box((0, 0, 1.0), (.09, .03, 1.0), Q.IVORY(), P)
    for i in range(20):
        Q.box((-.05 if i % 5 else -.03, -.032, .1 + i * .095), (.035 if i % 5 else .06, .004, .006), Q.BLACK(), P, bev=0)
    Q.box((-.32, -.02, 1.66), (.42, .02, .022), Q.GOLD(), P)
    n = V.digits("100", Q.NUM(), .34, .04, .008, P, (-.05, -.05, 1.80))
    F = Z = None
    import aqua as A
    F = A.fish(None, (.95, .50, .05), (.20, .08, .01), 1.1)
    F = F[0] if isinstance(F, tuple) else F
    E = getattr(F, "E", F)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .55, .72))
        bu(T, t, lt, b, -.25, .1, .5, look=(.8, -.5), brow=-.7, wide=.2, arms=(.4, 1.5 + .25 * math.sin(lt * 9) * seg(u, .4, .6)), nod=.1, blink=lt - .6)
        E.location = (lerp(.42, 2.6, seg(u, .72, 1.) ** 1.6), -.35, .78 + .03 * math.sin(lt * 5))
        E.rotation_euler.z = lerp(0, PI, k)
        cam((lerp(.8, .1, u), lerp(-3.0, -3.5, u), lerp(1.1, 1.4, u)), (.2, 0, 1.12), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_you(S, T):
    """And you, how old are you? Ziad bends down to the doorman, one eyebrow up; the hat gets smaller and smaller."""
    bb, D, r = front(k=.9)
    b = Q.burghi()
    z = Q.ziad((.62, -.75, 0), -1.1)

    def anim(t, lt, u):
        bb(t)
        r.set(0, t)
        bu(T, t, lt, b, -.42, -.75, .75, z=-.10 * ease(seg(u, .3, .8)), look=(.8, .4), wide=.8, brow=-.6, arms=(.4, .4), shake=.6 * seg(u, .5, .7), blink=lt - .7)
        zi(T, t, z, (.30, -.38, 1.18, -.8, .3), None, ease(seg(lt, .1, .5)), brows=1., pitch=.18, yaw=-.1, lean=.16 * ease(seg(u, .1, .5)), blink=lt - .5)
        cam((lerp(.2, -.1, u), lerp(-4.0, -3.4, u), 1.35), (.05, -.6, 1.22), 27, roll=lerp(.03, -.05, u))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody asks the doorman! He turns his back, polishes the brass door with his own hat, and it squeaks."""
    bb, D, r = front(rope=False)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        a = ease(seg(u, .1, .35))
        bu(T, t, lt, b, .15 * math.sin(lt * 5), .5, lerp(.1, 2.9, a), z=.12, look=(.3, .5), brow=.8, wide=.2, arms=(2.0 + .3 * math.sin(lt * 14), 2.0 - .3 * math.sin(lt * 14)), tilt=.08 * math.sin(lt * 7), blink=lt - .3)
        cam((lerp(1.4, .7, u), lerp(-2.6, -2.2, u), lerp(1.0, 1.5, u)), (.05, .6, 1.25), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bell(S, T):
    """A tiny ting. Who rang the bell? He looks right, left, over the horizon; the camera sinks along him: hat, eyes, wheel, and at the very bottom of the rope post, on a string as thin as a hair, hangs a bell; something small and red glows there."""
    bb, D, r = front()
    b = Q.burghi()
    J = tiny((.52, -1.45, .34), .11)
    BL = H_.bell(None, (.80, -.42, .60), .5)

    def anim(t, lt, u):
        bb(t)
        r.set(0, t)
        J.set(t, None, 0)
        J.E.location.z = .36 + .03 * math.sin(t * 3)
        a = math.sin(lt * 3.2)
        bu(T, t, lt, b, -.25, -.9, .4 * a, look=(a, lerp(.5, -.2, u)), wide=.7, brow=-.3, yaw=.5 * a, arms=(.6, 2.6), blink=lt - 1.3)
        k = ease(seg(u, .42, .95))
        cam((lerp(-.7, .55, k), lerp(-4.2, -3.0, k), lerp(1.7, .62, k)), (lerp(-.1, .32, k), -.9, lerp(1.45, .42, k)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_lens(S, T):
    """Take my lens. She is smaller than your finger nail. Ziad's lens slides in from the side, and in the brass ring she suddenly is huge: a glass bell, a red heart, ninety golden arms."""
    bb = Q.seabed(1., 9., rocks=5)
    z = Q.ziad((-.55, .35, 0), .35)
    L = Q.lens(None, 2.6)
    J = Q.Jelly(.40)
    n = K.empty("nail", (.62, -.55, .72))
    K.light("POINT", (.4, -1.3, 1.6), 9, (.8, 1, .85), .2).visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .02, .28))
        x = lerp(1.7, .42, k)
        L.location, L.rotation_euler = (x, -.72, 1.36), (0, lerp(.5, .10, k), 0)
        J.set(t, None, 0)
        g = .40 * ease(seg(u, .14, .34))
        J.E.scale = (max(1e-3, g),) * 3
        J.E.location = (.42 + .02 * math.sin(lt * 1.1), -.60, 1.38 - .012 * math.cos(t * 3.4))
        zi(T, t, z, (.44, -.42, 1.02, -.6, .5), (-.30, -.19, .98, 1.05, .35), k, brows=.6, yaw=.25, pitch=.10, blink=lt - .8)
        cam((lerp(.3, .55, u), lerp(-3.2, -2.5, ease(u)), lerp(1.5, 1.42, u)), (lerp(.0, .28, ease(u)), 0, 1.36), 27, roll=lerp(-.03, .05, u))
        return {}
    return anim


def s_child(S, T):
    """This is a child! Little one, go home! His giant face through the lens over her: one eye as big as a plate; his breath rocks her like a paper lamp."""
    bb = Q.seabed(1., 4., rocks=4)
    b = Q.burghi()
    J = Q.Jelly(.17)
    L = Q.lens(None, 1.5)

    def anim(t, lt, u):
        bb(t)
        J.set(t, None, 0)
        s = T.amp(t, "B")
        J.E.location = (.42 + .10 * s, -.75 - .06 * s, .80 + .02 * math.sin(t * 3))
        J.E.rotation_euler = (0, .5 * s, 0)
        L.location, L.rotation_euler = (.10, -.46, 1.18 + .01 * math.sin(lt * 3)), (.25, .5, 0)
        bu(T, t, lt, b, -.05, .1, .15, look=(.7, -.9), wide=1., brow=lerp(.4, -.7, seg(u, .4, .6)), nod=.22, arms=(.5, 1.4 + .4 * math.sin(lt * 7) * seg(u, .5, .7)), blink=lt - 1.)
        cam((lerp(1.2, .75, u), lerp(-2.4, -2.2, u), lerp(.62, .72, u)), (.12, 0, lerp(1.04, 1.12, u)), 26, roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_easy(S, T):
    """Easy. What does her card say? Ziad on one knee, the lens in one hand; she holds out a card with two of her fine arms: it is as big as herself."""
    bb, D, r = front(k=1., rope=False)
    z = Q.ziad((-.35, .1, -.42), .3)
    J = Q.Jelly(.26)
    k_ = Q.card(None, 1.15)
    K.light("POINT", (.5, -1.2, 1.3), 5, (1, .85, .6), .2).visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        J.set(t, None, 0)
        J.E.location = (.62, -.50, 1.08 + .02 * math.sin(t * 3.4))
        e = ease(seg(u, .15, .5))
        k_.location, k_.rotation_euler = (lerp(.62, .34, e), -.66, lerp(.80, .92, e)), (-.1, .10 * math.sin(lt * 2), -.12)
        zi(T, t, z, (.36, -.42, 1.16, -.9, .5), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .6)), brows=.5, yaw=.32, pitch=.10, blink=lt - .7)
        cam((lerp(.9, .4, u), lerp(-2.9, -2.4, u), lerp(1.2, 1.1, u)), (.14, -.1, .98), 26, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_ten(S, T):
    """Date of birth... no, that is too many! Here are ten dates! The card fills the picture; at each beat a small cake jumps out of the line and lights its candle, until ten candles dance round his head."""
    bb = Q.seabed(1., 6., rocks=4)
    b = Q.burghi()
    k_ = Q.card(None, 2.3)
    P = []
    for i in range(10):
        E = K.empty("ck", (0, 0, 0))
        V.lathe("ck", [(.075, 0), (.075, .055), (.07, .06), (0, .06)], Q.mat("c_cho", (.16, .055, .018), .6), E, n=30)
        V.lathe("ck", [(.077, .045), (.072, .068), (0, .070)], Q.mat("c_cre", (.96, .84, .58), .5), E, n=30)
        K.prim("cylinder", "ck", Q.IVORY(), E, loc=(0, 0, .10), radius=.008, depth=.07, vertices=12)
        K.prim("uv_sphere", "ck", Q.mat("c_flm", (1, .6, .2), .5, emit=(1, .36, .05), es=4.), E, loc=(0, 0, .155), scale=(.012, .012, .024), segments=16, ring_count=12)
        P.append(E)
    t1 = T.w(9, 2) - T.w(9)

    def anim(t, lt, u):
        bb(t)
        g = ease(seg(lt, t1 - .1, t1 + .9))
        bu(T, t, lt, b, -.02, .25, 0, look=(.6 * math.sin(lt * 4), -.5 + .7 * g), wide=1., brow=-.4, nod=.10, arms=(1.4 + .9 * g, 1.4 + .9 * g), tilt=.08 * math.sin(lt * 6), blink=lt - .7)
        k_.location, k_.rotation_euler = (0, lerp(-1.05, -.55, g), lerp(1.16, .62, g)), (lerp(0, -.25, g), .03 * math.sin(lt * 3), 0)
        for i, E in enumerate(P):
            q = ease(seg(lt, t1 + .10 * i, t1 + .10 * i + .35))
            a = 2 * PI * i / 10 + lt * .8
            E.location = (.86 * math.cos(a) * q, .25 + .55 * math.sin(a) * q - .5 * (1 - q), lerp(.7, 1.46 + .08 * math.sin(lt * 4 + i), q))
            E.scale = (max(1e-3, q),) * 3
        cam((lerp(.25, -.3, u), lerp(-2.4, -3.3, g), lerp(1.2, 1.35, g)), (0, 0, lerp(1.14, 1.20, g)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_how(S, T):
    """How can anybody be born ten times? Ziad counts candles that float past him like planets; his face goes warm and dark, warm and dark."""
    bb = Q.seabed(.7, 8., rocks=6)
    z = Q.ziad((0, .2, 0), 0)
    P = [V.candle((0, 0, 0), .15, None, 9) for _ in range(5)]

    def anim(t, lt, u):
        bb(t)
        zi(T, t, z, (.20, -.36, 1.40, -1.2, .8), (-.30, -.19, .98, 1.05, .35), ease(seg(lt, .1, .7)), brows=.9, yaw=.35 * math.sin(lt * .9), pitch=-.05, blink=lt - .6)
        for i, (E, F, L) in enumerate(P):
            a = lt * .9 + 2 * PI * i / 5
            E.location = (.95 * math.cos(a), .15 + .8 * math.sin(a), 1.25 + .14 * math.sin(a * 2 + i))
            V.flick((E, F, L), t + i)
        cam((lerp(.7, -.4, u), lerp(-3.0, -2.6, u), lerp(1.2, 1.5, u)), (0, 0, 1.36), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_forged(S, T):
    """This card is forged! He bites it like a gold coin, holds it against the lamp, bends it: it whips back into his face."""
    bb, D, r = front(rope=False)
    b = Q.burghi()
    k_ = Q.card(None, 1.25)

    def anim(t, lt, u):
        bb(t)
        q = seg(u, .55, .68)
        bu(T, t, lt, b, -1.0, .9, .35, z=.12, look=(.5, -.1), wide=1. if u > .62 else .2, brow=-.9, arms=(1.9, 2.1), tilt=.10 * math.sin(lt * 8) * (1 - seg(u, .6, .7)), nod=-.25 * math.sin(PI * seg(u, .6, .8)), blink=lt - .2)
        k_.location = (lerp(-.72, -.90, math.sin(PI * q)), .28, 1.12 + .10 * math.sin(PI * q))
        k_.rotation_euler = (lerp(-.3, -1.0, seg(u, .2, .5)) * (1 - q) + .2 * math.sin(lt * 30) * q * (1 - seg(u, .7, 1.)), .2, .3)
        cam((lerp(-.2, -.6, u), lerp(-2.0, -1.8, u), 1.25), (-.95, .8, 1.32), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_strange(S, T):
    """Perhaps. Or she is the strangest guest of this night. She swims alone in front of the giant door; her light runs over the brass ribs."""
    bb, D, r = front(rope=False, k=.75)
    J = Q.Jelly(.5)
    GL = K.light("POINT", (0, 0, 0), 26, (1, .42, .16), .25)
    GL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        J.set(t, None, 0)
        x, z_ = lerp(-1.1, .55, ease(u)), 1.55 + .22 * math.sin(lt * 1.5) - .02 * math.cos(t * 3.4)
        J.E.location, J.E.rotation_euler = (x, .55, z_), (0, .30 * math.cos(lt * 1.5), lt * .3)
        GL.location = (x, 1.0, z_)
        D.set(.10 * ease(seg(u, .5, 1.)))
        cam((lerp(-1.3, .9, u), lerp(-3.0, -4.6, ease(u)), lerp(.9, 1.6, u)), (lerp(-.7, .2, u), 1., lerp(1.5, 1.8, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_stay(S, T):
    """Little one, do not move until we know the truth! He sets a tiny velvet chair under her and ropes it off on all sides; behind him two huge claws and a pair of sunglasses come out of the dark."""
    bb = Q.seabed(.95, 3., rocks=4)
    Q.carpet(-7, 14)
    b = Q.burghi()
    c = Q.chair((.55, -.75, 0), .1, .42)
    J = Q.Jelly(.13)
    R1, R2 = Q.Rope((.25, -1.05, 0), (.90, -1.05, 0)), Q.Rope((.90, -1.05, 0), (.95, -.40, 0))
    L = Q.Lobster((-.75, 3.6, 0), 1.25, .1)
    K.light("SPOT", (-.6, 1.4, 3.8), 260, (1, .85, .6), .2, (-.7, 3.4, .9), None, 40).visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        J.set(t, None, 0)
        J.E.location = (.55, -.78, .42 + .012 * math.sin(t * 3))
        R1.set(0, t)
        R2.set(0, t + 1)
        L.set(t, (.9, .9), (.5 + .5 * math.sin(lt * 9), .5 + .5 * math.sin(lt * 9 + 2)))
        L.E.location.y = lerp(4.6, 2.3, ease(seg(u, .35, 1.)))
        bu(T, t, lt, b, -.30, -.4, .55, look=(.8, -.8), brow=-.6, wide=.4, nod=.14, arms=(.5, 1.5 + .3 * math.sin(lt * 8)), blink=lt - .9)
        cam((lerp(1.2, .3, ease(u)), lerp(-3.0, -4.1, ease(u)), lerp(.75, 1.35, ease(u))), (lerp(.3, -.1, u), 0, lerp(.72, 1.0, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim
