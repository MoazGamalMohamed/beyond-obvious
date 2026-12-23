"""FILM 15, scene 4: the highway.

Lines: 0 B this road is cleaner than our street! | 1 Z they clean it every day | 2 B give me a leaf, my lady! I shall help you! | 3 B it is very heavy! how do they carry it? | 4 Z one ant may carry eight times her own weight! | 5 B and this little one, why does she sit on top of the leaf? is she on a picnic? |
6 Z no; she is a guard | 7 B and where is the enemy? | 8 Z above us! a fly that wants to put its egg into the head of an ant! | 9 B into her head?! I have a very big head! | (the fly dives; the smallest one of all jumps up and kicks) 10 Z did you see? the smallest of them is the bravest | 11 B thank you, my little lady!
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
SOURCES = [(1, 1, "San Diego Zoo"), (4, 4, "Discover Wildlife"), (6, 8, "San Diego Zoo")]
FULL = ("s_kick",)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_clean)), dict(t0=w(1) - .3, f=live(s_sweep)), dict(t0=w(2) - .3, f=live(s_give)), dict(t0=w(3) - .3, f=live(s_heavy)), dict(t0=w(4) - .3, f=live(s_eight)), dict(t0=w(5) - .3, f=live(s_picnic)), dict(t0=w(6) - .3, f=live(s_guard)),
            dict(t0=w(7) - .3, f=live(s_where)), dict(t0=w(8) - .3, f=live(s_above)), dict(t0=w(9) - .3, f=live(s_head)), dict(t0=T.we(9) + .1, f=live(s_kick)), dict(t0=w(10) - .3, f=live(s_brave)), dict(t0=w(11) - .3, f=live(s_thanks))]


def traffic(M, n=34, side=.8, s=1., seed=1, back=True):
    """Two lanes: sails come towards us on one side, empty jaws go back on the other. Returns set(t)."""
    A_, B_ = A.Horde(n, s, seed=seed), A.Horde(n if back else 1, s, False, seed=seed + 1)
    q = random.Random(seed)
    pa, pb, w = [q.random() for _ in range(n)], [q.random() for _ in range(n)], [q.uniform(-.25, .25) for _ in range(n)]
    Y0, Y1 = -5., 24.

    def mv(t, v=1.5):
        P, D = [], []
        for p, e in zip(pa, w):
            y = Y1 - ((p + t * v / 29) % 1) * 29
            c, r = A.road(M, y, side + e)
            P.append(c), D.append(r)
        A_.set(t, P, D)
        P, D = [], []
        for p, e in zip(pb, w):
            y = Y0 + ((p + t * v * 1.2 / 29) % 1) * 29 if back else -40
            c, r = A.road(M, y, -side + e)
            P.append(c), D.append(r + PI)
        B_.set(t, P, D)
    return mv


def s_clean(S, T):
    """This road is cleaner than our street! Between green towers runs a polished road, two lanes, thousands on it. He rolls beside the sails, draws a claw over the ground and looks at it: not a crumb."""
    M = A.Meadow("morn", 1.1, clear=2.1, seed=11, n=80)
    mv = traffic(M, 32, 1.15)
    b = A.burghi()

    def anim(t, lt, u):
        M.set(t)
        mv(t)
        y = lerp(2.4, -.2, ease(u))
        x = M.road(y) - .05
        k = seg(u, .55, .75)
        bu(T, t, lt, b, x, y, .15 + .3 * math.sin(lt * 1.6), z=0, look=(lerp(.4, .5, k), lerp(-.3, .2, k)), wide=.7, brow=.8, nod=.10 * (1 - k), arms=(1.2, lerp(.8, 2.2, k)), blink=lt - 1.4)
        A.jiggle(t, 1., .5)
        cam((lerp(.5, -.8, ease(u)), lerp(-3.4, -3.7, u), lerp(2.6, 1.3, ease(u))), (lerp(.2, .1, u), lerp(4, 1, u), lerp(1.0, 1.1, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sweep(S, T):
    """They clean it every day. A road gang: one sweeps with a tuft of moss, two roll a pebble off the road, Ziad steps aside politely."""
    M = A.Meadow("morn", 1.1, clear=2.3, seed=12)
    a, c, d = A.Ant(.95), A.Ant(1.), A.Ant(1.)
    st = K.pbr("bgs", (.42, .32, .18), .8, bump=.7, bscale=5, col2=(.24, .21, .12), cscale=1.4)
    RK = L.blob(None, (0, 0, .5), .55, st, 3, .95, .12, 4)
    BR = K.empty("brm", (.42, 0, -.02), a.H)
    K.tube("brm", [(0, 0, 0), (.30, 0, -.20)], .025, L.WOOD(), BR)
    q = random.Random(2)
    for i in range(46):
        x, y = q.uniform(-.05, .05), q.uniform(-.22, .22)
        K.tube("brm", [(.30 + x, y * .4, -.20), (.42 + x * 2, y, -.46)], .014, A.leafmat(q.randrange(3)), BR, [1, .4])
    z = A.ziad((-1.75, .9, M.h(-1.75, .9)), .5)
    n = 90
    D = W.Dots(n, (.55, .36, .14), .3, "dus")
    qq = np.random.default_rng(1)
    p, r, f = qq.uniform(0, 1, n), qq.uniform(-.4, .4, n), qq.uniform(.3, 1, n)

    def anim(t, lt, u):
        M.set(t)
        sw = math.sin(lt * 5)
        a.put(lerp(-1.4, -.5, u), -.45, 0, -.25)
        a.set(t, .4, yaw=.55 * sw, pitch=.12, jaw=.1, blink=lt - 1.5)
        g = (p + lt * .8) % 1
        D.set(np.stack([lerp(-1.4, -.5, u) + .75 + .9 * g * f, -.6 + .5 * sw * f + r, .08 + .5 * g * f], 1), .022 * (1 - g) * f)
        x = lerp(.55, 2.3, ease(u))
        RK.location, RK.rotation_euler = (x, .75, .50 + M.h(x, .75) * .8), (0, (x - .5) * 1.9, 0)
        c.put(x - 1.05, .60, 0, .12)
        d.put(x - 1.0, 1.05, 0, -.20)
        c.set(t, 1, pitch=-.12, jaw=.5)
        d.set(t + .2, 1, pitch=-.12, jaw=.5)
        zi(T, t, z, (.30, -.34, 1.12, -1.2, .3), None, ease(seg(u, .1, .3)), brows=.4, yaw=.2, blink=lt - 1.1)
        cam((lerp(-.9, .5, ease(u)), lerp(-3.6, -3.9, u), lerp(1.5, 1.2, u)), (lerp(-.5, .2, u), .4, .85), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_give(S, T):
    """Give me a leaf, my lady! I shall help you! He bows like a gentleman, the belly swings up behind; a carrier stops, looks at the camera, and simply lets go."""
    M = A.Meadow("morn", 1.1, clear=2.2, seed=13)
    b = A.burghi()
    a = A.Ant(1.05)
    E = A.piece(None, 1.0, 5, 1)
    mv = traffic(M, 14, 1.75, .9, 5, False)

    def anim(t, lt, u):
        M.set(t)
        mv(t)
        k = math.sin(PI * seg(u, .10, .55))
        g = ease(seg(u, .74, .92))
        bu(T, t, lt, b, -.72, 0, .75, z=0, look=(.5, .2 + .5 * g), wide=.4 + .6 * g, brow=.8, nod=.35 * k, arms=(lerp(1., 2.5, g), lerp(1.8, 2.5, g)), blink=lt - 1.9)
        b.rotation_euler.x = .30 * k
        A.jiggle(t, 1.)
        a.put(.95, .15, 0, PI + .35)
        a.set(t, 0, yaw=lerp(0, 1.0, ease(seg(u, .55, .65))) * (1 - seg(u, .8, .9)), pitch=-.1, jaw=.15 + .5 * g, wide=.4 * seg(u, .55, .62), brow=-.4, blink=lt - 2.4)
        bpy.context.view_layer.update()
        q = a.H.matrix_world @ Vector((.30, 0, -.02))
        e = Vector((-.42, -.38, 1.05))
        E.location = q.lerp(e, g)
        E.rotation_euler = (0, lerp(-.30, .25, g), lerp(2.6, .6, g))
        cam((lerp(.9, -.5, ease(u)), lerp(-3.5, -3.1, u), lerp(1.1, 1.3, u)), (lerp(.1, .0, u), 0, 1.05), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_heavy(S, T):
    """It is very heavy! He sways under the green sail, forwards, backwards, in a circle, the wheel squeals, and slowly it comes down over him like a tent; two eyes look out."""
    M = A.Meadow("morn", 1.1, clear=2.2, seed=14)
    b = A.burghi()
    mv = traffic(M, 14, 1.9, .9, 6, False)
    E = A.piece(None, 1.25, 9, 1)

    def anim(t, lt, u):
        M.set(t)
        mv(t)
        s = .35 * math.sin(lt * 3.4) * (1 - seg(u, .6, .75))
        d = seg(u, .66, .84) ** 2
        x = .45 * math.sin(lt * 3.4 - .5) * (1 - seg(u, .6, .75))
        bu(T, t, lt, b, x, 0, .2, z=-.02, look=(.5 * math.sin(lt * 3.4) * (1 - d), .8 - 1.0 * d), wide=1., brow=-.8, tilt=.4 * s, arms=(2.75, 2.75), blink=lt - 3.4)
        b.rotation_euler.y = .5 * s
        b.rotation_euler.x = .10 * d
        A.jiggle(t, 2.)
        E.location = (x + 1.3 * math.sin(.5 * s), lerp(-.20, -.12, d), lerp(1.36, .22, d))
        E.rotation_euler = (lerp(.0, .28, d), .5 * s, .1)
        cam((lerp(-.8, .6, ease(u)), lerp(-3.7, -3.2, u), lerp(1.2, 1.4, u)), (0, 0, lerp(1.35, 1.15, u)), 29, roll=lerp(.06, -.05, u) - .1 * s)
        return {}
    return anim


def s_eight(S, T):
    """One ant may carry eight times her own weight! She walks past with a leaf; on it stand eight other ants in two rows like on a bus, and wave."""
    M = A.Meadow("morn", 1.1, clear=2.4, seed=15)
    a = A.Ant(1.1)
    pf = K.empty("pfm", (0, 0, 0))
    v = [(1.25 * f * math.cos(x) * 1.15, 1.05 * f * math.sin(x), .10 * f * f + .02 * math.sin(5 * x)) for f in np.linspace(0, 1, 7) for x in np.linspace(0, 2 * PI, 48, endpoint=False)]
    K.mesh("pfm", v, [(j * 48 + i, j * 48 + (i + 1) % 48, (j + 1) * 48 + (i + 1) % 48, (j + 1) * 48 + i) for j in range(6) for i in range(48)], A.leafmat(1), pf).modifiers.new("t", "SOLIDIFY").thickness = .04
    p0 = A.Ant(.52)
    PS = [p0] + [A.clone(p0) for _ in range(7)]
    for i, p in enumerate(PS):
        p.E.parent = pf

    def anim(t, lt, u):
        M.set(t)
        x = lerp(-1.3, .9, u)
        a.put(x, .1, 0, -.35)
        a.set(t, .8, yaw=-.35, pitch=-.30, jaw=.3, wide=.2, brow=.4, blink=lt - 1.6)
        st = .03 * math.sin(20 * t)
        pf.location, pf.rotation_euler = (x + .05, .05, 1.22 + st), (.06 * math.sin(lt * 4), .05 * math.sin(lt * 5), -.35)
        for i, p in enumerate(PS):
            p.put(-.72 + .48 * (i % 4), (-.42, .42)[i // 4], .07, -1.2)
            p.set(t + i * .3, .15, yaw=.4 * math.sin(lt * 2 + i), pitch=-.1, feel=2.5, wide=.3, blink=lt - .5 * i)
        cam((lerp(.8, -.6, ease(u)), lerp(-4.0, -3.5, u), lerp(1.0, 1.5, u)), (lerp(-.5, .4, u), 0, 1.05), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def carrier(s=1.1, seed=21, r=1.25):
    a = A.Ant(s)
    E = A.hold(a, A.piece(None, r, seed, 1), .15, .22)
    return a, E


def s_picnic(S, T):
    """And this little one, why does she sit on top of the leaf? Is she on a picnic? High up on the edge of the sail a tiny ant with crossed legs is carried past his nose."""
    M = A.Meadow("morn", 1.1, clear=2.3, seed=16)
    a, E = carrier()
    m = A.Ant(.30, "minim")
    b = A.burghi()

    def anim(t, lt, u):
        M.set(t)
        x = lerp(1.7, -.10, ease(u))
        a.put(x, .10, 0, PI + .25)
        a.set(t, 1 - seg(u, .8, 1.), pitch=-.12, jaw=.12, blink=lt - 1.3)
        bpy.context.view_layer.update()
        p = E.matrix_world @ Vector((.05, 0, 1.25))
        m.E.location, m.E.rotation_euler = p, (0, 0, -2.0 + .2 * math.sin(lt * 2))
        m.set(t, 0, yaw=.3 * math.sin(lt * 1.5), wide=.3, blink=lt - 1.8, belly=-.3)
        bu(T, t, lt, b, -1.12, -.1, .75, z=0, look=(.7, lerp(.4, .7, u)), wide=.7, brow=.5, nod=-.15, arms=(1.1, lerp(1.2, 2.3, seg(u, .4, .55))), blink=lt - 2.2)
        A.jiggle(t, .8)
        cam((lerp(-.6, .5, ease(u)), lerp(-3.7, -3.2, u), lerp(1.2, 1.7, u)), (lerp(.0, -.15, u), 0, lerp(1.2, 1.45, u)), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def top(seed, k=1.1):
    """On the upper edge of the sail, high over the road: the leaf fills the lower part of the picture."""
    M = A.Meadow("morn", k, clear=2.4, seed=seed, back=(5, 34))
    E = A.piece(None, 3.2, 21, 1)
    E.location = (0, 0, -.62)
    m = A.Ant(.62, "minim")
    K.light("AREA", (1.5, -2.4, 4.4), 90, (1, .82, .5), .8, (0, 0, 2.9)).visible_glossy = False
    rim = sorted((v.co.x, v.co.z) for v in E.children[0].data.vertices[-40:])
    f = lambda x: -.62 + float(np.interp(x, [p[0] for p in rim], [p[1] for p in rim]))
    return M, E, m, f


def s_guard(S, T):
    """No; she is a guard. On the edge of the sail she stands up on her last legs, small and round, and scans the sky: left, right, up. A salute with a feeler."""
    M, E, m, f = top(17)

    def anim(t, lt, u):
        M.set(t)
        sw = .03 * math.sin(lt * 5)
        E.rotation_euler = (0, sw, 0)
        k = ease(seg(u, .1, .3))
        m.put(0, 0, f(0) + .02, -1.15)
        m.B.rotation_euler = (0, 0, 0)
        m.set(t, 0, yaw=lerp(-.7, .8, .5 + .5 * math.sin(lt * 2.4)), pitch=-.25 * k, wide=.1, brow=.9, lid=.12, blink=lt - 1.6, feel=.6)
        m.B.rotation_euler.y = -.45 * k
        m.B.location.z += .10 * k
        cam((lerp(-1.1, .7, ease(u)), lerp(-1.9, -1.5, u), f(0) + lerp(.35, .55, u)), (0, 0, f(0) + lerp(.45, .52, u)), 31, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_where(S, T):
    """And where is the enemy? He turns his head once all the way round like an owl; a shadow slides over the road, over him, over the sails."""
    M = A.Meadow("morn", 1.1, clear=2.3, seed=18)
    b = A.burghi()
    mv = traffic(M, 12, 1.8, .9, 6, False)
    F = A.Fly(2.2)

    def anim(t, lt, u):
        M.set(t)
        mv(t)
        bu(T, t, lt, b, 0, 0, .1, z=0, look=(.6 * math.sin(lt * 3), -.1), wide=.6, brow=-.3, yaw=2 * PI * ease(seg(u, .12, .75)), arms=(1.5, 1.5), blink=lt - 2.)
        A.jiggle(t, 1.)
        F.E.location = (lerp(3.4, -4.4, u), lerp(-3.6, -2.4, u), 3.7 + .3 * math.sin(lt * 5))                # out of the picture; only its shadow
        F.E.rotation_euler = (0, 0, PI - .3)
        F.set(t)
        cam((lerp(.8, -.6, ease(u)), lerp(-3.1, -2.7, u), lerp(1.5, 1.1, u)), (0, 0, 1.1), 30, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_above(S, T):
    """Above us! A fly that wants to put its egg into the head of an ant! It hangs over the road like a helicopter, red eyes, the needle stretched out, and chooses."""
    M = A.Meadow("morn", 1.1, clear=2.4, seed=19)
    F = A.Fly(1.5)
    z = A.ziad((-.85, .2, 0), .5)
    a, E = carrier(1., 24, 1.0)
    K.light("AREA", (-.8, -2.6, 1.6), 70, (1, .80, .46), .8, (.4, 0, 2.2)).visible_glossy = False

    def anim(t, lt, u):
        M.set(t)
        F.E.location = (.55 + .30 * math.sin(lt * 1.7), .1, lerp(3.5, 2.35, ease(seg(u, 0, .35))) + .10 * math.sin(lt * 4.1))
        F.E.rotation_euler = (.12 * math.sin(lt * 2.3), .25 + .1 * math.sin(lt * 2), -2.1 + .5 * math.sin(lt * 1.3))
        F.set(t, (.5 * math.sin(lt * 2.7), -.6), .3 * math.sin(lt * 2.1))
        a.put(1.05, .3, 0, PI + .5)
        a.set(t, 0, pitch=-.3, wide=.8, brow=-.8, jaw=.15, feel=2.5, blink=9)
        zi(T, t, z, (.33, -.28, 1.62, -2.0, .1), None, ease(seg(u, .02, .15)), .4, brows=.8, pitch=-.28, yaw=.25, blink=lt - 2.1)
        cam((lerp(-1.0, .6, ease(u)), lerp(-3.8, -3.4, u), lerp(.8, .6, u)), (lerp(.1, .25, u), 0, lerp(1.75, 1.7, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_head(S, T):
    """Into her head?! I have a very big head! He grabs his own head with both claws, tries to push it under the cardboard; the eye of the fly fills with him."""
    M = A.Meadow("morn", 1.1, clear=2.3, seed=20)
    b = A.burghi()
    F = A.Fly(1.3)

    def anim(t, lt, u):
        M.set(t)
        d = ease(seg(u, .45, .75))
        bu(T, t, lt, b, 0, 0, .15 + .05 * math.sin(lt * 25), z=0, look=(.3 * math.sin(lt * 5), .9), wide=1., brow=-1., nod=-.08, tilt=.06 * math.sin(lt * 17), arms=(2.75 + .1 * math.sin(lt * 23), 2.75 + .1 * math.sin(lt * 21)), blink=9)
        bpy.data.objects["b_head"].location.z -= .17 * d
        A.jiggle(t, 2.)
        F.E.location = (.95 * math.cos(lt * 2.2), .55 + .5 * math.sin(lt * 2.2), 2.05 + .08 * math.sin(lt * 7))
        F.E.rotation_euler = (0, .3, lt * 2.2 + PI / 2 + .9)
        F.set(t, (0, -.8))
        cam((lerp(-.7, .5, ease(u)), lerp(-2.7, -2.2, u), lerp(1.7, 1.35, u)), (0, 0, lerp(1.35, 1.25, u)), 29, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_kick(S, T):
    """The fly dives. The smallest one of all runs along the edge of the leaf, jumps, turns once in the air, and kicks; the fly spins away between the towers like a leaf in the wind."""
    M, E, m, f = top(21, 1.15)
    F = A.Fly(1.35)
    n = 60
    D = W.Dots(n, (1, .72, .14), 2.4, "bam")
    D.o.visible_shadow = False
    q = np.random.default_rng(1)
    d = q.normal(0, 1, (n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]

    def anim(t, lt, u):
        M.set(t)
        H_T = .52
        r = seg(u, .12, .38)
        j = seg(u, .38, .72)
        x = lerp(-1.5, -.35, r) + 1.0 * j
        z = f(max(-1.5, min(1.2, x))) + .02 + 1.25 * 4 * j * (1 - j) * .8
        m.put(x, -.05, z, -.35)
        m.set(t, 1 if u < .38 or u > .75 else 0, yaw=-.3, brow=1., lid=.15, wide=.2, feel=2, spread=2 * j * (1 - j) * 2)
        m.E.rotation_euler.y = -2 * PI * ease(j) if j < 1 else 0
        hit = seg(u, H_T, 1.)
        c = Vector((.45, -.05, f(0) + 1.30))
        p0 = Vector((2.6, .6, f(0) + 2.6))
        if u < H_T:
            F.E.location = p0.lerp(c + Vector((.35, 0, .15)), ease(seg(u, .05, H_T)))
            F.E.rotation_euler = (0, .35, PI + .2)
        else:
            F.E.location = c + Vector((.35 + 3.4 * hit, 3.6 * hit, .15 + 2.6 * hit - 1.4 * hit * hit))
            F.E.rotation_euler = (9 * hit, 7 * hit, PI + 14 * hit)
        F.set(t, (0, -.3), 0, 1 if u < H_T else .3)
        k = seg(u, H_T, H_T + .16)
        D.set(np.array(c + Vector((.2, -.1, .1))) + d * .75 * ease(k), .045 * (k > 0) * (1 - k) * np.ones(n) + 1e-5)
        sh = .06 * math.exp(-9 * max(0, u - H_T)) * (u > H_T) * math.sin(lt * 60)
        cam((lerp(-.9, .2, ease(u)), lerp(-3.2, -2.9, u), f(0) + lerp(.5, .9, u) + sh), (lerp(-.3, .4, ease(u)), 0, f(0) + lerp(.55, .95, u)), 28, roll=lerp(-.08, .08, u) + sh)
        return {}
    return anim


def s_brave(S, T):
    """Did you see? The smallest of them is the bravest. Three big guards bow low before a dot on the edge of a leaf; Ziad claps."""
    M = A.Meadow("morn", 1.1, clear=2.5, seed=22)
    a, E = carrier(1.05, 21, .9)
    m = A.Ant(.30, "minim")
    G_ = A.Ant(.95, "guard")
    GG = [G_, A.clone(G_)]
    z = A.ziad((-1.15, .35, 0), .55)

    def anim(t, lt, u):
        M.set(t)
        a.put(.30, .35, 0, -1.2)
        a.set(t, 0, pitch=-.15, yaw=-.2, wide=.3, jaw=.12, blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = E.matrix_world @ Vector((.05, 0, .90))
        m.E.location, m.E.rotation_euler = p + Vector((0, 0, .10 * abs(math.sin(lt * 6)) * (u < .5))), (0, 0, -1.6)
        m.set(t, 0, brow=.8, wide=.3, pitch=-.2, blink=lt - 1.7, feel=2)
        for i, g in enumerate(GG):
            k = ease(seg(u, .25 + .08 * i, .45 + .08 * i))
            g.put(1.75 + .75 * i, -.1 + .9 * i, 0, PI + .25)
            g.set(t, 0, pitch=.45 * k, lid=.35 * k, blink=lt - 2.)
            g.B.rotation_euler.y = .22 * k
        c = .5 + .5 * math.sin(lt * 14)
        zi(T, t, z, (.06 + .10 * c, -.40, 1.22, -1.5, .5), (-.06 - .10 * c, -.40, 1.22, -1.5, .5), .95, brows=.6, yaw=.25, blink=lt - .9)
        cam((lerp(-.8, .7, ease(u)), lerp(-3.9, -3.5, u), lerp(1.5, 1.3, u)), (lerp(.0, .3, u), .2, lerp(1.15, 1.2, u)), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_thanks(S, T):
    """Thank you, my little lady! He holds up his claw; she steps on it, pats him on the nose; he melts, the spoons cross to a heart."""
    M = A.Meadow("morn", 1.1, clear=2.3, seed=23)
    b = A.burghi()
    m = A.Ant(.24, "minim")

    def anim(t, lt, u):
        M.set(t)
        k = ease(seg(u, .0, .25))
        g = ease(seg(u, .6, .8))
        bu(T, t, lt, b, -.05, 0, .10, z=0, look=(lerp(.7, .5, g), .1 - .3 * g), wide=.9, brow=lerp(.2, -.3, g), tilt=lerp(.0, .16, g), nod=.05, arms=(1.1, lerp(1.2, 2.25, k)), blink=lt - 1.2)
        A.jiggle(t, .7)
        for s in (-1, 1):
            bpy.data.objects["sfeel.%d" % s].rotation_euler.y = lerp(0, -s * .55, g)
        G.hold(b, m.E, 1, (.0, -.06, .055), (0, 0, 0))
        m.E.rotation_euler.z = lerp(-1.4, -2.7, ease(seg(u, .3, .5)))
        m.set(t, 0, wide=.5, pitch=.15 * math.sin(lt * 6) * seg(u, .4, .5), feel=2, blink=lt - 1.8)
        cam((lerp(1.0, .0, ease(u)), lerp(-2.4, -1.85, u), lerp(1.3, 1.25, u)), (.10, 0, 1.24), 32, roll=lerp(-.05, .05, u))
        return {}
    return anim
