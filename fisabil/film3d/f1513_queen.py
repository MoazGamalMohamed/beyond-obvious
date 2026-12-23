"""FILM 15, scene 13: the queen's pocket.

Lines: 0 B Ziad... she is as big as a bus! | 1 Z this is the queen; the mother of them all | 2 B is it she who gives the orders? | 3 Z no; she lays hundreds of eggs every day | 4 B then who taught them how to plant? | 5 Z when a new queen leaves, she carries a small treasure with her | 6 B is it gold, or jewels? | 7 Z a piece of her mother's farm, in a pocket inside her mouth! |
8 B a pocket in her mouth?! and I carry my sandwich in a bag! | (dawn: the ground opens and thousands of wings rise into the gold) 9 Z then she flies, digs a house, and plants alone | 10 B and does every queen succeed? | 11 Z no; of every hundred, two or three succeed | 12 B and in spite of that... the farm has reached us!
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
SOURCES = [(3, 6, "Discover Wildlife"), (7, 6, "Weber 1972"), (11, 7, "Piper 2007")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bus)), dict(t0=w(1) - .3, f=live(s_queen)), dict(t0=w(2) - .3, f=live(s_order)), dict(t0=w(3) - .3, f=live(s_eggs)), dict(t0=w(4) - .3, f=live(s_school)), dict(t0=w(5) - .3, f=live(s_leave)), dict(t0=w(6) - .3, f=live(s_chest)), dict(t0=w(7) - .3, f=live(s_pocket)),
            dict(t0=w(8) - .3, f=live(s_bag)), dict(t0=T.we(8) + .15, f=live(s_dawn)), dict(t0=w(9) - .3, f=live(s_alone)), dict(t0=w(10) - .3, f=live(s_bird)), dict(t0=w(11) - .3, f=live(s_hundred)), dict(t0=w(12) - .3, f=live(s_line))]


def throne(seed=1, k=1.1):
    """The queen's hall: round, warm, white cushions along the wall."""
    fh, GD, tick = A.garden([(-5.6, 4.4, 0, 1.8), (5.8, 4.8, 0, 1.8), (-2.2, 7.2, .2, 2.2), (3.0, 7.4, .2, 2.2)], (10, 11, 7.), k, seed, 30, 10, [(-2.6, 3.0, 4.4, .28), (2.7, 3.2, 4.6, .30), (-5.0, 5.0, 4.6, .28), (5.4, 5.2, 4.7, .28)])
    return fh, GD, tick


def minims(n, s=.36):
    a = A.Ant(s, "minim")
    return [a] + [A.clone(a) for _ in range(n - 1)]


def s_bus(S, T):
    """She is as big as a bus! Burghi waits beside a bus-stop pole with a little ant on it; the lens rises from him: and the wall behind him has eyes, and breathes."""
    fh, GD, tick = throne(91)
    qn = A.Ant(3.4, "queen")
    b = A.burghi()
    P = K.empty("pol", (.72, -.95, fh(.7, -.9)))
    K.prim("cylinder", "pol", K.pbr("pom", (.40, .36, .26), .3, .6), P, loc=(0, 0, .85), radius=.022, depth=1.7, vertices=20)
    K.prim("cylinder", "pol", R.mat("pog", (.06, .34, .10), .4, coat=.6), P, loc=(0, 0, 1.72), rot=(PI / 2, 0, 0), radius=.24, depth=.03, vertices=60)
    K.prim("torus", "pol", R.mat("poy", (.92, .62, .06), .4, coat=.6), P, loc=(0, 0, 1.72), rot=(PI / 2, 0, 0), major_radius=.24, minor_radius=.022, major_segments=60, minor_segments=10)
    y_ = R.mat("poy", (.92, .62, .06), .4, coat=.6)
    for x, r in ((-.085, .062), (.0, .040), (.075, .050)):
        K.prim("uv_sphere", "pol", y_, P, loc=(x, -.02, 1.72), scale=(r * 1.2, .02, r), segments=24, ring_count=14)
    for x in (-.03, .0, .03):
        K.tube("pol", [(x, -.025, 1.71), (x * 2.2, -.028, 1.61)], .008, y_, P)

    def anim(t, lt, u):
        tick(t)
        qn.put(1.4, 2.9, .10, PI + .75)
        qn.set(t, 0, wide=0, lid=.18, blink=lt - 2.1, belly=.5 + .5 * math.sin(lt * 1.6), jaw=.08, look=(-.2, -.6))
        k = ease(seg(u, .40, .60))
        bu(T, t, lt, b, -.05, -1.0, .1 + 2.7 * k, z=fh(0, -1) + .02, look=(.2 * math.sin(lt * 2), .1 + .7 * k), wide=.4 + .6 * k, brow=.5 - 1.2 * k, nod=-.18 * k, arms=(1.2 + 1.1 * k, 1.2 + 1.1 * k), blink=lt - .8)
        A.jiggle(t, .8)
        e = ease(seg(u, .05, .85))
        cam((lerp(.5, -1.9, e), lerp(-3.4, -6.2, e), lerp(1.0, 2.1, e)), (lerp(.15, .35, e), 0, lerp(1.05, 1.75, e)), lerp(30, 26, e), roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_queen(S, T):
    """This is the queen, the mother of them all. A slow ride along her flank: tiny ones comb her, others stand round her like a hem of lace; at the end the calm old eye."""
    fh, GD, tick = throne(92)
    qn = A.Ant(3.0, "queen")
    MN = minims(9, .42)
    qn.put(.2, 1.5, .10, PI + .12)
    qn.set(0, 0)
    q = random.Random(3)
    UP = []

    def anim(t, lt, u):
        tick(t)
        qn.set(t, 0, lid=.22, blink=lt - .78 * lt / max(u, .01) if u > .78 else 9, belly=.5 + .5 * math.sin(lt * 1.6), yaw=-.35 * ease(seg(u, .5, .8)), look=(-.3, -.2))
        if not UP:
            bpy.context.view_layer.update()
            UP.extend([p for p, n, r in A.stick((.2, .4, 9), (1.2, 1.5, 1.5), .9, 14, 2) if p.z > 1.4][:3])
        for i, a in enumerate(MN):
            if i < len(UP):
                p = UP[i]
                a.put(p.x, p.y, p.z - .04, .6 * i + .4 * math.sin(lt))
                a.set(t + i, .2, pitch=.25 + .15 * math.sin(lt * 6 + i), blink=(lt + i) % 2.4)
            else:
                x = -1.9 + .72 * (i - 3)
                y = .1 - .25 * math.sin((i - 3) * 1.1)
                a.put(x, y, fh(x, y), PI / 2 + .25 * math.sin(i * 2))
                a.set(t + i, 0, pitch=-.25, feel=1.3 + .3 * math.sin(lt * 3 + i), blink=(lt + i * .4) % 2.6)
        e = ease(u)
        cam((lerp(3.0, -2.6, e), lerp(-5.4, -4.8, u), lerp(2.7, 1.9, u)), (lerp(2.2, -1.2, e), 1, lerp(1.75, 1.7, u)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_order(S, T):
    """Is it she who gives the orders? With a pad and a pencil he stands ready like a waiter; the enormous head comes down to him, opens its jaws... and yawns."""
    fh, GD, tick = throne(93)
    qn = A.Ant(3.0, "queen")
    b = A.burghi()
    PD = K.empty("pad", (0, 0, 0))
    K.prim("cube", "pad", R.mat("pap", (.90, .80, .50), .8), PD, scale=(.11, .008, .15), size=2, bevel=.004)
    for i in range(5):
        K.prim("cube", "pad", Q.BLACK(), PD, loc=(-.01, .010, .09 - .045 * i), scale=(.075 - .012 * (i % 3), .002, .004), size=2)
    PN = K.empty("pen", (0, 0, 0))
    K.prim("cylinder", "pen", R.mat("pny", (.90, .52, .03), .4, coat=.6), PN, loc=(0, 0, .13), radius=.014, depth=.22, vertices=6)
    K.prim("cone", "pen", R.mat("pnw", (.80, .60, .32), .7), PN, loc=(0, 0, .005), rot=(PI, 0, 0), radius1=.014, radius2=.002, depth=.035, vertices=12)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .40, .60)) * (1 - ease(seg(u, .88, 1)))
        qn.put(2.55, 1.5, .10, PI + .42)
        qn.set(t, 0, pitch=.18 + .10 * u - .30 * k, jaw=.08 + 1.1 * k, lid=.25 + .55 * k, blink=9, belly=.5 + .5 * math.sin(lt * 1.6), look=(-.2, -.5))
        w = math.sin(lt * 16) * (1 - seg(u, .5, .55))
        bu(T, t, lt, b, -.90, -.55, .62, z=fh(-.9, -.5) + .02, look=(.5, .4 - .7 * (math.sin(lt * 3) > .3)), wide=.5, brow=.6, nod=-.05, arms=(1.45, 1.55), blink=lt - 1.1)
        A.jiggle(t, .5)
        PD.location, PD.rotation_euler = (-.66, -.93, fh(-.6, -.9) + .88), (-.35, 0, .62)
        PN.location, PN.rotation_euler = (-.60 + .03 * w, -.90, fh(-.6, -.9) + .90 + .015 * w), (.35, .55, 0)
        cam((lerp(-1.5, .5, ease(u)), lerp(-3.9, -3.4, u), lerp(1.4, 1.6, u)), (.05, 0, 1.28), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def egg(par=None, s=.10):
    return K.prim("uv_sphere", "egg", K.pbr("egm", (.95, .86, .60), .18, coat=1., sss=.4, emit=(1, .82, .42), es=.10), par, scale=(s * 1.5, s, s), segments=30, ring_count=18)


def s_eggs(S, T):
    """No; she lays hundreds of eggs every day. Pop, pop: pearly eggs leave the huge belly, the nurses pass them on like firemen their buckets, and the heap in the front grows and grows."""
    fh, GD, tick = throne(94)
    qn = A.Ant(3.0, "queen")
    a0 = A.Ant(.62)
    AN = [a0] + [A.clone(a0) for _ in range(4)]
    e0 = egg()
    e0.location = (0, 0, -40)
    N = 11
    EG, HP = [], []
    q = random.Random(5)
    for i in range(N + 150):
        o = e0.copy()
        bpy.context.scene.collection.objects.link(o)
        if i < N:
            EG.append(o)
        else:
            j = i - N
            r = .95 * math.sqrt(q.random()) * (1 - .0 * j)
            a = q.uniform(0, 6.3)
            h = .62 * (1 - (r / .95) ** 2)
            o.location = (-1.35 + r * math.cos(a), -.85 + r * math.sin(a) * .8, fh(-1.3, -.8) + .06 + h * q.uniform(.75, 1.))
            o.rotation_euler = (q.uniform(0, 6), q.uniform(-.6, .6), q.uniform(0, 6))
            HP.append((o, h, j))
    HP = [(o, o.location.z, j) for o, h, j in HP]
    W_ = [Vector(p) for p in ((1.75, 1.15, .55), (1.25, .55, .62), (.65, .15, .62), (.05, -.15, .62), (-.55, -.45, .62), (-1.2, -.80, .80))]

    def anim(t, lt, u):
        tick(t)
        pp = (lt * 1.9) % 1
        qn.put(3.9, 1.9, .10, .35)
        qn.set(t, 0, belly=.5 + .5 * math.cos(2 * PI * pp), lid=.2, blink=(lt + .7) % 3)
        for i, o in enumerate(EG):
            f = ((lt * 1.9 + i) / N) % 1 * (len(W_) - 1) * 1.0
            j = min(len(W_) - 2, int(f))
            g = ease(f - j)
            o.location = W_[j].lerp(W_[j + 1], g) + Vector((0, 0, .32 * math.sin(PI * g) * (j > 0)))
            o.rotation_euler = (f * 3, .3, f * 2)
            s = min(1, f * 6)
            o.scale = (.150 * s, .10 * s, .10 * s)
        for i, a in enumerate(AN):
            p = W_[i] if i else W_[0]
            x, y = W_[min(4, i + 0)].x + .12, W_[min(4, i)].y + .42
            a.put(x, y, fh(x, y), -PI / 2 - .5 + .5 * math.sin(lt * 1.9 * 2 * PI / 1 / 2 + i * 2))
            a.set(t, 0, pitch=.10 + .15 * math.sin(lt * 1.9 * PI + i), jaw=.35, blink=(lt + i * .5) % 2.5, brow=.2)
        n = int(len(HP) * lerp(.15, 1., u))
        for i, (o, h, j) in enumerate(HP):
            o.hide_render = i >= n
            o.location.z = lerp(fh(-1.3, -.8) + .07, h, lerp(.35, 1., u))
        cam((lerp(1.9, -1.4, ease(u)), lerp(-4.2, -3.5, u), lerp(1.6, 1.5, u)), (lerp(.8, -.45, ease(u)), 0, lerp(1.0, .85, u)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_school(S, T):
    """Then who taught them how to plant? In his head: a school. A blackboard with a leaf, an arrow and a white cap in chalk; the teacher points with a stalk; rows of tiny ones; Burghi sits among them, too big for the bench, and puts up all his arms."""
    fh, GD, tick = throne(95, 1.25)
    wd = R.mat("wod", (.42, .19, .035), .6, coat=.4, bump=.4, bscale=12)
    BB = K.empty("bbd", (.55, 1.7, 0))
    K.prim("cube", "bbd", R.mat("bbd", (.018, .065, .035), .85, bump=.2, bscale=20), BB, loc=(0, 0, 1.45), scale=(1.5, .04, .82), size=2)
    for x, z_, sx, sz in ((0, 2.31, 1.6, .06), (0, .59, 1.6, .06), (-1.55, 1.45, .06, .90), (1.55, 1.45, .06, .90)):
        K.prim("cube", "bbd", wd, BB, loc=(x, 0, z_), scale=(sx, .07, sz), size=2, bevel=.02)
    ck = R.mat("chk", (.92, .88, .72), .95, emit=(1, .95, .75), es=.25)
    cg = R.mat("chg", (.40, .75, .22), .95, emit=(.45, 1, .25), es=.20)
    y = -.055
    lf = [(-1.12 + .34 * math.sin(PI * f) * s * (1 - .25 * f), y, 1.05 + .85 * f) for s, F in ((1, np.linspace(0, 1, 14)), (-1, np.linspace(1, 0, 14))) for f in F]
    K.tube("chk", lf, .016, cg, BB)
    K.tube("chk", [(-1.12, y, .92), (-1.12, y, 1.86)], .013, cg, BB)
    for h in (1.2, 1.4, 1.6):
        for s in (-1, 1):
            K.tube("chk", [(-1.12, y, h), (-1.12 + s * .20, y, h + .12)], .010, cg, BB)
    K.tube("chk", [(-.55, y, 1.45), (.0, y, 1.45)], .016, ck, BB)
    K.tube("chk", [(-.14, y, 1.58), (.02, y, 1.45), (-.14, y, 1.32)], .016, ck, BB)
    cp = [(.75 + .46 * math.cos(a), y, 1.50 + .36 * math.sin(a)) for a in np.linspace(0, PI, 18)]
    K.tube("chk", cp + [(.29, y, 1.50)] + [(.29 + .92 * f, y, 1.50 - .04 * math.sin(PI * f)) for f in (.3, .6, 1)], .016, ck, BB)
    K.tube("chk", [(.64, y, 1.48), (.61, y, 1.02), (.89, y, 1.02), (.86, y, 1.48)], .016, ck, BB)
    te = A.Ant(.95)
    st = K.empty("stk", (0, 0, 0))
    K.tube("stk", [(0, 0, 0), (.5, 0, .28), (.95, 0, .75)], .018, R.mat("stg", (.50, .42, .10), .6), st, [1.4, 1, .5])
    MN = minims(8, .40)
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        te.put(-1.45, 1.05, fh(-1.4, 1), -.25)
        te.set(t, 0, pitch=-.12 + .06 * math.sin(lt * 5), jaw=.3, blink=lt - 1.3, brow=-.2)
        bpy.context.view_layer.update()
        st.location = te.H.matrix_world @ Vector((.34, 0, -.02))
        st.rotation_euler = (0, .10 * math.sin(lt * 5), .22 + .20 * math.sin(lt * 1.6))
        for i, a in enumerate(MN):
            x, y_ = -1.05 + .62 * (i % 4) + .2 * (i // 4), -.25 - .62 * (i // 4)
            if i % 4 == 3:
                x += .75
            a.put(x, y_, fh(x, y_) + .06 * max(0, math.sin(lt * 6 + i * 2)) * (i % 3 == 0), PI / 2 + .1 * math.sin(i))
            a.set(t + i, 0, pitch=-.30, feel=1 + (.8 if i % 3 == 0 else 0), blink=(lt + i * .4) % 2.4)
        k = ease(seg(u, .35, .5))
        bu(T, t, lt, b, .92, -.62, PI - .75 + 1.0 * k, z=fh(.9, -.6) - .06, look=(-.4, .3), wide=.6, brow=.8, tilt=.06 * math.sin(lt * 5), arms=(1.2 + 1.6 * k, 1.2 + 1.6 * k), blink=lt - 1.)
        A.jiggle(t, 1.5)
        cam((lerp(-1.6, .9, ease(u)), lerp(-4.3, -3.8, u), lerp(1.5, 1.9, u)), (.15, 0, 1.18), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_leave(S, T):
    """When a new queen leaves, she carries a small treasure with her. Young ones with long wings in a row towards the light; at the last white tower each bends down, takes one little ball between the jaws, and goes."""
    fh, GD, tick = A.garden([(-.9, .75, 0, 1.05), (-4.2, 3.4, 0, 1.7), (3.6, 4.0, 0, 1.7), (0, 5.8, 0, 2.2)], seed=96)
    K.light("AREA", (4.6, -1.0, 3.2), 520, (1, .80, .36), 1.4, (0, 0, .8)).visible_glossy = False
    AN = [A.Ant(1.15, wings=True) for _ in range(3)]
    BL = [L.blob(None, (0, 0, 0), .105, bpy.data.materials["fgs"], i, .5, .18, 3) for i in range(3)]

    def anim(t, lt, u):
        tick(t)
        for i, (a, o) in enumerate(zip(AN, BL)):
            f = u * 1.6 - .62 * i + .55                                                    # 0..1 come, at 1 take, 1.. go
            x = lerp(-3.6, -.35, seg(f, 0, .8)) + 3.8 * max(0, f - 1.05)
            y = -.55 - .12 * i
            tk = math.sin(PI * seg(f, .80, 1.05))
            a.put(x, y, fh(x, y), .0 + .45 * tk)
            a.set(t + i * .3, 1.0 if not .8 < f < 1.05 else 0, pitch=.10 - .32 * tk, jaw=.35 if f < .93 else .22, flap=.10 * math.sin(lt * 9 + i), blink=(lt + i * .7) % 2.6)
            bpy.context.view_layer.update()
            o.location = a.H.matrix_world @ Vector((.36, 0, -.03))
            o.hide_render = f < .92
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-3.9, -3.5, u), lerp(1.9, 2.3, u)), (lerp(-.4, .45, ease(u)), 0, .92), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_chest(S, T):
    """Is it gold, or jewels? The lid of a chest springs open in the dark, light like honey on his face: coins, a crown, green and red stones; he puts the crown on."""
    fh, GD, tick = throne(97, .8)
    b = A.burghi()
    wd = R.mat("wod", (.34, .13, .025), .55, coat=.5, bump=.5, bscale=12)
    go = K.pbr("gol", (.95, .58, .08), .25, .45, coat=.8)
    C_ = K.empty("chs", (.85, -.25, fh(.8, -.2)))
    C_.rotation_euler.z = -.35
    for x, y, sx, sy in ((0, -.40, .66, .04), (0, .40, .66, .04), (-.64, 0, .04, .40), (.64, 0, .04, .40)):
        K.prim("cube", "chs", wd, C_, loc=(x, y, .30), scale=(sx, sy, .30), size=2, bevel=.015)
    for x in (-.45, .45):
        K.prim("cube", "chs", go, C_, loc=(x, -.445, .30), scale=(.045, .012, .305), size=2, bevel=.006)
    LD = K.empty("lid", (0, .42, .60), C_)
    n, m = 24, 2
    v = [(sx * .68, -.42 + .44 * math.cos(a), .34 * math.sin(a)) for sx in (-1, 1) for a in np.linspace(0, PI, n)]
    K.mesh("lid", v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], wd, LD).modifiers.new("t", "SOLIDIFY").thickness = .05
    for x in (-.45, .45):
        K.tube("lid", [(x, -.42 + .455 * math.cos(a), .355 * math.sin(a)) for a in np.linspace(0, PI, 20)], .03, go, LD)
    q = random.Random(6)
    c0 = K.prim("cylinder", "coi", go, None, loc=(0, 0, -30), radius=.075, depth=.018, vertices=36)
    for i in range(130):
        o = c0.copy()
        bpy.context.scene.collection.objects.link(o)
        x, y = q.uniform(-.55, .55), q.uniform(-.32, .32)
        o.parent, o.location = C_, (x, y, .52 + .20 * (1 - (x / .6) ** 2) * (1 - (y / .4) ** 2) * q.uniform(.6, 1.))
        o.rotation_euler = (q.uniform(-.7, .7), q.uniform(-.7, .7), 0)
    for i in range(12):
        c = ((.03, .50, .12), (.05, .30, .25), (.88, .42, .02))[i % 3]
        K.prim("ico_sphere", "gem", K.pbr("gm%d" % (i % 3), c, .03, coat=1., emit=c, es=.25), C_, loc=(q.uniform(-.5, .5), q.uniform(-.3, .3), .74), radius=q.uniform(.05, .085), subdivisions=1)
    CR = K.empty("crw", (0, 0, 0))
    K.tube("crw", [(.21 * math.cos(a), .21 * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 40)], .024, go, CR)
    for i in range(6):
        a = 2 * PI * i / 6
        K.prim("cone", "crw", go, CR, loc=(.21 * math.cos(a), .21 * math.sin(a), .11), radius1=.075, radius2=.004, depth=.22, vertices=4)
        K.prim("uv_sphere", "crw", K.pbr("gm%d" % (i % 3), (.03, .5, .12), .03, coat=1.), CR, loc=(.21 * math.cos(a), .21 * math.sin(a), .24), radius=.028, segments=20, ring_count=12)
    gl = K.light("POINT", (.80, -.45, 1.0), 0, (1, .70, .20), .25)
    gl.visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .06, .20)) + .10 * math.sin(PI * seg(u, .20, .32))
        LD.rotation_euler.x = -1.85 * k
        gl.data.energy = 85 * min(1, k) * (1 + .1 * math.sin(lt * 9))
        c = ease(seg(u, .45, .68))
        bu(T, t, lt, b, -.55, -.35, .75 - .55 * c, z=fh(-.5, -.3) + .02, look=(lerp(.6, 0, c), lerp(-.4, .7, c)), wide=.6 + .4 * k, brow=.9, tilt=.05 * math.sin(lt * 4), arms=(1.5 + .8 * c, 1.8 + .6 * c), blink=lt - 1.2)
        A.jiggle(t, 1.)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world @ Vector((0, 0, .40))
        CR.location = Vector((.75, -.35, .95)).lerp(hd, c) + Vector((0, 0, .5 * math.sin(PI * c)))
        CR.rotation_euler = (.12 * c, -.15 * c, lt * 2 * (1 - c))
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.5, -3.1, u), lerp(1.4, 1.55, u)), (.10, 0, 1.08), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pocket(S, T):
    """A piece of her mother's farm, in a pocket inside her mouth! We are inside: the jaws open like two gates, day falls in; on the soft floor, in a fold like a cushion, the white ball; outside two eyes and a lamp look in."""
    K.world((.030, .020, .008), 1)
    fl = R.mat("mth", (.42, .13, .025), .30, coat=.8, sss=.4, bump=.4, bscale=4, col2=(.27, .07, .012), cscale=1.5)
    n, m = 90, 60
    v = []
    for j in range(m):
        y = lerp(-6, 2.4, j / (m - 1))
        for i in range(n):
            a = 2 * PI * i / n
            r = 2.0 * (1 + .06 * math.cos(y * 5.0)) * (1 - .30 * seg(y, .8, 2.4)) * (1 + .06 * K.fbm(2 * math.cos(a), 2 * math.sin(a), y * .6, 4))
            z = r * math.sin(a) * .85
            if z < -.9:                                                               # the pocket: a fold in the floor
                z = lerp(z, -.9 - .55 * math.exp(-((r * math.cos(a)) / .8) ** 2 - ((y + .2) / .8) ** 2), .85)
            v.append((r * math.cos(a) * 1.15, y, z))
    K.mesh("mth", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)], fl)
    GD = A.Garden([(0, -.2, -1.20, .48)], 5, 26, 6, .25)
    jm = R.mat("jaw", (.13, .035, .008), .25, coat=.9)
    J = []
    for s in (-1, 1):
        e = K.empty("jaw", (s * 2.0, 2.9, -.1))
        K.tube("jaw", [(0, 0, 0), (-s * .7, .30, .05), (-s * 1.5, .22, .0), (-s * 2.1, -.10, -.06)], .50, jm, e, [1.5, 1.3, 1.0, .35])
        for i in range(5):
            K.prim("cone", "jaw", R.mat("tth", (.72, .52, .24), .25, coat=.8), e, loc=(-s * (.7 + .30 * i), -.10, .02), rot=(PI / 2, 0, 0), radius1=.13, radius2=.01, depth=.42, vertices=16)
        J.append((e, s))
    K.prim("plane", "day", K.pbr("day", (1, .80, .34), 1., emit=(1, .72, .24), es=.9), None, loc=(0, 14, 2), rot=(PI / 2, 0, 0), size=30)
    K.light("AREA", (0, 5.0, 1.8), 700, (1, .82, .42), 1.6, (0, -.2, -.8)).visible_glossy = False
    K.light("AREA", (-.6, -4.0, 1.0), 60, (1, .60, .24), 1.0, (0, .2, -.9)).visible_glossy = False
    b, z = A.burghi(), A.ziad((-.85, 4.15, -1.55), PI * 0 + .15, False)
    K.light("AREA", (0, 1.8, 1.2), 160, (1, .74, .36), .8, (0, 4.2, 0)).visible_glossy = False

    def anim(t, lt, u):
        GD.set(t)
        k = ease(seg(u, .05, .35))
        for e, s in J:
            e.rotation_euler.z = -s * 1.05 * k
        zi(T, t, z, (.30, -.44, 1.18, -1.5, .3), (-.40, -.40, 1.10, -1.4, .3), 1., brows=.8, lean=.18, yaw=.1 * math.sin(lt), blink=lt - 2.)
        bu(T, t, lt, b, .75, 4.0, -.2, z=-1.5, look=(-.3, -.3), wide=1., brow=.7, nod=.10, arms=(1.8, 1.8), blink=lt - 1.5)
        A.jiggle(t, .8)
        cam((lerp(-.7, .6, ease(u)), lerp(-3.9, -3.0, ease(u)), lerp(.2, -.1, u)), (0, 0, lerp(-.45, -.62, u)), 25, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_bag(S, T):
    """A pocket in her mouth?! and I carry my sandwich in a bag! He holds up his lunch box, tries to get the sandwich into his own beak like she does, and it sticks out left and right."""
    fh, GD, tick = throne(99, 1.2)
    b = A.burghi()
    H = bpy.data.objects["b_head"]
    SW = A.Sandwich(None, 1.0)
    BX = K.empty("lbx", (0, 0, 0))
    gr = R.mat("lbx", (.05, .36, .12), .35, coat=.7)
    K.prim("cube", "lbx", gr, BX, scale=(.23, .13, .15), size=2, bevel=.03)
    K.tube("lbx", [(-.08, 0, .15), (-.06, 0, .22), (.06, 0, .22), (.08, 0, .15)], .016, R.mat("lby", (.90, .55, .04), .4, coat=.6), BX)
    K.prim("cube", "lbx", R.mat("lby", (.90, .55, .04), .4, coat=.6), BX, loc=(0, -.135, .02), scale=(.05, .012, .035), size=2, bevel=.008)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .45, .60))
        sh = k * math.sin(lt * 15) * (1 - seg(u, .88, .95))
        bu(T, t, lt, b, .0, -.35, .10 + .10 * math.sin(lt * 2), z=fh(0, -.3) + .02, look=(-.4 * (1 - k), .1 - .5 * k), wide=.5 + .5 * k, brow=lerp(.6, -.5, k), tilt=.10 * sh, nod=.05, arms=(2.2, 1.7 + .5 * k), blink=lt - 1.)
        A.jiggle(t, 1. + k)
        BX.location, BX.rotation_euler = (-.62, -.72, fh(-.6, -.7) + 1.02 + .04 * math.sin(lt * 4)), (.1 * math.sin(lt * 4), .1 * math.sin(lt * 3), .3)
        bpy.context.view_layer.update()
        be = H.matrix_world @ Vector((0, -.47, .02))
        SW.E.location = Vector((.60, -.75, fh(.6, -.7) + 1.05)).lerp(be, k) + Vector((0, 0, .15 * math.sin(PI * k)))
        SW.E.rotation_euler = (lerp(.5, 0, k), .10 * sh, lerp(.6, .1, k))
        cam((lerp(.9, -.6, ease(u)), lerp(-3.1, -2.7, u), lerp(1.3, 1.4, u)), (0, 0, 1.18), 31, roll=lerp(.05, -.06, u))
        return {}
    return anim


def flock(n, s=.5, seed=1):
    """n flying queens from two frozen beats. Returns set(t, P, A)."""
    ME = []
    for k in range(2):
        a = A.Ant(1., wings=True)
        a.set(.2, 0, flap=(.75, -.35)[k], spread=.5)
        ME.append(A.solid(a.E))
    q = random.Random(seed)
    O, ph, sc = [], [q.random() for _ in range(n)], [s * q.uniform(.8, 1.2) for _ in range(n)]
    for i in range(n):
        o = bpy.data.objects.new("flk", ME[i % 2])
        bpy.context.scene.collection.objects.link(o)
        O.append(o)

    def set_(t, P, An, up=.25):
        for i, (o, p, a) in enumerate(zip(O, P, An)):
            o.data = ME[int(t * 15 + ph[i] * 2) % 2]
            o.location, o.rotation_euler, o.scale = p, (.15 * math.sin(t * 3 + i), -up, a), (sc[i],) * 3
    return set_


def s_dawn(S, T):
    """Dawn. The ground opens between the blades; first one, then ten, then hundreds of wings climb out of the crater into the gold, a spiral like smoke; Ziad and Burghi, tiny, turn their heads up."""
    M = A.Meadow("morn", 1.15, clear=4.6, seed=100, back=(5, 34), n=90)
    A.gate(3.2, .8, 1.2)
    K.light("AREA", (-4, -5, 4), 560, (1, .82, .48), 2.2, (0, 1, 1.4)).visible_glossy = False
    n = 130
    F = flock(n, .42, 4)
    q = np.random.default_rng(6)
    t0, r0, a0, v0 = np.sort(q.uniform(0, .80, n)), q.uniform(.5, 1.5, n), q.uniform(0, 6.3, n), q.uniform(.8, 1.3, n)
    b, z = A.burghi(), A.ziad((-1.75, -.55, M.h(-1.7, -.5)), 2.4, False)

    def anim(t, lt, u):
        M.set(t)
        D_ = lt / max(u, 1e-3)
        P, An = [], []
        for i in range(n):
            f = max(0, lt - t0[i] * D_ * .8) * v0[i]
            r = .25 + r0[i] * 1.1 * f
            a = a0[i] + 1.15 * f
            P.append((r * math.cos(a), 1.9 + r * math.sin(a) * .9 - .25 * f, .75 + 1.35 * f - (.0 if f > 0 else 6)))
            An.append(a + PI / 2)
        F(t, P, An, .45)
        zi(T, t, z, (.44, -.30, 1.50, -1.6, .3), (-.30, -.28, 1.04, -1.1, .3), ease(seg(u, .3, .5)), brows=1., yaw=.2, pitch=-.28 * ease(seg(u, .2, .5)), blink=lt - 1.9)
        bu(T, t, lt, b, 1.85, -.55, PI - .6, z=M.h(1.8, -.5) + .02, look=(-.2, .8), wide=1., brow=.8, nod=-.22 * ease(seg(u, .2, .5)), arms=(1.6, 1.6), blink=9)
        A.jiggle(t, 1.)
        e = ease(u)
        cam((lerp(-1.2, .9, e), lerp(-4.8, -5.6, e), lerp(1.0, 1.5, e)), (0, 1, lerp(1.1, 2.7, e)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_alone(S, T):
    """Then she flies, digs a house, and plants alone. The ground cut open: she comes down like a leaf, the wings fall off, a passage grows down before her; at its end one small round room, one lamp; she lays the white ball down and breathes on it."""
    K.world((.030, .022, .010), 1)
    RM = [(0, .15, .34), (-.35, -1.9, .95)]
    CU = A.Cut(RM, [(0, 1)], (-5, 5), (-4.2, .5), 260, 8, 2, True, 0., False, 1.1, 20)
    K.light("AREA", (-3, -6, 4), 420, (1, .80, .46), 2.2, (0, 0, -.8)).visible_glossy = False
    K.prim("plane", "sky", K.pbr("skp", (.60, .66, .26), 1., emit=(.78, .74, .26), es=.55), None, loc=(0, 9, 4), rot=(PI / 2, 0, 0), size=40)
    a = A.Ant(.85, wings=True)
    WG = [e for e, *_ in a.wg]
    GD = A.Garden([(-.75, .28, -2.42, .17)], 4, 14, 0, .3)
    G_ = [o for o in bpy.data.objects if o.name.startswith(("fgt", "fgk", "blb")) and o.location.z > -10]
    ball = L.blob(None, (0, 0, 0), .09, GD.m, 3, .5, .2, 3)
    WP = [Vector((2.6, -.1, 2.6)), Vector((.6, .0, .72)), Vector((0, .05, .45)), Vector((-.10, .22, -.8)), Vector((.0, .30, -2.05))]

    def anim(t, lt, u):
        CU.set(t, lambda i: ease(seg(u, .45, .7)) if i == 1 else .4)
        GD.set(t)
        K_ = (0, .28, .40, .58, .74)
        j = max(i for i in range(5) if u >= K_[i])
        f = ease((u - K_[j]) / (K_[j + 1] - K_[j])) if j < 4 else 0
        p = WP[j].lerp(WP[min(4, j + 1)], f)
        hd = (PI, PI, -PI / 2 - .4, -PI / 2 - .6, PI + .15)[j]
        a.put(p.x, p.y, p.z - .30, hd)
        a.E.rotation_euler.y = .0 if j in (0, 1, 4) else .85
        a.set(t, 1.4 if 0 < j < 4 else 0, flap=.8 * math.sin(lt * 40) * (u < .28), pitch=(-.15 + .10 * math.sin(lt * 4)) if j == 4 else .1, jaw=.25, blink=lt - 1.7)
        for i, e in enumerate(WG):
            k = seg(u, .29 + .015 * i, .40 + .015 * i)
            e.scale = (1 - .999 * (k >= 1),) * 3
            e.location.z = .15 + .5 * k - 1.0 * k * k
            e.rotation_euler.x += 2.5 * k
        bpy.context.view_layer.update()
        ho = a.H.matrix_world @ Vector((.36, 0, -.04))
        d = ease(seg(u, .78, .84))
        ball.location = ho.lerp(Vector((-.75, .26, -2.36)), d)
        ball.scale = (1 + .5 * d + .05 * math.sin(lt * 3),) * 3
        g = seg(u, .84, 1)
        for o in G_:
            o.hide_render = g <= 0
        e = ease(seg(u, .2, .8))
        cam((lerp(1.5, -.9, ease(u)), lerp(-5.0, -3.9, e), lerp(1.7, -1.5, e)), (lerp(.6, -.25, e), 0, lerp(1.1, -1.85, e)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bird(S, T):
    """And does every queen succeed? A shadow with wide wings sweeps over the meadow; the little ones scatter; Burghi pulls his head in; one feather sails down."""
    M = A.Meadow("morn", 1.1, clear=5., seed=102, back=(3.0, 34), n=80)
    K.light("AREA", (-4, -5, 4), 480, (1, .82, .48), 2.2, (0, 0, 1)).visible_glossy = False
    F = flock(26, .5, 7)
    q = np.random.default_rng(3)
    p0, a0 = np.column_stack([q.uniform(-3, 3, 26), q.uniform(-.4, 4, 26), q.uniform(1.2, 3.2, 26)]), q.uniform(0, 6.3, 26)
    b = A.burghi()
    dk = R.mat("brd", (.09, .055, .02), .8, bump=.5, bscale=20)
    BD = K.empty("brd", (0, 0, 0))
    K.prim("uv_sphere", "brd", dk, BD, scale=(1.25, .42, .40), segments=40, ring_count=24)
    K.prim("uv_sphere", "brd", dk, BD, loc=(1.25, 0, .16), radius=.34, segments=36, ring_count=22)
    K.prim("cone", "brd", R.mat("bek", (.88, .46, .03), .4, coat=.5), BD, loc=(1.70, 0, .10), rot=(0, PI / 2, 0), radius1=.12, radius2=.01, depth=.42, vertices=24)
    for s in (-1, 1):
        K.prim("uv_sphere", "brd", R.mat("bey", (.92, .60, .05), .2, coat=1.), BD, loc=(1.42, s * .22, .26), radius=.075, segments=24, ring_count=16)
        K.prim("uv_sphere", "brd", Q.BLACK(), BD, loc=(1.47, s * .265, .27), radius=.042, segments=20, ring_count=12)
    WI = []
    for s in (-1, 1):
        e = K.empty("bwi", (.1, s * .3, .12), BD)
        for i in range(11):
            f = i / 10
            K.prim("uv_sphere", "bwi", R.mat("bw%d" % (i % 2), ((.12, .07, .025), (.42, .24, .07))[i % 2], .8), e, loc=(-.30 - .25 * f, s * (.25 + 2.3 * f), 0), rot=(0, 0, s * (.10 + .55 * f)), scale=(.62 - .1 * f, .17, .025), segments=24, ring_count=12)
        K.tube("bwi", [(.0, 0, 0), (.12, s * 1.2, .06), (-.15, s * 2.5, 0)], .10, dk, e, [1.4, 1.1, .4])
        WI.append((e, s))
    fe = K.empty("fth", (0, 0, 0))
    K.prim("uv_sphere", "fth", R.mat("bw1", (.42, .24, .07), .8), fe, scale=(.34, .07, .012), segments=30, ring_count=14)

    def anim(t, lt, u):
        M.set(t)
        k = seg(u, .12, .75)
        x = lerp(-8, 9, k)
        BD.location, BD.rotation_euler = (x, 2.4, 3.0 - 1.35 * math.sin(PI * k)), (.15 * math.sin(lt * 3), -.35 * math.cos(PI * k) * -1 * .6, .0)
        for e, s in WI:
            e.rotation_euler.x = s * (.25 + .45 * math.sin(lt * 7))
        P = []
        for i in range(26):
            d = ease(seg(u, .2 + .02 * (p0[i, 0] + 3), .45 + .02 * (p0[i, 0] + 3)))
            P.append((p0[i, 0] * (1 + .9 * d) + .3 * math.sin(lt * 2 + i), p0[i, 1], p0[i, 2] * (1 - .55 * d) + 1.8 * d * (i % 3 == 0) + .15 * math.sin(lt * 5 + i)))
        F(t, P, list(a0 + lt * .6))
        h = ease(seg(u, .25, .38)) * (1 - ease(seg(u, .75, .88)))
        bu(T, t, lt, b, .05, -.55, .10, z=M.h(0, -.5) + .02 - .10 * h, look=(lerp(-.8, .8, k), .6), wide=1., brow=-.9, nod=.12 * h, arms=(1.3 + 1.4 * h, 1.3 + 1.4 * h), blink=lt - .8)
        A.jiggle(t, 1 + 2 * h)
        g = seg(u, .55, 1)
        fe.location, fe.rotation_euler = (.75 + .30 * math.sin(lt * 3), -.55, lerp(2.7, .5, g)), (.5 * math.cos(lt * 3), .5 * math.sin(lt * 3), .4)
        cam((lerp(-1.0, .8, ease(u)), lerp(-4.2, -3.8, u), lerp(.9, 1.2, u)), (.1, 0, lerp(1.55, 1.35, u)), 25, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_hundred(S, T):
    """No; of every hundred, two or three. Evening from above: a hundred little houses under the ground, each with a honey light; one after another goes out, till only three are left; round these the grass begins to glow."""
    H = lambda x, y: .55 * K.fbm(x * .16, y * .16, 3, 4) * 2 + .05 * K.fbm(x, y, 2, 3)
    L.sky("night", 60, 1.6, None)
    n, m = 150, 130
    v = [(lerp(-15, 15, i / (n - 1)), lerp(-8, 24, j / (m - 1))) for j in range(m) for i in range(n)]
    K.mesh("hil", [(x, y, H(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], R.mat("hil", (.05, .15, .05), .95, bump=.8, bscale=4, col2=(.10, .12, .035), cscale=1.2))
    q = random.Random(9)
    L.Grass([(q.uniform(-14, 14), q.uniform(-6, 20)) for _ in range(2600)], H, "night", (.10, .34))
    X = []
    for j in range(10):
        for i in range(10):
            X.append((-9.0 + 2.0 * i + q.uniform(-.55, .55) + .9 * (j % 2), -2.2 + 1.75 * j + q.uniform(-.45, .45)))
    K3 = (34, 57, 72)
    ds = [q.uniform(0, 1) for _ in X]
    ea = A.earth(0)
    c0 = L.blob(None, (0, 0, -30), .42, ea, 4, .4, .2, 3)
    G_ = []
    for i, (x, y) in enumerate(X):
        o = c0.copy()
        bpy.context.scene.collection.objects.link(o)
        o.location, o.scale = (x, y, H(x, y) - .06), (1, 1, .62)
        m_ = K.pbr("hl%03d" % i, (.10, .06, .02), .9, emit=(1, .46, .04), es=3.)
        d = K.prim("uv_sphere", "hli", m_, None, loc=(x, y - .22, H(x, y) + .16), scale=(.17, .16, .15), segments=20, ring_count=12)
        G_.append((d, m_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]))
    LT = []
    for i in range(0, 100, 9):
        l = K.light("POINT", (X[i][0], X[i][1] - .4, H(*X[i]) + .7), 30, (1, .60, .16), .3)
        l.visible_glossy = False
        LT.append((l, i))
    L3 = []
    for i in K3:
        l = K.light("POINT", (X[i][0], X[i][1] - .8, H(*X[i]) + 1.3), 0, (1, .64, .18), .4)
        l.visible_glossy = False
        L3.append(l)

    def anim(t, lt, u):
        on = lambda i: 1 - seg(u, .16 + .52 * ds[i], .19 + .52 * ds[i]) if i not in K3 else 1 + 1.2 * ease(seg(u, .72, .9))
        for i, (d, e) in enumerate(G_):
            e.default_value = 3.4 * on(i) * (1 + .15 * math.sin(t * 6 + i)) + .01
        for l, i in LT:
            l.data.energy = 30 * min(1, on(i))
        for i, l in enumerate(L3):
            l.data.energy = 240 * ease(seg(u, .70, .9)) * (1 + .06 * math.sin(t * 5 + i))
        e = ease(u)
        cam((lerp(-3.6, 1.6, e), lerp(-10.5, -8.6, e), lerp(5.2, 6.8, e)), (lerp(-.6, .3, e), 5.2, .2), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_line(S, T):
    """And in spite of that the farm has reached us! Out of the dark of the ages comes a line of queens in a long curve; the white ball goes from mouth to mouth, nearer and nearer, and the last lays it into Burghi's claws."""
    K.world((.020, .024, .014), 1)
    K.light("AREA", (-3, -5, 5), 460, (1, .82, .48), 2, (0, .5, .8)).visible_glossy = False
    K.light("AREA", (5, 5, 5), 420, (.40, 1, .50), 2, (0, 3, .5)).visible_glossy = False
    fl = lambda x, y: .10 * K.fbm(x * .5, y * .5, 3, 4)
    n, m = 90, 120
    v = [(lerp(-14, 14, i / (n - 1)), lerp(-6, 34, j / (m - 1))) for j in range(m) for i in range(n)]
    K.mesh("flr", [(x, y, fl(x, y)) for x, y in v], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], A.earth(0))
    N = 15
    X = [(1.05 + 2.6 * math.sin(i * .36) + .0, .05 + 1.25 * i) for i in range(N)]
    a0 = A.Ant(1.0)
    AN = [a0] + [A.clone(a0) for _ in range(N - 1)]
    b = A.burghi()
    GD = A.Garden([(0, 0, -60, .2)], 5, 4, 0, .5)
    BL = K.empty("bal", (0, 0, 0))
    L.blob(BL, (0, 0, 0), .15, GD.m, 5, .5, .2, 4)
    for i in range(8):
        a = i * 2.4
        L.blob(BL, (.10 * math.cos(a), .10 * math.sin(a), .10 * math.cos(i * 1.3)), .075, GD.m, i, .5, .2, 3)
    l = K.light("POINT", (0, 0, 0), 40, (1, .84, .46), .15)
    l.visible_glossy = False
    ST = W.Dots(500, (1, .90, .60), 2.2, "sta")
    q = np.random.default_rng(2)
    ST.set(np.column_stack([q.uniform(-26, 26, 500), np.full(500, 36.), q.uniform(1, 24, 500)]), .035)

    def anim(t, lt, u):
        g = (1 - ease(seg(u, .0, .72)) ** .8) * (N - 1)                                     # where the ball is, N-1 .. 0
        j = min(N - 2, int(g))
        f = g - j
        H_P = []
        for i, a in enumerate(AN):
            x, y = X[i]
            nx, ny = X[i - 1] if i else (-.6, -.9)
            hd = math.atan2(ny - y, nx - x)
            nr = math.exp(-((g - i) / .6) ** 2)
            a.put(x, y, fl(x, y), hd + .5 * (1 - nr) * (i % 2 - .5))
            a.set(t, 0, pitch=-.12 * nr, jaw=.30 * nr + .1, blink=(lt + i * .37) % 2.5, brow=.3)
            H_P.append(Vector((x + .62 * math.cos(hd), y + .62 * math.sin(hd), fl(x, y) + .68)))
        k = ease(seg(u, .72, .82))
        p = H_P[j].lerp(H_P[j + 1], f) + Vector((0, 0, .45 * math.sin(PI * f)))
        hb = Vector((-.42, -.86, fl(-.4, -.8) + .98))
        p = p.lerp(hb, k) + Vector((0, 0, .3 * math.sin(PI * k)))
        BL.location, l.location, l.data.energy = p, p + Vector((0, -.25, .15)), 34
        BL.rotation_euler = (g * 2, 0, g)
        bu(T, t, lt, b, -.75, -.45, .60, z=fl(-.7, -.4) + .02, look=(.6 - .3 * k, .3 - .6 * k), wide=.8, brow=.8, arms=(1.2 + .55 * k, 1.5 + .35 * k), blink=lt - 1.)
        A.jiggle(t, .8)
        cam((lerp(-1.4, .3, ease(u)), lerp(-3.9, -3.3, u), lerp(1.9, 1.5, u)), (lerp(.35, .0, u), 0, lerp(1.1, 1.05, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim
