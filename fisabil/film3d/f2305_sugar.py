"""FILM 23, scene 5: the sugar factory (inside the liver of the frog).

Lines: 0 B what is this place? I smell sweets! | 1 Z we are in the liver. And this is the sugar factory | 2 B a sugar factory... in a frog? | 3 Z he stored his food all summer. And now he turns it into sugar! | 4 B how many spoons does he take? | 5 Z many! His blood becomes a hundred times sweeter! |
6 B that is not blood. That is rose syrup! | 7 Z and if this happened to a human, it would be very dangerous. But he takes no harm | 8 B and why does he want all this sugar? | 9 Z because the city is in danger | 10 B which city? | 11 Z small houses in his whole body. Come, get in!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "National Park Service"), (3, 3, "National Park Service"), (5, 5, "National Park Service"), (7, 7, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m3 = w(3) + (e(3) - w(3)) * .50
    m5 = w(5) + (e(5) - w(5)) * .34
    m7 = w(7) + (e(7) - w(7)) * .60
    return [dict(t0=0, f=live(s_whistle)), dict(t0=w(0) - .3, f=live(s_smell)), dict(t0=w(1) - .3, f=live(s_liver)), dict(t0=w(2) - .3, f=live(s_infrog)), dict(t0=w(3) - .3, f=live(s_store)), dict(t0=m3, f=live(s_press)), dict(t0=w(4) - .3, f=live(s_spoon)), dict(t0=m5, f=live(s_flood)),
            dict(t0=w(6) - .3, f=live(s_syrup)), dict(t0=w(7) - .3, f=live(s_human)), dict(t0=m7, f=live(s_noharm)), dict(t0=w(8) - .3, f=live(s_why)), dict(t0=w(9) - .3, f=live(s_danger)), dict(t0=w(10) - .3, f=live(s_glass)), dict(t0=w(11) - .3, f=live(s_ride))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


SYR = lambda es=.45: K.pbr("syr%d" % (es * 100), (.72, .27, .016), .08, coat=1., emit=(1, .30, .012), es=es * .42)
GLASS = lambda: K.pbr("gls", (.80, .92, .74), .03, coat=1., alpha=.13)


class Hall:
    """The night shift: a long vault of brown-red ribs, glass towers of syrup, brass pipes, wheels and a belt that carries stores in and sugar cubes out. run(t) moves all."""

    def __init__(self, k=1., belt=True, y0=2.3, seed=1, far=22):
        K.world((.055, .032, .012), .7 * k)
        fl = K.pbr("hfl", (.13, .070, .030), .22, coat=.8, bump=.25, bscale=2.2, col2=(.08, .10, .055), cscale=1.4)
        K.prim("cube", "hl", fl, None, loc=(0, far / 2 - 2, -.05), scale=(5, far / 2 + 2, .05), size=2)
        wl = K.pbr("hwl", (.30, .085, .022), .45, coat=.6, bump=1.0, bscale=2.4, sss=.08, col2=(.20, .052, .016), cscale=1.2)
        n, m = 60, 70
        v = []
        for j in range(m):
            y = -3 + (far + 3) * j / (m - 1)
            rb = .24 * max(0, math.cos(y * 2 * PI / 2.2)) ** 5
            for i in range(n):
                a = PI * i / (n - 1)
                r = 4.2 - rb + .06 * K.fbm(math.cos(a) * 2, y * .6, math.sin(a) * 2, 3)
                v.append((r * math.cos(a), y, 1.12 * r * math.sin(a) - .05))
        K.mesh("hv", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], wl, None)
        K.prim("cube", "hv", wl, None, loc=(0, far, 2), scale=(5, .1, 3), size=2)
        g, s, br = GLASS(), SYR(.40), X.BRASS()
        self.LV, q = [], random.Random(seed)
        for i in range(8):
            for sd in (-1, 1):
                x, y = sd * 3.0, 1.2 + 2.2 * i
                r, h = .52 + .08 * (i % 2), 2.1 + .4 * (i % 3)
                K.prim("cylinder", "hl", g, None, loc=(x, y, h / 2 + .25), radius=r, depth=h, vertices=40)
                f = q.uniform(.45, .85)
                self.LV.append((K.prim("cylinder", "hl", s, None, loc=(x, y, .25 + h * f / 2), radius=r * .94, depth=h * f, vertices=40), h, f, y, q.uniform(0, 6)))
                for z in (.16, h + .30):
                    K.prim("cylinder", "hl", br, None, loc=(x, y, z), radius=r * 1.10, depth=.20, vertices=44, bevel=.03)
                K.prim("uv_sphere", "hl", br, None, loc=(x, y, h + .40), scale=(r * .9, r * .9, .28), segments=34, ring_count=18)
                K.tube("hl", [(x, y, h + .6), (x, y, h + .95), (x - sd * .3, y, h + 1.1), (x - sd * 1.2, y, h + 1.1 + .1 * (i % 2))], .07, br, None)
            if i % 2 == 0:
                K.light("POINT", (0, 1.8 + 2.2 * i, 3.5), 95 * k, (1, .64, .26), .25)
                K.prim("uv_sphere", "hl", X.AMB(1.4), None, loc=(0, 1.8 + 2.2 * i, 3.75), radius=.12, segments=20, ring_count=12)
                K.tube("hl", [(0, 1.8 + 2.2 * i, 3.85), (0, 1.8 + 2.2 * i, 4.7)], .015, X.INK(), None)
        for sd in (-1, 1):
            K.tube("hl", [(sd * 1.7, -2, 3.55), (sd * 1.7, far, 3.55)], .10, br, None)
            K.tube("hl", [(sd * 2.0, -2, 3.30), (sd * 2.0, far, 3.30)], .055, X.COPPER(), None)
        self.WH = []
        for x, y, z, r in ((-2.25, 3.4, 2.7, .55), (-1.65, 3.4, 3.15, .34), (2.3, 5.6, 2.75, .60), (1.7, 5.6, 3.2, .30)):
            E = K.empty("hw", (x, y - .35, z))
            K.prim("torus", "hw", br, E, rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.045, major_segments=60)
            for a in range(6):
                K.tube("hw", [(0, 0, 0), (r * math.cos(a * PI / 3), 0, r * math.sin(a * PI / 3))], .022, br, E)
            for a in range(16):
                K.prim("cube", "hw", br, E, loc=((r + .06) * math.cos(a * PI / 8), 0, (r + .06) * math.sin(a * PI / 8)), rot=(0, -a * PI / 8, 0), scale=(.05, .04, .035), size=2)
            self.WH.append((E, .5 / r * (1 if len(self.WH) % 2 else -1)))
        self.CU, self.y0 = [], y0
        if belt:
            lt_ = mat("blt", (.07, .055, .035), .8, bump=.8, bscale=30)
            K.prim("cube", "hb", lt_, None, loc=(0, y0, .70), scale=(3.9, .24, .02), size=2)
            for sd in (-1, 1):
                K.prim("cube", "hb", br, None, loc=(0, y0 + sd * .27, .69), scale=(3.9, .02, .045), size=2)
            for i in range(9):
                K.prim("cylinder", "hb", X.STEEL(), None, loc=(-3.6 + .9 * i, y0, .64), rot=(PI / 2, 0, 0), radius=.06, depth=.5, vertices=24)
                K.tube("hb", [(-3.6 + .9 * i, y0, .62), (-3.6 + .9 * i, y0, 0)], .025, X.WALN(), None)
            m_ = K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
            for i in range(22):
                E = K.empty("cu", (0, y0, .72))
                for j in range(1 + i % 3):
                    X.cube(E, .15, (.02 * j, 0, .075 + .15 * j), (0, 0, .2 * math.sin(i * 3 + j)), m_)
                self.CU.append((E, i / 22))

    def run(self, t, sp=.10):
        for E, k in self.WH:
            E.rotation_euler.y = t * k
        for E, f in self.CU:
            E.location.x = -3.9 + 7.8 * ((f + t * sp) % 1)
        for o, h, f, y, p in self.LV:
            f2 = f + .06 * math.sin(t * .7 + p)
            o.scale.z = f2 / f
            o.location.z = .25 + h * f2 / 2


class Steam:
    def __init__(self, n=70, seed=1, r=.05):
        self.D, self.r, self.R = W.Dots(n, (.86, .74, .50), .25, "stm"), np.random.default_rng(seed).random((n, 4)), r

    def __call__(self, t, c, d=(0, 0, 1.), k=1., w=.5, sp=.7):
        f = (self.r[:, 0] + t * sp) % 1
        self.D.set(np.column_stack([c[i] + d[i] * f + w * f * (self.r[:, i + 1] - .5) for i in range(3)]), self.R * k * np.sin(PI * f) * (.4 + .6 * self.r[:, 2]) + 1e-6)


def s_whistle(S, T):
    """A steam whistle. Night shift: the camera flies through the vault between glowing towers of syrup; workers, small amber drops in boots and caps, march in a row with shovels; the belt starts."""
    H = Hall(1.1)
    D_ = [X.Drop((0, 0, 0), 0, .85, cap=i % 3 != 2) for i in range(5)]
    st = Steam(80, 2, .07)
    WS = K.empty("ws", (.95, 1.2, 2.55))
    V.lathe("ws", [(0, 0), (.09, 0), (.09, .22), (.12, .24), (.12, .30), (.06, .36), (0, .37)], X.BRASS(), WS, n=50)
    K.tube("ws", [(0, 0, 0), (0, .2, -.2), (.7, .4, -.2), (.75, .4, 1.)], .05, X.BRASS(), WS)
    SH = []
    for d in D_:
        E = K.empty("sv", (.36, -.10, .55), d.E)
        K.tube("sv", [(0, 0, -.35), (0, 0, .55)], .016, X.WALN(), E)
        K.prim("uv_sphere", "sv", X.STEEL(), E, loc=(0, 0, .62), scale=(.09, .02, .12), segments=24, ring_count=14)

    def anim(t, lt, u):
        H.run(t, .02 + .10 * seg(u, .2, .6))
        for i, d in enumerate(D_):
            f = lt * .9 - .75 * i
            d.E.location.x, d.E.location.y = -2.2 + 1.1 * f + 1.6, 1.15 + .05 * i
            d.E.rotation_euler.z = PI / 2 - .35
            d.set(t, talk=max(0, math.sin(lt * 6 + i)) * .6, look=(.3, .2), L=(.35, -.12, .55), walk=lt * 8 + i * 1.3)
        s = seg(lt, .1, .3) * (1 - seg(lt, 1.6, 1.9))
        st(t, (.95, 1.2, 2.90), (0, 0, 1.1), s, .5, 1.3)
        WS.scale = (1 + .06 * s * math.sin(lt * 50),) * 3
        cam((lerp(1.2, -.6, ease(u)), lerp(-3.0, -1.4, ease(u)), lerp(3.2, 1.1, ease(u))), (lerp(.1, .05, u), 3.0, lerp(1.7, 1.15, u)), 19, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_smell(S, T):
    """What is this place? I smell sweets! Burghi crashes head first into a hill of sugar cubes, comes up with cubes in front of his eyes, follows a band of steam with his nose until his wheel lifts off."""
    H = Hall(1.1, belt=False, seed=2)
    b = X.burghi()
    m_ = K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
    q = random.Random(4)
    CU = []
    for i in range(110):
        a, r = q.uniform(0, 6.28), .95 * q.random() ** .6
        CU.append((X.cube(None, .15, (.1 + r * math.cos(a), .75 + .7 * r * math.sin(a), max(.07, .50 * (1 - r / .95) + q.uniform(-.04, .04))), (q.uniform(0, 3), q.uniform(0, 3), q.uniform(0, 3)), m_), a, r))
    P0 = [o.location.copy() for o, a, r in CU]
    st = Steam(70, 3, .035)
    A.key(1., (0, .5, 1.1))

    def anim(t, lt, u):
        H.run(t)
        j = ease(seg(u, .0, .18))
        k = ease(seg(u, .55, 1))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, .1 - .25 * k, .55, -.1 - .3 * k, z=lerp(-.5, .10, j) + .28 * k + .02 * s * k, look=(-.3 * k, .3), wide=.3 + .5 * (1 - k), brow=.9, tilt=lerp(.4, -.08, j) - .15 * k, arms=(lerp(2.2, 1.3, j) + .2 * k, lerp(2.2, 1.3, j) + .2 * k), blink=lt - 1.4)
        for (o, a, r), p in zip(CU, P0):
            h_ = math.sin(PI * seg(lt, 0, .8 + .4 * r)) * (1.1 - r)
            o.location = p + Vector((.5 * h_ * math.cos(a), .3 * h_ * math.sin(a), .8 * h_))
        f = st.r[:, 0]
        c = (f + lt * .22) % 1
        st.D.set(np.column_stack([lerp(-1.6, -.25, c), .2 + .15 * np.sin(6 * c + lt), 1.75 + .16 * np.sin(8 * c - lt * 2) + .05 * st.r[:, 2]]), .030 * np.sin(PI * c) * (.4 + .6 * st.r[:, 3]) + 1e-6)
        cam((lerp(.95, -.35, ease(u)), lerp(-1.9, -1.6, u), lerp(.85, 1.25, u)), (lerp(.1, -.05, u), .6, lerp(.95, 1.35, u)), 22, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_liver(S, T):
    """We are in the liver. And this is the sugar factory. Ziad, a worker's cap in his hand, on a gallery above the hall; below him wheels, belt, towers; he spreads his arms like the owner."""
    H = Hall(1.1, seed=3)
    z = X.ziad((0, 0, 0), 0)
    gl = X.BRASS()
    K.prim("cube", "ga", X.WALN(), None, loc=(0, -.2, 1.16), scale=(2.2, .42, .04), size=2)
    K.tube("ga", [(-2.2, .20, 2.0), (2.2, .20, 2.0)], .025, gl, None)
    for i in range(9):
        K.tube("ga", [(-2.2 + .55 * i, .20, 1.2), (-2.2 + .55 * i, .20, 2.0)], .012, gl, None)
    D_ = [X.Drop((-1.1 + 1.2 * i, 1.55, 0), .3 - .3 * i, .8, cap=i != 1) for i in range(3)]
    A.key(1., (0, -.2, 2.4))

    def anim(t, lt, u):
        H.run(t)
        for i, d in enumerate(D_):
            d.set(t, talk=.2, look=(.2, .8), bob=.6, L=(.34, -.10, .8 + .1 * math.sin(lt * 6 + i)))
        g = math.sin(lt * 1.8)
        q = ease(seg(u, .25, .5))
        z.location, z.rotation_euler = (-.15, -.30, 1.20), (0, 0, lerp(-.35, .15, q))
        zi(T, t, z, (lerp(.30, .60, q), lerp(-.24, -.20, q), lerp(1.05, 1.34 + .02 * g, q), .1, .3), (lerp(-.30, -.60, q), lerp(-.24, -.20, q), lerp(1.05, 1.34 - .02 * g, q), .1, .3), 1, yaw=lerp(.2, -.1, q), pitch=.05, brows=.7, blink=lt - 1.1)
        cam((lerp(-1.1, .75, ease(u)), lerp(-2.6, -2.35, u), lerp(2.35, 3.0, u)), (lerp(-.05, -.05, u), .4, lerp(2.15, 2.05, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_infrog(S, T):
    """A sugar factory... in a frog? Burghi with both cheeks full, a cube on each claw; a worker pulls the cube out of his claw; behind them a round window: outside, huge, the white frozen eye of the groom's reflection turns by."""
    H = Hall(1.1, seed=4)
    b = X.burghi()
    d = X.Drop((-.72, .35, 0), -.7, .95)
    c1, c2 = X.cube(None, .16), X.cube(None, .16)
    A.key(1.05, (0, .2, 1.1))

    def anim(t, lt, u):
        H.run(t)
        k = seg(u, .42, .62)
        s = math.sin(lt * 8)
        bu(T, t, lt, b, .15, .45, -.1, z=0, look=(lerp(.1, -.6, seg(u, .4, .5)), lerp(.2, -.45, seg(u, .4, .5))), wide=.9, brow=lerp(.9, -.3, k), tilt=.06 * s * (1 - k), arms=(1.45, 1.9), blink=lt - 2.)
        bpy.context.view_layer.update()
        a, c = claw(-1), claw(1)
        c2.location = c + Vector((0, -.03, .10))
        c2.rotation_euler = (0, 0, .4 + .1 * s)
        h0 = a + Vector((0, -.03, .10))
        dh = Vector((-.36, .18, .92))
        c1.location = h0.lerp(dh, ease(k))
        c1.rotation_euler = (0, 0, .2)
        l = d.E.matrix_world.inverted() @ (c1.location + Vector((0, .02, -.05)))
        d.set(t, talk=.5 * (k > .1) * abs(math.sin(lt * 9)), look=(.6, .7), bob=.5 * (k == 1), L=tuple(l) if k > 0 or u > .3 else (.34, -.1, .5), R=(-.32, -.12, .55))
        cam((lerp(-.85, .40, ease(u)), lerp(-1.8, -1.5, u), lerp(1.0, 1.25, u)), (lerp(-.10, -.02, u), .4, lerp(1.0, 1.02, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_store(S, T):
    """He stored his food all summer. The store room of summer: rows of bead stars, honey yellow, hang like lamps from floor to roof under a painted sun; a worker rides on a ladder past them; dry flies and beetles in jars."""
    K.world((.07, .045, .015), .8)
    wl = K.pbr("swl", (.26, .10, .03), .6, bump=1., bscale=2., col2=(.18, .07, .02), cscale=1.2)
    K.prim("cube", "st", wl, None, loc=(0, 4.0, 2), scale=(7, .1, 4), size=2)
    K.prim("cube", "st", K.pbr("sfl", (.12, .08, .035), .25, coat=.8, bump=.2, bscale=3), None, loc=(0, 1, -.05), scale=(7, 5, .05), size=2)
    ST = []
    q = random.Random(5)
    base = [X.star(None, .24, i, 24) for i in range(3)]
    for b_ in base:
        b_.location = (0, 0, -20)
    for r in range(4):
        K.prim("cube", "st", X.WALN(), None, loc=(0, 3.4, .30 + .95 * r), scale=(5.4, .30, .03), size=2)
        for i in range(12):
            o = L.copy(base[(i + r) % 3], (-3.3 + .6 * i + .3 * (r % 2), 3.35, .60 + .95 * r), q.uniform(.85, 1.1), q.uniform(0, 6))
            ST.append((o, q.uniform(0, 6)))
    for i in range(5):
        L.copy(base[i % 3], (-1.8 + .9 * i, 1.6 + .5 * (i % 2), .27), 1.1, i)
    LD = K.empty("ld", (0, 2.75, 0))
    for s in (-1, 1):
        K.tube("ld", [(s * .22, 0, 0), (s * .22, .30, 3.7)], .025, X.BRASS(), LD)
        K.prim("torus", "ld", X.INK(), LD, loc=(s * .22, 0, .06), rot=(0, PI / 2, 0), major_radius=.055, minor_radius=.022)
    for i in range(12):
        K.tube("ld", [(-.22, .3 * (i + 1) / 13, .28 * (i + 1)), (.22, .3 * (i + 1) / 13, .28 * (i + 1))], .016, X.BRASS(), LD)
    d = X.Drop((0, 0, 0), 0, .8)
    hs = X.star(None, .22, 7, 24)
    z = X.ziad((0, 0, 0), 0)
    K.light("AREA", (-2.5, -1.5, 4.5), 300, (1, .76, .40), 2., (0, 2.5, 1.5)).visible_glossy = False
    K.light("AREA", (3.5, .5, 3.), 130, (.5, 1, .66), 1.6, (0, 2.5, 1.5)).visible_glossy = False
    A.key(.8, (-.6, .6, 1.3))

    def anim(t, lt, u):
        for o, p in ST:
            o.rotation_euler.z = p + .25 * lt
        x = lerp(1.9, .35, ease(u))
        LD.location.x = x
        d.E.location = (x, 2.72, 1.05)
        d.z0 = 1.05
        d.E.rotation_euler.z = -.25
        d.set(t, talk=.4 * abs(math.sin(lt * 7)), look=(-.6, .2), L=(.30, .10, .80), R=(-.38, -.18, .55))
        bpy.context.view_layer.update()
        hs.location = d.E.matrix_world @ Vector((-.44, -.22, .82))
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-.85, .75, 0), (0, 0, .15)
        zi(T, t, z, (.50, -.14, 1.40 + .02 * g, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.05, brows=.7, blink=lt - .9)
        cam((lerp(-1.3, .15, ease(u)), lerp(-1.8, -1.45, u), lerp(1.1, 1.75, u)), (lerp(-.35, .02, u), 2.0, lerp(1.35, 1.55, u)), 20, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_press(S, T):
    """And now he turns it into sugar! On the belt a bead star rolls under the brass stamp: boom, it bursts into single beads; behind the stamp out come white cubes, one, two, three; the wheel hisses."""
    H = Hall(1.1, y0=1.2, seed=6)
    for E, f in H.CU:
        for o in E.children:
            o.hide_render = True
    PR = K.empty("pr", (0, 1.2, 0))
    for s in (-1, 1):
        K.prim("cylinder", "pr", X.BRASS(), PR, loc=(s * .42, 0, 1.2), radius=.06, depth=1.9, vertices=36)
    K.prim("cube", "pr", X.COPPER(), PR, loc=(0, 0, 2.15), scale=(.55, .32, .12), size=2, bevel=.04)
    PL = K.empty("pl", (0, 0, 1.6), PR)
    K.prim("cylinder", "pr", X.STEEL(), PL, loc=(0, 0, .35), radius=.09, depth=.8, vertices=36)
    K.prim("cylinder", "pr", X.BRASS(), PL, loc=(0, 0, 0), radius=.30, depth=.16, vertices=60, bevel=.03)
    G = [X.star(None, .20, i, 24) for i in range(3)]
    m_ = K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
    CU = [X.cube(None, .17, m=m_) for _ in range(14)]
    n = 240
    D_ = W.Dots(n, (.95, .55, .08), .5, "bd")
    r_ = np.random.default_rng(3).random((n, 4))
    st = Steam(50, 5, .05)
    A.key(1.0, (0, .9, 1.1))
    TT = 1.15

    def anim(t, lt, u):
        H.run(t)
        p = (lt / TT) % 1
        k = int(lt / TT)
        dn = ease(seg(p, .30, .40)) * (1 - ease(seg(p, .55, .85)))
        PL.location.z = lerp(1.6, .86, dn)
        for i, E in enumerate(G):
            j = ((i - k) % 3)
            x = 1.1 * (p - .36) - 1.1 * j
            E.location = (min(x, 0) if j == 0 else x, 1.2, .92)
            E.rotation_euler = (0, x * 4, .3)
            E.scale = (1 if not (j == 0 and p > .37) else .001,) * 3
        f = seg(p, .37, .80)
        a = 6.28 * r_[:, 0]
        v = .35 + .75 * r_[:, 1]
        D_.set(np.column_stack([v * f * np.cos(a), 1.2 + v * f * np.sin(a) * .8 - .1, .86 + 1.6 * f * r_[:, 2] - 2.0 * f * f * .8]), (.010 + .013 * r_[:, 3]) * (0 < f < 1) + 1e-6)
        for i, o in enumerate(CU):
            x = .40 + (i % 7) * .37 - .18 * (i > 6) + .37 * ((lt / TT * 3) % 1)
            o.location = (x, 1.2 + (-.08 if i < 7 else .09), .72 + .085)
            o.rotation_euler = (0, 0, .15 * math.sin(i * 5.))
            o.hide_render = x > .40 + .37 * (lt / TT * 3)
        st(t, (0, 1.05, .85), (0, -.5, .3), dn, 1.6, 1.4)
        sh = .012 * math.sin(lt * 70) * math.exp(-9 * max(0, p - .38)) * (p > .38)
        cam((lerp(-1.5, 1.05, ease(u)), lerp(-1.4, -1.2, u), lerp(1.25, 1.55, u) + sh), (lerp(-.45, .45, u), 1.2, lerp(1.10, 1.02, u) + sh), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_spoon(S, T):
    """How many spoons does he take? Many! Burghi, very polite, one small tea spoon with a single cube, stands before a brass funnel as large as a house; Ziad points up: above his head the slide opens."""
    H = Hall(1.1, belt=False, seed=7)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    FN = K.empty("fn", (1.15, 1.6, 0))
    V.lathe("fn", [(.16, .55), (.18, 1.0), (1.05, 1.95), (1.10, 2.02), (1.07, 2.05), (.14, 1.05)], X.BRASS(), FN, n=90)
    K.tube("fn", [(0, 0, .6), (0, .1, .25), (0, .8, .15), (0, 2.5, .15)], .15, X.COPPER(), FN)
    for a in (.5, 2.6, 4.7):
        K.tube("fn", [(.9 * math.cos(a), .9 * math.sin(a), 0), (.85 * math.cos(a), .85 * math.sin(a), 1.75)], .04, X.WALN(), FN)
    SP = K.empty("sp", (0, 0, 0))
    K.tube("sp", [(0, 0, 0), (0, 0, -.24)], .010, X.STEEL(), SP)
    K.prim("uv_sphere", "sp", X.STEEL(), SP, loc=(0, -.05, .02), rot=(PI / 2 - .2, 0, 0), scale=(.045, .015, .065), segments=26, ring_count=16)
    c = X.cube(SP, .06, (0, -.05, .06))
    A.key(1., (0, .3, 1.2))

    def anim(t, lt, u):
        H.run(t)
        g = math.sin(lt * 2.2)
        k = ease(seg(u, .55, .72))
        bu(T, t, lt, b, .12, .45, .25, look=(lerp(.35, .25, k), lerp(.1, .65, k)), wide=lerp(.3, 1, k), brow=.9, tilt=.05 * g, arms=(1.2, 1.75), blink=lt - 1.)
        bpy.context.view_layer.update()
        SP.location = claw(1) + Vector((0, -.05, .14))
        SP.rotation_euler = (0, .06 * g, .2)
        z.location, z.rotation_euler = (-.85, .55, 0), (0, 0, .20)
        zi(T, t, z, (lerp(.28, .36, k), lerp(-.26, -.30, k), lerp(1.05, 1.80, k), .0, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, pitch=lerp(.05, -.15, k), brows=.7, blink=lt - 1.6)
        cam((lerp(-.55, -.05, ease(u)), lerp(-1.6, -2.4, ease(u)), lerp(1.25, .80, u)), (lerp(.12, .15, u), .7, lerp(1.20, 1.45, u)), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_flood(S, T):
    """His blood becomes a hundred times sweeter! The slide opens: hundreds of cubes thunder down into the funnel, bounce over the rim; a dial, needle from the left end to the right, big brass digits 100 rise behind it."""
    H = Hall(1.0, belt=False, seed=8)
    FN = K.empty("fn", (0, 1.4, -.35))
    V.lathe("fn", [(.16, .55), (.18, 1.0), (1.05, 1.95), (1.10, 2.02), (1.07, 2.05), (.14, 1.05)], X.BRASS(), FN, n=90)
    m_ = K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
    n = 170
    CU = [X.cube(None, .13, m=m_) for _ in range(n)]
    r_ = np.random.default_rng(9).random((n, 6))
    DG = V.digits("100", X.BRASS(), 1.0, .10, .03, None, (0, 2.9, 0))
    b = X.burghi()
    GA = K.empty("ga", (-1.55, .75, 1.15))
    K.prim("cylinder", "ga", X.BRASS(), GA, rot=(PI / 2, 0, 0), radius=.42, depth=.10, vertices=80, bevel=.015)
    K.prim("cylinder", "ga", X.CREAM(), GA, loc=(0, -.055, 0), rot=(PI / 2, 0, 0), radius=.37, depth=.008, vertices=80)
    for i in range(17):
        a = -2.0 + 4.0 * i / 16
        K.prim("cube", "ga", X.INK(), GA, loc=(.31 * math.sin(a), -.062, .31 * math.cos(a)), rot=(0, a, 0), scale=(.005, .002, .035 if i % 4 == 0 else .018), size=2)
    ND = K.empty("nd", (0, -.07, 0), GA)
    K.prim("cube", "ga", mat("x_red", (.46, .06, .012), .5), ND, loc=(0, 0, .12), scale=(.010, .004, .15), size=2)
    K.tube("ga", [(0, 0, -.42), (0, 0, -1.15)], .04, X.BRASS(), GA)
    A.key(1.05, (0, .8, 1.4))

    def anim(t, lt, u):
        H.run(t)
        on = seg(lt, .0, .15)
        for i, o in enumerate(CU):
            f = (r_[i, 0] + lt * .75) % 1
            esc = r_[i, 1] < .30
            a = 6.28 * r_[i, 2]
            r0 = .55 * r_[i, 3] ** .5
            if f < .45:
                h = 4.3 - 2.9 * (f / .45) ** 2
                p = (r0 * math.cos(a), 1.4 + r0 * math.sin(a), h)
            elif esc:
                g = (f - .45) / .55
                R_ = lerp(r0, 1.7 + .8 * r_[i, 4], g)
                p = (R_ * math.cos(a), 1.4 + R_ * math.sin(a), 1.4 + 2.6 * g - 4.1 * g * g)
            else:
                g = (f - .45) / .55
                R_ = r0 * (1 - .8 * g)
                p = (R_ * math.cos(a), 1.4 + R_ * math.sin(a), 1.4 - .6 * g)
            o.location = p
            o.rotation_euler = (9 * f * r_[i, 4], 7 * f * r_[i, 5], i)
        k = ease(seg(u, .08, .60))
        ND.rotation_euler.y = -2.0 + 4.0 * k + .04 * math.sin(lt * 40) * (k == 1)
        DG.location.z = lerp(-1.2, 2.05, ease(seg(u, .25, .65)))
        bu(T, t, lt, b, 1.45, .55, -.35, look=(-.45, .45), wide=1, brow=1, tilt=.06 * math.sin(lt * 9), arms=(2.2, 2.3), blink=9)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.7, -3.1, u), lerp(1.9, 1.5, u)), (lerp(-.05, .0, u), 1.3, lerp(1.45, 1.55, u)), 21, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_syrup(S, T):
    """That is not blood. That is rose syrup! A thick glass pipe with slow amber; Burghi behind it, his face big and bent by the glass; round him the drops of light swim; he puts a straw to the tap."""
    H = Hall(.9, belt=False, seed=9)
    b = X.burghi()
    pg = K.pbr("pgl", (.80, .92, .74), .02, coat=1., alpha=.16)
    K.prim("cylinder", "pp", pg, None, loc=(0, .05, 1.0), rot=(0, PI / 2, 0), radius=.36, depth=7, vertices=80)
    sy = K.pbr("psy", (.72, .27, .016), .06, coat=1., alpha=.24, emit=(1, .30, .012), es=.10)
    n, m = 90, 30
    PS = K.mesh("ps", np.zeros((n * m, 3)), [(j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m) for j in range(n - 1) for i in range(m)], sy, None)
    for x in (-1.45, 1.45):
        K.prim("cylinder", "pp", X.BRASS(), None, loc=(x, .05, 1.0), rot=(0, PI / 2, 0), radius=.42, depth=.18, vertices=70, bevel=.03)
    BU = W.Dots(70, (1, .70, .22), .8, "pb")
    r_ = np.random.default_rng(4).random((70, 4))
    ST = K.tube("sw", [(0, 0, 0)] * 5, .016, K.pbr("sw", (.10, .30, .16), .4, coat=.6), None)
    K.tube("tp", [(.55, -.22, .80), (.55, -.42, .78), (.55, -.44, .70)], .035, X.BRASS(), None)
    A.key(1.0, (0, .2, 1.1))
    xs = np.linspace(-3.4, 3.4, n)

    def anim(t, lt, u):
        H.run(t)
        s = math.sin(lt * 3)
        k = ease(seg(u, .5, .72))
        bu(T, t, lt, b, -.05, .75, lerp(-.15, .1, u), z=lerp(-.35, .05, k), look=(lerp(-.5, .4, u), lerp(-.05, -.3, k)), wide=.7, brow=.9, tilt=.05 * s, arms=(1.55, 1.6 + .1 * s), blink=lt - 1.2)
        a = np.linspace(0, 2 * PI, m, endpoint=False)
        X_, A_ = np.meshgrid(xs, a, indexing="ij")
        lv = .12 + .05 * np.sin(2.4 * X_ - 3 * lt) + .03 * np.sin(5 * X_ - 4 * lt)
        y, z_ = .33 * np.cos(A_), np.minimum(.33 * np.sin(A_), lv)
        PS.data.vertices.foreach_set("co", np.stack([X_, .05 + y, 1.0 + z_], -1).astype(np.float32).ravel())
        PS.data.update()
        f = (r_[:, 0] + lt * .10) % 1
        BU.set(np.column_stack([-3 + 6 * f, -.10 + .25 * r_[:, 1], .74 + .32 * r_[:, 2] + .03 * np.sin(5 * lt + 9 * r_[:, 3])]), .006 + .012 * r_[:, 3])
        hd = bpy.data.objects["b_head"].matrix_world.translation
        p0, p1 = Vector((.55, -.44, .72)), Vector((lerp(.75, hd.x + .06, k), lerp(-.4, hd.y - .36, k), lerp(1.75, hd.z - .10, k)))
        A.pts(ST, [tuple(p0.lerp(p1, f_) + Vector((0, -.12 * math.sin(PI * f_), .10 * math.sin(PI * f_)))) for f_ in np.linspace(0, 1, 5)])
        cam((lerp(-.95, .40, ease(u)), lerp(-1.75, -1.45, u), lerp(1.15, 1.42, u)), (lerp(-.05, .08, u), .3, lerp(1.10, 1.24, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def figure(par, m, s=1.):
    """A small glass human without a face."""
    V.lathe("hu", [(0, .74), (.085, .75), (.115, .95), (.15, 1.18), (.12, 1.30), (.045, 1.34), (.04, 1.40)], m, par, n=50, sy=.7)
    K.prim("uv_sphere", "hu", m, par, loc=(0, 0, 1.52), scale=(.105, .11, .135), segments=36, ring_count=24)
    for q in (-1, 1):
        K.tube("hu", [(q * .06, 0, .78), (q * .075, 0, .42), (q * .08, 0, .05), (q * .08, -.08, .02)], .055, m, par, [1.2, 1, .7, .6])
        K.tube("hu", [(q * .13, 0, 1.24), (q * .22, 0, 1.0), (q * .24, -.04, .78)], .036, m, par, [1.2, 1, .8])


def s_human(S, T):
    """If this happened to a human, it would be very dangerous. In a round alcove a glass human on a brass stand; amber rises in it from the feet, over the knees, the chest; it shakes; lamps blink; cracks run over the glass; Ziad shuts the tap."""
    H = Hall(.8, belt=False, seed=10)
    E = K.empty("hu", (.35, 1.0, .30))
    g = K.pbr("hgl", (.80, .92, .74), .03, coat=1., alpha=.16, emit=(.5, .9, .5), es=.05)
    figure(E, g)
    E2 = K.empty("h2", (0, 0, 0), E)
    am = K.pbr("ham", (.74, .22, .012), .15, coat=1., emit=(1, .22, .008), es=.30)
    figure(E2, am)
    E2.scale = (.90, .90, 1)
    # a slab hides what is not filled yet: the filling is cut in the shader by height
    nt = am.node_tree
    b_ = nt.nodes["Principled BSDF"]
    tc, sp, gt, vl = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeValue")
    gt.operation = "LESS_THAN"
    nt.links.new(tc.outputs["Position"], sp.inputs[0])
    nt.links.new(sp.outputs["Z"], gt.inputs[0])
    nt.links.new(vl.outputs[0], gt.inputs[1])
    nt.links.new(gt.outputs[0], b_.inputs["Alpha"])
    V.lathe("hs", [(0, 0), (.55, 0), (.55, .08), (.40, .14), (.40, .28), (0, .30)], X.BRASS(), None, n=80).location = (.35, 1.0, 0)
    z = X.ziad((0, 0, 0), 0)
    K.tube("tp", [(.05, 1.0, .20), (-.35, .85, .20), (-.45, .80, .55), (-.45, .80, .95)], .045, X.COPPER(), None)
    TP = K.prim("torus", "tp", mat("x_red", (.46, .06, .012), .5), None, loc=(-.45, .72, 1.0), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.022, major_segments=40)
    LR = K.light("POINT", (.35, .3, 2.5), 0, (1, .25, .04), .15)
    bl = K.pbr("bl", (.4, .05, .01), .3, coat=1., emit=(1, .16, .01), es=.2)
    K.prim("uv_sphere", "bl", bl, None, loc=(.35, 1.0, 2.45), radius=.10, segments=26, ring_count=18)
    A.key(.85, (0, .5, 1.2))

    def anim(t, lt, u):
        H.run(t)
        k = seg(u, .05, .72)
        vl.outputs[0].default_value = lerp(.30, 2.0, k)
        sh = .012 * math.sin(lt * 45) * seg(u, .4, .7)
        E.location = (.35 + sh, 1.0, .30)
        E.rotation_euler = (0, sh * 1.5, -.15)
        bk = max(0, math.sin(lt * 9)) * seg(u, .4, .5)
        LR.data.energy = 60 * bk
        next(x for x in bl.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = .1 + 1.2 * bk
        TP.rotation_euler.y = 5 * ease(seg(u, .72, .98))
        g_ = math.sin(lt * 2)
        q = ease(seg(u, .60, .74))
        z.location, z.rotation_euler = (-.90, .60, 0), (0, 0, .45)
        zi(T, t, z, (lerp(.30, .36, q), lerp(-.24, -.10, q), lerp(1.2 + .02 * g_, 1.02, q), .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=.02, brows=lerp(.2, .8, u), blink=lt - 1.4)
        cam((lerp(-1.2, .55, ease(u)), lerp(-2.0, -1.7, u), lerp(1.1, 1.4, u)), (lerp(-.15, -.05, u), .8, lerp(1.15, 1.25, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_noharm(S, T):
    """But he takes no harm. The groom as a frog on a pile of cubes, a glass of syrup with a leaf in it, belly amber, a sun chair of a spoon; he hums; the workers fan him."""
    H = Hall(1.1, seed=11)
    F = X.Frog((0, 0, 0), .15, .95)
    m_ = K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
    q = random.Random(4)
    for i in range(70):
        a, r = q.uniform(0, 6.28), .75 * q.random() ** .5
        X.cube(None, .16, (r * math.cos(a), .75 + .55 * r * math.sin(a), max(.07, .42 * (1 - (r / .75) ** 2))), (q.uniform(0, .4), q.uniform(0, .4), q.uniform(0, 3)), m_)
    K.prim("cylinder", "gs", GLASS(), None, loc=(.42, .35, .30), radius=.07, depth=.26, vertices=40)
    K.prim("cylinder", "gs", SYR(.5), None, loc=(.42, .35, .27), radius=.064, depth=.19, vertices=40)
    X.leaf(None, (.46, .35, .46), .05, 2, rot=(.3, -.8, .4))
    D_ = [X.Drop((s * .95, .75, 0), -s * .75, .85, cap=s > 0) for s in (-1, 1)]
    LF = [X.leaf(None, (0, 0, 0), .20, 2 if i else 0, rot=(0, 0, 0)) for i in range(2)]
    A.key(1.05, (0, .5, .8))

    def anim(t, lt, u):
        H.run(t)
        s = math.sin(lt * 4)
        F.E.location = (.0, .70, .44 + .012 * s)
        F.set(breathe=lt * 3, look=(.12 * math.sin(lt * 2), .10), lid=.45, sac=.35 * max(0, math.sin(lt * 5)))
        for i, d in enumerate(D_):
            q_ = -1 if i == 0 else 1
            h = (-q_ * .34, -.22, .78 + .08 * math.sin(lt * 6 + i))
            d.set(t, talk=.15, look=(-.5 * q_, .3), bob=.3, **({"R": h} if i else {"L": h}))
            bpy.context.view_layer.update()
            LF[i].location = d.E.matrix_world @ Vector((h[0], h[1] - .02, h[2] + .20))
            LF[i].rotation_euler = (0, -PI / 2 + .35 * math.sin(lt * 6 + i), d.E.rotation_euler.z)
        cam((lerp(-.8, .55, ease(u)), lerp(-1.6, -1.25, u), lerp(1.15, .95, u)), (lerp(.0, .03, u), .7, lerp(.62, .64, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_why(S, T):
    """And why does he want all this sugar? Burghi sits on the belt among the cubes and is carried through the picture, the cubes on his hat, a stamp comes down and stops a finger above it."""
    H = Hall(1.1, y0=.9, seed=12)
    b = X.burghi()
    m_ = K.pbr("x_sug", (.86, .80, .60), .75, coat=.2, bump=1.0, bscale=30, sss=.35)
    TOP = [X.cube(None, .15, m=m_) for _ in range(3)]
    PL = K.empty("pl", (0, .9, 3.0))
    K.prim("cylinder", "pr", X.STEEL(), PL, loc=(0, 0, .8), radius=.09, depth=1.6, vertices=36)
    K.prim("cylinder", "pr", X.BRASS(), PL, loc=(0, 0, 0), radius=.34, depth=.16, vertices=60, bevel=.03)
    A.key(1.05, (0, .7, 1.4))

    def anim(t, lt, u):
        H.run(t, .10)
        x = lerp(-1.25, .75, u)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, x, .9, lerp(-.1, -.35, u), z=.56, look=(.0, lerp(.0, .75, seg(u, .62, .72))), wide=lerp(.5, 1, seg(u, .62, .72)), brow=.8, tilt=.04 * s, arms=(1.35, lerp(1.35, 2.0, seg(u, .1, .3))), blink=lt - 1.3)
        for E, f in H.CU:
            E.scale = (0.001 if abs(E.location.x - x) < .32 else 1,) * 3
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world.translation
        for i, o in enumerate(TOP):
            o.location = (hd.x + .02 * i, hd.y, hd.z + .73 + .15 * i)
            o.rotation_euler = (0, .05 * s, .4 * i)
        PL.location = (.75, .9, lerp(4.0, hd.z + 1.18, ease(seg(u, .60, .74)) if u > .60 else 0))
        cam((lerp(-1.1, .55, ease(u)), lerp(-2.1, -1.95, u), lerp(1.2, 1.55, u)), (lerp(-.75, .55, ease(u)), .8, lerp(1.50, 1.72, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def cold_city(S, y=7., k=1.):
    """What lies behind the gate: a green dusk, hundreds of round houses, white streets."""
    H_.gradient((0, y + 26, 2), (90, 40), [(0, (.012, .050, .038)), (.40, (.10, .30, .20)), (.52, (.30, .40, .20)), (.7, (.05, .20, .15)), (1, (.012, .06, .05))], 1. * k)
    q = random.Random(4)
    gl = [K.pbr("cc%d" % i, c, .2, coat=1., emit=c, es=.10) for i, c in enumerate(((.20, .42, .26), (.42, .40, .16)))]
    nu = K.pbr("ccn", (.8, .4, .05), .4, emit=(1, .48, .06), es=.7)
    ic = X.ICE()
    for i in range(150):
        x, yy = q.uniform(-13, 13), y + 2 + 18 * q.random() ** 1.3
        r = q.uniform(.5, .8)
        K.prim("uv_sphere", "cc", gl[i % 2], None, loc=(x, yy, -1.6 + r * .7), scale=(r, r, r * .85), segments=26, ring_count=16)
        if i % 3 == 0:
            K.prim("uv_sphere", "cc", nu, None, loc=(x, yy - r * .93, -1.6 + r * .75), radius=r * .16, segments=14, ring_count=8)
    for i in range(170):
        x, yy, l = q.uniform(-10, 10), y + 1.2 + 14 * q.random(), q.uniform(.3, 1.3)
        K.prim("cone", "cc", ic, None, loc=(x, yy, -1.7 + l * .4), rot=(q.uniform(-.4, .4), q.uniform(-.4, .4), 0), radius1=.10, radius2=.004, depth=l, vertices=6)
    K.prim("cube", "cc", K.pbr("ccf", (.30, .44, .32), .3, coat=.6, bump=.5, bscale=1.), None, loc=(0, y + 13, -1.75), scale=(24, 13, .05), size=2)
    K.light("SUN", (3, y - 4, 8), 1.6 * k, (.62, 1, .78), .1, (0, y + 6, 0))


class Gate:
    """A round iris gate of brass blades. set(k): 0 closed, 1 open."""

    def __init__(self, c, r=1.35, wall=True):
        self.c, self.r = c, r
        if wall:
            wl = K.pbr("gwl", (.28, .085, .024), .5, coat=.5, bump=1., bscale=2., col2=(.19, .055, .018), cscale=1.2)
            n = 80
            v, f = [], []
            for i in range(n):
                a = 2 * PI * i / n
                for q in (r, 9.):
                    v.append((c[0] + q * math.cos(a), c[1] + .05, c[2] + q * math.sin(a)))
            K.mesh("gw", v, [(2 * i, 2 * i + 1, 2 * ((i + 1) % n) + 1, 2 * ((i + 1) % n)) for i in range(n)], wl, None).modifiers.new("s", "SOLIDIFY").thickness = .2
        K.prim("torus", "gt", X.BRASS(), None, loc=c, rot=(PI / 2, 0, 0), major_radius=r + .06, minor_radius=.10, major_segments=90)
        for i in range(16):
            a = i * PI / 8
            K.prim("uv_sphere", "gt", X.COPPER(), None, loc=(c[0] + (r + .06) * math.cos(a), c[1] - .10, c[2] + (r + .06) * math.sin(a)), radius=.035, segments=16, ring_count=10)
        self.BL = []
        m = K.pbr("gbl", (.60, .36, .10), .28, 1., bump=.1, bscale=4)
        for i in range(9):
            a = i * 2 * PI / 9
            P = K.empty("gb", (c[0] + (r + .02) * math.cos(a), c[1] - .012 * i - .02, c[2] + (r + .02) * math.sin(a)))
            Q_ = K.empty("gb", (0, 0, 0), P)
            Q_.rotation_euler = (0, -a, 0)
            v = [(-r * 1.02, 0, -.02), (-r * .9, 0, r * .55), (-r * .4, 0, r * .86), (.0, 0, r * .74), (.0, 0, -.05)]
            K.mesh("gb", v, [(0, 1, 2, 3, 4)], m, Q_, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
            self.BL.append(P)

    def set(self, k):
        for P in self.BL:
            P.rotation_euler.y = 1.30 * k


def s_danger(S, T):
    """Because the city is in danger. At the end of the hall Ziad turns a wheel: a round gate of brass blades opens like the eye of a camera; green light and cold fall in; behind it a white valley full of round houses."""
    K.world((.03, .040, .025), .8)
    cold_city(S, 3.)
    G = Gate((0, 2.2, 1.55))
    K.prim("cube", "fl", K.pbr("hfl", (.13, .070, .030), .22, coat=.8, bump=.25, bscale=2.2), None, loc=(0, -.3, -.05), scale=(6, 2.6, .05), size=2)
    z = X.ziad((0, 0, 0), 0)
    b = X.burghi()
    WL = K.empty("wl", (-1.62, 1.75, 1.15))
    K.prim("torus", "wl", mat("x_red", (.46, .06, .012), .5), WL, rot=(PI / 2, 0, 0), major_radius=.22, minor_radius=.028, major_segments=50)
    for i in range(3):
        K.tube("wl", [(.22 * math.cos(i * PI / 3), 0, .22 * math.sin(i * PI / 3)), (-.22 * math.cos(i * PI / 3), 0, -.22 * math.sin(i * PI / 3))], .014, X.BRASS(), WL)
    K.tube("wl", [(0, 0, 0), (0, .5, 0)], .03, X.BRASS(), WL)
    LG = K.light("AREA", (0, 3.0, 2.0), 0, (.62, 1, .76), 1.8, (0, 0, .9))
    st = Steam(110, 7, .035)
    K.light("POINT", (-1.2, -.6, 2.8), 60, (1, .62, .26), .2)
    A.key(.7, (0, .4, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .18, .70))
        G.set(k)
        LG.data.energy = 190 * k
        WL.rotation_euler.y = 6 * k
        g = math.sin(6 * k * 1.)
        z.location, z.rotation_euler = (-1.30, 1.15, 0), (0, 0, PI - .35)
        zi(T, t, z, (-.02 + .14 * g, -.46, 1.20 + .12 * math.cos(6 * k), .1, .3), (-.34, -.42, 1.12 - .12 * math.cos(6 * k), .1, .3), 1, yaw=lerp(.1, -.55, k), pitch=.02, brows=.5, blink=9)
        bu(T, t, lt, b, .75, .85, lerp(-.3, PI - .5, ease(seg(u, .30, .55))), look=(0, .1), wide=1, brow=1, tilt=.04 * math.sin(lt * 7), arms=(1.2, 1.2), blink=lt - 2.)
        st(t, (0, 2.3, .7), (0, -2.4, -.4), k, 2.6, .5)
        cam((lerp(.9, .10, ease(u)), lerp(-2.6, -2.2, u), lerp(1.0, 1.35, u)), (lerp(-.35, .0, u), 2.0, lerp(1.30, 1.42, u)), 21, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_glass(S, T):
    """Which city? From outside, through the round window: Burghi's face pressed flat to the glass, behind him the warm hall; before him, mirrored in the pane, small lamps; his breath freezes on the glass in a ring."""
    H = Hall(1.1, belt=False, seed=13)
    b = X.burghi()
    K.prim("torus", "wi", X.BRASS(), None, loc=(0, -.02, 1.35), rot=(PI / 2, 0, 0), major_radius=.78, minor_radius=.09, major_segments=90)
    wl = K.pbr("gwl", (.20, .30, .20), .5, coat=.5, bump=1., bscale=2., col2=(.14, .22, .15), cscale=1.2)
    n = 80
    v = []
    for i in range(n):
        a = 2 * PI * i / n
        for q in (.78, 7.):
            v.append((q * math.cos(a), .0, 1.35 + q * math.sin(a)))
    K.mesh("gw", v, [(2 * i, 2 * i + 1, 2 * ((i + 1) % n) + 1, 2 * ((i + 1) % n)) for i in range(n)], wl, None)
    K.prim("cylinder", "wi", K.pbr("wgl", (.8, .95, .8), .02, coat=1., alpha=.035), None, loc=(0, 0, 1.35), rot=(PI / 2, 0, 0), radius=.78, depth=.01, vertices=70)
    ic = X.ICE()
    N = []
    q = random.Random(8)
    for i in range(80):
        a, r = q.uniform(0, 6.28), q.uniform(.55, .80)
        N.append((K.prim("cone", "wi", ic, None, loc=(r * math.cos(a), -.05, 1.35 + r * math.sin(a)), rot=(PI / 2 + q.uniform(-.5, .5), q.uniform(-1, 1), 0), radius1=.014, radius2=.001, depth=q.uniform(.06, .20), vertices=6), q.random()))
    D_ = W.Dots(200, (.86, .95, .78), .3, "br")
    r_ = np.random.default_rng(2).random((200, 3))
    K.light("AREA", (-1.5, -2.8, 2.4), 95, (.66, 1, .78), 1.4, (0, 0, 1.3)).visible_glossy = False
    A.key(.5, (0, .4, 1.4))

    def anim(t, lt, u):
        H.run(t)
        k = ease(seg(u, .0, .25))
        s = math.sin(lt * 4)
        bu(T, t, lt, b, .02, lerp(1.0, .50, k), .0, z=-.02, look=(.5 * math.sin(lt * 2.4), .05), wide=.9, brow=1, tilt=.05 * s, arms=(2.1, 2.1), blink=lt - 1.6)
        for o, p in N:
            o.scale = (max(.001, ease(seg(u * 1.4 - p, 0, .4))),) * 3
        f = seg(u, .25, .7)
        a = 6.28 * r_[:, 0]
        rr = .26 * np.sqrt(r_[:, 1]) * f
        D_.set(np.column_stack([rr * np.cos(a), np.full(200, -.012), 1.12 + .7 * rr * np.sin(a)]), .004 * (r_[:, 2] < f) + 1e-6)
        cam((lerp(-1.1, .25, ease(u)), lerp(-1.55, -1.75, u), lerp(1.75, 1.40, u)), (lerp(-.05, .0, u), .1, lerp(1.38, 1.36, u)), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_ride(S, T):
    """Small houses in his whole body. Come, get in! A barrel with a lantern as a boat; both jump in, and it shoots down a glass slide of syrup out of the gate, over the white valley, Burghi's arms high."""
    K.world((.03, .055, .040), .9)
    cold_city(S, 5., 1.1)
    P = [Vector((-2.4 + 1.1 * f + .9 * math.sin(3.2 * f), -1.6 + 9 * f, 3.0 - 3.6 * f + .35 * math.sin(7 * f))) for f in np.linspace(0, 1, 40)]
    g = K.pbr("sld", (.80, .92, .74), .04, coat=1., alpha=.28)
    sy = SYR(.45)
    n = len(P)
    v, vs = [], []
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized()
        s = d.cross(Vector((0, 0, 1))).normalized()
        up = s.cross(d)
        for j in range(13):
            a = PI + PI * j / 12
            v.append(p + s * .62 * math.cos(a) + up * .55 * math.sin(a))
        for j in range(5):
            vs.append(p + s * (-.50 + .25 * j) + up * (-.30))
    K.mesh("sl", v, [(i * 13 + j, (i + 1) * 13 + j, (i + 1) * 13 + j + 1, i * 13 + j + 1) for i in range(n - 1) for j in range(12)], g, None)
    K.mesh("sl", vs, [(i * 5 + j, (i + 1) * 5 + j, (i + 1) * 5 + j + 1, i * 5 + j + 1) for i in range(n - 1) for j in range(4)], sy, None)
    for i in range(0, n, 5):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized()
        e = K.prim("torus", "sl", X.BRASS(), None, loc=P[i], major_radius=.64, minor_radius=.03, major_segments=50)
        e.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    BT = K.empty("bt", (0, 0, 0))
    V.lathe("bt", [(0, -.28), (.36, -.28), (.46, -.02), (.42, .22), (.38, .22), (.41, -.02), (.32, -.22), (0, -.22)], mat("bt_w", (.32, .16, .05), .7, bump=1., bscale=9), BT, n=60)
    for z_, r in ((-.16, .425), (.10, .455)):
        K.prim("torus", "bt", X.BRASS(), BT, loc=(0, 0, z_), major_radius=r, minor_radius=.018, major_segments=60)
    CL, LL, fl = X.candlelamp((0, -.52, .02), BT, .8, 20)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    sp = W.Dots(120, (1, .55, .08), .6, "sp")
    r_ = np.random.default_rng(3).random((120, 4))
    A.key(.9, (-1, 1, 2.2))

    def anim(t, lt, u):
        f = lerp(.10, .60, ease(seg(u, .0, 1)) ** 1.3)
        i = f * (n - 1)
        p = P[int(i)].lerp(P[min(n - 1, int(i) + 1)], i % 1)
        d = (P[min(n - 1, int(i) + 2)] - P[int(i)]).normalized()
        yaw = math.atan2(d.y, d.x) + PI / 2
        BT.location = p + Vector((0, 0, .26))
        BT.rotation_euler = (.30, .08 * math.sin(lt * 5), yaw)
        c, s_ = math.cos(yaw), math.sin(yaw)
        o = lambda x, y: (p.x + x * c - y * s_, p.y + x * s_ + y * c)
        x1, y1 = o(-.17, .02)
        x2, y2 = o(.20, .06)
        w_ = math.sin(lt * 10)
        z.location, z.rotation_euler = (x1, y1, p.z + .02), (0, 0, yaw - PI + .9)
        zi(T, t, z, (.42, -.20, 1.45, .1, .3), (-.34, -.26, 1.15, .1, .3), 1, yaw=.1, pitch=-.02, brows=.9, blink=lt - 1.2)
        bu(T, t, lt, b, x2, y2, yaw - PI + .7, z=p.z + .04, look=(-.2, .2), wide=1, brow=1, tilt=.08 * w_, arms=(2.4 + .1 * w_, 2.4 - .1 * w_), blink=9)
        q = (r_[:, 0] + lt * 1.6) % 1
        sp.set(np.column_stack([p.x + (r_[:, 1] - .5) * (.7 + .9 * q) + d.x * .4, p.y + d.y * .4 + (r_[:, 2] - .5) * .6, p.z - .2 + 1.1 * q - 1.3 * q * q]), (.010 + .016 * r_[:, 3]) * (1 - q))
        cam((p.x + lerp(.9, 1.5, u), p.y - lerp(2.0, 2.5, u), p.z + lerp(.35, .95, u)), (p.x + .1, p.y + .4, p.z + lerp(1.05, .85, u)), 20, roll=lerp(.10, -.10, u))
        return {}
    return anim
