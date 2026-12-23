"""FILM 11, scene 14: the fence. Behind it the town has children again; in front of it stands somebody who knows every hole.

Lines: 0 B give me a hammer! I will build a fence! | 1 Z they built it. And look what happened behind it | 2 B children! Ziad, children everywhere! | 3 Z behind the good fence more than five times as many | 4 B and this sweet one? Where does he eat? |
5 Z whole mountains lie before him. He is no enemy of ours. But he needs limits | 6 B and the fence that has a hole in it? | 7 Z it was of no use. The deer knows every hole | 8 B then I will sit in the hole! | 9 Z no need. Most of Pando is behind a fence today | 10 B I will sit there just in case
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
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "Rogers & McAvoy 2018, PLOS ONE"), (9, 9, "Friends of Pando")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_hammer)), dict(t0=w(1) - .3, f=live(s_behind)), dict(t0=w(2) - .3, f=live(s_children)), dict(t0=w(3) - .3, f=live(s_five)), dict(t0=w(4) - .3, f=live(s_sweet)), dict(t0=w(5) - .3, f=live(s_hills)),
            dict(t0=w(6) - .3, f=live(s_hole)), dict(t0=w(7) - .3, f=live(s_knows)), dict(t0=w(8) - .3, f=live(s_plug)), dict(t0=w(9) - .3, f=live(s_most)), dict(t0=w(10) - .3, f=live(s_case))]


def dawn(seed=1, xs=(-3.4, -2.3, 2.3, 3.4), y=2.2, sunx=1, far=130, look="spring"):
    G.light(look, sunx)
    G.ground("spring")
    G.rows(seed, xs, y, far)


def caps(P, k, seed=2, s=.62):
    """Small knitted caps on the trees with the numbers k. Returns [(empty, tree index)]."""
    cs = ((.70, .12, .03), (.02, .34, .26), (.88, .46, .03))
    out = []
    for n, i in enumerate(k):
        x, y, h = P[i]
        E = K.empty("cp", (x, y, h + .02))
        E.scale = (s,) * 3
        m = K.pbr("cap%d" % (n % 3), cs[n % 3], .95, bump=1.2, bscale=50)
        V.lathe("cp", [(.095, 0), (.09, .04), (.06, .11), (.0, .14)], m, E, n=30)
        K.prim("torus", "cp", K.pbr("cre", G.CREAM, .6), E, loc=(0, 0, .012), major_radius=.092, minor_radius=.020, major_segments=36)
        K.prim("ico_sphere", "cp", K.pbr("cre", G.CREAM, .6), E, loc=(0, 0, .15), radius=.032, subdivisions=3)
        out.append((E, i))
    return out


def s_hammer(S, T):
    """Give me a hammer! I will build a fence! In the first sun: planks, nails, sawdust; he has nailed three boards crosswise and in it, by mistake, his own sleeve garter; he hammers on, the whole thing jumps."""
    dawn(3, sunx=1)
    G.tint()
    b = G.burghi()
    HM = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, -.06), (0, 0, .30)], .018, G.WOOD(), HM)
    K.prim("cube", "hm", K.pbr("irn", (.30, .30, .27), .3, .8), HM, loc=(0, 0, .31), scale=(.105, .042, .042), size=2, bevel=.01)
    F = K.empty("fr", (.62, -.05, 0))
    wd = K.pbr("plk", (.72, .46, .20), .7, bump=.5, bscale=8, col2=(.56, .32, .12), cscale=4)
    for x, zz, a, l in ((-.28, .62, .06, .66), (.02, .58, -.05, .62), (.32, .66, .04, .70)):
        K.prim("cube", "fr", wd, F, loc=(x, 0, zz), rot=(0, a, 0), scale=(.085, .018, l), size=2, bevel=.008)
    for zz, a in ((.45, .14), (.98, -.20)):
        K.prim("cube", "fr", wd, F, loc=(.02, -.045, zz), rot=(0, a, 0), scale=(.58, .018, .070), size=2, bevel=.008)
    for i in range(9):
        K.prim("cylinder", "fr", K.pbr("irn", (.30, .30, .27), .3, .8), F, loc=(-.32 + .32 * (i % 3), -.075, .45 + .26 * (i // 3)), rot=(PI / 2, 0, 0), radius=.016, depth=.03, vertices=12)
    CH = W.Dots(50, (.94, .70, .34), .1, "chp")
    q = random.Random(3)
    J = [(q.uniform(-1.6, 1.6), q.uniform(-1.4, .2), q.uniform(1, 2.6), q.random()) for _ in range(50)]
    for x, y, a in ((-1.2, .3, .4), (-1.05, .4, .7), (1.7, .5, -.5)):
        K.prim("cube", "pk", wd, None, loc=(x, y, .05 + .04 * a), rot=(0, 0, a), scale=(.6, .08, .02), size=2, bevel=.006)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        h = abs(math.sin(lt * 8.5))
        hit = max(0, 1 - ((lt * 8.5 / PI) % 1) * 5)
        place(b, -.22, -.12, .03 * hit, .75)
        C.act(t, s, look=(.5, .0), wide=.6, brow=-.7, tilt=.05 * hit, nod=.05, arms=(1.75 + .95 * h, 1.7), blink=lt - 1.1)
        G.hold(b, HM, 1, (0, -.02, 0), (0, lerp(1.35, .1, h), 0))
        F.rotation_euler = (.05 * hit, .05 * hit, 0)
        F.location.z = .04 * hit
        ps = []
        for i, (vx, vy, vz, a) in enumerate(J):
            g = ((lt * 1.35 + a) % 1) * 1.2
            ps.append((.45 + vx * g, -.16 + vy * g, max(.01, .95 + vz * g - 4.9 * g * g)))
        CH.set(ps, .012)
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.0, -2.6, u), lerp(1.6, 1.25, u)), (.16, 0, lerp(1.02, 1.10, u)), 22, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_behind(S, T):
    """They built it. And look what happened behind it. Ziad walks along the high net; the camera pushes forward, through one mesh, and is in another world: young green to the shoulder."""
    dawn(9, (-3.6, -2.6, 2.6, 3.6), 5.0, -1)
    G.fence(-6, 6, .35)
    N = G.Nursery(G.field(130, (-3.2, 3.2), (.75, 4.6), (.7, 1.45), 3, .22), 3)
    G.tint()
    z = G.ziad((-1.2, -.25, 0), .9)
    d = T.we(1) - T.w(1) + .3

    def anim(t, lt, u):
        N.set(t, .6)
        x = lerp(-1.35, -.55, u)
        z.location = (x, -.25, .02 * abs(math.sin(lt * 6)))
        hands(z, HANG, ((.44, .02, 1.40, .6, .3), (-.32, -.12, 1.0, .1, .6)), ease(seg(lt, d * .35, d * .55)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(-.6, .3, ease(seg(lt, d * .35, d * .5))), blink=lt - .9)
        S3.wear(z)
        k = ease(seg(lt, d * .30, d * 1.0))
        cam((lerp(.35, .77, k), lerp(-3.0, .18, k ** 1.5), lerp(1.55, 1.27, k)), (lerp(-.35, .8, k), 3.0, lerp(1.30, 1.02, k)), lerp(23, 19, k), roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_children(S, T):
    """Children! Ziad, children everywhere! He whirls through the green with an armful of small knitted caps and puts them on: cap, cap, cap; the little trees shake themselves with laughter."""
    dawn(15, (-3.6, -2.6, 2.6, 3.6), 3.4, 1)
    P = G.field(95, (-2.6, 2.6), (-1.0, 3.0), (.45, 1.05), 5, .24, [(0, -.1, .45), (0, -1.0, .5)])
    N = G.Nursery(P, 5)
    G.tint()
    near = sorted(range(len(P)), key=lambda i: abs(math.hypot(P[i][0], P[i][1] + .1) - 1.0))[:15]
    near.sort(key=lambda i: math.atan2(P[i][1] + .1, P[i][0]))
    CP = caps(P, near)
    b = G.burghi()
    d = T.we(2) - T.w(2) + .4

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = np.ones(len(P))
        k += .05 * np.sin(lt * 9 + np.arange(len(P)))
        N.set(t, 1., k)
        a = lt * 4.2 - 1.0
        place(b, .12 * math.cos(a), -.10 + .12 * math.sin(a), .06 * abs(math.sin(lt * 8)), .9 * math.sin(lt * 3.4))
        C.act(t, s, look=(.7 * math.sin(lt * 3.4), -.3), wide=.9, brow=1., tilt=.12 * math.sin(lt * 8), arms=(2.1 + .5 * math.sin(lt * 8), 2.1 - .5 * math.sin(lt * 8)), blink=lt - 1.4)
        for n, (E, i) in enumerate(CP):
            g = seg(lt, .15 + d * .75 * n / len(CP), .15 + d * .75 * n / len(CP) + .35)
            p = Vector((P[i][0], P[i][1], P[i][2] * k[i] + .01))
            E.location = Vector((0, -.1, 1.3)).lerp(p, ease(g)) + Vector((0, 0, .7 * math.sin(PI * g)))
            E.scale = (.62 * min(1, g * 6) + .0001,) * 3
            E.rotation_euler = (0, .15 * math.sin(lt * 9 + n) + 5 * (1 - g) * (g > 0), 0)
        cam((lerp(1.3, -.9, ease(u)), lerp(-3.0, -3.4, u), lerp(1.2, 1.9, u)), (0, 0, lerp(.98, .88, u)), 21, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_five(S, T):
    """Behind the good fence more than five times as many. The net seen from its end cuts the picture in two: left bare ground and one single shoot; right they come up, one, two, three, four, five, and a sixth that is only half; Ziad on the border counts with his hand."""
    dawn(21, (-3.8, -2.9, 2.9, 3.8), 3.6, -1)
    rp = K.pbr("fpo", (.46, .26, .10), .85, bump=.8, bscale=10, col2=(.30, .15, .05), cscale=6)
    wr = K.pbr("fwi", (.62, .60, .50), .35, .7)
    for y in (-.6, 1.0, 2.6, 4.2):
        K.prim("cylinder", "fp", rp, None, loc=(-.55, y, 1.2), radius=.06, depth=2.5, vertices=20, bevel=.015)
    for i in range(14):
        K.tube("fw", [(-.55, -.6, .06 + .17 * i), (-.55, 4.2, .06 + .17 * i)], .006, wr, None)
    for i in range(28):
        K.tube("fw", [(-.55, -.6 + .175 * i, .03), (-.55, -.6 + .175 * i, 2.3)], .006, wr, None)
    P = [(-1.45, -.1, .62)] + [(x, y, h) for x, y, h in ((.62, -.35, .62), (1.02, -.02, .70), (1.45, -.30, .66), (1.85, .05, .72), (2.25, -.28, .64), (2.62, .05, .36))]
    P += [(x, y, h) for x, y, h in G.field(50, (-.2, 3.4), (.9, 3.2), (.5, .9), 4, .28)]
    N = G.Nursery(P, 7, .055)
    CP = caps(P, range(7), s=.8)
    st = K.pbr("shs", (.42, .50, .10), .6, sss=.2)
    q = random.Random(8)
    for i in range(15):
        x, y, h = q.uniform(-2.7, -.8), q.uniform(-.7, 2.6), q.uniform(.05, .12)
        K.prim("cylinder", "st", st, None, loc=(x, y, h / 2), radius=.014, depth=h, vertices=12)
    G.tint()
    z = G.ziad((.12, .28, 0), .0)
    d = T.we(3) - T.w(3) + .3
    TA = [.05] + [.25 + d * (.38 + .075 * i) for i in range(6)] + [.25 + d * (.30 + .012 * i) for i in range(len(P) - 7)]

    def anim(t, lt, u):
        k = np.array([ease(seg(lt, a, a + .3)) * (1 + .18 * math.sin(PI * seg(lt, a + .15, a + .5))) for a in TA])
        N.set(t, .7, k)
        for (E, i) in CP:
            E.location.z = P[i][2] * k[i] + .02
            E.scale = (.8 * k[i] + .0001,) * 3
        q_ = ease(seg(lt, d * .30, d * .42))
        n = seg(lt, d * .38, d * .85)
        hands(z, HANG, ((lerp(.34, .50, q_), -.24, lerp(1.0, 1.25 + .05 * math.sin(n * 5 * 2 * PI), q_), .6, .3), (lerp(-.46, -.32, q_), -.20, lerp(1.20, 1.0, q_), .5, .4)), ease(seg(lt, .0, .3)))
        K.face(z, brows=lerp(.1, .8, q_), jaw=T.amp(t, "Z"), yaw=lerp(-.40, .40, q_), pitch=.10, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.2, -3.6, u), lerp(1.5, 1.4, u)), (lerp(-.30, .55, ease(u)), 0, lerp(.95, .86, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sweet(S, T):
    """And this sweet one? Where does he eat? Outside the deer has pressed its nose through a mesh, the ears hang, the eyes are huge; Burghi inside holds a claw at its cheek."""
    dawn(27, (-3.4, -2.4, 2.4, 3.4), 3.0, 1)
    G.fence(-5, 5, .0, post=2.0)
    D = G.Deer((.52, .92, 0), .12, 1.05, True)
    D2 = G.Deer((-1.5, 1.7, 0), .4, .95, False)
    N = G.Nursery(G.field(26, (-2.4, 2.4), (-.62, -.18), (.35, .62), 6, .22, [(-.4, -.3, .42), (.5, -.3, .3)]), 4)
    G.tint()
    b = G.burghi()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, .5)
        place(b, -.42, -.55, 0, 2.2 - .5 * ease(seg(lt, .4, .8)))
        C.act(t, s, look=(.5, .1), wide=.7, brow=-.6, yaw=-.2, tilt=.14, arms=(1.3, 1.9 + .06 * math.sin(lt * 5)), blink=lt - 1.0)
        D.pose(t, look=(-.4, -.15), wide=.9, neck=.12, nod=.06, yaw=.12 * math.sin(lt * 1.5), ears=-1.6, blink=lt - .8)
        D2.pose(t, look=(.3, 0), wide=.3, neck=.1, ears=-1.2, blink=lt - 1.3)
        cam((lerp(.95, -.1, ease(u)), lerp(-2.9, -2.4, u), lerp(1.5, 1.35, u)), (.08, 0, lerp(1.18, 1.20, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_hills(S, T):
    """Whole mountains lie before him. He is no enemy of ours. But he needs limits. From a rock: green hills behind green hills to the horizon, one golden patch among them; Ziad and the deer side by side, seen from behind and then from the side; the deer looks at him, he at the deer."""
    G.high(-1, (0, 0, 1.2))
    HL = G.Hills(-13, 5200, 7, patch=(6., 30., 6.), y=(6, 74))
    HL.set(.0)
    rk = K.pbr("rck", (.46, .36, .22), .95, bump=1.4, bscale=2.5, col2=(.26, .24, .15), cscale=2.)
    for x, y, zz, a, b_, c in ((0, .1, -.75, 1.9, 1.3, .80), (-1.6, .6, -1.2, 1.4, 1.3, 1.0), (1.7, .4, -1.3, 1.5, 1.2, 1.0), (.2, 1.2, -1.6, 2.6, 1.2, 1.2)):
        o = K.prim("ico_sphere", "rk", rk, None, loc=(x, y, zz), scale=(a, b_, c), subdivisions=6)
        me = o.data
        for v in me.vertices:
            v.co *= 1 + .10 * K.fbm(v.co.x * 2 + x, v.co.y * 2, 3, 4) + .06 * K.fbm(v.co.z * 4, v.co.x * 3, 5, 3)
        me.update()
    z = G.ziad((-.45, -.10, .03), .35)
    D = G.Deer((.55, .05, .02), .35, 1.0, True)
    K.light("AREA", (-1.0, -3.2, 2.4), 90, (1, .84, .58), 1.6, (0, 0, 1.1)).visible_glossy = False
    d = T.we(5) - T.w(5) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .02, d * .14))
        g = ease(seg(lt, d * .34, d * .44))
        h = ease(seg(lt, d * .68, d * .78))
        hands(z, HANG, ((lerp(lerp(.30, .56, k), .52, g), lerp(-.10, .02, g), lerp(lerp(1.0, 1.52, k), lerp(1.24, 1.42, h), g), .6, .3), (lerp(-.32, -.36, h), lerp(-.12, -.26, h), lerp(1.0, 1.32, h), .5, .5)), 1)
        K.face(z, brows=lerp(.4, .2, h), jaw=T.amp(t, "Z"), yaw=lerp(lerp(.5, .45, g), -.05, h), pitch=.04 * g, blink=lt - 1.6)
        S3.wear(z)
        D.pose(t, look=(lerp(.5, -.5, g), .1), wide=.4, yaw=lerp(.6, -.45, g), neck=.05, ears=.4, blink=lt - 2.1, chew=float(h > .5), sprig=h > .5)
        cam((lerp(-1.7, 1.1, ease(u)), lerp(-3.8, -3.1, u), lerp(2.2, 1.55, u)), (lerp(.2, .02, u), 0, lerp(1.20, 1.18, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hole(S, T):
    """And the fence that has a hole in it? Burghi puts his head through a torn gap, looks left, looks right; the bent wires hang about him like whiskers."""
    dawn(33, (-3.4, -2.4, 2.4, 3.4), 2.8, -1)
    G.fence(-5, 5, .0, hole=(.0, 1.28, .56))
    N = G.Nursery(G.field(34, (-2.6, 2.6), (.5, 2.4), (.4, .9), 6, .26, [(0, .5, .6)]), 4)
    G.tint()
    b = G.burghi()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, .5)
        k = ease(seg(lt, .0, .4))
        c = math.sin(max(0, lt - .4) * 3.2)
        place(b, 0, lerp(.7, .20, k), 0, .55 * c)
        b.rotation_euler.x = .22 * k
        C.act(t, s, look=(.7 * c, 0), wide=.7, brow=-.3, yaw=.2 * c, arms=(1.7, 1.7), blink=lt - 1.0)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.4, -2.9, u), lerp(1.2, 1.5, u)), (0, 0, lerp(1.32, 1.24, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_knows(S, T):
    """It was of no use. The deer knows every hole. As at a turnstile they jump through one after the other in high arcs, the third turns its head politely sideways because of the antlers; Ziad beside it does not even look any more, he only counts with a finger."""
    dawn(39, (-3.6, -2.6, 2.6, 3.6), 3.6, 1)
    G.fence(-5, 5, .55, hole=(.55, 1.22, .92))
    st = K.pbr("shs", (.42, .50, .10), .6, sss=.2)
    q = random.Random(8)
    for i in range(22):
        x, y, h = q.uniform(-2.4, 2.6), q.uniform(-1.0, .3), q.uniform(.05, .14)
        K.prim("cylinder", "st", st, None, loc=(x, y, h / 2), radius=.014, depth=h, vertices=12)
    G.tint()
    D = [G.Deer((0, 0, 0), 0, .72, i % 2 == 1) for i in range(4)]
    z = G.ziad((-.85, -.20, 0), .25)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        for i, o in enumerate(D):
            g = seg(lt, d * (.02 + .22 * i), d * (.02 + .22 * i) + 1.15)
            y = lerp(3.4, -1.6, g)
            up = max(0, math.sin(PI * seg(-y, -1.9, .8)))
            o.E.location = (lerp(.55, 3.0 if i % 2 else -.1, ease(seg(-y, .5, 1.6))), y, .62 * up)
            o.E.rotation_euler = (-.38 * math.cos(PI * seg(-y, -1.9, .8)) * (0 < up), 0, .12 * (1 if i % 2 else -1))
            o.pose(t, walk=lt * 15 + i, amp=.75, look=(0, 0), wide=.5, yaw=.8 * up * (i % 2), ears=.8, blink=9)
            o.E.scale = (.72 if 0 < g < 1 or g == 1 else .0001,) * 3
        hands(z, HANG, ((.36, -.32, 1.24 + .06 * math.sin(lt * 9), .5, .3), (-.30, -.10, 1.0, .1, .6)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.3, lids=.22, jaw=T.amp(t, "Z"), yaw=.06, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.6, -3.9, u), lerp(1.0, 1.4, u)), (lerp(-.05, .1, u), 0, lerp(1.08, 1.04, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_plug(S, T):
    """Then I will sit in the hole! He takes a run, jumps, plop: he is stuck in the net like a cork, wheel out in front, spinning; dust; a proud face."""
    dawn(45, (-3.4, -2.4, 2.4, 3.4), 2.8, -1)
    o = G.fence(-5, 5, .0, hole=(.0, 1.02, .44))
    base = np.array([v.co for v in o.data.vertices])
    N = G.Nursery(G.field(30, (-2.6, 2.6), (.6, 2.4), (.4, .9), 9, .26, [(0, .5, .6)]), 4)
    G.tint()
    b = G.burghi()
    PF = S3.puff(40, 5, .10)
    d = T.we(8) - T.w(8) + .3
    th = d * .55

    def anim(t, lt, u):
        s = T.amp(t, "B")
        N.set(t, .5)
        g = seg(lt, th - .45, th)
        a = max(0, lt - th)
        w = .16 * math.exp(-a * 3.2) * math.sin(a * 16) * (lt > th)
        r2 = base[:, 0] ** 2 + (base[:, 2] - 1.05) ** 2
        X = base.copy()
        X[:, 1] += (w - .10 * (lt > th)) * np.exp(-r2 / .9)
        o.data.vertices.foreach_set("co", X.astype(np.float32).ravel())
        o.data.update()
        y = lerp(1.5, .0, g) + (w - .08) * (lt > th)
        place(b, 0, y, lerp(0, .32, g) + .35 * math.sin(PI * g), .10 * math.sin(a * 3))
        b.rotation_euler.x = lerp(.15, -.10, g)
        C.act(t, s, look=(0, .1), wide=lerp(.9, .3, seg(a, .3, .6)), brow=lerp(-.5, 1., seg(a, .3, .6)), tilt=.06 * math.sin(lt * 7), arms=(lerp(2.6, 1.5, g), lerp(2.6, 1.5, g)), blink=lt - th - .5)
        PF((0, -.1, 1.0), seg(lt, th - .02, th + .8), 1.)
        cam((lerp(.9, -.5, ease(u)), lerp(-3.0, -2.5, u), lerp(1.3, 1.5, u)), (0, 0, lerp(1.18, 1.32, u)), 22, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_most(S, T):
    """No need. Most of Pando is behind a fence today. From the balloon's height: over the green hills lies the golden patch, and a thin line of posts runs round it, post after post, until only a small corner is open; Ziad at the edge of the basket."""
    G.high(1, (0, 0, 1.2))
    pc = (3.0, 27., 10.)
    HL = G.Hills(-15, 6200, 3, patch=pc, y=(4, 70))
    HL.set(1.)
    G.balloon((-1.7, .3, 0))
    z = G.ziad((-1.75, .32, .02), .35)
    px, py, pr = pc
    n = 74
    L = []
    pm = K.pbr("fp2", (.96, .90, .70), .6, emit=(1, .86, .5), es=.5)
    for i in range(n):
        a = 2 * PI * i / n - .9
        R = pr * (1.10 + .20 * math.sin(3 * a + 1) + .12 * math.sin(5 * a)) + .8
        x, y = px + 1.35 * R * math.cos(a), py + R * math.sin(a)
        L.append(Vector((x, y, HL.H(x, y) + 1.0)))
    PO = [K.prim("cylinder", "po", pm, None, loc=p, radius=.13, depth=3.4, vertices=10) for p in L]
    RA = []
    for i in range(n - 1):
        RA.append([K.tube("ra", [L[i] + Vector((0, 0, zz)), L[i + 1] + Vector((0, 0, zz))], .06, pm, None) for zz in (.5, 1.3)])
    K.light("AREA", (-1.4, -3.0, 2.6), 70, (1, .84, .58), 1.4, (0, 0, 1.3)).visible_glossy = False
    d = T.we(9) - T.w(9) + .3
    end = int(n * .86)

    def anim(t, lt, u):
        k = seg(lt, d * .12, d * .80) * end
        for i, o in enumerate(PO):
            g = max(0, min(1, k - i)) if i < end else 0
            o.scale = (1, 1, max(.0001, g))
            if i < n - 1:
                for r in RA[i]:
                    r.hide_render = not (i + 1 < min(k, end))
        hands(z, HANG, ((.42, -.30, 1.24, .6, .3), (-.34, -.34, 1.02, .2, .3)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.45, -.1, ease(seg(lt, d * .6, d * .75))), pitch=.08, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.0, .3, ease(u)), lerp(-3.6, -3.0, u), lerp(2.9, 2.6, u)), (lerp(.3, .7, u), 6, lerp(-.6, -1.1, u)), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_case(S, T):
    """I will sit there just in case. Evening. He sits in the hole, arms crossed, a thermos beside him; behind him the deer stand in a queue; the first licks his cap thoughtfully."""
    G.light("dusk", -1)
    G.ground("dusk")
    G.rows(51, (-3.4, -2.4, 2.4, 3.4), 3.4, 130)
    G.fence(-5, 5, .0, hole=(.0, 1.02, .44))
    G.tint()
    b = G.burghi()
    D = [G.Deer((x, y, 0), a, .98, i % 2 == 0) for i, (x, y, a) in enumerate(((.10, 1.02, .05), (.95, 1.7, .25), (-.95, 1.9, -.2), (1.9, 2.2, .3)))]
    K.light("AREA", (-1.0, -3.0, 2.2), 70, (1, .80, .50), 1.2, (0, 0, 1.2)).visible_glossy = False
    TH = K.empty("th", (.62, -.30, 0))
    V.lathe("th", [(0, 0), (.055, 0), (.055, .22), (.04, .25), (.045, .25), (.045, .31), (0, .31)], K.pbr("prt", G.RED, .35), TH, n=36)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        lk = .5 + .5 * math.sin(lt * 5)
        place(b, 0, -.08, .32, .05 * math.sin(lt * 2))
        C.act(t, s, look=(.1, lerp(0, .7, seg(lt, .7, .9))), wide=.1, brow=lerp(-.6, .2, seg(lt, .7, .9)), tilt=.05 * lk, arms=(1.75, 1.75), blink=lt - .6)
        D[0].E.location.z = .16
        D[0].pose(t, look=(0, -.5), wide=.3, neck=.06, nod=.10 + .18 * lk, mouth=.8 * lk, ears=.5, blink=lt - 1.0)
        for i, o in enumerate(D[1:]):
            o.pose(t + i, look=(-.2, 0), wide=.5, yaw=.2 * math.sin(lt * 2 + i), ears=.4, blink=lt - .7 - .3 * i)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.7, -3.4, u), lerp(1.3, 1.6, u)), (0, 0, lerp(1.38, 1.30, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim
