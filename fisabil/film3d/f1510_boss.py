"""FILM 15, scene 10: who is the boss here?

Lines: 0 B I will help them too! I have brought the fungus a present! | 1 Z what is this leaf? and where did you get it? | 2 B I do not know; but its colour is beautiful! | (the hours run; the white city droops and turns grey) 3 B Ziad... why has its colour become grey? | 4 Z because your leaf harms it! |
5 B I am sorry! I am very sorry! | 6 Z watch what will happen tomorrow; no ant will carry it | 7 B all of them refuse it?! and who told them? | 8 Z when the fungus is ill, the smell of its waste changes, and so they understand the message | 9 Z and they may remember it for long weeks! |
10 B wait... the fungus orders, and the ants obey?! | 11 Z so who is the boss here?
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
SOURCES = [(6, 6, "PLoS ONE 2017"), (8, 6, "PLoS ONE 2017"), (9, 5, "PLoS ONE 2017")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_gift)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_pretty)), dict(t0=T.we(2) + .15, f=live(s_hours)), dict(t0=w(3) - .3, f=live(s_grey)), dict(t0=w(4) - .3, f=live(s_harm)),
            dict(t0=w(5) - .3, f=live(s_sorry)), dict(t0=w(6) - .3, f=live(s_morrow)), dict(t0=w(7) - .3, f=live(s_refuse)), dict(t0=w(8) - .3, f=live(s_smell)), dict(t0=w(9) - .3, f=live(s_memory)), dict(t0=w(10) - .3, f=live(s_orders)), dict(t0=w(11) - .3, f=live(s_boss))]


def gleaf(r=.8, seed=5, par=None):
    """The beautiful leaf: a maple leaf like a sunset, deep red at the rim, then orange, gold in the middle, veins like sunbeams, a bow of grass round its stalk. Returns the empty."""
    E = K.empty("glf", (0, 0, 0), par)
    c = Vector((0, 0, .50 * r))

    def R_(a, q):
        d = a - PI / 2
        lob = abs(math.cos(2.5 * d)) ** .8                                            # five points
        up = .62 + .38 * math.cos(d * .75) ** 2
        cut = 1 - .75 * math.exp(-(abs(d) - PI) ** 2 / .10)                             # notch at the stalk
        return r * .80 * up * cut * (.46 + .54 * lob + .035 * abs(math.sin(14 * d)) * lob) * q
    y = lambda x, z: .10 * r * math.sin(2.2 * x / r + seed) + .07 * r * math.cos(3 * z / r)
    n, m = 200, 12
    for k, (q, col, c2) in enumerate(((1., (.50, .040, .008), (.66, .10, .010)), (.86, (.78, .22, .012), (.86, .34, .02)), (.66, (.90, .50, .030), (.92, .62, .06)))):
        v = [(0, y(0, c.z) - .008 * r * k, c.z)]
        for g in range(1, m):
            for h in range(n):
                a = 2 * PI * h / n
                w = R_(a, q) * g / (m - 1)
                x, z = w * math.cos(a), c.z + w * math.sin(a)
                v.append((x, y(x, z) - .012 * r * k, z))
        f = [(0, 1 + h, 1 + (h + 1) % n) for h in range(n)] + [(1 + (g - 1) * n + h, 1 + (g - 1) * n + (h + 1) % n, 1 + g * n + (h + 1) % n, 1 + g * n + h) for g in range(1, m - 1) for h in range(n)]
        K.mesh("glf", v, f, R.mat("gl%d" % k, col, .35, coat=.8, bump=.25, bscale=12, col2=c2, cscale=3, sss=.2), E).modifiers.new("t", "SOLIDIFY").thickness = .012 * r
    vm = R.mat("glv", (.62, .12, .010), .4, coat=.6)
    for h in range(5):
        a = PI / 2 + (h - 2) * 2 * PI / 5
        L_ = R_(a, .93)
        P = [(L_ * f * math.cos(a), y(L_ * f * math.cos(a), c.z + L_ * f * math.sin(a)) - .045 * r, c.z + L_ * f * math.sin(a)) for f in np.linspace(0, 1, 7)]
        K.tube("glv", P, .016 * r, vm, E, [1.5, 1.3, 1.1, .9, .7, .5, .2])
        for f in (.35, .58):
            for s in (-1, 1):
                b_ = a + s * .75
                p = Vector((L_ * f * math.cos(a), 0, c.z + L_ * f * math.sin(a)))
                e = p + Vector((math.cos(b_), 0, math.sin(b_))) * .17 * r
                K.tube("glv", [(p.x, y(p.x, p.z) - .045 * r, p.z), (e.x, y(e.x, e.z) - .040 * r, e.z)], .010 * r, vm, E, [1.2, .3])
    K.tube("glv", [(0, y(0, c.z) - .04 * r, c.z), (0, -.02 * r, .15 * r), (.03 * r, 0, -.22 * r)], .022 * r, vm, E)
    g = R.mat("bow", (.10, .45, .06), .4, coat=.6)
    for s in (-1, 1):
        K.tube("bow", [(0, -.06 * r, .03 * r), (s * .20 * r, -.12 * r, .14 * r), (s * .28 * r, -.12 * r, .02 * r), (0, -.06 * r, .0)], .030 * r, g, E)
        K.tube("bow", [(0, -.06 * r, .0), (s * .12 * r, -.10 * r, -.18 * r)], .026 * r, g, E, [1.2, .7])
    return E


HEAPS = [(-2.7, 2.2, 0, 1.4), (2.8, 2.4, 0, 1.5), (0, 4.4, 0, 2.0), (-5.2, 4.4, 0, 1.6), (5.3, 4.6, 0, 1.6)]


def s_gift(S, T):
    """I will help too! He rolls in proudly, a leaf like a sunset over his head with a bow of grass, turns once round himself like a waiter and holds it out to the white."""
    fh, GD, tick = A.garden(HEAPS, seed=41)
    b = A.burghi()
    E = gleaf(.85)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .0, .55))
        r = 2 * PI * ease(seg(u, .25, .62)) + .15
        x = lerp(-2.6, .1, k)
        bu(T, t, lt, b, x, -.35, r, z=fh(x, -.3) + .02 + .04 * abs(math.sin(lt * 6)), look=(.2, .3), wide=.5, brow=.9, tilt=.10 * math.sin(lt * 4), arms=(2.75, 2.75), blink=lt - 1.2)
        A.jiggle(t, 1.6)
        E.location = (x + .06 * math.sin(lt * 5), -.42, fh(x, -.3) + 1.60 + .04 * math.sin(lt * 6))
        E.rotation_euler = (.12 * math.sin(lt * 4), .08 * math.sin(lt * 5), r * 1.0)
        cam((lerp(-1.2, .8, ease(u)), lerp(-4.2, -3.5, u), lerp(1.0, 1.5, u)), (lerp(-.7, .1, ease(u)), 0, 1.46), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_what(S, T):
    """What is this leaf, and where did you get it? Through the leaf: the light falls through its veins; Ziad's face comes up over the edge like the sun, frowning."""
    fh, GD, tick = A.garden(HEAPS, seed=42)
    z, b = A.ziad((.28, .10, fh(.2, .1)), -.10), A.burghi()
    E = gleaf(.72)
    lk = K.light("AREA", (.2, .9, 1.9), 60, (1, .84, .45), .5, (-.2, -.8, 1.0))
    lk.visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        zi(T, t, z, (.26, -.38, 1.26, -1.4, .2), (-.34, -.34, 1.16, -1.3, .2), ease(seg(u, .1, .3)), brows=-.8, lean=.08 * ease(seg(u, .1, .4)), yaw=-.35 + .25 * math.sin(lt * 1.3), pitch=.10, blink=lt - 1.5)
        E.location, E.rotation_euler = (-.42, -.50, .62 + .02 * math.sin(lt * 2)), (.10, .06 * math.sin(lt * 1.7), .12)
        bu(T, t, lt, b, -1.05, -.15, .65, z=fh(-1, -.1) + .02, look=(.7, .2), wide=.4, brow=.6, tilt=.06 * math.sin(lt * 3), arms=(1.4, 1.9), blink=lt - 1.)
        A.jiggle(t, .6)
        cam((lerp(-1.5, .6, ease(u)), lerp(-3.1, -2.7, u), lerp(1.0, 1.45, u)), (-.22, 0, lerp(1.1, 1.2, u)), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_pretty(S, T):
    """I do not know, but its colour is beautiful! He plants it in the middle of the white tower like a flag, steps back like a painter, and looks at it through a frame of claws."""
    fh, GD, tick = A.garden([(.75, 1.2, 0, 1.35), (-2.9, 2.8, 0, 1.4), (3.8, 3.2, 0, 1.5), (0, 5.2, 0, 2.1)], seed=43, n=44)
    b = A.burghi()
    E = gleaf(.62)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .05, .35))
        p = Vector((-.25, -.65, 1.3)).lerp(Vector((.62, .02, 1.42)), k) + Vector((0, 0, .25 * math.sin(PI * k)))
        E.location, E.rotation_euler = p, (.10, .18 * math.exp(-5 * max(0, u - .35)) * math.sin(lt * 14) * (u > .35), .1)
        f = ease(seg(u, .45, .6))
        bu(T, t, lt, b, lerp(-.42, -.75, f), -.40, .85, z=fh(-.4, -.4) + .02, look=(.6, .35), wide=.5, brow=.9, tilt=.16 * math.sin(lt * 3.5) * f, arms=(lerp(2.4, 1.75, f), lerp(2.4, 1.75, f)), blink=lt - .9)
        A.jiggle(t, 1.)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.6, -3.1, u), lerp(1.2, 1.7, u)), (.12, 0, 1.30), 26, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_hours(S, T):
    """The hours run: honey lamps swing like pendulums, light rushes round, ants are only streaks; from the pretty leaf the grey spreads: tower by tower droops, the pearls go out."""
    fh = A.hall((9, 11, 5.4), (0, 2.2, 0), seed=44, k=1., roots=12, fill=(.45, 1, .55))
    HP = [(0, 1.7, 0, 1.6), (-3.3, 2.6, 0, 1.6), (3.3, 2.8, 0, 1.6), (0, 5.0, 0, 2.2)]
    GD = [A.Garden([p], 44 + i, 40, 12) for i, p in enumerate(HP)]
    P = [(-1.7, 1.6, 3.2, .24), (1.7, 1.6, 3.3, .24), (-4.0, 3.4, 3.7, .26), (4.2, 3.6, 3.8, .26)]
    LP = A.Lamps(P, 46)
    E = gleaf(.6)
    sun = K.light("AREA", (0, -4, 4), 500, (1, .74, .36), 1.0, (0, 1.6, .8))
    sun.visible_glossy = False
    Hd = A.Horde(16, .5, False, "worker", 3)
    q = random.Random(4)
    PH = [(q.uniform(0, 6.3), q.uniform(1.9, 2.5), q.choice((-1, 1)) * q.uniform(1.6, 2.6)) for _ in range(16)]

    def anim(t, lt, u):
        for i, g in enumerate(GD):
            d = (0, .28, .34, .5)[i]
            g.set(t, ease(seg(u, .15 + d * .7, .60 + d * .7)))
        LP.set(t, .75 + .25 * math.sin(lt * 5))
        a = lt * 2.6
        sun.location = (5.5 * math.sin(a), -4 + 1.0 * math.cos(a), 3.6 + 1.2 * math.cos(a * 2))
        sun.rotation_euler = (Vector((0, 1.6, .8)) - sun.location).to_track_quat("-Z", "Y").to_euler()
        sun.data.energy = 380 + 260 * math.cos(a * 2)
        E.location, E.rotation_euler = (.0, .35, lerp(1.62, 1.12, ease(seg(u, .3, .7)))), (.15 + .4 * ease(seg(u, .3, .7)), .05 * math.sin(lt * 6), 0)
        X, An = [], []
        for p, r, v in PH:
            w = p + v * lt * 1.2
            x, y = r * math.cos(w) * 1.1, 1.7 + r * math.sin(w)
            X.append((x, y, fh(x, y)))
            An.append(w + PI / 2 * (1 if v > 0 else -1))
        Hd.set(t, X, An, 3.)
        cam((lerp(-2.4, 2.2, ease(u)), lerp(-4.6, -4.0, u), lerp(1.8, 2.6, u)), (0, 1.0, 1.15), 27, roll=lerp(-.07, .07, u))
        return {}
    return anim


def grey(seed, P=None, k=1., n=40):
    """The ill hall: grey drooping towers, tired lamps."""
    fh, GD, tk = A.garden(P or HEAPS, seed=seed, n=n, k=1.7, dust=60)

    def tick(t, ill=1.):
        tk(t, .7)
        GD.set(t, ill * k)
    return fh, GD, tick


def s_grey(S, T):
    """Ziad... why has its colour become grey? He touches a tower with one claw: it bends over slowly and lies down on his head like a wet sock."""
    fh, GD, tick = grey(45)
    b = A.burghi()
    m = bpy.data.materials["fgs"]
    sg = []
    N = 14
    for i in range(N):
        sg.append(K.prim("uv_sphere", "sok", m, None, radius=1, segments=36, ring_count=22))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .30, .75))
        bu(T, t, lt, b, -.35, -.30, .35, z=fh(-.3, -.3) + .02, look=(lerp(.7, .3, k), .5), wide=.8, brow=-.8, nod=.05 + .10 * k, tilt=-.08 * k, arms=(1.0, 2.0 - .7 * k), blink=lt - 1.2)
        A.jiggle(t, .5)
        p, a = Vector((.62, -.05, fh(.6, 0) - .1)), PI / 2
        for i, o in enumerate(sg):
            o.location = p
            o.scale = (lerp(.26, .13, i / N) * (1 + .08 * math.sin(i * 2.4)),) * 3
            a += k * 2.35 / N * (1.6 * i / N + .3) + .012 * math.sin(lt * 3 + i * .5)
            p = p + Vector((math.cos(a), -.10 * k, math.sin(a))) * .135
        cam((lerp(.9, -.6, ease(u)), lerp(-3.2, -2.8, u), lerp(1.2, 1.45, u)), (.05, 0, 1.15), 29, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_harm(S, T):
    """Because your leaf harms it! Ziad pulls the leaf out of the grey with both hands; beneath it a dark hole smokes a little."""
    fh, GD, tick = grey(46, [(1.0, .75, 0, 1.15), (-2.9, 2.8, 0, 1.4), (3.8, 3.2, 0, 1.5), (0, 5.2, 0, 2.1)])
    z = A.ziad((-.42, -.35, fh(-.4, -.3)), .85)
    E = gleaf(.55)
    n = 80
    D = W.Dots(n, (.62, .55, .30), .5, "smk")
    q = np.random.default_rng(3)
    sm = np.column_stack([q.uniform(0, 1, n), q.uniform(-1, 1, n), q.uniform(-1, 1, n)])

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .18, .42))
        x, h = lerp(.52, .10, k), lerp(.95, 1.30, k)
        zi(T, t, z, (lerp(.34, .22, k), -.44, lerp(1.10, 1.30, k), -1.4, .2), (lerp(.02, -.10, k), -.46, lerp(1.08, 1.26, k), -1.4, .2), 1., brows=-.9, lean=.16 * (1 - k), yaw=.15 - .35 * seg(u, .5, .6), pitch=.08, blink=lt - 1.6)
        E.location, E.rotation_euler = (x, -.72, h - .22), (.15, -.2 + .1 * math.sin(lt * 9) * k * (1 - seg(u, .5, .7)), .30)
        f = (sm[:, 0] + lt * .35) % 1
        D.set(np.column_stack([.72 + (.05 + .22 * f) * sm[:, 1] + .08 * np.sin(5 * f + lt), -.35 + .1 * sm[:, 2], 1.0 + 1.1 * f]), .017 * np.sin(PI * f) * seg(u, .3, .45) + 1e-5)
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.2, -2.8, u), lerp(1.4, 1.35, u)), (.08, 0, 1.15), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sorry(S, T):
    """I am sorry! He lies flat before the grey tower, hugs it, strokes it, lays a plaster on it, and pats it with a spoon."""
    fh, GD, tick = grey(47, [(.95, .25, 0, 1.05), (-2.9, 2.8, 0, 1.4), (3.8, 3.2, 0, 1.5), (0, 5.2, 0, 2.1)])
    b = A.burghi()
    pl = R.mat("pls", (.78, .52, .20), .7, bump=.5, bscale=40)
    pt, nr, _ = A.stick((-.3, -3.2, 1.0), (.62, 0, .95), .01, 1)[0]
    X = K.empty("pls", tuple(pt))
    X.rotation_euler = (nr * .4 + Vector((-.15, -1, .1)).normalized()).to_track_quat("-Y", "Z").to_euler()
    for s in (-1, 1):
        K.prim("cube", "pls", pl, X, loc=(0, -.03, 0), rot=(0, s * .75, 0), scale=(.17, .014, .045), size=2, bevel=.012)
    w = K.pbr("wat", (.75, .95, .85), .03, coat=1., alpha=.75)
    TR = [K.prim("uv_sphere", "tea", w, None, radius=.03, segments=20, ring_count=14) for _ in range(6)]

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.28, -.45 + .02 * s, .95, z=fh(-.2, -.4) + .02, look=(.5, .3), wide=.7, brow=-1., tilt=.14 + .05 * s, nod=.12, arms=(1.75 + .15 * s, 1.75 - .15 * s), blink=lt - 1.)
        b.rotation_euler.y = .10
        A.jiggle(t, .9)
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world
        for i, o in enumerate(TR):
            f = (lt * .9 + i / 6) % 1
            o.location = M @ Vector(((-1) ** i * (.17 + .03 * f), -.27 - .03 * f, .10 - .1 * f)) - Vector((0, 0, .55 * f * f))
            o.scale = (min(1, f * 5) * .9, min(1, f * 5) * .9, min(1, f * 5) * 1.4)
        cam((lerp(-1.4, .3, ease(u)), lerp(-2.9, -2.5, u), lerp(1.0, 1.3, u)), (.12, 0, 1.05), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def hill(seed=48, look="morn", back=True):
    """Outside in the morning: the heap of golden leaves; a road of ants."""
    M = A.Meadow(look, 1.1, clear=5., seed=seed, back=(2.4, 32), n=80)
    G_ = [gleaf(.42 + .05 * (i % 3), i) for i in range(9)]
    q = random.Random(seed)
    for i, e in enumerate(G_):
        a = i * 2.4
        x, y = 1.25 + .30 * math.cos(a) * math.sqrt(i / 3), .15 + .30 * math.sin(a) * math.sqrt(i / 3)
        e.location, e.rotation_euler = (x, y, M.h(x, y) + .04 + .05 * (i // 3)), (-1.25 + q.uniform(-.2, .2), q.uniform(-.2, .2), i * 1.3)
    return M


def s_morrow(S, T):
    """Watch what will happen tomorrow. Morning light: a row of ants comes to the heap of golden leaves; the first smells it, starts back, and the whole row makes a bow round it, as if it were a puddle."""
    M = hill(48)
    K.light("AREA", (-3.2, -5, 3.6), 520, (1, .84, .54), 2.2, (0, 0, .8)).visible_glossy = False
    a0 = A.Ant(.62)
    AN = [a0] + [A.clone(a0) for _ in range(6)]
    z = A.ziad((-1.55, .75, M.h(-1.5, .7)), .7, False)

    def anim(t, lt, u):
        M.set(t)
        for i, a in enumerate(AN):
            f = lt * .85 - i * .95 + 2.6
            x = -3.2 + f
            d = x - 1.25
            y = -.55 - .75 * math.exp(-(d / .95) ** 2) + .05 * math.sin(i * 4)
            dy = .75 * 2 * d / .95 ** 2 * math.exp(-(d / .95) ** 2)
            a.put(x, y, M.h(x, y), math.atan2(dy, 1))
            s = math.exp(-((d + .8) / .35) ** 2)
            a.set(t + i * .3, 1.2, pitch=-.3 * s, yaw=.5 * s, feel=1 + 1.2 * s, brow=-.6 * s, wide=.5 * s, blink=(lt + i * .6) % 2.5)
        zi(T, t, z, (.42, -.32, 1.32, -1.5, .1), (-.30, -.28, 1.02, -1.1, .3), ease(seg(u, .05, .2)), brows=.4, yaw=.1 + .25 * u, blink=lt - 2.)
        cam((lerp(-1.6, .8, ease(u)), lerp(-4.0, -3.6, u), lerp(1.2, 1.7, u)), (lerp(-.3, .35, u), 0, .92), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_refuse(S, T):
    """All of them refuse it? And who told them? Burghi holds the leaf under the nose of one after the other, like a waiter with a tray; each turns her head away."""
    M = A.Meadow("morn", 1.1, clear=5., seed=49, back=(2.2, 32), n=80)
    K.light("AREA", (-3.2, -5, 3.6), 520, (1, .84, .54), 2.2, (0, 0, .8)).visible_glossy = False
    b = A.burghi()
    E = gleaf(.45, 3)
    AN = [A.Ant(.85) for _ in range(3)]

    def anim(t, lt, u):
        M.set(t)
        q = min(2.999, u * 3.0)
        i0 = int(q)
        f = q - i0
        w = (-.75, .45, 1.15)
        yw = lerp(w[i0], w[min(2, i0 + 1)], ease(seg(f, .75, 1.)))
        bu(T, t, lt, b, -.05, .25, yw * .9, z=M.h(0, .2) + .02, look=(yw * .5, -.4), wide=.6 + .3 * seg(u, .6, .7), brow=lerp(.7, -.6, u), nod=.12, arms=(1.65, 1.65), blink=lt - 1.3)
        A.jiggle(t, .9)
        E.location = (-.05 + .62 * math.sin(yw * .9), .25 - .62 * math.cos(yw * .9), .52 + .02 * math.sin(lt * 5))
        E.rotation_euler = (.35, 0, yw * .9)
        for i, a in enumerate(AN):
            x, y = (-1.40, .62, 1.55)[i], (-.55, -1.30, -.15)[i]
            a.put(x, y, M.h(x, y), math.atan2(.25 - y, -.05 - x) + (.0, -.35, .0)[i])
            k = ease(seg(u * 3 - i, .30, .5))
            a.set(t, 0, yaw=(1.0, -1.0, -1.0)[i] * .85 * k, pitch=-.20 * k + .10, brow=-.5 * k, lid=.55 * k, blink=(lt + i) % 2.6, feel=1 - .5 * k)
        cam((lerp(-1.3, 1.1, ease(u)), lerp(-4.0, -3.6, u), lerp(1.7, 1.5, u)), (0, 0, .92), 28, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_smell(S, T):
    """When the fungus is ill, the smell of its waste changes, and they understand the message. A green ribbon of scent leaves the grey tower, curls through the air like handwriting, and goes from feeler to feeler: each pair stands on end, one after the other."""
    fh, GD, tick = grey(50, [(-2.6, 1.3, 0, 1.4), (3.2, 3.6, 0, 1.5), (0, 5.4, 0, 2.1), (-5.6, 4.4, 0, 1.6)])
    AN = [A.Ant(.9 - .06 * i) for i in range(4)]
    X = [(-.55, -.25), (.55, .15), (1.55, .65), (2.45, 1.25)]
    SM = K.pbr("scn", (.55, .85, .10), .5, emit=(.55, .95, .08), es=1.2, alpha=.55)
    n = 260
    D = W.Dots(n, (.62, 1, .12), 1.6, "scd")
    BL = [K.prim("uv_sphere", "scn", SM, None, radius=1, segments=16, ring_count=10) for _ in range(70)]
    way = [Vector(p) for p in ((-2.2, .1, 1.5), (-1.6, -.4, 1.95), (-1.1, -.35, 1.45), (-.75, -.4, 1.15), (-.1, -.3, 1.55), (.35, .0, 1.12), (.9, .1, 1.5), (1.35, .5, 1.08), (1.9, .7, 1.4), (2.3, 1.1, 1.05), (3.2, 1.2, 1.7))]

    def at(f):
        g = min(.9999, max(0, f)) * (len(way) - 1)
        i = int(g)
        a, b_, c, d = way[max(0, i - 1)], way[i], way[i + 1], way[min(len(way) - 1, i + 2)]
        h = g - i
        return .5 * ((2 * b_) + (c - a) * h + (2 * a - 5 * b_ + 4 * c - d) * h * h + (3 * b_ - a - 3 * c + d) * h ** 3)

    def anim(t, lt, u):
        tick(t)
        hd = seg(u, .03, .82)
        for i, o in enumerate(BL):
            f = hd - i * .0062
            o.hide_render = f <= 0
            if f > 0:
                p = at(f)
                o.location = p + Vector((0, 0, .05 * math.sin(f * 60 - lt * 6)))
                o.scale = (.052 * (1 - i / 74),) * 3
        pts = np.zeros((n, 3)) + (0, 0, -9)
        for i in range(n):
            f = i / n
            if f < hd:
                p = at(f)
                pts[i] = (p.x + .10 * math.sin(i * 7 + lt), p.y + .1 * math.cos(i * 5), p.z + .12 * math.sin(i * 3 + lt * 1.4))
        D.set(pts, .010)
        for i, a in enumerate(AN):
            k = ease(seg(hd, .29 + .20 * i, .36 + .20 * i))
            a.put(X[i][0], X[i][1], fh(*X[i]), -2.2 + .1 * i)
            a.set(t, 0, pitch=-.16 * k, feel=1 + 1.8 * k * (1 if k < 1 else .7), wide=.8 * k, brow=-.4 * k, blink=(lt + i * .5) % 2.7 if k == 0 else 9, look=(-.3, .4 * k))
        cam((lerp(-2.0, 1.4, ease(u)), lerp(-3.9, -3.5, u), lerp(1.4, 1.7, u)), (lerp(-1.1, .95, ease(u)), 0, 1.08), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_memory(S, T):
    """And they may remember it for long weeks! Before our eyes the moon and the sun chase over the meadow, flowers open and close; the leaf dries to brown paper; still the row makes its bow round it."""
    M = A.Meadow("day", 1., clear=5., seed=51, back=(2.6, 32), n=80)
    a0 = A.Ant(.62)
    AN = [a0] + [A.clone(a0) for _ in range(6)]
    E = gleaf(.75, 5)
    E.location = (.35, .35, M.h(.35, .3) + .02)
    sm, mo = K.pbr("sud", (1, .66, .10), .5, emit=(1, .62, .08), es=5.), K.pbr("mod", (.95, .92, .70), .6, emit=(1, .95, .70), es=1.6)
    SU, MO = K.prim("uv_sphere", "sud", sm, None, radius=1.0, segments=40, ring_count=24), K.prim("uv_sphere", "mod", mo, None, radius=.8, segments=40, ring_count=24)
    LS = K.light("SUN", (0, 0, 9), 3, (1, .85, .55), .02)

    def anim(t, lt, u):
        M.set(t)
        d = u * 4.5 + .15                                                            # days
        a = 2 * PI * d
        SU.location, MO.location = (-9 * math.cos(a), 17, 1.5 + 8 * math.sin(a)), (9 * math.cos(a), 17, 1.5 + 8 * math.sin(a + PI))
        dy = max(0, math.sin(a))
        LS.data.energy = 3.4 * dy ** .5
        LS.rotation_euler = (Vector((0, 0, 0)) - Vector((-6 * math.cos(a), -5, 1 + 7 * abs(math.sin(a))))).to_track_quat("-Z", "Y").to_euler()
        K.world(tuple(lerp(x, y, dy ** .6) for x, y in zip((.010, .030, .035), (.20, .46, .42))), 1)
        dr = ease(seg(u, .1, .9))
        E.rotation_euler, E.scale = (-.35 - .7 * dr, .1, .1 + .3 * dr), (1 - .25 * dr, 1, 1 - .30 * dr)
        for i, a_ in enumerate(AN):
            x = -3.4 + (lt * 1.0 + i * .98) % 6.9
            g = x - .35
            y = -.35 - .75 * math.exp(-(g / .95) ** 2)
            a_.put(x, y, M.h(x, y), math.atan2(.75 * 2 * g / .95 ** 2 * math.exp(-(g / .95) ** 2), 1))
            a_.set(t + i * .3, 1.3, blink=(lt + i * .6) % 2.5)
        cam((lerp(1.6, -1.2, ease(u)), lerp(-4.2, -3.8, u), lerp(1.0, 1.7, u)), (.1, .2, lerp(1.05, .95, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_orders(S, T):
    """Wait... the fungus orders and the ants obey? The white mountain in Burghi's head: a lump in a high chair with a crown of pearls; one of its towers points, and six ants run at once that way, then the other way."""
    fh, GD, tick = A.garden([(-3.4, 3.2, 0, 1.5), (3.5, 3.4, 0, 1.5), (0, 5.8, 0, 2.2)], seed=52)
    ch = R.mat("chr", (.11, .035, .010), .45, coat=.8, bump=.3, bscale=9)
    go = K.pbr("gol", (.95, .62, .12), .2, 1.)
    Tn = K.empty("thr", (1.0, 1.0, 0))
    K.prim("cube", "chr", ch, Tn, loc=(0, .1, .30), scale=(.72, .55, .30), size=2, bevel=.05)
    K.prim("cube", "chr", ch, Tn, loc=(0, .58, 1.15), scale=(.72, .10, .95), size=2, bevel=.05)
    for s in (-1, 1):
        K.prim("cube", "chr", ch, Tn, loc=(s * .70, .1, .80), scale=(.10, .52, .10), size=2, bevel=.04)
        K.prim("uv_sphere", "gol", go, Tn, loc=(s * .70, .58, 2.18), radius=.11, segments=30, ring_count=18)
        K.prim("uv_sphere", "gol", go, Tn, loc=(s * .70, -.44, .82), radius=.10, segments=30, ring_count=18)
    fm = bpy.data.materials["fgs"]
    BO = L.blob(Tn, (0, 0, 1.05), .58, fm, 5, .55, .18, 5)
    for i in range(12):
        a = 2 * PI * i / 12
        L.blob(Tn, (.36 * math.cos(a), .30 * math.sin(a), 1.10 + .22 * (i % 3)), .24, fm, 10 + i, .5, .2, 3)
    for i in range(9):
        a = 2 * PI * i / 9
        K.prim("uv_sphere", "prl", bpy.data.materials["prl"], Tn, loc=(.30 * math.cos(a), -.02 + .26 * math.sin(a), 1.72 + .05 * (i % 2)), radius=.085, segments=30, ring_count=20)
    AR = K.empty("arm", (0, -.42, 1.25), Tn)
    K.tube("arm", [(0, 0, 0), (.30, -.12, .04), (.62, -.16, .12)], .085, fm, AR, [1.3, 1., .8])
    K.tube("arm", [(.62, -.16, .12), (.80, -.17, .14)], .035, fm, AR)
    AN = [A.Ant(.5)]
    AN += [A.clone(AN[0]) for _ in range(5)]
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.2)
        d = 1 if s > 0 else -1
        AR.rotation_euler = (0, 0, PI / 2 - (PI / 2) * max(-1, min(1, s * 3)))
        sq = 1 + .03 * math.sin(lt * 9)
        BO.scale.z = BO.scale.x * sq
        for i, a in enumerate(AN):
            x = 1.0 - 1.25 * math.cos(lt * 2.2) + .52 * (i % 3 - 1)
            y = -.55 - .55 * (i // 3)
            a.put(x, y, fh(x, y), 0 if d > 0 else PI)
            a.set(t + i * .2, 1.6 * abs(s) ** .5, wide=.4, blink=(lt + i * .4) % 2.4)
        bu(T, t, lt, b, -1.0, -.25, .75, z=fh(-1, -.2) + .02, look=(.6, .4 * s), wide=1., brow=-.3, tilt=.10 * s, arms=(1.3, 1.3 + .7 * abs(s)), blink=lt - 1.4)
        A.jiggle(t, .8)
        cam((lerp(-1.5, .7, ease(u)), lerp(-4.2, -3.7, u), lerp(1.3, 1.7, u)), (.18, 0, 1.12), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_boss(S, T):
    """So who is the boss here? Ziad small before a ring of white mountains: they seem to lean over him and listen; all the ants stop and look into the lens."""
    fh, GD, tick = A.garden([(-1.9, 1.6, 0, 1.45), (2.0, 1.7, 0, 1.5), (0, 3.4, .3, 2.1), (-4.4, 2.4, 0, 1.7), (4.5, 2.6, 0, 1.7)], seed=53, n=44)
    z = A.ziad((0, -.30, fh(0, -.3)), 0)
    AN = [A.Ant(.6)]
    AN += [A.clone(AN[0]) for _ in range(3)]

    def anim(t, lt, u):
        tick(t)
        for o, s, r, a, p in GD.T:                                                       # they lean in
            c = Vector((0, -.3, 0)) - o.location
            k = .35 * ease(seg(u, .2, .8))
            o.rotation_euler = (r.x - c.y / 3 * k, r.y + c.x / 3 * k, r.z)
        for i, a in enumerate(AN):
            x, y = (-1.75, -.95, 1.0, 1.8)[i], (-.35, .35, .30, -.40)[i]
            a.put(x, y, fh(x, y), -PI / 2 + (.5, .25, -.25, -.5)[i])
            k = ease(seg(u, .5, .6))
            a.set(t, .8 * (1 - k), wide=.7 * k, brow=-.3 * k, yaw=0, pitch=-.12 * k, blink=9 if u < .75 else lt - .8 * lt / u)
        zi(T, t, z, (.44, -.30, 1.16, -1.2, .4), (-.44, -.30, 1.16, -1.2, .4), ease(seg(u, .3, .5)), brows=.9, yaw=.30 * math.sin(lt * 1.4) * (1 - seg(u, .5, .6)), blink=lt - 1.2)
        cam((lerp(-1.3, .1, ease(u)), lerp(-3.3, -4.6, ease(u)), lerp(1.5, 1.9, u)), (0, 0, lerp(1.25, 1.15, u)), 27, roll=lerp(-.08, 0, ease(u)))
        return {}
    return anim
