"""FILM 22, scene 12: the ship without a sail.

Lines: 0 B are we on an island? | 1 Z on its belly! The river carried it to the sea | 2 B you said it sinks like a stone! | 3 Z gases gathered in its belly, and it became like a balloon | 4 B that smell! And I thought it was you | 5 Z legs up... and the wind pushes it like a sail! |
6 B two days... three... where is the restaurant? | 7 Z beneath us. But it is closed | 8 B when do we arrive? | 9 Z about a week it stayed afloat. And the balloon grows... and grows | 10 B and what happens to a balloon that grows? (creak) | 11 Z do not... move... the spoon (tick) | 12 B it fell by itself!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic"), (5, 5, "CBC The Nature of Things"), (9, 9, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_island)), dict(t0=w(1) - .3, f=live(s_belly)), dict(t0=w(2) - .3, f=live(s_said)), dict(t0=w(3) - .3, f=live(s_gas)), dict(t0=w(4) - .3, f=live(s_smell)), dict(t0=w(5) - .3, f=live(s_sail)), dict(t0=w(6) - .3, f=live(s_days)),
            dict(t0=w(7) - .3, f=live(s_closed)), dict(t0=w(8) - .3, f=live(s_when)), dict(t0=w(9) - .3, f=live(s_week)), dict(t0=w(10) - .3, f=live(s_grows)), dict(t0=w(11) - .3, f=live(s_spoon)), dict(t0=e(11) + .1, f=live(s_tick)), dict(t0=w(12) - .3, f=live(s_fell))]


class Ship:
    """The giant on its back in the sea: belly up like a cream-coloured island, four legs as masts; the belly swells with k."""

    def __init__(self, loc=(0, 2.2, 0), rot=0., s=1.35):
        self.E = K.empty("shp", loc)
        self.E.rotation_euler.z = rot
        self.R = K.empty("shr", (0, 0, 0), self.E)
        self.N = Y.Nodo((0, 0, 0), 0, s, par=self.R)
        self.N.E.rotation_euler = (0, PI, 0)
        self.N.E.location = (0, 0, 1.02)
        self.N.set(0, lid=1.)
        self.b = next(o for o in self.N.B.children if o.name.startswith("n22_body"))
        n = len(self.b.data.vertices)
        c = np.empty(n * 3, np.float32)
        self.b.data.vertices.foreach_get("co", c)
        self.c = c.reshape(-1, 3)
        x, y, z = self.c.T
        self.g = (np.exp(-((y - .25) / .85) ** 2) * np.clip((.98 - z) / .55, 0, 1) ** .7)[:, None]
        self.d = self.c - np.array([0, .25, .95])
        self.d /= np.linalg.norm(self.d, axis=1)[:, None] + 1e-6

    def set(self, t, k=.3, bob=1., yaw=0., legs=.6):
        """k: 0 flat .. 1 tight like a drum."""
        p = 1 + .015 * math.sin(t * 2.2) * k
        c = self.c + self.d * self.g * (.52 * k * p)
        self.b.data.vertices.foreach_set("co", c.astype(np.float32).ravel())
        self.b.data.update()
        for e, ph, q, z in self.N.LG:
            f = 1 if e.location.y < 0 else -1
            e.rotation_euler = (.35 * legs * f + .05 * math.sin(t * 1.3 + ph * 6), q * (.30 * k + .15), 0)
        self.R.location.z = .06 * bob * math.sin(t * 1.25)
        self.R.rotation_euler = (.03 * bob * math.sin(t * 1.0 + 1), .05 * bob * math.sin(t * .9), yaw)
        self.N.H.rotation_euler = (-.35, 0, 0)

    def h(self, x, y, r=.10):
        """Height of the belly under the point (x, y): where a foot stands."""
        bpy.context.view_layer.update()
        n = len(self.b.data.vertices)
        c = np.empty(n * 3, np.float32)
        self.b.data.vertices.foreach_get("co", c)
        M_ = np.array(self.b.matrix_world)
        c = c.reshape(-1, 3) @ M_[:3, :3].T + M_[:3, 3]
        q = np.hypot(c[:, 0] - x, c[:, 1] - y) < r
        return float(c[q, 2].max()) if q.any() else self.R.location.z

    def top(self, k):
        """Height of the belly's middle above the water."""
        return self.E.location.z + 1.02 * 1 - (.30 - .52 * k) * -0 + (1.35 * (-.31 + .52 * k * .95)) + self.R.location.z


def sea(k=1., look="open", col=(.018, .17, .135), amp=.16):
    import island
    r = island.sea(amp, col, look=None)
    A.air(look, k)
    return r[0]


def birds(n=4, seed=1):
    BD = []
    q = random.Random(seed)
    for i in range(n):
        e = K.empty("pt", (0, 0, 0))
        W2 = []
        for s in (-1, 1):
            w_ = K.empty("pw", (0, 0, 0), e)
            K.mesh("pw", [(0, -.10, 0), (s * .55, -.14, .02), (s * 1.05, .06, 0), (s * .5, .10, 0), (0, .16, 0)], [(0, 1, 2, 3, 4)], mat("pt_m", (.20, .10, .035), .7), w_, smooth=False)
            W2.append((w_, s))
        K.tube("pt", [(0, -.42, .04), (0, -.15, .03), (0, .2, 0)], .05, mat("pt_m", (.20, .10, .035), .7), e, [.1, 1, .5])
        BD.append((e, W2, q.uniform(0, 6), q.uniform(2.5, 5), q.uniform(3.4, 5.5)))

    def f(t, c=(0, 9)):
        for i, (e, W2, p, r, z) in enumerate(BD):
            a = p + t * .45
            e.location = (c[0] + r * math.cos(a), c[1] + .7 * r * math.sin(a), z + .2 * math.sin(t + i))
            e.rotation_euler = (0, -.25, a + PI)
            for w_, s in W2:
                w_.rotation_euler.y = -s * (.12 + .35 * max(0, math.sin(t * 4 + i)) * (math.sin(t * .8 + i) > 0))
    return f


def s_island(S, T):
    """Are we on an island? A round cream-coloured hill in the middle of the blue-green sea; four strange trees; under one lies Burghi with a fern as a palm parasol, Ziad sleeps beside him."""
    tk = sea(1.1)
    SH = Ship((0, 2.4, 0), -PI / 2 + .25)
    BD = birds()
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    A.key(1.2, (0, 1.6, 1.4))

    def anim(t, lt, u):
        tk(t), BD(t)
        SH.set(t, .35)
        tp = 1.05 + SH.R.location.z
        z.location, z.rotation_euler = (-.55, 1.75, SH.h(-.55, 1.75) - .02), (-.15, 0, .3)
        zi(T, t, z, (.22, -.34, 1.02, .1, .5), (-.22, -.34, 1.02, -.1, .5), 1, yaw=.1, pitch=-.1, brows=.1, blink=.09 if u < .6 else 9)
        s = math.sin(lt * 3)
        k = ease(seg(u, .40, .55))
        bu(T, t, lt, b, .42, 1.75, lerp(-.2, .3, u), z=SH.h(.42, 1.75) - .01 + .1 * k, look=(.8 * math.sin(lt * 2) * k, .2), wide=lerp(0, .9, k), brow=.7, tilt=.05 * s, arms=(lerp(.8, 1.9, k), lerp(.8, 1.5, k)), blink=.09 if u < .32 else 9)
        cam((lerp(-3.4, .8, ease(u)), lerp(-3.6, -2.4, u), lerp(3.4, 1.7, ease(u))), (0, 2., lerp(.7, 1.45, u)), 21, roll=lerp(-.07, .05, u) + .015 * math.sin(lt * 1.2))
        return {}
    return anim


def s_belly(S, T):
    """On its belly! The river carried it to the sea. The camera dives beside the hill half into the water: below the line hangs the whole giant, back down, plates and spikes like the keel of a ship; above, the two."""
    import island
    A.air("open", 1.15)
    r = island.sea(.07, (.05, .30, .24), rough=.03, w=8.)
    tk = r[0]
    wm = next(o for o in bpy.data.objects if o.name.split(".")[0] == "se").data.materials[0]
    b_ = next(x for x in wm.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b_.inputs["Alpha"].default_value = .45
    K.prim("cube", "dp", K.pbr("dp_m", (.012, .13, .10), 1., emit=(.010, .16, .12), es=.35), None, loc=(0, 13, -6), scale=(30, .1, 5.8), size=2)
    K.prim("cube", "dp", K.pbr("dp_f", (.02, .15, .11), 1.), None, loc=(0, 4, -5.5), scale=(30, 12, .1), size=2)
    SH = Ship((0, 2.8, 0), -PI / 2 + .1)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    FS = []
    q = random.Random(4)
    fm = [mat("fs%d" % i, c, .3, coat=.6) for i, c in enumerate(((.60, .30, .04), (.42, .44, .22), (.10, .30, .20)))]
    for i in range(16):
        e = K.empty("fi", (0, 0, 0))
        K.prim("uv_sphere", "fi", fm[i % 3], e, scale=(.10, .025, .045), segments=20, ring_count=12)
        K.prim("cone", "fi", fm[i % 3], e, loc=(-.11, 0, 0), rot=(0, PI / 2, 0), scale=(1, .3, 1), radius1=.045, radius2=.01, depth=.07, vertices=10)
        FS.append((e, q.uniform(0, 6), q.uniform(1.4, 2.6), q.uniform(-2.2, -.7)))
    K.light("AREA", (0, .2, -1.2), 140, (.62, 1, .78), 2.5, (0, 2.8, -.6)).visible_glossy = False
    A.key(1.2, (0, 1.8, 1.2))

    def anim(t, lt, u):
        tk(t)
        SH.set(t, .35, .6)
        tp = 1.05 + SH.R.location.z
        g = math.sin(lt * 2.2)
        z.location, z.rotation_euler = (-.40, 2.2, SH.h(-.40, 2.2) - .02), (0, 0, .25)
        zi(T, t, z, (.40, -.36, 1.06 + .04 * g, -.4, -.4), (-.26, -.28, 1.05, .3, .3), 1, yaw=.25, pitch=.10, brows=.8, blink=lt - 1.6)
        bu(T, t, lt, b, .45, 2.2, -.30, z=SH.h(.45, 2.2) - .01, look=(-.3, lerp(.2, -.7, seg(u, .4, .5))), wide=.8, brow=1, tilt=.04 * g, arms=(1.3, 1.3), blink=9)
        for e, p, r_, zz in FS:
            a = p + lt * .8
            e.location = (r_ * math.cos(a), 2.4 + .8 * math.sin(a) - .6, zz)
            e.rotation_euler = (0, 0, a + PI / 2)
        k = ease(seg(u, .25, .80))
        cam((lerp(-1.6, .5, ease(u)), lerp(-2.6, -2.9, u), lerp(1.7, .02, k)), (0, 2.4, lerp(1.3, .10, k)), 20, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_said(S, T):
    """You said it sinks like a stone! Burghi taps with the spoon on the drum of a belly: boom, boom; every blow lifts Ziad a little."""
    tk = sea(1.1)
    SH = Ship((0, 2.0, 0), -PI / 2 - .2)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    SP = Y.spoon()
    A.key(1.2, (0, 1., 1.5))

    def anim(t, lt, u):
        tk(t)
        p = (lt * 2.1) % 1
        hit = math.exp(-6 * p) * (u < .75)
        SH.set(t, .35 + .02 * hit * math.sin(p * 40))
        tp = 1.05 + SH.R.location.z
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-.62, 1.35, SH.h(-.62, 1.35) - .02 + .16 * math.sin(PI * min(1, p * 2)) * (u < .75)), (0, 0, .5)
        zi(T, t, z, (.44, -.22, 1.10 + .1 * hit, -.8, .1), (-.44, -.22, 1.10 + .1 * hit, .8, .1), 1, yaw=.3, pitch=.10, brows=.7, blink=lt - 1.)
        bu(T, t, lt, b, .35, 1.30, -.45, z=SH.h(.35, 1.30) - .01, look=(-.5, .2), wide=.4, brow=-.5, tilt=.05 * g, arms=(1.0 + .8 * seg(p, .5, 1) * (u < .75), .9), blink=lt - .8)
        bpy.context.view_layer.update()
        h_ = bpy.data.objects["b_hand.-1"].matrix_world.translation
        SP.location, SP.rotation_euler = h_, (.6, PI - .5 + .6 * seg(p, .5, 1), 0)
        cam((lerp(1., -.55, ease(u)), lerp(-1.4, -1.0, u), lerp(1.7, 1.95, u)), (-.08, 1.3, lerp(1.95, 2.02, u)), 23, roll=lerp(-.05, .05, u) + .015 * math.sin(lt * 1.2))
        return {}
    return anim


def s_gas(S, T):
    """Gases gathered in its belly, and it became like a balloon. Inside: a round hall of copper-coloured skin, light through the skin; from below bubbles rise and gather under the vault; the vault stretches."""
    K.world((.30, .12, .03), .5)
    n, m = 90, 60
    sk = K.pbr("ga_s", (.62, .24, .07), .5, coat=.5, bump=.5, bscale=6, col2=(.42, .13, .035), cscale=1.4, sss=.5)
    v = []
    for i in range(n):
        a = 2 * PI * i / (n - 1)
        for j in range(m):
            f = PI * j / (m - 1)
            v.append((3.0 * math.cos(a) * math.sin(f), 3.6 * math.sin(a) * math.sin(f), 2.0 * math.cos(f)))
    O = K.mesh("ga", v, [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)], sk, None)
    B0 = np.array(v)
    for a in np.linspace(-1.2, 1.2, 9):                                          # ribs shine through
        K.tube("ga", [(2.9 * math.sin(a) * .98, 3.4 * math.cos(a) * math.cos(f) * 0 + 2.9 * math.cos(a) * math.cos(f), 1.95 * math.sin(f)) for f in np.linspace(-1.2, 1.35, 24)], .10, K.pbr("ga_r", (.80, .46, .18), .5, sss=.5), None, taper=(.6, 1, .5))
    nb = 46
    q = np.random.default_rng(3)
    P0 = np.column_stack([q.uniform(-1.8, 1.8, nb), q.uniform(-.6, 2.6, nb), q.random(nb), q.uniform(.05, .22, nb)])
    gb = K.pbr("ga_b", (.86, .84, .46), .03, coat=1., alpha=.32, sss=.2)
    BB = [K.prim("uv_sphere", "gb", gb, None, radius=1., segments=30, ring_count=20) for _ in range(nb)]
    K.prim("cylinder", "ga", K.pbr("ga_w", (.16, .20, .035), .06, coat=1., bump=.4, bscale=4), None, loc=(0, .5, -1.25), radius=2.7, depth=.1, vertices=80)
    K.light("POINT", (0, 1.8, 1.2), 160, (1, .62, .24), .8)
    K.light("AREA", (0, -1.5, 1.0), 40, (1, .80, .46), 1.5, (0, 1.5, 0)).visible_glossy = False
    b = Y.burghi(False, False)

    def anim(t, lt, u):
        s = lerp(.92, 1.12, ease(u)) + .012 * math.sin(lt * 5)
        O.scale = (s, s, s)
        for i, o in enumerate(BB):
            f = (P0[i, 2] + lt * .32) % 1
            r_ = P0[i, 3] * (.5 + .6 * f)
            x, y = P0[i, 0] * (1 - .2 * f), P0[i, 1]
            top = 2.0 * s * math.sqrt(max(.05, 1 - (x / 3) ** 2 - (y / 3.6) ** 2)) - r_
            o.location = (x + .06 * math.sin(lt * 3 + i), y, min(top, lerp(-1.25, 2.3, ease(f))))
            sq = seg(o.location.z, top - .15, top)
            o.scale = (r_ * (1 + .25 * sq), r_ * (1 + .25 * sq), r_ * (1 - .3 * sq))
        a = math.sin(lt * 2)
        bu(T, t, lt, b, .25 + .2 * a, 1.1, .3 * a, z=lerp(-.9, .15, ease(u)), look=(.5 * a, .3), wide=.9, brow=1, tilt=.25 * a, arms=(2.3, 2.3), blink=9)
        cam((lerp(-1.2, .8, ease(u)), lerp(-2.3, -1.9, u), lerp(-.6, .2, u)), (0, 1.4, lerp(.1, .55, u)), 19, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_smell(S, T):
    """That smell! And I thought it was you. Burghi has a clothes peg on his nose; Ziad sniffs at his own armpit; a bird flies in, turns stiff and falls down."""
    tk = sea(1.1)
    SH = Ship((0, 2.0, 0), -PI / 2 - .1)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    PG = K.empty("pg", (0, 0, 0))
    wd = mat("pg_w", (.52, .32, .13), .8, bump=.5, bscale=40)
    for q in (-1, 1):
        K.prim("cube", "pg", wd, PG, loc=(q * .020, -.05, 0), rot=(0, 0, q * .10), scale=(.012, .085, .020), size=2, bevel=.004)
    K.prim("torus", "pg", Y.STEEL(), PG, loc=(0, -.04, 0), rot=(PI / 2, 0, 0), major_radius=.022, minor_radius=.004, major_segments=30)
    G_ = K.empty("gu", (0, 0, 0))
    wh = mat("gu_m", (.70, .62, .42), .8)
    K.prim("uv_sphere", "gu", wh, G_, scale=(.055, .12, .050), segments=26, ring_count=18)
    K.prim("uv_sphere", "gu", wh, G_, loc=(0, -.13, .035), radius=.040, segments=20, ring_count=14)
    K.prim("cone", "gu", mat("gu_b", (.70, .30, .03), .5), G_, loc=(0, -.19, .030), rot=(PI / 2, 0, 0), radius1=.012, radius2=.001, depth=.06, vertices=12)
    GW = []
    for q in (-1, 1):
        g_ = K.empty("gw", (0, 0, .02), G_)
        K.mesh("gu", [(0, -.05, 0), (q * .18, -.07, 0), (q * .36, .03, 0), (q * .16, .05, 0), (0, .07, 0)], [(0, 1, 2, 3, 4)], wh, g_, smooth=False)
        GW.append((g_, q))
    A.key(1.2, (0, 1., 1.6))

    def anim(t, lt, u):
        tk(t)
        SH.set(t, .45)
        tp = 1.12 + SH.R.location.z
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.55, 1.35, SH.h(-.55, 1.35) - .02), (0, 0, .35)
        k = ease(seg(u, .50, .65))
        zi(T, t, z, (.26, -.28, 1.06, -.3, .3), (lerp(-.26, -.40, k), lerp(-.28, -.18, k), lerp(1.06, 1.50, k), .3, -.2), 1, yaw=lerp(.35, -.55, k), pitch=lerp(.0, .22, k), brows=lerp(.3, .9, k), blink=lt - 1.1)
        bu(T, t, lt, b, .38, 1.30, -.30, z=SH.h(.38, 1.30) - .01, look=(lerp(.0, -.6, seg(u, .35, .45)), .1), wide=.3, brow=.7, tilt=.05 * g, arms=(1.0, 2.0 + .2 * g), blink=lt - .8)
        bpy.context.view_layer.update()
        PG.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((0, -.325, -.02))
        f = seg(u, .10, .72)
        if f < .55:
            q = f / .55
            G_.location, G_.rotation_euler = (lerp(-2.2, .05, q), 1.7, lerp(3.1, 2.75, q)), (0, 0, PI / 2)
        else:
            q = (f - .55) / .45
            G_.location, G_.rotation_euler = (.05 + .1 * q, 1.7, lerp(2.75, 1.0, q * q)), (0, PI * min(1, q * 2.5), PI / 2)
        for g_, s in GW:
            g_.rotation_euler.y = -s * (.7 * math.sin(lt * 14) if f < .55 else .9)
        cam((lerp(-.85, .55, ease(u)), lerp(-1.1, -.8, u), lerp(2.1, 2.0, u)), (-.05, 1.3, lerp(2.08, 2.05, u)), 24, roll=lerp(.05, -.05, u) + .015 * math.sin(lt * 1.2))
        return {}
    return anim


def s_sail(S, T):
    """Legs up... and the wind pushes it like a sail! From the side and far: a foot against the big sun; waves; the ship of flesh sails with foam at the bow; Ziad stands in front, scarf blowing, like a captain."""
    tk = sea(1.15, amp=.26)
    SH = Ship((0, 6.2, 0), -PI / 2, 1.45)
    BD = birds(5, 3)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    n = 260
    D_ = W.Dots(n, (.86, .90, .72), .25, "fo")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(1.2, (0, 5, 1.6))

    def anim(t, lt, u):
        X = lerp(1.8, -1.6, u)
        tk(t), BD(t, (X, 12))
        SH.E.location.x = X
        SH.set(t, .5, 1.6)
        tp = 1.22 + SH.R.location.z
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (X - .95, 6.2, SH.h(X - .95, 6.2) - .02), (0, 0, -PI / 2 + .5)
        zi(T, t, z, (.30, -.55, 1.45 + .03 * g, 0, .1), (-.26, -.20, 1.05, .6, .2), 1, yaw=-.2, pitch=-.08, brows=.4, blink=lt - 2.)
        bu(T, t, lt, b, X + .75, 5.9, -.4, z=SH.h(X + .75, 5.9) - .01, look=(-.4, .2), wide=.5, brow=.6, tilt=.12 * g, arms=(2.3 + .3 * g, 2.3 - .3 * g), blink=lt - 1.3)
        f = (r_[:, 2] + lt * .9) % 1
        D_.set(np.column_stack([X - 2.4 + 3.6 * f, 6.2 + (r_[:, 0] - .5) * (1.0 + 2.6 * f), .10 + .35 * np.sin(PI * np.minimum(1, f * 2.2)) * r_[:, 1]]), .03 * (1 - f) * r_[:, 3] + 1e-4)
        cam((lerp(-2.0, .8, ease(u)), lerp(-3.4, -2.4, u), lerp(.6, 1.3, u)), (lerp(.4, -.7, u), 6, lerp(1.4, 1.6, u)), 23, roll=lerp(.07, -.05, u) + .02 * math.sin(lt * 1.3))
        return {}
    return anim


def s_days(S, T):
    """Two days... three... where is the restaurant? Burghi scratches strokes on a claw of the giant; sun and stars rush over; he looks at a spoon with a little rain in it."""
    tk = sea(1.0)
    SH = Ship((0, 2.0, 0), -PI / 2 + .1)
    b = Y.burghi(False, False)
    z = Y.ziad((0, 0, 0), 0)
    SP = Y.spoon()
    PO = K.tube("po", [(.98, 1.30, 1.0), (.96, 1.28, 1.6), (.98, 1.30, 2.35)], .05, Y.HORN(), None, taper=(1.2, 1, .8))
    ST = [K.prim("cube", "st", Y.INK(), None, loc=(.965 - .012, 1.235, 2.18 - .11 * i), rot=(0, .15, 0), scale=(.045, .006, .010), size=2) for i in range(6)]
    A.key(1.2, (0, 1, 1.6))
    LS = [o for o in bpy.data.objects if o.type == "LIGHT"]
    L0 = [(o.data.energy, tuple(o.data.color)) for o in LS]

    def anim(t, lt, u):
        tk(t)
        SH.set(t, .55)
        tp = 1.20 + SH.R.location.z
        d = .5 + .5 * math.cos(2 * PI * 3 * u)
        for o, (e, c) in zip(LS, L0):
            o.data.energy = e * lerp(.22, 1.15, d)
            o.data.color = tuple(lerp(a, x, d) for a, x in zip((.45, .85, .80), c))
        for i, o in enumerate(ST):
            o.hide_render = u < .06 + .13 * i
        s = math.sin(lt * 6)
        k = ease(seg(u, .72, .84))
        bu(T, t, lt, b, .38, 1.15, lerp(.55, -.1, k), z=SH.h(.38, 1.15) - .01, look=(lerp(.4, -.2, k), lerp(.3, -.5, k)), wide=.4, brow=.9, tilt=.05 + .02 * s, arms=(lerp(.9, 1.6, k), lerp(1.9 + .15 * s, 1.0, k)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        SP.location, SP.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation, (.9, -.5, 0)
        z.location, z.rotation_euler = (-.62, 1.55, SH.h(-.62, 1.55) - .02), (-.12, 0, .2)
        zi(T, t, z, (.22, -.34, 1.02, .1, .5), (-.22, -.34, 1.02, -.1, .5), 1, yaw=.15 * math.sin(lt), pitch=.05, brows=.1, blink=.09 if d < .5 else 9)
        cam((lerp(-1.0, .5, ease(u)), lerp(-1.2, -.9, u), lerp(1.9, 2.05, u)), (.12, 1.3, lerp(1.95, 2.02, u)), 23, roll=lerp(-.05, .05, u) + .015 * math.sin(lt * 1.2))
        return {}
    return anim


def s_closed(S, T):
    """Beneath us. But it is closed. Dive: under the ship swims a long sea reptile with paddles and teeth, twice as long as a boat, looks up at Burghi's wheel, and swims on."""
    tick = D.deep(1.15, "green")
    SH = Ship((.2, 4.6, 2.35), -PI / 2 + .2, 1.2)
    E = K.empty("pls", (0, 0, 0))
    sk = mat("pl_s", (.10, .24, .15), .45, coat=.5, bump=.4, bscale=14, col2=(.05, .13, .09), cscale=3)
    be = mat("pl_v", (.62, .60, .36), .6)
    BODY = K.tube("pl", [(0, -3.0, 0)] * 20, .52, sk, E, [.30, .34, .28, .26, .28, .32, .40, .55, .78, .95, 1.0, 1.0, .95, .85, .70, .52, .38, .26, .16, .05])
    H = K.empty("ph", (0, 0, 0), E)
    K.prim("uv_sphere", "pl", sk, H, loc=(0, -.12, .02), scale=(.16, .34, .12), segments=40, ring_count=26)
    JW = K.empty("pj", (0, .05, -.05), H)
    K.prim("uv_sphere", "pl", be, JW, loc=(0, -.17, -.02), scale=(.13, .30, .055), segments=36, ring_count=20)
    iv = Y.CREAM()
    for q in (-1, 1):
        for i in range(8):
            a = -.05 - .045 * i
            w_ = .145 * math.sqrt(max(.05, 1 - ((a + .12) / .36) ** 2))
            K.prim("cone", "pl", iv, H, loc=(q * w_, a, -.055), rot=(PI, 0, 0), radius1=.011, radius2=.001, depth=.07, vertices=10)
            K.prim("cone", "pl", iv, JW, loc=(q * w_ * .85, a - .07, .035), radius1=.010, radius2=.001, depth=.06, vertices=10)
        K.prim("uv_sphere", "pl", K.pbr("h_ey", (.9, .55, .06), .1, coat=1., emit=(1, .55, .04), es=.9), H, loc=(q * .125, -.10, .085), radius=.030, segments=20, ring_count=14)
        K.prim("uv_sphere", "pl", Y.INK(), H, loc=(q * .142, -.112, .092), radius=.017, segments=16, ring_count=10)
    FN = []
    for y, l in ((-.35, 1.15), (1.05, .95)):
        for q in (-1, 1):
            e = K.empty("pf", (q * .42, y, -.10), E)
            P = [(q * l * f, .20 * math.sin(PI * f ** .7) * s + .28 * f * f, 0) for s in (-1, 1) for f in np.linspace(0, 1, 14)[::-s]]
            K.mesh("pl", P, [tuple(range(28))], sk, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .05
            FN.append((e, q, y))
    b = Y.burghi(False, False)
    BB = Q.bubbles(60, ((-3, 3), (0, 6), (-2, 3)), 4)
    K.light("AREA", (0, 1.5, 2.2), 260, (.75, 1, .72), 2.5, (0, 4, 0)).visible_glossy = False

    def anim(t, lt, u):
        if callable(tick):
            tick(t)
        BB(t)
        SH.set(t, .5)
        x = lerp(-3.4, 2.0, u)
        E.location, E.rotation_euler = (x, 3.6, .35 + .10 * math.sin(lt)), (-.06, .10 * math.sin(lt * .9), PI / 2 + .10)
        up = math.sin(PI * seg(u, .30, .75))
        pt = []
        for i in range(20):
            f = i / 19
            y = lerp(-2.9, 2.7, f)
            nk = 1 - seg(f, 0, .38)
            pt.append((.16 * math.sin(lt * 2.2 - f * 5) * (nk + seg(f, .7, 1)), y, .55 * up * nk ** 1.6 + .05 * math.sin(lt * 2 - 4 * f)))
        A.pts(BODY, pt)
        H.location = pt[0]
        H.rotation_euler = (-.55 * up, 0, .15 * math.sin(lt * 2.2))
        JW.rotation_euler.x = .10 + .25 * up
        for e, q, y in FN:
            e.rotation_euler = (.35 * math.sin(lt * 2.4 + y), q * (.25 + .55 * math.sin(lt * 2.4 + y + .8)), 0)
        bu(T, t, lt, b, .75, 4.1, .2, z=2.05, look=(0, -.3), wide=1, arms=(.9, .9), blink=9)
        cam((lerp(-1.6, .7, ease(u)), lerp(-1.8, -1.2, u), lerp(-.5, .1, u)), (lerp(-.9, .4, u), 3.8, lerp(.85, 1.05, u)), 21, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_when(S, T):
    """When do we arrive? Burghi, sun-tired, chin on the edge of a great foot, one claw drums; seven strokes stand behind him; a small crab does the same on its own stone."""
    tk = sea(1.1)
    SH = Ship((0, 2.0, 0), -PI / 2 - .3)
    b = Y.burghi(False, False)
    CB = K.empty("cb", (-.45, .95, 1.42))
    cm = mat("cb_m", (.60, .15, .025), .35, coat=.8)
    K.prim("uv_sphere", "cb", cm, CB, scale=(.085, .06, .045), segments=26, ring_count=18)
    for q in (-1, 1):
        K.tube("cb", [(q * .025, -.03, .03), (q * .03, -.04, .085)], .006, cm, CB)
        K.prim("uv_sphere", "cb", Y.INK(), CB, loc=(q * .03, -.045, .095), radius=.013, segments=14, ring_count=10)
        for i in range(3):
            K.tube("cb", [(q * .06, -.02 + .025 * i, 0), (q * .12, -.03 + .035 * i, .03), (q * .145, -.03 + .04 * i, -.045)], .008, cm, CB, [1.2, .9, .3])
    CL = [K.empty("cl", (q * .075, -.05, .01), CB) for q in (-1, 1)]
    for e, q in zip(CL, (-1, 1)):
        K.prim("uv_sphere", "cb", cm, e, loc=(q * .035, -.03, .01), scale=(.030, .040, .022), segments=18, ring_count=12)
    A.key(1.2, (0, .9, 1.6))

    def anim(t, lt, u):
        tk(t)
        SH.set(t, .62)
        tp = 1.25 + SH.R.location.z
        d = max(0, math.sin(lt * 7))
        bu(T, t, lt, b, .15, 1.10, -.10, z=SH.h(.15, 1.10) - .01, look=(-.1, -.25), wide=.0, brow=.5, tilt=.16, nod=.14, arms=(1.0 + .18 * d, .8), blink=lt - .9)
        CB.location.z = SH.h(CB.location.x, CB.location.y) + .03
        CB.rotation_euler = (0, .12, .3)
        for e, q in zip(CL, (-1, 1)):
            e.rotation_euler.x = -.6 * (d if q > 0 else .2)
        cam((lerp(-1.1, .15, ease(u)), lerp(-.75, -.45, u), lerp(1.75, 2.0, u)), (lerp(-.12, .02, u), 1.1, lerp(1.82, 1.95, u)), 25, roll=lerp(-.05, .05, u) + .015 * math.sin(lt * 1.2))
        return {}
    return anim


def s_week(S, T):
    """About a week it stayed afloat. And the balloon grows... and grows. Ziad slowly rises on the belly, he does not notice; when he does, he stands on the top of a drum-tight ball and rows with his arms."""
    tk = sea(1.1)
    SH = Ship((0, 2.4, 0), -PI / 2 + .1, 1.35)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.2, (0, 1.4, 1.8))
    BD = birds(3, 5)

    def anim(t, lt, u):
        tk(t), BD(t)
        k = lerp(.45, 1.12, ease(seg(u, .25, .95)))
        SH.set(t, k)
        tp = 1.02 + 1.35 * (-.31 + .52 * k * .95) + SH.R.location.z + .28
        w_ = seg(u, .60, .75)
        s = math.sin(lt * 8)
        g = math.sin(lt * 2.2)
        z.location, z.rotation_euler = (0, 2.05, SH.h(0, 2.05) - .02), (.0, .08 * s * w_, .05)
        zi(T, t, z, (lerp(.42, .62, w_), lerp(-.38, -.12, w_), lerp(1.20 + .05 * g, 1.42 + .14 * s, w_), -.6, .1), (lerp(-.42, -.62, w_), lerp(-.38, -.12, w_), lerp(1.20 - .05 * g, 1.42 - .14 * s, w_), .6, .1), 1, yaw=.15 * g * (1 - w_), pitch=lerp(.0, .28, w_), brows=lerp(.5, 1, w_), blink=lt - 2.2)
        cam((lerp(-2.1, 1.1, ease(u)), lerp(-3.0, -2.7, u), lerp(1.2, 1.5, u)), (0, 2.1, lerp(1.45, 1.75, u)), 21, roll=lerp(-.06, .05, u) + .015 * math.sin(lt * 1.2))
        return {}
    return anim


def s_grows(S, T):
    """And what happens to a balloon that grows? Burghi blows up a leaf bag with great pleasure, big, bigger; it stands before his whole face; creak..."""
    tk = sea(1.05)
    SH = Ship((0, 2.2, 0), -PI / 2 + .2, 1.35)
    b = Y.burghi(False, False)
    BL = K.prim("uv_sphere", "ba", K.pbr("ba_m", (.22, .36, .05), .25, coat=.8, sss=.4, bump=.3, bscale=9, col2=(.12, .24, .03), cscale=3), None, segments=60, ring_count=40)
    TI = K.prim("cone", "ba", K.pbr("ba_m", (.22, .36, .05), .25, coat=.8, sss=.4, bump=.3, bscale=9, col2=(.12, .24, .03), cscale=3), None, radius1=.05, radius2=.012, depth=.07, vertices=20)
    A.key(1.3, (0, 1., 1.9))

    def anim(t, lt, u):
        tk(t)
        SH.set(t, 1.12, .7)
        tp = 1.02 + 1.35 * (-.31 + .52 * 1.12 * .95) + SH.R.location.z + .24
        p = abs(math.sin(lt * 4))
        r_ = lerp(.05, .30, ease(seg(u, .35, .95))) * (1 + .05 * p)
        bu(T, t, lt, b, 0, 1.55, 0, z=SH.h(0, 1.55) - .01, look=(0, lerp(.2, -.1, u)), wide=.5 + .3 * p, brow=.8, tilt=.03 * math.sin(lt * 2), arms=(1.75, 1.75), blink=lt - .8)
        bpy.context.view_layer.update()
        M_ = bpy.data.objects["b_head"].matrix_world
        BL.location = M_ @ Vector((0, -.36 - r_, -.14))
        BL.scale = (r_, r_ * 1.05, r_ * 1.02)
        TI.location, TI.rotation_euler = M_ @ Vector((0, -.35, -.14)), (PI / 2, 0, 0)
        BL.hide_render = TI.hide_render = u < .33
        cam((lerp(-.95, -.40, ease(u)), lerp(-.55, -.45, u), lerp(2.35, 2.25, u)), (.02, 1.4, lerp(2.42, 2.45, u)), 25, roll=lerp(.05, -.05, u) + .015 * math.sin(lt * 1.2))
        return {}
    return anim


def s_spoon(S, T):
    """Do not... move... the spoon. Ziad, frozen, only his lips; the spoon stands on its handle on the drum-tight belly, leans, sways; behind it Burghi with eyes like plates."""
    tk = sea(.95)
    SH = Ship((0, 2.4, 0), -PI / 2, 1.35)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    SP = Y.spoon()
    A.key(1.2, (0, 1.2, 1.9))

    def anim(t, lt, u):
        tk(t)
        SH.set(t, 1.15, .5)
        tp = 1.02 + 1.35 * (-.31 + .52 * 1.15 * .95) + SH.R.location.z + .24
        g = .008 * math.sin(lt * 18)
        z.location, z.rotation_euler = (-.55, 1.85, SH.h(-.55, 1.85) - .02), (0, 0, .4)
        zi(T, t, z, (.46, -.34, 1.02 + g, -.7, -.6), (-.44, -.28, 1.04 - g, .7, -.6), 1, yaw=.15, pitch=.22, brows=1., blink=9)
        bu(T, t, lt, b, .48, 1.80, -.45, z=SH.h(.48, 1.80) - .01, look=(-.5, -.5), wide=1, brow=1, tilt=g, arms=(1.8 + g, 1.8 - g), blink=9)
        SP.location, SP.rotation_euler = (.03, 1.25, SH.h(.03, 1.25) + .12), (.08 * math.sin(lt * 2.1), .12 * math.sin(lt * 2.9) * lerp(.4, 1.3, u), 0)
        cam((lerp(.45, -.28, ease(u)), lerp(-.75, -.25, u), lerp(2.0, 2.15, u)), (0, 1.6, lerp(2.10, 2.12, u)), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_tick(S, T):
    """Tick. Near and slow: the point of the handle; the spoon tips over, over, over, and touches the skin with its edge."""
    tk = sea(.95)
    sk = K.pbr("ti_s", (.72, .50, .26), .5, bump=.7, bscale=22, col2=(.56, .34, .15), cscale=7, sss=.2)
    n, m = 90, 50
    v = [(1.6 * math.sin(f) * math.cos(a), 1.4 + 1.6 * math.sin(f) * math.sin(a), .55 + 1.05 * math.cos(f)) for a in np.linspace(0, 2 * PI, n + 1)[:-1] for f in np.linspace(.001, 1.6, m)]
    BL = K.mesh("ti", v, [(i * m + j, i * m + j + 1, ((i + 1) % n) * m + j + 1, ((i + 1) % n) * m + j) for i in range(n) for j in range(m - 1)], sk, None)
    SP = Y.spoon()
    A.key(1.2, (0, 1.2, 1.7))

    def anim(t, lt, u):
        tk(t)
        f = seg(u, .20, .78)
        a = 1.50 * f * f + .06 * math.sin(lt * 7) * (1 - f)
        SP.location = (-.18 + .26 * math.sin(a), 1.25, 1.60 + .26 * math.cos(a))
        SP.rotation_euler = (0, a, 0)
        d = math.exp(-6 * max(0, u - .78) * 2) * (u > .78)
        BL.scale = (1 + .012 * d * math.sin(lt * 60), 1, 1 - .02 * d * math.sin(lt * 60))
        cam((lerp(-.75, .05, ease(u)), lerp(-.35, -.05, u), lerp(1.95, 1.85, u)), (lerp(-.12, .12, u), 1.25, lerp(1.78, 1.70, u)), 30, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_fell(S, T):
    """It fell by itself! Burghi, both arms up; under him the belly trembles faster and faster, legs of the giant rattle; both rise into the air a hand's width; white."""
    tk = sea(1.05)
    SH = Ship((0, 2.4, 0), -PI / 2, 1.35)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(False, False)
    A.key(1.3, (0, 1.2, 1.9))
    L1 = K.light("POINT", (0, 1.9, 1.35), 0, (1, .82, .42), .4)

    def anim(t, lt, u):
        tk(t)
        j = seg(u, .2, 1.) ** 2
        q = .03 * j * math.sin(lt * 70)
        SH.set(t, 1.15 + .12 * j + q, .5)
        tp = 1.02 + 1.35 * (-.31 + .52 * (1.15 + .12 * j) * .95) + SH.R.location.z + .24
        L1.data.energy = 900 * seg(u, .84, 1.) ** 2
        z.location, z.rotation_euler = (-.55, 1.85, SH.h(-.55, 1.85) - .02 + abs(q) * 3 + .30 * seg(u, .88, 1)), (0, q * 2, .3)
        zi(T, t, z, (.50, -.20, 1.40 + q, -.6, .2), (-.50, -.20, 1.40 - q, .6, .2), 1, yaw=.2, pitch=.1, brows=1., blink=9)
        bu(T, t, lt, b, .42, 1.75, -.15, z=SH.h(.42, 1.75) - .01 + abs(q) * 4 + .35 * seg(u, .88, 1), look=(-.4 * math.sin(lt * 3), .1), wide=1, brow=1, tilt=q * 3, arms=(2.6, 2.6), blink=9)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.0, -.7, u), lerp(1.9, 2.1, u) + q * .5), (-.02, 1.7, lerp(2.18, 2.28, u) + q * .5), 23, roll=lerp(.05, -.06, u) + q * .4)
        return {}
    return anim
