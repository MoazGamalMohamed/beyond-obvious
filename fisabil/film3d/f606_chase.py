"""FILM 6, scene 6: follow the wire. A handcar, two drivers, three norths, and at the end of the wire: nobody.

Lines: 0 B we follow the wire. and at its end... we find the writer! | 1 Z the wire is hundreds of kilometres long! | 2 B no problem. I push. and you push   (the handcar flies) | 3 Z Burghi! the compass! it is spinning! | 4 B north is here! no, here! no, here! |
5 Z the needles danced everywhere | 6 B north itself is lost! | 7 Z stop! the wire ends here | 8 B it goes down into the ground. and nobody! | 9 Z nobody is holding the wire. but something... is shaking the whole earth | 10 B who can shake the earth?! | 11 Z don't look down. look up
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f601_key import sparks
    from f603_wanted import compass
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_fly",)
SOURCES = [(5, 5, "NOAA NESDIS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_plan)), dict(t0=w(1) - .3, f=live(s_far)), dict(t0=w(2) - .3, f=live(s_push)), dict(t0=T.we(2) + .3, f=live(s_fly)), dict(t0=w(3) - .3, f=live(s_spin)), dict(t0=w(4) - .3, f=live(s_here)),
            dict(t0=w(5) - .3, f=live(s_dance)), dict(t0=w(6) - .3, f=live(s_lost)), dict(t0=w(7) - .3, f=live(s_stop)), dict(t0=w(8) - .3, f=live(s_down)), dict(t0=w(9) - .3, f=live(s_shake)), dict(t0=w(10) - .3, f=live(s_who)), dict(t0=w(11) - .3, f=live(s_up))]


class Car:
    """A handcar: a deck, four wheels, a pump beam. Runs along x. ride(x, phase) every frame."""

    def __init__(self, y=0., s=1.):
        wd, rd, go = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8), K.pbr("trr", (.70, .03, .03), .35, coat=.6), K.pbr("gol", (1, .66, .22), .22, 1.)
        self.E = E = K.empty("car", (0, y, .12))
        E.scale = (s,) * 3
        for i in range(6):
            K.prim("cube", "c0", wd, E, loc=(0, -.42 + .17 * i, .46), scale=(1.10, .078, .035), bevel=.012, size=2)
        for x in (-.85, .85):
            K.prim("cube", "c1", rd, E, loc=(x, 0, .38), scale=(.07, .50, .05), bevel=.012, size=2)
        self.w = []
        for x in (-.70, .70):
            for q in (-1, 1):
                w = K.empty("cw", (x, q * .40, .26), E)
                K.prim("torus", "c2", rd, w, rot=(PI / 2, 0, 0), major_radius=.215, minor_radius=.032, major_segments=50)
                K.prim("cylinder", "c2", go, w, rot=(PI / 2, 0, 0), radius=.05, depth=.09, vertices=20)
                for k in range(3):
                    K.prim("cylinder", "c2", rd, w, rot=(0, PI * k / 3, 0), radius=.014, depth=.42, vertices=10)
                self.w.append(w)
        for q in (-1, 1):
            K.tube("c3", [(-.20, q * .16, .48), (0, q * .10, 1.12)], .028, rd, E)
            K.tube("c3", [(.20, q * .16, .48), (0, q * .10, 1.12)], .028, rd, E)
        self.B = K.empty("cb", (0, 0, 1.12), E)
        K.prim("cube", "c4", wd, self.B, scale=(.62, .035, .045), bevel=.012, size=2)
        for x in (-.62, .62):
            K.prim("cylinder", "c4", go, self.B, loc=(x, 0, 0), rot=(PI / 2, 0, 0), radius=.026, depth=.62, vertices=20)
        self.s = s

    def ride(self, x, a=0., bump=0.):
        """x on the rails, a = angle of the beam."""
        self.E.location.x = x
        self.E.rotation_euler = (.0, bump, 0)
        self.B.rotation_euler.y = a
        for w in self.w:
            w.rotation_euler.y = x / (.24 * self.s)


def grip(E, a, side):
    """Where the handle of one side is, in the car's space."""
    return Vector((side * .62 * math.cos(a), 0, 1.12 - side * .62 * math.sin(a)))


def follow(A):
    """The sky and its light travel with the camera. f(x)."""
    O = [(o, o.location.x) for o in bpy.data.objects if o.type == "LIGHT"] + [(q[0], 0) for q in A.O]

    def f(x):
        for o, x0 in O:
            o.location.x = x0 + x
    return f


def s_plan(S, T):
    """Hat of an explorer, foot (well, wheel) on the rail, one claw into the distance along the wire."""
    A = W.night(1.2, W.RED, (0, 0, 1.4), seed=51.)
    h = W.desert(51)
    W.railway(-26, 26, 1.1)
    L = W.Line((-3, 2.6, 0), (20, 14, 0), 8, 2.8, h)
    W.cactus((-3.6, 5.5, h(-3.6, 5.5)), 1.1, 2, (.55, .10, .06))
    CR = Car(1.1)
    b = W.burghi()
    p = T.w(0, 1) - T.w(0) + .6

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t, 1, .30)
        CR.ride(.8, .12)
        k = ease(seg(lt, .2, .6))
        place(b, -.45, -.15, .02 * abs(math.sin(lt * 5)), lerp(-.3, .75, k))
        C.act(t, T.amp(t, "B"), look=(lerp(0, .9, k), .3), wide=.4, brow=.8, nod=-.08, tilt=.05 * math.sin(lt * 3), arms=(.6, lerp(.6, 1.75, k)), blink=lt - 1.3)
        cam((lerp(-2.0, .2, ease(u)), lerp(-2.8, -4.0, u), lerp(.6, 1.35, u)), (lerp(-.3, .25, u), .4, lerp(1.2, 1.35, u)), 26, roll=lerp(-.11, .05, u))
        return {}
    return anim


def s_far(S, T):
    """From a bird's height: post after post after post, over the hills to the edge of the sky. Two very small heroes."""
    A = W.night(1.4, W.RED, (0, 5, 0), seed=52., bands=((W.GREEN, W.RED, 62, 8.0, 18, .9), (W.RED, W.VIOLET, 68, 12, 22, .8)))
    for q in A.O:
        q[0].scale.x = 5
    h = W.desert(52, size=(150, 150), flat=0, n=240, mesas=False)
    for x, y, s, q in ((-9, 14, 2.2, 1), (12, 22, 2.6, 2), (-16, 30, 3., 3), (7, 7, 1.3, 4), (-5, 5.5, 1.1, 5)):
        W.cactus((x, y, h(x, y)), s, q)
    L = W.Line((1.2, -1, 0), (-14, 62, 0), 16, 2.8, h)
    z, b = W.ziad((-.55, -.2, h(-.55, -.2)), PI - .15), W.burghi()

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t, 2.2, .12)
        hands(z, HANG, ((.50, -.36, 1.30 + .04 * math.sin(lt * 7), -.2, .9), (-.50, -.36, 1.30 + .04 * math.sin(lt * 7 + 1), .2, .9)), .9)
        K.face(z, brows=.6, lids=0, jaw=T.amp(t, "Z"), yaw=.2, pitch=-.05, blink=9)
        S3.wear(z)
        place(b, .35, -.25, h(.35, -.25), PI + .2)
        C.act(t, 0, look=(0, .1), wide=.6, arms=(.6, .6), blink=9)
        q = ease(u)
        cam((lerp(.5, 2.6, q), lerp(-3.2, -6.5, q), lerp(1.7, 6.5, q)), (lerp(-.2, -2.5, q), lerp(1.5, 12, q), lerp(1.5, .6, q)), 26, roll=lerp(.06, -.06, u))
        return {}
    return anim


def riders(CR, y):
    """Burghi at the left handle, Ziad at the right one, face to face. Returns pose(t, T, x, w, k)."""
    z, b = W.ziad((0, 0, 0), 0), W.burghi()

    def pose(t, T, x, a, look=0., scare=0., bend=1.):
        up = a / .45                                                                        # a > 0: the right end is down
        z.location = (x + 1.02, y + .02, .58 - .10 * max(0, up) * bend)
        z.rotation_euler.z = -1.15
        g = grip(CR.E, a, 1) + Vector((x, y, .12))
        M = z.matrix_basis.inverted()
        l = [M @ (g + Vector((0, q * .17, .03))) for q in (-1, 1)]
        l.sort(key=lambda v: -v.x)
        hands(z, HANG, ((l[0].x, l[0].y, l[0].z, -.4, .2), (l[1].x, l[1].y, l[1].z, .4, .2)), 1)
        K.face(z, brows=.4 + .5 * scare, lids=.0, jaw=T.amp(t, "Z"), yaw=-look, pitch=.05, lean=.10 + .16 * up, blink=(t % 2.1) - .3)
        S3.wear(z)
        place(b, x - .98, y, .52 + .05 * up * bend, 1.05)
        C.act(t, T.amp(t, "B"), look=(.5, .1 - .3 * up), wide=.3 + .6 * scare, brow=.5 - .9 * scare, nod=.12 * -up, arms=(1.35 + .35 * up, 1.35 + .35 * up), blink=(t % 1.9) - .2)
    return z, b, pose


def s_push(S, T):
    """They stand on it face to face. He pushes, very relaxed. Ziad goes up and down like a cork."""
    A = W.night(1.1, W.RED, (0, 0, 1.4), seed=53.)
    h = W.desert(53)
    W.railway(-26, 26, .2)
    L = W.Line((-16, 3.4, 0), (16, 3.4, 0), 9, 2.8, h)
    CR = Car(.2)
    z, b, pose = riders(CR, .2)

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        a = .42 * math.sin(lt * (3.0 + 2.2 * u))
        x = -.5 + .5 * lt * lt * .35
        CR.ride(x, a)
        pose(t, T, x, a)
        cam((x + lerp(-1.5, .9, ease(u)), lerp(-3.9, -4.3, u), lerp(1.0, 1.6, u)), (x + .05, .2, lerp(1.25, 1.35, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_fly(S, T):
    """The handcar flies. Posts whip by, a cactus loses its hat, they are flags in the wind."""
    A = W.night(1.2, W.RED, (0, 0, 1.4), seed=54.)
    fo = follow(A)
    h = W.desert(54, size=(130, 40), flat=60, n=240)
    W.railway(-10, 60, .2)
    L = W.Line((-14, 2.2, 0), (62, 2.2, 0), 20, 2.8, h)
    r = random.Random(3)
    for i in range(14):
        x, y = -4 + 4.6 * i + r.uniform(-1, 1), r.choice((-1.9, 3.8, 5.0, 6.5))
        W.cactus((x, y, 0), r.uniform(.6, 1.2), i, (r.uniform(.1, .6), .12, .08) if i % 2 else None)
    CR = Car(.2)
    b = W.burghi()
    z = W.ziad((0, 0, 0), 0)
    dst = K.pbr("dst", (.75, .35, .25), 1., sss=.3, alpha=.55)
    PF = [(K.prim("ico_sphere", "pf", dst, None, subdivisions=3), i) for i in range(20)]
    f = sparks(36, .014)
    ht = W.cowhat(None, (0, 0, 0), .8, (.55, .12, .08))

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        x = 1 + 13.5 * lt
        fo(x)
        a = .42 * math.sin(lt * 21)
        bump = .03 * math.sin(lt * 34)
        CR.ride(x, a, bump)
        z.location, z.rotation_euler = (x + .95, .22, .60 + .10 * abs(math.sin(lt * 10))), (0, 0, -1.2)
        M = z.matrix_basis.inverted()
        g = grip(CR.E, a, 1) + Vector((x, .2, .12))
        l = sorted([M @ (g + Vector((0, q * .17, .03))) for q in (-1, 1)], key=lambda v: -v.x)
        hands(z, HANG, ((l[0].x, l[0].y, l[0].z, -.4, .2), (l[1].x, l[1].y, l[1].z, .4, .2)), 1)
        K.face(z, brows=1, lids=-.1, jaw=.9, yaw=.3, pitch=-.1, lean=.25, blink=9)
        S3.wear(z)
        place(b, x - .98, .2, .56 + .06 * abs(math.sin(lt * 10.5)), 1.1)
        b.rotation_euler.y = -.12
        C.act(t, 0, look=(.6, .1), wide=.6, brow=.9, tilt=-.12 + .05 * math.sin(lt * 20), arms=(1.4 + .4 * math.sin(lt * 21),) * 2, blink=9)
        for o, i in PF:
            q = (lt * 2.2 + i / 20) % 1
            o.location = (x - .9 - 3.2 * q, .2 + .5 * math.sin(i * 3) * q, .15 + .5 * q)
            o.scale = (.05 + .32 * q * (1.2 - q),) * 3
        f(lt * 1.5, (x - .75, -.2, .18), True, .55)
        q = seg(lt, .15, 1.6)
        ht.location, ht.rotation_euler = (x + lerp(2.6, -2.8, q), -.5, 1.9 + 1.0 * math.sin(PI * q)), (5 * q, 3 * q, 6 * q)
        cam((x + lerp(3.4, -.6, ease(u)), lerp(-3.0, -4.4, ease(u)), lerp(.55, 1.5, u)), (x + lerp(.3, .1, u), .2, 1.2), lerp(25, 27, u), roll=lerp(.14, -.10, u) + .012 * math.sin(lt * 40))
        return {}
    return anim


def s_spin(S, T):
    """Ziad holds the compass in his flat hand. The needle is a propeller and tries to take off."""
    A = W.night(1.1, W.RED, (0, 0, 1.3), seed=55.)
    fo = follow(A)
    h = W.desert(55, size=(130, 40), n=200)
    L = W.Line((-4, 2.6, 0), (60, 2.6, 0), 17, 2.8, h)
    z = W.ziad((0, 0, 0), .1)
    CE, N = compass(None, .115)
    f = sparks(12, .004, (.4, .7, 1))

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        x = 5.5 * lt
        fo(x)
        z.location.x, z.location.z = x, .02 * math.sin(lt * 23)
        g = Vector((.12, -.46, 1.30 + .05 * abs(math.sin(lt * 9))))
        hands(z, HANG, ((g.x + .02, g.y + .02, g.z - .05, -.2, 1.5), (-.22, -.42, 1.22, .3, 1.2)), 1)
        K.face(z, brows=1, lids=-.12, jaw=T.amp(t, "Z"), yaw=.05, pitch=.26, blink=lt - 1.0)
        S3.wear(z)
        CE.location, CE.rotation_euler = (x + g.x, g.y - .06, g.z + .02), (.55, .08 * math.sin(lt * 20), 0)
        N.rotation_euler.z = 26 * lt
        f(lt, (x + g.x, g.y - .06, g.z + .06), True, .16)
        cam((x + lerp(1.0, -.25, ease(u)), lerp(-1.35, -1.75, u), lerp(1.95, 1.72, u)), (x + .04, 0, lerp(1.42, 1.50, u)), 28, roll=lerp(.13, -.07, u))
        return {}
    return anim


def s_here(S, T):
    """He is the compass now: his arms are the needle, the wheel is the pivot. Here! No, here! No, here!"""
    A = W.night(1.2, W.RED, (0, 0, 1.1), seed=56.)
    W.desert(56, flat=14)
    ms = [K.pbr("nr%d" % i, c, .4, coat=.6, emit=c, es=.35) for i, c in enumerate(((.95, .05, .04), (1, .60, .04), (.05, .35, .95)))]
    AR = []
    for i, a in enumerate((-.95, .15, 1.15)):                                             # three signs that all say north
        E = K.empty("ar", (1.35 * math.sin(a), 1.0 - 1.0 * math.cos(a) * .1, 0), None)
        K.prim("cylinder", "a0", K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9), E, loc=(0, 0, .6), radius=.035, depth=1.3, vertices=16)
        P = K.empty("ap", (0, -.05, 1.35), E)
        P.rotation_euler.y = a * 1.35
        v = [(-.09, 0, -.36), (.09, 0, -.36), (.09, 0, .08), (.21, 0, .08), (0, 0, .42), (-.21, 0, .08), (-.09, 0, .08)]
        o = K.mesh("a1", v, [tuple(range(7))], ms[i], P, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .05
        AR.append((E, P, i, a))
    b = W.burghi()
    W4 = T.lines[4]["words"]
    n = len(W4)
    ts = [W4[min(n - 1, int(round(i * n / 3)))]["t0"] - T.w(4) + .3 if "t0" in W4[0] else .3 + i * .9 for i in range(3)]

    def anim(t, lt, u):
        A.move(t)
        c = sum(lt >= q - .15 for q in ts) - 1
        c = max(0, c)
        a0, a1 = (AR[c - 1][3] if c else 0), AR[c][3]
        k = ease(seg(lt, ts[c] - .15, ts[c] + .08))
        a = lerp(a0, a1, k)
        for E, P, i, q in AR:
            hop = math.exp(-5 * max(0, lt - ts[i])) * abs(math.sin((lt - ts[i]) * 14)) if lt > ts[i] else 0
            s = ease(seg(lt, ts[i] - .12, ts[i] + .05))
            E.location.z = lerp(-2.4, 0, s) + .12 * hop
            P.rotation_euler.y = q * 1.35 + .25 * math.sin(lt * 9 + i) * hop + .05 * math.sin(lt * 5 + i)
        place(b, 0, -.15, .06 * abs(math.sin(lt * 11)), a * .9)
        C.act(t, T.amp(t, "B"), look=(a * .8, .3), wide=.8, brow=[.5, -.5, -.9][c], tilt=.18 * a, arms=(1.0 + (1.6 if a > 0 else 0), 1.0 + (1.6 if a <= 0 else 0)), blink=9)
        cam((lerp(-1.1, .8, ease(u)), lerp(-2.7, -3.5, u), lerp(.8, 1.3, u)), (0, .1, lerp(1.05, 1.12, u)), 28, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_dance(S, T):
    """A ballroom of compasses. The needles have taken off their glass and waltz in pairs, red with blue."""
    K.world((.02, .01, .045), 1)
    fl = K.pbr("bfl", (.05, .02, .08), .12, coat=1.)
    K.prim("cube", "fl", fl, None, loc=(0, 2, -.03), scale=(9, 7, .03), size=2)
    r = random.Random(9)
    CS = []
    for i in range(11):
        CE, N = compass(None, .30)
        x, y = ((i % 4) - 1.5) * 1.05 + (.5 if (i // 4) % 2 else 0), .2 + 1.05 * (i // 4)
        CE.location = (x, y, 0)
        CE.rotation_euler.z = r.uniform(0, 6)
        CS.append((CE, N, r.random(), x, y))
    ND = []
    for i in range(6):                                                                  # the dancers stand on their points
        E = K.empty("nd")
        c = [(.90, .03, .03), (.05, .16, .70)][i % 2]
        m = K.pbr("nd%d" % (i % 2), c, .25, coat=1., emit=c, es=.25)
        o = K.mesh("n", [(0, 0, 0), (.13, 0, .42), (0, 0, 1.0), (-.13, 0, .42), (0, .045, .42), (0, -.045, .42)], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 0, 5), (0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)], m, E, smooth=False)
        e = Z5.eyes(E, .040, .050, -.045, .56)
        for q in (-1, 1):
            K.tube("na", [(q * .10, 0, .44), (q * .20, -.05, .40), (q * .26, -.02, .50)], .014, m, E)
        ND.append((E, e, i))
    SP = [K.light("SPOT", (x, -1.5, 5.0), 420, c, .1, (0, 1, 0), angle=34) for x, c in ((-2.4, W.RED), (0, (1, .85, .6)), (2.4, (.2, .5, 1)))]
    K.light("AREA", (0, -3.4, 1.6), 45, (1, .75, .55), 1.6, (0, .6, .5))

    def anim(t, lt, u):
        for CE, N, p, x, y in CS:
            N.rotation_euler.z = (7 + 5 * p) * lt * (1 if p > .5 else -1) + 6 * p
            CE.location.z = .03 * abs(math.sin(lt * 8 + p * 6))
        for i, s in enumerate(SP):
            s.location.x = (-2.4, 0, 2.4)[i] + 1.3 * math.sin(lt * 1.9 + i * 2)
        for E, e, i in ND:
            pr = i // 2
            a = lt * 3.1 * (1 if pr % 2 else -1) + pr * 2.1
            cx, cy = ((-1.05, .55), (.95, .35), (.05, 1.35))[pr]
            q = 1 if i % 2 else -1
            cx += .35 * math.sin(lt * 1.3 + pr * 2)
            E.location = (cx + q * .20 * math.cos(a), cy + q * .20 * math.sin(a), .10 + .10 * abs(math.sin(lt * 6.2 + pr)))
            E.rotation_euler = (.10 * math.sin(a), .16 * math.sin(lt * 6.2 + i), .5 * math.sin(a))
            Z5.look(e, q * .6, .1, .040, .06 if (lt + i * .3) % 1.7 < .15 else 9, .1)
        cam((lerp(-1.9, 1.2, ease(u)), lerp(-2.7, -3.4, u), lerp(.8, 1.7, u)), (0, .7, lerp(.50, .42, u)), 27, roll=lerp(-.13, .09, u))
        return {}
    return anim


def s_lost(S, T):
    """A 'missing' poster: north, last seen this evening. He pins it to a cactus."""
    A = W.night(1., W.VIOLET, (0, 0, 1.3), seed=58.)
    W.desert(58, flat=14)
    W.cactus((.70, .45, -.1), 1.25, 3, (.45, .28, .12))
    from f603_wanted import poster
    P = poster(None, .56, .76)
    P.location = (.66, .13, 1.30)
    v = [(-.05, 0, -.13), (.05, 0, -.13), (.05, 0, .04), (.13, 0, .04), (0, 0, .20), (-.13, 0, .04), (-.05, 0, .04)]
    o = K.mesh("a1", v, [tuple(range(7))], K.pbr("nr0", (.95, .05, .04), .4, coat=.6, emit=(.95, .05, .04), es=.35), P, smooth=False, loc=(0, -.03, .10))
    o.modifiers.new("t", "SOLIDIFY").thickness = .03
    e = Z5.eyes(P, .026, .034, -.055, .15)
    b = W.burghi()

    def anim(t, lt, u):
        A.move(t)
        o.rotation_euler.y = .5 * math.sin(lt * 4)
        P.rotation_euler = (0, .02 * math.sin(lt * 5), 0)
        Z5.look(e, math.sin(lt * 6), -.4, .026, lt - .9, .5)
        place(b, -.35, -.10, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.8 if lt < 1.0 else 0, .1), wide=.8, brow=-1, tilt=.10 * math.sin(lt * 2.4), arms=(2.5, 1.7), blink=lt - 1.1)
        cam((lerp(1.0, -.2, ease(u)), lerp(-1.9, -2.6, u), lerp(1.5, 1.3, u)), (lerp(.35, .12, u), 0, lerp(1.30, 1.24, u)), 27, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_stop(S, T):
    """Full brake: a fan of sparks from four wheels; they stop one hand from the last post."""
    A = W.night(1.1, W.RED, (0, 0, 1.4), seed=59.)
    h = W.desert(59, flat=8)
    W.railway(-26, 2.0, .2)
    L = W.Line((-24, 1.5, 0), (2.5, .9, 0), 8, 2.7, h)
    K.prim("cube", "bf", K.pbr("trr", (.70, .03, .03), .35, coat=.6), None, loc=(2.1, .2, .5), scale=(.08, .62, .16), bevel=.03, size=2)
    CR = Car(.2)
    z, b, pose = riders(CR, .2)
    F = [sparks(36, .013) for _ in range(2)]
    LG = K.light("POINT", (0, 0, 0), 0, (1, .5, .15), .1)
    d = .95

    def anim(t, lt, u):
        A.move(t)
        L.pulse(t)
        q = min(1, lt / d)
        x = .55 - 6.5 * (1 - q) ** 2
        on = q < .97
        CR.ride(x, .30 * math.sin(lt * 15) * (1 - q), .10 * (1 - q) - .16 * math.exp(-5 * max(0, lt - d)) * math.sin(max(0, lt - d) * 16) * (lt > d))
        pose(t, T, x, .30 * math.sin(lt * 15) * (1 - q), look=-.4 * (lt > d), scare=1 - .6 * seg(lt, d, d + .8))
        for i, f in enumerate(F):
            f(lt * 1.4, (x + (-.7 if i else .7), -.2, .17), on, .75 * (1.1 - q))
        LG.location, LG.data.energy = (x, -.5, .3), 60 * (1 - q)
        cam((lerp(.6, 1.7, ease(u)), lerp(-3.6, -4.8, ease(u)), lerp(.5, 1.6, u)), (lerp(-.6, .8, ease(seg(lt, 0, d))), .2, lerp(1.1, 1.35, u)), 27, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_down(S, T):
    """The wire comes down the last post and disappears into a hole. He looks in with a lamp: it is only earth."""
    A = W.night(1., W.RED, (0, 0, .9), seed=60.)
    hh = W.desert(60, flat=8)
    wd = K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9)
    K.prim("cylinder", "p0", wd, None, loc=(.55, .45, 1.3), radius=.075, depth=3.0, vertices=24)
    cu = K.pbr("cwr", (.95, .38, .12), .25, 1., emit=(1, .22, .04), es=.5)
    P = [(.45, .36, 2.8), (.46, .36, 1.6), (.42, .34, .8), (.30, .05, .22), (.22, -.12, .03), (.22, -.14, -.3)]
    K.tube("w", P, .016, cu)
    ea = K.pbr("ear", (.10, .035, .025), .95, bump=1., bscale=8)
    r = random.Random(4)
    for i in range(36):
        a = 2 * PI * i / 36
        q = r.uniform(.24, .34)
        K.prim("ico_sphere", "cl", ea, None, loc=(.22 + q * math.cos(a), -.14 + .8 * q * math.sin(a), .015), subdivisions=2, radius=r.uniform(.03, .065))
    K.prim("cylinder", "ho", K.pbr("5h", (.001, .001, .002), 1.), None, loc=(.22, -.14, .012), scale=(1, .8, 1), radius=.23, depth=.012, vertices=50)
    B = [K.prim("ico_sphere", "pu", K.pbr("pul", (1, .8, .5), .4, emit=(1, .50, .14), es=5.), None, subdivisions=2, radius=.04) for _ in range(6)]
    b = W.burghi()
    LM = K.empty("lm")
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "l0", go, LM, loc=(0, 0, -.10), radius=.07, depth=.03, vertices=30)
    K.prim("cylinder", "l1", K.pbr("lgl", (1, .8, .5), .1, emit=(1, .62, .22), es=2.5), LM, radius=.055, depth=.16, vertices=30)
    K.prim("cylinder", "l2", go, LM, loc=(0, 0, .10), radius=.07, depth=.03, vertices=30)
    K.prim("torus", "l3", go, LM, loc=(0, 0, .16), rot=(PI / 2, 0, 0), major_radius=.05, minor_radius=.007)
    L = K.light("POINT", (0, 0, 0), 7, (1, .68, .32), .06)

    def anim(t, lt, u):
        A.move(t)
        for i, o in enumerate(B):
            x = ((lt * .7 + i / 6) % 1) * (len(P) - 1)
            j = min(int(x), len(P) - 2)
            o.location = Vector(P[j]).lerp(Vector(P[j + 1]), x - j)
        k = ease(seg(lt, .1, .8))
        g = seg(lt, T.we(8) - T.w(8) - .6, T.we(8) - T.w(8) - .2)
        place(b, -.40, .05, 0, .65)
        b.rotation_euler.x = .30 * k * (1 - g)
        C.act(t, T.amp(t, "B"), look=(.6 * (1 - g), lerp(-.95, .2, g)), wide=.7 + .3 * g, brow=-.4, nod=lerp(.30, 0, g), arms=(.5 + 1.2 * g, 1.25), blink=lt - 1.2)
        LM.location, LM.rotation_euler = (.02, -.36, .72 + .02 * math.sin(lt * 3)), (0, .12 * math.sin(lt * 4), 0)
        L.location = LM.location + Vector((0, -.1, 0))
        cam((lerp(1.5, -.3, ease(u)), lerp(-1.6, -2.7, ease(u)), lerp(.45, 1.35, u)), (.08, 0, lerp(.55, .92, u)), 28, roll=lerp(.12, -.06, u))
        return {}
    return anim


def globe(loc=(0, 0, 0), r=1., par=None):
    """The Earth as a cutie: blue ball with land in relief and clouds. Returns (E, sphere)."""
    E = K.empty("gb", loc, par)
    K.prim("uv_sphere", "g0", K.pbr("gsea", (.015, .14, .42), .18, coat=1., emit=(.01, .10, .4), es=.12), E, segments=120, ring_count=70, radius=r)
    ln = K.pbr("glnd", (.16, .36, .08), .85, bump=.6, bscale=9, col2=(.42, .30, .12), cscale=2.2)
    o = K.prim("ico_sphere", "g1", ln, E, subdivisions=7, radius=r)
    for v in o.data.vertices:
        d = v.co.normalized()
        n = K.fbm(d.x * 1.7 + 4, d.y * 1.7, d.z * 1.7 + 2, 5)
        v.co = d * r * (1 + max(-.03, min(.045, .22 * (n - .06))))
    cl = K.pbr("gcl", (.95, .95, 1), 1., sss=.3)
    rr = random.Random(6)
    for i in range(24):
        a, z = rr.uniform(0, 6.28), rr.uniform(-.75, .75)
        c = math.sqrt(1 - z * z)
        for k in range(4):
            d = Vector((c * math.cos(a + .10 * k), c * math.sin(a + .10 * k), z + .02 * math.sin(k * 2))).normalized()
            K.prim("ico_sphere", "g2", cl, E, loc=d * r * 1.11, scale=(1, 1, .55), subdivisions=3, radius=r * rr.uniform(.05, .10))
    return E


def s_shake(S, T):
    """The whole Earth in the dark, and it trembles like a bell that somebody has struck."""
    K.world((.004, .004, .016), 1)
    G = globe((0, 0, 0), 1.)
    r = random.Random(2)
    st = K.pbr("sts", (1, 1, 1), .5, emit=(.9, .95, 1), es=2.5)
    for i in range(150):
        d = Vector((r.uniform(-1, 1), r.uniform(.3, 1), r.uniform(-1, 1))).normalized() * 16
        K.prim("ico_sphere", "st", st, None, loc=d, subdivisions=1, radius=r.uniform(.012, .035))
    RG = [K.prim("torus", "rg", K.pbr("rgg", (.2, .8, 1), .4, emit=(.10, .55, 1), es=1.6), None, major_radius=1, minor_radius=.006, major_segments=120, minor_segments=8) for _ in range(6)]
    wr = K.pbr("cwr3", (.95, .38, .12), .25, 1., emit=(1, .30, .06), es=1.)
    N = 260
    o = K.mesh("wi", [(0, 0, 0)] * (N * 6), [(j * 6 + q, j * 6 + (q + 1) % 6, (j + 1) * 6 + (q + 1) % 6, (j + 1) * 6 + q) for j in range(N - 1) for q in range(6)], wr)
    K.light("AREA", (-4, -3.4, 2.5), 420, (1, .80, .55), 1.6, (0, 0, 0))
    K.light("AREA", (4, 1.5, -1), 220, (.35, .2, 1), 2., (0, 0, 0))

    def anim(t, lt, u):
        k = ease(seg(lt, T.w(9, 2) - T.w(9), T.w(9, 2) - T.w(9) + .6)) if len(T.lines[9]["words"]) > 3 else 1
        s = math.sin(lt * 47) * k
        G.location = (.022 * s, 0, .016 * math.sin(lt * 39) * k)
        G.scale = (1 + .012 * math.sin(lt * 31) * k, 1, 1 - .012 * math.sin(lt * 31) * k)
        G.rotation_euler = (.35, .08 * math.sin(lt * 21) * k, .35 * lt)
        co = []
        for j in range(N):                                                               # the wire: once around the world
            a = 2 * PI * j / (N - 1)
            rr_ = 1.13 + .05 * k * math.sin(a * 24 + lt * 20)
            for q in range(6):
                c = PI / 3 * q
                co += (G.location.x + (rr_ + .010 * math.cos(c)) * math.cos(a), (rr_ + .010 * math.cos(c)) * math.sin(a) * .97, .28 * math.sin(a + .6) + .010 * math.sin(c))
        o.data.vertices.foreach_set("co", co)
        o.data.update()
        for i, g in enumerate(RG):
            q = (lt * .8 + i / 6) % 1
            g.scale = (1.1 + 1.5 * q,) * 3
            g.rotation_euler = (PI / 2, 0, 0)
            g.hide_render = k < .3 or q > .8
        cam((lerp(-1.4, 1.0, ease(u)), lerp(-3.9, -5.4, ease(u)), lerp(.5, 1.0, u)), (.0, 0, 0), 26, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_who(S, T):
    """He measures his own arm muscle. It is a spring. He looks at the ground, then at Ziad, who holds quite still."""
    A = W.night(1.1, W.RED, (0, 0, 1.3), seed=62.)
    W.desert(62, flat=14)
    W.railway(-26, 26, 2.2)
    CR = Car(2.2)
    b = W.burghi()
    r = random.Random(4)
    ro = K.pbr("rck", (.24, .09, .09), .95, bump=1., bscale=5)
    RK = [(K.prim("ico_sphere", "rk", ro, None, subdivisions=3, radius=r.uniform(.03, .085)), r.uniform(-1.6, 1.6), r.uniform(-.8, 1.4), r.random()) for _ in range(38)]

    def anim(t, lt, u):
        A.move(t)
        CR.ride(.9 + .02 * math.sin(lt * 33), .1 * math.sin(lt * 9))
        q = abs(math.sin(lt * 9))
        for o, x, y, p in RK:                                                          # everything on the ground hops
            o.location = (x, y, .03 + .22 * p * abs(math.sin(lt * 11 + p * 6)))
            o.rotation_euler = (lt * 5 * p, lt * 4, p)
        place(b, .012 * math.sin(lt * 41), 0, .03 * q, .12 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 2.6), -.5), wide=1, brow=-.8, shake=.6, arms=(1.3, 1.3), blink=lt - 1.0)
        cam((lerp(-1.2, .5, ease(u)) + .008 * math.sin(lt * 37), lerp(-2.2, -3.0, u), lerp(.5, 1.15, u) + .008 * math.sin(lt * 43)), (0, 0, lerp(1.0, 1.05, u)), 27, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_up(S, T):
    """His finger goes up; the picture follows it, past the wires and the curtains, to one bright point."""
    A = W.night(1.5, W.RED, (0, 0, 1.4), seed=63.)
    h = W.desert(63)
    L = W.Line((1.6, 1.8, 0), (-10, 20, 0), 7, 2.8, h)
    z, b = W.ziad((-.42, .1, 0), .05), W.burghi()
    p = T.w(11, 3) - T.w(11) + .2 if len(T.lines[11]["words"]) > 3 else 1.2

    def anim(t, lt, u):
        A.move(t, 1.2)
        L.pulse(t)
        k = ease(seg(lt, p - .3, p + .2))
        hands(z, HANG, ((.30, -.36, 1.10, -.2, .8), (lerp(-.34, -.36, k), lerp(-.36, -.30, k), lerp(1.12, 2.02, k), .1, .1)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(.30, .05, k), pitch=lerp(.12, -.34, k), blink=lt - .7)
        S3.wear(z)
        place(b, .50, -.05, 0, -.25)
        q = ease(seg(lt, p + .15, p + .5))
        C.act(t, 0, look=(lerp(-.7, 0, q), lerp(-.7, 1, q)), wide=.9, brow=-.4, nod=lerp(.15, -.38, q), arms=(.5, .5), blink=lt - 1.0)
        g = ease(seg(lt, p + .1, max(p + .9, lt / max(u, 1e-3))))
        cam((lerp(.5, 0, ease(u)), lerp(-3.0, -3.6, u), lerp(1.4, .55, ease(u))), (0, lerp(0, 1.2, g), lerp(1.20, 3.4, g)), lerp(27, 22, g), roll=lerp(.07, -.05, u))
        return {}
    return anim
