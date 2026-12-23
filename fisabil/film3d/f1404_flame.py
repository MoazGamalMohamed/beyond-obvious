"""FILM 14, scene 4: how to catch something nobody can see.

Lines: 0 B how do we catch a thing that has no colour and no smell? | 1 Z we catch it with a candle | (the lantern goes down step by step; the flame bends, shrinks and is gone) 2 B Ziad! Who put it out? |
3 Z carbon dioxide | 4 B but we breathe it every day! | 5 Z a little of it does no harm; much of it puts out the candle, and makes a person sleep | 6 B and why did it go down to the villages? |
7 Z because it is heavier than our air; it runs downhill as if it were water | 8 B a river that nobody sees! | 9 Z and most of those who survived were up on the hills
"""
import math
import random

try:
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
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Smithsonian Magazine"), (3, 3, "Smithsonian Magazine"), (5, 5, "Smithsonian Magazine"), (7, 7, "Smithsonian Magazine"), (9, 9, "Smithsonian Magazine")]
GAS = (.62, .92, .44)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_net)), dict(t0=w(1) - .3, f=live(s_light)), dict(t0=T.we(1) + .25, f=live(s_steps)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_pool)), dict(t0=w(4) - .3, f=live(s_soap)),
            dict(t0=w(5) - .3, f=live(s_three)), dict(t0=w(6) - .3, f=live(s_rim)), dict(t0=w(7) - .3, f=live(s_flow)), dict(t0=w(8) - .3, f=live(s_river)), dict(t0=w(9) - .3, f=live(s_hills))]


def lantern(power=26, s=1.):
    """A lantern on a ring: brass, four posts, a candle inside. Origin = the ring. Returns (E, candle)."""
    E = K.empty("ltn", (0, 0, 0))
    E.scale = (s,) * 3
    br = L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20)
    K.prim("torus", "lt", br, E, rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.008)
    V.lathe("lt", [(0, -.04), (.03, -.05), (.05, -.09), (.13, -.15), (.14, -.165), (0, -.165)], br, E, n=40)
    V.lathe("lt", [(0, -.46), (.13, -.46), (.145, -.475), (.145, -.50), (0, -.51)], br, E, n=40)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        K.prim("cylinder", "lt", br, E, loc=(.118 * math.cos(a), .118 * math.sin(a), -.31), radius=.007, depth=.30, vertices=10)
    cn = V.candle((0, 0, -.475), .09, E, power)
    cn[2].visible_glossy = False
    return E, cn


def hollow(x, y):
    """Ground with a round pit before us: rim at 0, bottom at -1.75."""
    d = math.hypot((x - .55) / 1.9, (y - 1.6) / 1.9)
    return -1.75 * (1 - ease(seg(d, .35, 1.05))) + .10 * K.fbm(x * .7, y * .7, 5., 4) + .14 * max(0, y - 4.4) ** 1.2 + .035 * max(0, abs(x) - 5) ** 1.5


def pit(look="day", steps=6, **a):
    """The hollow with a stair of flat stones down its left side. Returns (country, places of the steps)."""
    W_ = L.Country(look, None, h=hollow, clear=((-3.2, 3.6), (-9, 4.2)), grass=1000, **a)
    P = []
    for i in range(steps):
        k = i / (steps - 1)
        x, y, z = lerp(-1.05, .35, k), lerp(.60, 1.45, k), lerp(-.10, -1.62, k)
        o = R.rock(None, .30, 20 + i, (.17, .19, .13), sub=4)
        o.location, o.scale, o.rotation_euler = (x, y, z - .06), (1.15, .95, .38), (0, 0, i * .7)
        P.append((x, y, z))
    return W_, P


def surface(z=-.62, r=1.62, a=.20):
    """The top of the unseen lake of gas: a thin pale skin. Returns (object, move(t, push))."""
    m = K.pbr("gsf", GAS, .5, alpha=a, emit=GAS, es=.12)
    n, k = 80, 30
    A = [(.55 + r * (j / (k - 1)) * math.cos(2 * PI * i / n), 1.6 + r * (j / (k - 1)) * math.sin(2 * PI * i / n)) for j in range(k) for i in range(n)]
    o = K.mesh("gsf", [(x, y, z) for x, y in A], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], m)
    o.visible_shadow = False
    X = np.array(A)

    def mv(t, push=0., at=(.3, 1.4)):
        d = np.hypot(X[:, 0] - at[0], X[:, 1] - at[1])
        Z = z + .022 * np.sin(X[:, 0] * 3 + t * 1.3) * np.sin(X[:, 1] * 2.6 - t) + push * .05 * np.sin(d * 11 - t * 7) * np.exp(-d * 1.6)
        o.data.vertices.foreach_set("co", np.stack([X[:, 0], X[:, 1], Z], 1).ravel().astype(np.float32))
        o.data.update()
    return o, mv


def s_net(S, T):
    """How to catch what has no colour and no smell? Burghi hunts nothing with a butterfly net, jumps, claps it down on the grass, looks under it: empty."""
    W_ = L.Country("day", c=(0, 12), r=(10, 8), seed=6., grass=1100, clear=((-3, 3), (-9, 2.4)))
    b = L.burghi()
    N_ = K.empty("net", (0, 0, 0))
    K.prim("cylinder", "nt", L.WOOD(), N_, loc=(0, 0, .52), radius=.014, depth=1.05, vertices=16)
    K.prim("torus", "nt", L.STEEL(), N_, loc=(0, -.02, 1.25), rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.010, major_segments=50)
    nm = L.mat("ntm", (.95, .92, .75), .8, alpha=.45)
    V.lathe("ntb", [(.20, 0), (.19, .10), (.155, .28), (.09, .42), (0, .47)], nm, K.empty("nb", (0, -.02, 1.25), N_), n=40).rotation_euler.x = -PI / 2
    h0 = W_.h(0, 0)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        a = lt * 5.2
        hit = seg(u, .50, .56)
        x = lerp(-.55, .15, ease(seg(u, 0, .5)))
        hop = .16 * abs(math.sin(a * .8)) * (1 - hit)
        bu(T, t, lt, b, x, 0, lerp(.35 * math.sin(a * .5), .25, hit), z=h0 + hop, look=(lerp(.7 * math.sin(a), .5, hit), lerp(.4, -.6, hit)), wide=.8, brow=lerp(.6, -.5, hit), arms=(1.2, lerp(2.0 + .5 * math.sin(a), 1.0, hit)), nod=.18 * hit, blink=lt - 2.1)
        L.visor(0)
        sw = lerp(.5 * math.sin(a), 1.02, hit)
        up = .30 * math.sin(PI * seg(u, .72, .92))
        N_.location = (x + .30, -.38, h0 + hop + lerp(.62, .30, hit) + up * .5)
        N_.rotation_euler = (lerp(.15, .5, hit), sw + (.12 * math.sin(lt * 20) if .56 < u < .62 else 0) - up * .6, .2)
        cam((lerp(1.0, -.4, u), lerp(-3.7, -3.2, u), h0 + lerp(1.0, 1.3, u)), (lerp(-.1, .45, ease(u)), 0, h0 + lerp(1.12, .95, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_light(S, T):
    """We catch it with a candle. Dusk under the trees: Ziad's face over the lantern, the small flame grows and paints him gold."""
    W_, P = pit("dusk", k=.55)
    z = L.ziad((-.95, -.45, hollow(-.95, -.45)), .25)
    E, cn = lantern(20, 1.15)
    h0 = hollow(-.95, -.45)

    def anim(t, lt, u):
        W_.grass.set(t)
        V.flick(cn, t, max(.02, seg(u, .06, .30)))
        E.location, E.rotation_euler = (-.62, -.98, h0 + 1.42 + .01 * math.sin(lt * 2)), (.05 * math.sin(lt * 1.9), .07 * math.sin(lt * 1.6), 0)
        zi(T, t, z, (.16, -.54, 1.36, -1.3, .5), (-.24, -.40, 1.06, -.8, .4), 1, brows=.3, yaw=.12, pitch=.12, blink=lt - 1.1)
        cam((lerp(-.1, -.95, u), lerp(-2.6, -2.35, u), h0 + lerp(1.15, 1.35, u)), (-.80, -.5, h0 + 1.32), 32, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_steps(S, T):
    """The lantern goes down into the green hollow, step by step, on a line. First step: bright. Second: it flickers. Third: it bends flat. Fourth: it is gone, and the smoke lies down like a cat."""
    W_, P = pit("dusk", k=1.7)
    E, cn = lantern(34, 1.0)
    ln = K.tube("lin", [(0, 0, 0)] * 2, .008, L.ROPE())
    n = 60
    SM = L.Mist(n, (.85, .82, .60), .10, .10, 8)
    q = np.random.default_rng(3)
    a, r = q.uniform(0, 6.3, n), q.uniform(.1, 1., n)
    b = L.burghi()

    def anim(t, lt, u):
        W_.grass.set(t)
        s = 3.6 * seg(u, .02, .74)
        i = min(4, int(s))
        f = ease(seg(s - i, .15, .85))
        p, e = Vector(P[i]), Vector(P[i + 1])
        c = p.lerp(e, f) + Vector((.05, -.16, .62 + .10 * math.sin(PI * f)))
        sw = .10 * math.sin(lt * 5) * (1 - seg(u, .74, .9))
        E.location, E.rotation_euler = c, (0, sw, 0)
        low = seg(c.z - .40, -.35, -.98)
        k = max(1e-3, (1 - low) * (1 - .25 * low * abs(math.sin(lt * 17))))
        V.flick(cn, t, k, .9 * low)
        ln.data.splines[0].bezier_points[0].co, ln.data.splines[0].bezier_points[1].co = c + Vector((0, 0, .04)), (-.55, -.35, 1.55)
        o = seg(u, .70, .98)
        z0 = c.z - .28
        SM.set([(c.x + 1.1 * o * r[j] * math.cos(a[j]), c.y + .9 * o * r[j] * math.sin(a[j]), z0 + .07 * math.sin(PI * min(1, o * 2)) * r[j]) for j in range(n)], [.13 * seg(o, 0, .3) * (1 - .4 * o)] * n, .22)
        bu(T, t, lt, b, -1.0, -.45, 2.5, z=hollow(-1.0, -.45), look=(.3, -.6), wide=.8, arms=(1.6, 1.2))
        L.visor(0)
        cam((lerp(1.9, 1.35, u), lerp(-2.6, -1.25, ease(u)), lerp(1.75, .85, ease(u))), (lerp(-.50, .05, ease(u)), 1., lerp(.28, -.72, ease(u))), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_who(S, T):
    """Ziad! Who put it out? The dead lantern before his visor; he turns round fast, nobody behind him; he looks at the wick again, then at us."""
    W_, P = pit("dusk", k=1.7)
    b = L.burghi()
    E, cn = lantern(0, 1.15)
    h0 = hollow(-1, -.5)
    V.flick(cn, 0, 1e-3)

    def anim(t, lt, u):
        W_.grass.set(t)
        y = 2.2 * math.sin(PI * seg(u, .38, .68)) ** 2
        bu(T, t, lt, b, -1.0, -.5, .1 + y, z=h0, look=(lerp(.5, 0, seg(u, .7, .8)), -.1), wide=1., brow=.8, arms=(1.2, 1.9), tilt=.05 * math.sin(lt * 5), shake=.2, blink=lt - .8)
        L.visor(0)
        E.location, E.rotation_euler = (-.60, -1.0, h0 + 1.45), (0, .12 * math.sin(lt * 4), 0)
        cam((lerp(-1.9, -.5, u), lerp(-3.0, -2.7, u), h0 + lerp(1.0, 1.35, u)), (-.88, -.5, h0 + 1.15), 31, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_pool(S, T):
    """Carbon dioxide. Now we see what the lantern found: the whole hollow is full to a line, like a basin; the pale skin of the unseen lake ripples under Ziad's hand."""
    W_, P = pit("dusk", k=2.)
    o, mv = surface(-.45, 1.70, .22)
    M = L.Mist(60, GAS, .06, .08, 9)
    q = np.random.default_rng(5)
    a, r, p = q.uniform(0, 6.3, 60), np.sqrt(q.uniform(0, 1, 60)), q.uniform(0, 1, 60)
    z = L.ziad((-1.30, .20, hollow(-1.3, .2)), .95)

    def anim(t, lt, u):
        W_.grass.set(t)
        mv(t, seg(u, .25, .45), (-.45, .35))
        g = seg(u, 0, .35)
        M.set([(.55 + 1.35 * r[i] * math.cos(a[i] + .15 * lt), 1.6 + 1.3 * r[i] * math.sin(a[i] + .15 * lt), -1.35 + .75 * p[i]) for i in range(60)], (.55 + .3 * p) * g, .5)
        zi(T, t, z, (.44, -.62, .60 + .04 * math.sin(lt * 3), -.5, .5), (-.26, -.22, .92, -.6, .3), ease(seg(lt, .1, .6)), brows=.5, yaw=.10, pitch=.30, lean=.45, blink=lt - 1.2)
        cam((lerp(2.9, 1.9, u), lerp(-2.9, -3.1, u), lerp(1.7, 1.35, u)), (lerp(-.15, -.30, u), .8, lerp(.22, .30, u)), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_soap(S, T):
    """But we breathe it every day! He blows soap bubbles out over the hollow; and there, where they should fall, they stop and float in the air, on something."""
    W_, P = pit("day", k=1.)
    o, mv = surface(-.42, 1.70, .10)
    b = L.burghi()
    n = 26
    sm = K.pbr("sop", (.75, 1, .85), .03, coat=1., alpha=.16, emit=(.7, 1, .6), es=.10)
    BB = [K.prim("uv_sphere", "sop", sm, None, radius=1, segments=40, ring_count=26) for _ in range(n)]
    q = random.Random(4)
    R_ = [q.uniform(.045, .115) for _ in BB]
    D_ = [(q.uniform(.1, 1.7), q.uniform(.5, 2.7), q.uniform(0, 6)) for _ in BB]
    for x in BB:
        x.visible_shadow = False
    WD = K.empty("wnd", (0, 0, 0))
    K.prim("torus", "wd", L.ORNG(), WD, loc=(0, 0, 0), rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.008)
    K.prim("cylinder", "wd", L.ORNG(), WD, loc=(0, 0, -.13), radius=.007, depth=.15, vertices=12)
    h0 = hollow(-1.15, -.10)

    def anim(t, lt, u):
        W_.grass.set(t)
        mv(t)
        bu(T, t, lt, b, -1.15, -.10, .95, z=h0, look=(.3, -.2), wide=.4, brow=.4, tilt=.06 * math.sin(lt * 3), arms=(.9, 2.0), blink=lt - 1.5)
        L.visor(0)
        m0 = Vector((-.72, -.42, h0 + 1.16))
        WD.location, WD.rotation_euler = m0, (0, .15, .95)
        for i, (x, r, (dx, dy, p)) in enumerate(zip(BB, R_, D_)):
            k = (lt - (-1.6 + .16 * i)) / 1.9
            e = 1 - math.exp(-2.4 * max(0, k))
            tgt = Vector((dx, dy, -.42 + r * .9 + .035 * math.sin(lt * 2 + p)))
            c = m0.lerp(tgt, e)
            c.z = lerp(m0.z + .25 * math.sin(PI * min(1, e)), tgt.z, e ** 1.5)
            x.location = c
            w = 1 + .06 * math.sin(lt * 9 + p)
            g = max(1e-3, r * seg(k, 0, .08))
            x.scale = (g * w, g * w, g / w)
        cam((lerp(2.6, 1.6, u), lerp(-3.2, -3.0, u), lerp(1.5, 1.25, u)), (lerp(-.15, -.05, u), .6, lerp(.45, .38, u)), 28, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_three(S, T):
    """A little does no harm; much of it puts out the candle, and sends a person to sleep. Three candles on three stones; Ziad pours an EMPTY jug over them: out, out, out."""
    W_ = L.Country("dusk", None, h=lambda x, y: .10 * K.fbm(x * .5, y * .5, 3., 4) + .13 * max(0, y - 3) ** 1.3, clear=((-3, 3), (-9, 3)), grass=900, k=.95)
    CN = []
    Pp = [(-.95, -.45, .62), (-.45, -.55, .42), (.05, -.62, .22)]
    for i, (x, y, z) in enumerate(Pp):
        o = R.rock(None, .30, 30 + i, (.16, .18, .12), sub=4)
        o.scale, o.location = (.95, .85, z / .3 * .55), (x, y, z * .45)
        o = Q.box((x, y, z - .02), (.20, .17, .025), L.WOOD(), None, (0, 0, .1 * i), .02)
        CN.append(V.candle((x, y, z), .20, None, 26))
        CN[-1][2].visible_glossy = False
    z_ = L.ziad((-1.55, .10, 0), .65)
    JG = K.empty("jug", (0, 0, 0))
    ck = L.mat("jgc", (.05, .34, .24), .25, coat=.8, bump=.1, bscale=12)
    V.lathe("jg", [(0, 0), (.10, 0), (.15, .05), (.165, .14), (.14, .24), (.095, .31), (.10, .36), (.125, .39), (.112, .39), (.08, .33), (.12, .24), (.14, .14), (0, .02)], ck, JG, n=50)
    K.tube("jg", [(-.10, 0, .33), (-.22, 0, .30), (-.24, 0, .18), (-.15, 0, .10)], .018, ck, JG)
    n = 60
    M = L.Mist(n, GAS, .09, .10, 9)
    q = np.random.default_rng(6)
    e1, e2 = q.normal(0, .05, n), q.normal(0, .06, n)

    def anim(t, lt, u):
        W_.grass.set(t)
        k = ease(seg(u, .16, .32))
        J = Vector((lerp(-1.18, -1.16, k), -.40, lerp(1.10, 1.26, k)))
        JG.location, JG.rotation_euler = J, (0, lerp(.05, 1.95, k), 0)
        zi(T, t, z_, (.38, -.30, lerp(1.22, 1.36, k), -.9, .4), (-.28, -.30, 1.0, -.7, .3), 1, brows=.2, yaw=.15, pitch=.18, blink=lt - 1.6)
        P_, R_ = [], []
        way = [J + Vector((.33, 0, .02)), Vector((-.86, -.48, .82)), Vector((-.45, -.55, .56)), Vector((.05, -.62, .36)), Vector((.75, -.75, .10)), Vector((1.7, -.9, .06))]
        for i in range(n):
            a = ((lt * .42 - i / n * 1.0) % 1.0) if u > .30 else 0
            on = seg(u, .28 + .22 * (i / n), .32 + .22 * (i / n))
            c = a * (len(way) - 1)
            j = min(len(way) - 2, int(c))
            p = way[j].lerp(way[j + 1], c - j)
            P_.append((p.x, p.y + e1[i] * (1 + a), p.z + e2[i]))
            R_.append(on * (.07 + .10 * a) * min(1, a * 8) * min(1, (1 - a) * 4))
        M.set(P_, R_, .7)
        for i, c in enumerate(CN):
            f = 1 - seg(u, .42 + .15 * i, .49 + .15 * i)
            V.flick(c, t, max(1e-3, f), .5 * (1 - f))
        cam((lerp(.9, -.35, u), lerp(-3.4, -2.9, u), lerp(1.35, 1.05, u)), (-.62, -.2, lerp(.92, .86, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


VIL = [(-1.6, 7.6, 1.), (1.2, 8.4, 1.05), (-.3, 10.4, 1.), (2.6, 11.4, 1.), (-2.6, 12.2, 1.1), (.8, 13.8, 1.)]


def dale(x, y):
    """A valley that winds away from the rim before us."""
    c = 1.5 * math.sin(y * .32)
    return min(3.4, .20 * max(0, abs(x - c) - 1.5) ** 1.35) - .22 * min(11, max(0, y - 1)) + .30 * K.fbm(x * .3, y * .3, 4., 4) + .05 * max(0, y - 16) ** 1.5


def s_rim(S, T):
    """And why did it go down to the villages? Burghi lies in wait on the rim; far below, between green slopes, the round roofs in the last light."""
    W_ = L.Country("dusk", None, h=dale, clear=((-3.6, 3.6), (-9, 15)), grass=700, trees=30, k=2.)
    L.Village(dale, VIL, 3, 5)
    b = L.burghi()

    def anim(t, lt, u):
        W_.grass.set(t)
        a = ease(seg(u, .30, .62))
        bu(T, t, lt, b, -.42, -.15, lerp(.6, 2.6, a), z=dale(-.42, -.15), look=(.4, -.2), wide=.6, brow=.6, arms=(.9, lerp(1.0, 1.9, a)), blink=lt - 1.)
        L.visor(0)
        cam((lerp(.8, .3, u), lerp(-3.6, -3.0, u), lerp(1.75, 2.15, u)), (lerp(-.15, .15, u), 2.5, lerp(.72, .55, u)), 30, roll=lerp(-.04, .04, u))
        return {}
    return anim


def pour(n, seed=2):
    """The unseen river: clouds along the middle of the dale. Returns set(front 0..1, t)."""
    M = L.Mist(n, (.72, .92, .60), .055, .09, 9, 4.)
    q = np.random.default_rng(seed)
    s, e, r = q.uniform(0, 1, n), q.uniform(-1, 1, n), q.uniform(.7, 1.3, n)

    def f(k, t, y0=.2, y1=15., big=1.):
        P, R_ = [], []
        for i in range(n):
            a = (s[i] + t * .055) % 1
            y = lerp(y0, y1, a)
            w = lerp(.35, 1.35, min(1, a * 2.5))
            x = 1.5 * math.sin(y * .32) + e[i] * w
            P.append((x, y, dale(x, y) + .16))
            R_.append(big * r[i] * lerp(.45, 1.15, min(1, a * 2)) * seg(k * 1.12 - a, 0, .06) * min(1, a * 12))
        M.set(P, R_, .36)
    return f


def s_flow(S, T):
    """It is heavier than our air, it runs downhill as if it were water. From the edge a pale stream pours down the valley, in every bend it swings out, between the houses it becomes a lake."""
    W_ = L.Country("dusk", None, h=dale, clear=((-3.6, 3.6), (-9, 15)), grass=900, trees=34, k=2.1)
    L.Village(dale, VIL, 3, 5)
    f = pour(260)

    def anim(t, lt, u):
        c = lerp(.2, 15, 1.12 * seg(u, 0, .85))
        W_.grass.set(t, lambda x, y: (0 * x, .8 * (y < c) * np.exp(-((x - 1.5 * np.sin(y * .32)) / 1.0) ** 2)))
        f(ease(seg(u, -.05, .85)), t)
        cam((lerp(-2.2, 1.7, ease(u)), lerp(-3.6, -1.6, u), lerp(2.5, 3.6, u)), (lerp(.2, .1, u), lerp(3.2, 6.4, ease(u)), lerp(.2, -.9, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_river(S, T):
    """A river nobody sees! He stands in it up to the belly; it parts at him like at a stone; he lifts one arm, drops run from it that are not there."""
    W_ = L.Country("dusk", None, h=dale, clear=((-3.6, 3.6), (-9, 15)), grass=900, trees=30, k=2.1)
    b = L.burghi()
    n = 200
    M = L.Mist(n, (.72, .92, .60), .05, .10, 9, 4.)
    q = np.random.default_rng(4)
    s, e, r = q.uniform(0, 1, n), q.uniform(-2.6, 2.6, n), q.uniform(.40, .85, n)
    y0 = .3

    def anim(t, lt, u):
        W_.grass.set(t)
        P = []
        for i in range(n):
            a = (s[i] + lt * .13) % 1
            y = lerp(-1.0, 6, a)
            d = math.exp(-((y - y0) / .8) ** 2)
            x = e[i] * lerp(.6, 1, min(1, a * 2)) + math.copysign(.55 * d * math.exp(-abs(e[i])), e[i])
            P.append((x, y, dale(x, y) + .20 + .12 * math.sin(i)))
        M.set(P, r * np.minimum(1, ((s + lt * .13) % 1) * 6), .62)
        bu(T, t, lt, b, 0, y0, .15 * math.sin(lt * 1.3), z=dale(0, y0), look=(.5 * math.sin(lt * 1.6), -.6 + .8 * seg(u, .6, .75)), wide=1., brow=.7, arms=(1.6 + .3 * math.sin(lt * 2.6), 2.1 + .3 * math.sin(lt * 2.2)), nod=.08, blink=lt - 1.1)
        L.visor(0)
        cam((lerp(-1.4, 1.1, u), lerp(-3.2, -2.8, u), lerp(1.9, 1.35, u)), (0, 0, lerp(.75, .85, u)), 30, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hills(S, T):
    """Most of those who survived were up on the hills. Night: the valley is full of still white mist to the brim; above it, like islands, the hilltops, and on each one lamp that burns."""
    q = random.Random(3)
    TOP = [(-6.5, 11, 3.2), (-1.8, 15, 3.6), (3.6, 10.5, 2.9), (7.6, 16, 3.8), (-11, 18, 4.2), (1.6, 22, 4.4)]

    def h(x, y):
        z = -1.9 + .35 * K.fbm(x * .25, y * .25, 3., 4)
        for a, b, c in TOP:
            z = max(z, -1.3 + c * math.exp(-((x - a) ** 2 + (y - b) ** 2) / (4.6 + .25 * c)) * (1 + .12 * K.fbm(x * .8, y * .8, 1., 3)) + .25 * K.fbm(x * .4, y * .4, 3., 4))
        return z + 1.2 * seg(y, .8, -1.6)
    W_ = L.Country("night", None, h=h, clear=((-40, 40), (-9, 60)), trees=0, bush=0, grass=0, k=1.6, moon=(-10, 14))
    P = [flat for flat in (L.flattree((0, 0, -60), 1., s, "night") for s in (1, 2))]
    for i, (a, b, c) in enumerate(TOP):
        L.copy(P[i % 2], (a + .75, b + .3, h(a + .75, b + .3) - .05), .8, i * 1.3)
    VI = L.Village(h, [(a - .25, b - .35, .82) for a, b, c in TOP], 3, 16)
    n = 260
    M = L.Mist(n, (.74, .92, .82), .075, .07, 4, 3.5)
    r = np.random.default_rng(3)
    x, y, s = r.uniform(-17, 17, n), r.uniform(1.8, 30, n), r.uniform(1.4, 2.8, n)

    def anim(t, lt, u):
        M.set([(x[i] + .5 * math.sin(lt * .25 + i), y[i], -.45 + .12 * math.sin(i * 3.)) for i in range(n)], s, .30)
        for i in range(6):
            VI.lamp(i, seg(u, .06 + .10 * i, .14 + .10 * i) * (1 + .06 * math.sin(t * 7 + i * 2)))
        cam((lerp(-2.6, 1.6, ease(u)), lerp(-3.4, -2.2, u), lerp(2.0, 2.7, u)), (lerp(-.6, .4, u), 11, lerp(1.1, .8, u)), 29, roll=lerp(.04, -.04, u))
        return {}
    return anim
