"""Thumbnail of film 12: the umbrella seller on the blue planet; a rain of glass comes in from the side and has gone straight through his best umbrella."""
import math
import random

try:
    import bpy
    from mathutils import Vector
    import cast as C
    import f1205_glass as F
    import kit as K
    import rain as R
    from f402_crowd import place
    from m001_knock import cam, lerp, live
except ImportError:
    pass


def s_thumb(S, T):
    F.blue(1.1)
    b = R.burghi()
    U = R.Um(1, .86, .92, holes=14, seed=4)
    q = random.Random(8)
    m = [K.pbr("tg%d" % i, c, .04, coat=1., alpha=.92, emit=c, es=.35) for i, c in enumerate(((.01, .16, .70), (.02, .38, .80), (.03, .60, .72)))]
    for i in range(64):
        near = i < 7
        L = q.uniform(.20, .34) if near else q.uniform(.07, .22)
        x, y, z = ((-1.35, .55, 1.25, 1.45, -.95, .35, 1.0)[i], q.uniform(-1.9, -1.4), (.95, 2.12, .90, 1.95, 2.10, .72, 1.45)[i]) if near else (q.uniform(-3, 3), q.uniform(-.7, 3.5), q.uniform(.1, 3.2))
        n = q.choice((3, 4, 5))                                                    # a broken pane: a crooked plate with a long tip that flies ahead
        P = [(-L * q.uniform(1.6, 2.4), 0)] + [(L * math.cos(a) * q.uniform(.5, 1.1), L * .55 * math.sin(a) * q.uniform(.5, 1.1)) for a in (lerp(-2.0, 2.0, k / (n - 1)) for k in range(n))]
        d, N = L * .07, len(P)
        v = [(a, e, c) for e in (-d, d) for a, c in P]
        f = [tuple(range(N)), tuple(range(2 * N - 1, N - 1, -1))] + [(k, (k + 1) % N, N + (k + 1) % N, N + k) for k in range(N)]
        o = K.mesh("tsh", v, f, m[i % 3], None, smooth=False)
        o.location, o.rotation_euler = (x, y, z), (q.uniform(-.7, .7), q.uniform(-.30, .10), q.uniform(-.5, .5))
    K.light("AREA", (2.8, -2.6, 1.0), 150, (1, .55, .18), 1.2, (0, 0, 1.4)).visible_glossy = False
    K.light("AREA", (-2.6, -4.2, 3.2), 110, (1, .90, .70), 1.6, (-.3, 0, 1.4))

    def anim(t, lt, u):
        place(b, -.42, -.55, 0, .20)
        C.act(.4, .9, look=(.75, .1), wide=1., brow=-.8, yaw=.14, tilt=-.12, arms=(2.6, 2.3), blink=9)
        R.hold(b, U.E, 1, (.02, -.02, 0), (.45, .50, .3))
        cam((.05, -3.9, 1.30), (.12, .1, 1.40), 31)
        return {}
    return anim


def shots(T):
    return [dict(t0=0, f=live(s_thumb))]
