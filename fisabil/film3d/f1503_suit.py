"""FILM 15, scene 3: six legs.

Lines: 0 Z we will go into their home; and for that we must shrink | 1 B how much shall we shrink? | 2 Z until we are as big as an ant | (they shrink; a blade of grass grows into the sky) 3 B Ziad! the grass has become a forest! | 4 Z and now put on this suit | 5 B how many legs has an ant? |
6 Z six legs; and three parts: head, breast, belly | 7 B and I have one wheel! who will believe me? | 8 Z do not fear; they know each other by smell | 9 B and what is my smell? | 10 Z oil... iron... cheese | 11 B this is the smell of heroes!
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
SOURCES = [(6, 8, "San Diego Zoo")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_glass)), dict(t0=w(1) - .3, f=live(s_much)), dict(t0=w(2) - .3, f=live(s_thumb)), dict(t0=T.we(2) + .1, f=live(s_shrink)), dict(t0=w(3) - .3, f=live(s_forest)), dict(t0=w(4) - .3, f=live(s_suit)), dict(t0=w(5) - .3, f=live(s_count)),
            dict(t0=w(6) - .3, f=live(s_parts)), dict(t0=w(7) - .3, f=live(s_wheel)), dict(t0=w(8) - .3, f=live(s_smell)), dict(t0=w(9) - .3, f=live(s_sniff)), dict(t0=w(10) - .3, f=live(s_three)), dict(t0=w(11) - .3, f=live(s_hero))]


def warm(h=0., x=1.5, k=1.):
    K.light("AREA", (x, -2.3, h + 2.1), 60 * k, (1, .80, .46), .8, (0, 0, h + 1)).visible_glossy = False


def s_glass(S, T):
    """We will go into their home, and for that we must shrink. Ziad holds a big magnifying glass, turns it slowly round... he looks at Burghi through the wrong side."""
    W_ = A.night(1.1)
    h0 = W_.h(0, 0)
    z = A.ziad((.50, .05, h0), -.45, False)
    b = A.scout()
    X = Q.lens(None, 1.5)
    warm(h0)

    def anim(t, lt, u):
        W_.grass.set(t)
        k = ease(seg(u, .1, .35))
        zi(T, t, z, (.16, -.46, 1.34, -1.4, .3), None, k, brows=.4, yaw=-.2, blink=lt - 1.4)
        c = z.matrix_world @ Vector((.02, -.56, 1.52))
        X.location, X.rotation_euler = c + Vector((0, 0, -.9 * (1 - k))), (0, 0, lerp(-1.2, 2.2, ease(seg(u, .4, .8))))
        bu(T, t, lt, b, -.55, .05, .55, z=h0, look=(.8, .2), wide=.6 + .4 * seg(u, .6, .8), brow=.3, arms=(1., 1.4), blink=lt - 2.)
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.9, -2.5, u), h0 + lerp(1.2, 1.4, u)), (0, 0, h0 + 1.28), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_much(S, T):
    """How much shall we shrink? Burghi seen through the wrong side of the glass: a tiny robot with a tiny voice, in a round golden frame."""
    W_ = A.night(1.2)
    h0 = W_.h(0, 0)
    b = A.scout()
    RG = K.prim("torus", "rng", Q.GOLD(), None, loc=(0, -1.0, h0 + 1.05), rot=(PI / 2, 0, 0), major_radius=.40, minor_radius=.034, major_segments=90)
    GL = K.prim("uv_sphere", "gls", K.pbr("gls", (.75, 1, .85), .02, coat=1., alpha=.07), None, loc=(0, -1.0, h0 + 1.05), scale=(.39, .03, .39), segments=60, ring_count=40)
    GL.visible_shadow = False
    warm(h0)

    def anim(t, lt, u):
        W_.grass.set(t)
        s = lerp(1., .30, ease(seg(u, .1, .5)))
        b.scale = (s,) * 3
        bu(T, t, lt, b, .02, 0, .25 * math.sin(lt * 2), z=h0 + lerp(0, .72, ease(seg(u, .1, .5))), look=(.2, .6), wide=1., brow=-.5, nod=-.15, arms=(1.4 + .3 * math.sin(lt * 5), 2.2), blink=lt - 1.)
        a = .1 * math.sin(lt * 2.2)
        RG.rotation_euler.y = a
        cam((lerp(-.35, .25, u), lerp(-2.7, -2.2, ease(u)), h0 + lerp(1.0, 1.12, u)), (0, 0, h0 + 1.05), 34, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_thumb(S, T):
    """Until we are as big as an ant. One ant climbs onto Ziad's finger; he lifts her to his eye: the two look at each other."""
    W_ = A.night(1.1)
    h0 = W_.h(0, 0)
    z = A.ziad((0, 0, h0), .1, False)
    a = A.Ant(.13)
    warm(h0, -1.4)

    def anim(t, lt, u):
        W_.grass.set(t)
        k = ease(seg(u, .0, .35))
        zi(T, t, z, (.27, -.44, lerp(1.05, 1.26, k), -1.45, .1), None, 1., brows=.6, yaw=.35, pitch=.12, blink=lt - 1.7)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((.27, -.55, lerp(1.13, 1.345, k)))
        a.E.location, a.E.rotation_euler = p, (0, 0, 1.9)
        a.set(t, .3, yaw=.3, pitch=-.3, wide=.6, blink=lt - 1.1)
        cam((lerp(1.0, .55, ease(u)), lerp(-1.7, -1.45, u), h0 + lerp(1.3, 1.55, u)), (.14, -.2, h0 + lerp(1.36, 1.44, u)), 34, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_shrink(S, T):
    """They shrink. Both stand still, holding on to each other; round them everything shoots up: grass becomes towers, pebbles rocks, a drop of dew a glass house, the moon slides away behind blades."""
    M = A.Meadow("night", moon=(-8, 18), clear=1.6, back=(1.5, 30), n=80)
    b, z = A.scout(), A.ziad((.50, .12, 0), -.25, False)
    warm()
    B0 = [(o, o.scale.copy(), o.location.copy()) for o, _, _ in M.B]
    P0 = [(o, o.scale.copy(), o.location.copy()) for o in bpy.data.objects if o.name.startswith(("blb", "dew"))]

    def anim(t, lt, u):
        M.set(t)
        k = ease(seg(u, .12, .9)) ** 1.5
        s = lerp(.035, 1, k)
        for o, sc, l in B0 + P0:
            o.scale = sc * s
            o.location = (l.x * lerp(.16, 1, k), l.y * lerp(.16, 1, k) + .8 * (1 - k), l.z * s)
        sh = .02 * math.sin(lt * 37) * (0 < k < 1)
        bu(T, t, lt, b, -.32 + sh, 0, .3, z=.0, look=(.5 * math.sin(lt * 4), .8 * k), wide=1., brow=-.8, nod=-.25 * k, arms=(2.6, 2.4), blink=9)
        zi(T, t, z, (.30, -.32, 1.0, -.8, .3), (-.30, -.34, 1.15, -1.1, .3), 1., 1., brows=.8, pitch=-.25 * k, yaw=-.2, blink=lt - 1.1)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.0, -3.6, u), lerp(1.7, .55, ease(u))), (.05, 0, lerp(1.0, 1.9, ease(u))), lerp(32, 24, u), roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_forest(S, T):
    """The grass has become a forest! Straight up: green towers bend over them in the moon; a drop as big as a ball falls, bursts on his head, and he shines."""
    M = A.Meadow("night", moon=(3, 26), clear=1.7, back=(.6, 28), n=90, seed=4)
    b = A.scout()
    D = K.prim("uv_sphere", "drp", R.mat("a_dw", (.80, 1, .88), .02, coat=1., alpha=.22, emit=(.3, 1, .6), es=.03), None, radius=.26, segments=50, ring_count=34)
    n = 70
    SP = W.Dots(n, (.6, 1, .8), .5, "spl")
    q = np.random.default_rng(1)
    v = q.normal(0, 1, (n, 3)) * (1, 1, .5) + (0, 0, .9)
    warm()

    def anim(t, lt, u):
        M.set(t, 1.6)
        f = seg(u, .50, .66)
        hit = seg(u, .66, .95)
        D.location = (.05, 0, 1.65 + 5.5 * (1 - f ** 2))
        D.scale = (1 - .15 * f, 1 - .15 * f, 1 + .25 * f)
        D.hide_render = f >= 1
        SP.set(np.array((.05, 0, 1.55)) + v * hit * 1.3 - np.array((0, 0, 3.2)) * hit ** 2, .035 * (hit > 0) * (1 - hit) * np.ones(n) + 1e-5)
        sq = math.sin(PI * seg(u, .66, .76))
        b.scale = (1 + .12 * sq, 1 + .12 * sq, 1 - .16 * sq)
        bu(T, t, lt, b, 0, 0, lt * .9 if u < .5 else .9 * .5 * lt / max(u, .01), z=0, look=(.3, 1.), wide=1., brow=.3, nod=-.35 * (1 - sq), arms=(2.2, 2.2), blink=(lt - .68 * lt / max(u, .01)))
        cam((lerp(.6, -.5, ease(u)), lerp(-2.3, -3.1, u), lerp(.35, .55, u)), (0, .2, lerp(3.1, 1.7, ease(seg(u, .1, .6)))), 22, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_suit(S, T):
    """And now put on this suit. Behind a pebble it rumbles, tape rips, a wheel spins in the air, then he steps out: cardboard, two more legs on wires, spoons. Ziad, with two feelers and a collar of leaves, sticks on the last tape."""
    M = A.Meadow("morn", 1.1, clear=2.2, seed=2)
    b, z = A.burghi(), A.ziad((.62, -.10, 0), -.65)
    st = K.pbr("bgs", (.42, .32, .18), .8, bump=.7, bscale=5, col2=(.24, .21, .12), cscale=1.4)
    RK = L.blob(None, (-1.35, .15, .55), .95, st, 3, .85, .2, 4)

    def anim(t, lt, u):
        M.set(t)
        k = ease(seg(u, .34, .60))
        sh = (1 - seg(u, .30, .36))
        RK.rotation_euler = (.02 * math.sin(lt * 33) * sh, .02 * math.sin(lt * 27) * sh, 0)
        x = lerp(-1.7, -.42, k)
        bu(T, t, lt, b, x + .06 * math.sin(lt * 29) * sh, lerp(1.1, -.05, k), lerp(.2, .45, k), z=.05 * abs(math.sin(lt * 11)) * k * (k < 1), look=(.5, .2), wide=.6, brow=.7, tilt=.12 * math.sin(lt * 20) * sh, arms=(lerp(2.8, 1.3, k), lerp(2.8, 1.6, k)), blink=lt - 2.)
        A.jiggle(t, 1 + 2 * (k < 1))
        zi(T, t, z, (.20, -.50, 1.0, -1.1, .3), (-.16, -.52, 1.0, -1.1, .3), ease(seg(u, .55, .72)) * .9, brows=.4, yaw=-.1, lean=.10 * ease(seg(u, .6, .75)), blink=lt - 1.2)
        cam((lerp(.8, -.5, ease(u)), lerp(-3.7, -3.0, u), lerp(1.3, 1.25, u)), (lerp(-.4, .0, u), 0, 1.08), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_count(S, T):
    """How many legs has an ant? He counts his own on the claw: one wheel, two arms, four on wires... and gets lost."""
    M = A.Meadow("morn", 1.1, clear=2.2, seed=3)
    b = A.burghi()

    def anim(t, lt, u):
        M.set(t)
        i = int(lt * 3.2) % 4
        bu(T, t, lt, b, 0, 0, .15 * math.sin(lt * 1.4), z=0, look=((-.8, .8, -.7, .7)[i], (-.5, -.5, -.9, -.9)[i]), wide=.5, brow=(-.4, .6)[i % 2], nod=.14, tilt=(-.08, .08, -.12, .12)[i], arms=(1.3 + .4 * (i % 2), 1.7 - .4 * (i % 2)), blink=lt - 1.1)
        A.jiggle(t, 1.)
        O = bpy.data.objects["sleg.%d" % i]
        O.rotation_euler.y += (-.5 if i % 2 == 0 else .5) * math.sin(PI * ((lt * 3.2) % 1)) * -1
        cam((lerp(-.8, .7, ease(u)), lerp(-2.4, -2.1, u), lerp(1.0, 1.2, u)), (0, 0, lerp(.90, 1.0, u)), 31, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_parts(S, T):
    """Six legs; and three parts: head, breast, belly. An ant like a museum piece on a turning drop of dew: the legs light up one by one, then she gently comes apart into three and clicks together again."""
    M = A.Meadow("morn", 1.15, clear=2.6, seed=5)
    a = A.Ant(1.15)
    dr = K.prim("uv_sphere", "ped", R.mat("ped", (.30, .62, .30), .06, coat=1., alpha=.55, emit=(.2, .9, .4), es=.05), None, loc=(0, 0, .10), scale=(1.25, 1.25, .28), segments=70, ring_count=40)
    lt_ = K.light("AREA", (-1.4, -2.2, 2.6), 90, (1, .84, .5), .6, (0, 0, .9))
    lt_.visible_glossy = False
    L0 = [(e, e.location.copy()) for e, _, _ in a.leg]
    g0, n0 = a.G.location.copy(), a.N.location.copy()

    def anim(t, lt, u):
        M.set(t)
        a.put(0, 0, .30, -.9 + .55 * lt)
        w = [.10 + .045 * i for i in range(6)]
        a.set(t, 0, blink=lt - 1.9, wide=.2)
        for i, (e, l) in enumerate(L0):
            k = math.sin(PI * seg(u, w[i], w[i] + .10))
            e.rotation_euler.x += (-1 if i % 2 == 0 else 1) * .55 * k
        s = ease(seg(u, .50, .60)) - ease(seg(u, .90, .97))
        hh, br, be = (math.sin(PI * seg(u, x, x + .12)) for x in (.60, .70, .80))
        a.N.location = n0 + Vector((.42 * s, 0, .10 * s + .16 * hh))
        a.G.location = g0 + Vector((-.36 * s, 0, .06 * s + .16 * be))
        a.B.location.z += .10 * br
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.5, -3.0, u), lerp(1.7, 1.45, u)), (0, 0, lerp(.90, 1.0, u)), 31, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_wheel(S, T):
    """And I have one wheel! Who will believe me? He turns once round himself like in front of a mirror, the big belly swings out behind and knocks a pebble away."""
    M = A.Meadow("morn", 1.1, clear=2.2, seed=6)
    b = A.burghi()
    st = K.pbr("bgs", (.42, .32, .18), .8, bump=.7, bscale=5, col2=(.24, .21, .12), cscale=1.4)
    RK = L.blob(None, (.95, .15, .22), .24, st, 3, .85, .2, 3)

    def anim(t, lt, u):
        M.set(t)
        r = 2 * PI * ease(seg(u, .08, .62))
        bu(T, t, lt, b, 0, 0, -r + .2, z=0, look=(.3, -.3 + .5 * u), wide=.4 + .5 * seg(u, .62, .7), brow=lerp(.3, -.9, seg(u, .62, .7)), nod=.08, arms=(lerp(1., 2.0, seg(u, .62, .75)),) * 2, blink=lt - 2.)
        A.jiggle(t, 1.6)
        bpy.data.objects["sbel"].rotation_euler.z += .35 * math.sin(PI * seg(u, .08, .62))
        f = seg(u, .36, .75)
        RK.location, RK.rotation_euler = (.95 + 2.6 * f, .15 - .4 * f, .22 + 1.5 * f * (1 - f)), (0, 9 * f, 0)
        cam((lerp(.9, -.4, ease(u)), lerp(-3.3, -2.6, u), lerp(.8, 1.2, u)), (.05, 0, lerp(.9, 1.05, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_smell(S, T):
    """Do not fear; they know each other by smell. Two ants meet on the road and drum with their feelers on each other; golden dust hangs between them; both nod and go on."""
    M = A.Meadow("morn", 1.15, clear=2.2, seed=7)
    a, c = A.Ant(1.), A.Ant(1.)
    n = 160
    D = W.Dots(n, (1, .66, .12), 2.2, "sml")
    D.o.visible_shadow = False
    q = np.random.default_rng(3)
    p, f = q.uniform(0, 1, n), q.uniform(0, 6.3, (n, 2))

    def anim(t, lt, u):
        M.set(t)
        k, g = ease(seg(u, .0, .28)), ease(seg(u, .82, 1.))
        a.put(lerp(-2.0, -.72, k) - .1 * g, -.05 - .3 * g, 0, 0 - .5 * g)
        c.put(lerp(2.0, .72, k) + .1 * g, .05 + .3 * g, 0, PI - .5 * g)
        w = 1 - seg(u, .25, .30) + g
        nd = .25 * math.sin(PI * seg(u, .70, .80))
        a.set(t, w, pitch=nd, feel=3., wide=.3, blink=lt - 1.2)
        c.set(t + .3, w, pitch=nd, feel=3., wide=.3, blink=lt - 1.8)
        s = (p + lt * .45) % 1
        y = np.sin(s * PI)
        D.set(np.stack([-.32 + .64 * s, .10 * np.sin(f[:, 0] + lt * 3) * y, 1.0 + .20 * y + .10 * np.cos(f[:, 1] + lt * 2) * y], 1), .012 * y * seg(u, .28, .4) * (1 - g) + 1e-5)
        cam((lerp(-.8, .6, ease(u)), lerp(-2.7, -2.1, u), lerp(1.0, 1.15, u)), (0, 0, lerp(.85, .92, u)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sniff(S, T):
    """And what is my smell? He sniffs at his own elbow, at the other one, at the big belly; the spoons droop."""
    M = A.Meadow("morn", 1.1, clear=2.2, seed=8)
    b = A.burghi()

    def anim(t, lt, u):
        M.set(t)
        s = -1 if u < .42 else 1
        k = math.sin(PI * seg(u, .05, .40)) + math.sin(PI * seg(u, .45, .80))
        bu(T, t, lt, b, 0, 0, .1, z=0, look=(.9 * s * k, -.5 * k), wide=.3, brow=.5, tilt=.24 * s * k, nod=.12 * k + .015 * math.sin(lt * 30) * k, yaw=.35 * s * k, arms=(1.2 + 1.2 * (s < 0) * k, 1.2 + 1.2 * (s > 0) * k), blink=lt - 1.9)
        A.jiggle(t, .8)
        cam((lerp(.6, -.5, ease(u)), lerp(-2.2, -1.95, u), lerp(1.3, 1.15, u)), (0, 0, 1.12), 32, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_three(S, T):
    """Oil... iron... cheese. With every word a cloud pops up over his head: a black drop, a nut, a wedge of cheese with holes; Ziad holds his nose with two fingers."""
    M = A.Meadow("morn", 1.1, clear=2.2, seed=9)
    b, z = A.burghi(), A.ziad((.72, .05, 0), -.5)
    PR = []
    for i in range(3):
        E = K.empty("sm", (0, 0, 0))
        MM = L.Mist(6, ((.60, .56, .30), (.62, .50, .28), (.90, .66, .20))[i], .16, .04, 5 + i)
        PR.append((E, MM))
    V.lathe("oil", [(0, -.10), (.075, -.085), (.105, -.02), (.085, .05), (.035, .13), (0, .19)], R.mat("oil", (.012, .012, .008), .05, coat=1.), PR[0][0], n=40)
    n = K.prim("cylinder", "nut", Q.GOLD() if False else R.mat("nt", (.50, .46, .36), .28, 1., bump=.1), PR[1][0], rot=(PI / 2, 0, 0), radius=.115, depth=.07, vertices=6, bevel=.008)
    K.prim("cylinder", "nut", Q.BLACK(), PR[1][0], rot=(PI / 2, 0, 0), radius=.055, depth=.075, vertices=40)
    ch = R.mat("s_ch", (.95, .56, .04), .35, coat=.4, sss=.2)
    v = [(-.17, -.06, -.08), (.17, -.06, -.08), (.17, .06, -.08), (-.17, .06, -.08), (.17, -.06, .11), (.17, .06, .11), (-.17, -.06, -.07), (-.17, .06, -.07)]
    K.mesh("chs", v, [(0, 1, 4, 6), (3, 7, 5, 2), (1, 2, 5, 4), (6, 4, 5, 7), (0, 3, 2, 1), (0, 6, 7, 3)], ch, PR[2][0], False)
    for x, zz, r in ((.10, .02, .030), (.02, -.04, .024), (.13, -.045, .018), (-.07, -.055, .014)):
        K.prim("uv_sphere", "chh", R.mat("chh", (.50, .24, .01), .5), PR[2][0], loc=(x, -.060, zz), scale=(r, .008, r), segments=24, ring_count=12)

    def anim(t, lt, u):
        M.set(t)
        w0 = [T.w(10, i) if False else None for i in range(3)]
        for i, (E, MM) in enumerate(PR):
            k = seg(u, .10 + .24 * i, .17 + .24 * i)
            p = Vector((-.95 + .52 * i, .05, 1.78 + .10 * (i == 1) + .04 * math.sin(lt * 2.4 + i)))
            s = k * (1 + .35 * math.sin(PI * k))
            E.location, E.scale, E.rotation_euler = p, (max(1e-3, 1.25 * s),) * 3, (0, .15 * math.sin(lt * 2 + i), .5 * math.sin(lt * 1.6 + i))
            MM.set([tuple(p + Vector((.15 * math.cos(a), .14, .11 * math.sin(a)))) for a in np.linspace(0, 5.2, 6) + lt * .4], [.17 * s] * 6, .9)
        i = min(2, max(0, int((u - .10) / .24)))
        bu(T, t, lt, b, -.42, 0, .15, z=0, look=(-.8 + .7 * i, .9), wide=.7, brow=.4 - .3 * i, nod=-.12, arms=(1.2, 1.2), blink=lt - 2.2)
        A.jiggle(t, .8)
        zi(T, t, z, None, (-.03, -.20, 1.47, -1.6, .1), ease(seg(u, .60, .74)), brows=.5, yaw=-.25, pitch=-.05, blink=lt - 1.4)
        cam((lerp(-.9, .3, ease(u)), lerp(-3.1, -2.7, u), lerp(1.1, 1.35, u)), (.02, 0, lerp(1.28, 1.36, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hero(S, T):
    """This is the smell of heroes! Fists on the hips on top of a pebble, wind in the spoons, the sun comes up behind him; a passing ant stops, sniffs, and keels over."""
    M = A.Meadow("morn", 1.15, clear=2.4, seed=10)
    b = A.burghi()
    st = K.pbr("bgs", (.42, .32, .18), .8, bump=.7, bscale=5, col2=(.24, .21, .12), cscale=1.4)
    L.blob(None, (-.1, .2, .30), .85, st, 5, .62, .15, 4)
    a = A.Ant(.8)
    K.light("AREA", (-2.4, 2.4, 2.6), 120, (1, .70, .28), .8, (0, 0, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        M.set(t, 2.2)
        bu(T, t, lt, b, -.1, .1, lerp(.5, .1, ease(seg(u, 0, .3))), z=.80, look=(0, .3), wide=.3, brow=1., nod=-.14, arms=(1.5, lerp(1.5, 2.8, ease(seg(u, .35, .5)))), blink=lt - 1.7)
        A.jiggle(t, 2.2)
        k = seg(u, 0, .45)
        f = ease(seg(u, .66, .80))
        a.put(lerp(2.6, 1.05, k), -.55, 0 + .52 * f, PI + .5)
        a.E.rotation_euler.x = PI * f
        a.set(t, 1 if k < 1 else 0, pitch=-.25 * seg(u, .5, .6), wide=seg(u, .55, .62), lid=.95 * f, feel=2, spread=f)
        cam((lerp(-1.1, .5, ease(u)), lerp(-3.0, -3.4, u), lerp(.7, 1.0, u)), (lerp(-.1, .35, u), 0, lerp(1.75, 1.35, u)), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim
