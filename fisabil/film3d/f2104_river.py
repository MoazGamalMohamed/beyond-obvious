"""FILM 21, scene 4: a river of gold.

Lines: 0 B Ziad! Why are we inside the employee? | 1 Z to see how he walks without legs (a slow heart; the river turns) | 2 B this river runs forward! | 3 Z wait... and now it comes back! | 4 B he forgot something at home! | 5 Z no. His wall squeezes and lets go, so it pushes the river here, then there |
6 B and what are these lamps? | 7 Z these are nuclei. Our cell has one in it, and he has thousands! | 8 B and when does he arrive at work? | 9 Z he gets one centimetre further in an hour, and if he hurries, four! | 10 B that is faster than the post office! | 11 Z and if he finds food, he beats faster, so the river runs towards it | 12 B I too run towards the kitchen!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
SOURCES = [(5, 5, "PBS NOVA"), (7, 7, "CNRS"), (9, 9, "CNRS"), (11, 11, "PBS NOVA")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_enter)), dict(t0=w(0) - .3, f=live(s_why)), dict(t0=w(1) - .3, f=live(s_legs)), dict(t0=e(1) + .15, f=live(s_turn)), dict(t0=w(2) - .3, f=live(s_forward)), dict(t0=w(3) - .3, f=live(s_back)), dict(t0=w(4) - .3, f=live(s_forgot)),
            dict(t0=w(5) - .3, f=live(s_squeeze)), dict(t0=w(6) - .3, f=live(s_lamps)), dict(t0=w(7) - .3, f=live(s_nuclei)), dict(t0=w(8) - .3, f=live(s_when)), dict(t0=w(9) - .3, f=live(s_centimetre)), dict(t0=w(10) - .3, f=live(s_post)), dict(t0=w(11) - .3, f=live(s_food)), dict(t0=w(12) - .3, f=live(s_kitchen))]


def inside(look=1.):
    K.world((.055, .026, .006), 1)
    H_.gradient((0, 90, 0), (90, 60), [(0, (.30, .10, .01)), (.5, (1., .52, .08)), (1, (.40, .14, .01))], 1.)
    A.key(1.1 * look, (0, .4, 1.1))


def crew(rot=0.):
    """Both on the raft; returns (raft, burghi, ziad, put(t, lt, V, x, y, s))."""
    r = Y.raft(1.55)
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)

    def put(t, V_, x=0., y=.6, s=0., k=1.):
        h = float(V_.h(x, y, t, s, k))
        r.location = (x, y, h + .02)
        r.rotation_euler = (.05 * math.sin(t * 1.3), .045 * math.sin(t * 1.7 + 1), rot)
        return h + .14
    return r, b, z, put


def s_enter(S, T):
    """A tunnel of amber, alive: folds, a slow river of gold with lamps in it; from the bend comes an oat flake as a raft with two small figures and one lantern."""
    inside(.7)
    V_ = Y.Vein(3., -6, 42)
    r, b, z, put = crew(.2)
    LN = K.prim("uv_sphere", "ln", Y.AMB(), None, radius=.07, segments=24, ring_count=14)
    LL = K.light("POINT", (0, 0, 0), 60, (1, .74, .40), .08)

    def anim(t, lt, u):
        s = -lt * 2.2
        V_.set(t, s)
        y = lerp(11., 5.2, u)
        x = float(V_.cx(y)) - .1
        h = put(t, V_, x, y, s)
        bu(T, t, lt, b, x - .52, y - .05, .1, z=h, look=(.5 * math.sin(lt * 2), .4), wide=.8, brow=.3, tilt=.06 * math.sin(lt * 2), arms=(.6, 1.9), blink=lt - 1.)
        z.location, z.rotation_euler = (x + .48, y + .1, h), (0, 0, -.1)
        zi(T, t, z, None, None, 0, yaw=.3 * math.sin(lt), blink=lt - .6)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, -.10))
        LN.location, LL.location = c, c + Vector((0, -.15, 0))
        cam((lerp(1.2, .3, u), -2.6 + 1.2 * u, lerp(1.9, 1.0, ease(u))), (lerp(-.3, .1, u), 5., lerp(.4, .8, u)), 22, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_why(S, T):
    """Why are we inside the employee? Burghi clings to the edge of the raft in a swimming ring; a golden drop falls on his cap."""
    inside()
    V_ = Y.Vein(3., -8, 30, lamps=30)
    r, b, z, put = crew(-.1)
    RG = K.prim("torus", "rg", Y.RUST(), bpy.data.objects["b_body"], loc=(0, 0, .16), major_radius=.36, minor_radius=.095, major_segments=80, minor_segments=24)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        K.prim("torus", "rg", A.CREAM(), bpy.data.objects["b_body"], loc=(.36 * math.cos(a), .36 * math.sin(a), .16), rot=(PI / 2, 0, a), major_radius=.085, minor_radius=.030, major_segments=40)
    DP = K.prim("uv_sphere", "dp", Y.SLIME(), None, segments=30, ring_count=18)

    def anim(t, lt, u):
        s = -lt * 1.6
        V_.set(t, s)
        h = put(t, V_, 0, .6, s)
        q = math.sin(lt * 6)
        f = seg(u, .45, .56)
        bu(T, t, lt, b, -.30, .50, .15, z=h, look=(.5, .1 + .8 * seg(u, .4, .5)), wide=1., brow=-1, tilt=.06 * q, nod=.12 * math.sin(PI * seg(u, .56, .64)), arms=(1.3 + .2 * q, 1.5 - .2 * q), shake=.4, blink=lt - .3)
        z.location, z.rotation_euler = (.62, .80, h), (0, 0, -.45)
        zi(T, t, z, None, (-.36, -.26, 1.12, -.4, .4), ease(seg(u, .5, .7)), yaw=-.25, brows=.6, blink=lt - 1.)
        DP.location = (-.27, .47, lerp(h + 2.6, h + 1.30, f ** 2))
        g = .055 * (1 - seg(u, .9, 1) * .2)
        DP.scale = (g, g, g * 1.5) if f < 1 else (g * 1.9, g * 1.9, g * .5)
        cam((lerp(1.1, -.6, ease(u)), lerp(-2.0, -1.8, u), h + lerp(1.4, 1.0, u)), (.08, .6, h + lerp(.80, .88, u)), 23, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_legs(S, T):
    """To see how he walks without legs. Ziad lies on the front of the raft with one hand in the gold; grains stream round his fingers."""
    inside()
    V_ = Y.Vein(3., -8, 30, seed=2)
    r, b, z, put = crew(.4)

    def anim(t, lt, u):
        s = lt * 1.5 * (1 - ease(seg(u, .75, 1)))
        V_.set(t, s)
        h = put(t, V_, 0, .7, s)
        z.location, z.rotation_euler = (.05, .35, h - .42), (.0, 0, .55)
        q = math.sin(lt * 2)
        zi(T, t, z, (.46, -.42, .92 + .02 * q, .7, .3), (-.34, -.24, 1.24 + .03 * q, -.8, .5), ease(seg(u, .0, .15)), yaw=.2 - .35 * seg(u, .5, .65), pitch=.12 - .1 * seg(u, .5, .65), brows=.7, blink=lt - 1.3)
        bu(T, t, lt, b, -.70, 1.0, .35, z=h, look=(.6, -.5), wide=.5, brow=-.4, tilt=.05 * q, arms=(.5, .5), blink=lt - 2.)
        cam((lerp(-.7, .9, ease(u)), lerp(-1.9, -1.7, u), h + lerp(.75, 1.1, u)), (.08, .5, h + lerp(.55, .62, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_turn(S, T):
    """The river slows, stands still like glass, all the lamps hang; one deep beat goes through the wall; then everything starts to run the other way."""
    inside(.8)
    V_ = Y.Vein(3., -8, 42, lamps=60, grains=1400)
    r, b, z, put = crew(.0)

    def anim(t, lt, u):
        s = 3.2 * math.sin(PI * (.25 + .62 * u))
        V_.set(t, s, 1. + 1.4 * math.sin(PI * seg(u, .30, .60)))
        h = put(t, V_, .1, 3.2 + .3 * s, s)
        y = 3.2 + .3 * s
        bu(T, t, lt, b, -.42, y, .0, z=h, look=(.8 * math.cos(PI * u), 0), wide=.8, brow=-.5, tilt=.10 * math.sin(lt * 2.), arms=(.8, .8), blink=lt - .7)
        z.location, z.rotation_euler = (.55, y + .1, h), (0, 0, 0)
        zi(T, t, z, None, None, 0, yaw=.5 * math.cos(PI * u), brows=1., blink=lt - 1.)
        cam((lerp(-1.4, 1.3, ease(u)), lerp(-1.6, -1.3, u), lerp(1.8, .75, u)), (0, 3.5, lerp(.2, .75, u)), 21, roll=lerp(-.12, .12, u))
        return {}
    return anim


def s_forward(S, T):
    """This river runs forward! Fast: the raft shoots towards us, Burghi at the bow like a captain, one arm out; the walls fly by."""
    inside()
    V_ = Y.Vein(3., -8, 40, seed=3, grains=1300)
    r, b, z, put = crew(.0)

    def anim(t, lt, u):
        s = -lt * 6.5
        V_.set(t, s, 1.2)
        q = math.sin(lt * 5)
        h = put(t, V_, .06 * q, lerp(2.2, .9, u), s, 1.2) + .03 * q
        y = lerp(2.2, .9, u)
        bu(T, t, lt, b, -.05, y - .25, .10, z=h, look=(0, .3), wide=.6, brow=1., nod=-.10, tilt=.08 * q, arms=(2.2, .4), blink=lt - .8)
        z.location, z.rotation_euler = (.72, y + .55, h), (0, 0, -.2)
        zi(T, t, z, (.40, -.10, 1.30, -.7, 0), (-.40, -.10, 1.30, -.7, 0), 1, yaw=-.2, brows=1., blink=lt - .5)
        cam((lerp(-.9, .5, u), lerp(-2.0, -1.6, u), h + lerp(.55, .95, u)), (.10, y, h + .88), 22, roll=lerp(-.10, .08, u) + .015 * q)
        return {}
    return anim


def s_back(S, T):
    """Wait... and now it comes back! The raft brakes, Burghi falls against Ziad; lamps and grains sweep past to the back; Ziad points where it goes."""
    inside()
    V_ = Y.Vein(3., -8, 40, seed=3, grains=1300)
    r, b, z, put = crew(.0)

    def anim(t, lt, u):
        k = seg(u, .30, .46)
        s = -4 + 2.4 * math.exp(-lt * 2) + (lt - .38 * (T.w(4) - T.w(3))) * 5.5 * ease(k) * (u > .3)
        V_.set(t, s, 1.2)
        jerk = math.sin(PI * seg(u, .32, .55))
        y = lerp(.9, 2.0, ease(seg(u, .4, 1)))
        h = put(t, V_, 0, y, s, 1.2)
        q = math.sin(lt * 5)
        bu(T, t, lt, b, -.42 + .30 * jerk, y - .15 + .2 * jerk, .2, z=h, look=(-.7, 0), wide=1., brow=-1, tilt=.34 * jerk + .04 * q, arms=(1.6 * jerk + .6, 2.4 * jerk + .4), blink=lt - 1.)
        z.location, z.rotation_euler = (.60, y + .15, h), (0, .10 * jerk, -.25)
        a = ease(seg(u, .5, .62))
        zi(T, t, z, (.30, -.34, 1.30, -1.3, .6), (lerp(-.34, -.50, a), lerp(-.30, -.05, a), 1.28, lerp(-1.2, -.1, a), lerp(.6, .1, a)), ease(seg(u, .02, .12)), yaw=-.35 * a, brows=.9, blink=lt - .4)
        cam((lerp(.9, -.7, ease(u)), lerp(-1.9, -1.5, u), h + lerp(1.2, .85, u)), (.10, y, h + .92), 23, roll=lerp(.05, -.08, u) + .06 * jerk)
        return {}
    return anim


def s_forgot(S, T):
    """He forgot something at home! Burghi looks back over his shoulder with his claw at his brow; a house key floats by on the gold, and a tiny umbrella."""
    inside()
    V_ = Y.Vein(3., -8, 40, seed=4)
    r, b, z, put = crew(.2)
    z.location = (0, -30, 0)
    KY = K.empty("ky", (0, 0, 0))
    K.prim("torus", "ky", Y.GOLD(), KY, loc=(0, 0, 0), major_radius=.10, minor_radius=.026, major_segments=50)
    K.tube("ky", [(.10, 0, 0), (.25, 0, 0), (.42, 0, 0)], .022, Y.GOLD(), KY)
    for x in (.34, .41):
        K.prim("cube", "ky", Y.GOLD(), KY, loc=(x, -.05, 0), scale=(.018, .045, .014), size=2, bevel=.004)
    UM = I.Chute(None, .26, .0, 8, (0, 0, 0), 5)
    K.tube("us", [(0, 0, -.30), (0, 0, .0), (0, 0, .24)], .012, A.WOOD(), UM.E)

    def anim(t, lt, u):
        s = lt * 2.2
        V_.set(t, s)
        q = math.sin(lt * 3)
        h = put(t, V_, 0, .6, s)
        bu(T, t, lt, b, .0, .55, lerp(1.0, .15, ease(seg(u, .45, .65))), z=h, look=(-.4, .1), wide=.4, brow=1., tilt=.08 * q, nod=.04 * q, arms=(1.3, 2.55), blink=lt - 1.2)
        for E, x, y0, sp in ((KY, -.95, -.5, 1.1), (UM.E, .95, -.9, 1.3)):
            y = y0 + sp * lt * .8
            E.location = (x, y, float(V_.h(x, y, t, s)) + (.10 if E is KY else .16))
        KY.rotation_euler = (.5 + .2 * q, .1, lt * .6)
        UM.E.rotation_euler = (2.7 + .1 * q, .1, lt * .5)
        cam((lerp(-1.0, .7, ease(u)), lerp(-1.9, -1.7, u), h + lerp(1.3, .9, u)), (.0, .55, h + lerp(.66, .74, u)), 24, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_squeeze(S, T):
    """His wall squeezes and lets go. Seen from outside: a glass clear vein, a ring of squeeze runs along it, the gold inside sloshes left, then right; Ziad presses it with both hands like a tube of paste."""
    A.air("plain", 1.3)
    A.ground((60, 60), 16, .02, 3, Y.AGAR())
    n, m = 150, 44
    f = [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(n - 1) for i in range(m)]
    W_ = K.mesh("ov", np.zeros((n * m, 3)), f, K.pbr("y_ov", (.80, .50, .10), .06, coat=1., alpha=.34, sss=.1), None)
    I_ = K.mesh("iv", np.zeros((n * m, 3)), f, Y.SLIME(), None)
    x = np.linspace(-6, 6, n)
    a = np.arange(m) * 2 * PI / m
    g = 260
    q = np.random.default_rng(3)
    G = W.Dots(g, (1, .36, .04), 1.4, "gr")
    gx, ga, gr = q.uniform(-6, 6, g), q.uniform(0, 6.28, g), np.sqrt(q.uniform(0, 1, g))
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.3, (0, .6, 1.1))

    def anim(t, lt, u):
        ph = lt * 1.9
        sq = 1 - .30 * np.exp(-((np.mod(x + 6 - ph * 1.5, 12) - 6) / 1.1) ** 2) - .12 * np.sin(x * .6 - ph)
        R0 = .46 * sq
        cy, cz = 1.0 + .10 * np.sin(x * .7), .92 + .05 * np.sin(x * .9 + 1)
        for o, k in ((W_, 1.), (I_, .74)):
            P = np.stack([np.repeat(x[:, None], m, 1), cy[:, None] + k * R0[:, None] * np.cos(a)[None], cz[:, None] + k * R0[:, None] * np.sin(a)[None]], -1)
            A.put(o, P.reshape(-1, 3))
        sl = 1.5 * math.sin(ph * .9)
        xx = np.mod(gx + sl * (1.2 - gr ** 2) + 6, 12) - 6
        r = np.interp(xx, x, R0) * .84 * np.maximum(gr, .90)
        G.set(np.column_stack([xx, np.interp(xx, x, cy) - np.abs(r * np.cos(ga)), np.interp(xx, x, cz) + r * np.sin(ga)]), .018)
        z.location, z.rotation_euler = (.0, 1.95, 0), (0, 0, .0)
        p = .5 + .5 * math.sin(ph * 1.5)
        zi(T, t, z, (.34, -.52, 1.40 - .05 * p, .3, .6), (-.34, -.52, 1.40 - .05 * (1 - p), .3, .6), ease(seg(u, .02, .1)), yaw=.35 * math.sin(ph * .9), pitch=.08, brows=.6, blink=lt - 1.9)
        cam((lerp(-1.6, 1.4, ease(u)), lerp(-1.9, -1.6, u), lerp(1.15, 1.55, u)), (lerp(-.3, .25, u), 1.2, lerp(1.10, 1.14, u)), 23, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_lamps(S, T):
    """And what are these lamps? Burghi tries to put one of the floating lamps under his arm; it slips out like soap and lands on his head."""
    inside()
    V_ = Y.Vein(3., -8, 36, seed=5, lamps=70)
    r, b, z, put = crew(.1)
    z.location = (0, -30, 0)
    E = K.empty("n1", (0, 0, 0))
    K.prim("uv_sphere", "nu", K.pbr("y_nu", (1, .40, .06), .15, coat=1., alpha=.45, emit=(1, .30, .02), es=.35), E, radius=1, segments=50, ring_count=30)
    K.prim("uv_sphere", "nu", K.pbr("y_nk", (1, .66, .24), .4, emit=(1, .58, .16), es=2.6), E, loc=(.1, 0, .05), radius=.42, segments=30, ring_count=18)
    L_ = K.light("POINT", (0, 0, 0), 26, (1, .66, .26), .2)

    def anim(t, lt, u):
        s = -lt * 1.2
        V_.set(t, s)
        q = math.sin(lt * 5)
        h = put(t, V_, 0, .6, s)
        k = seg(u, .55, .80)
        up = ease(seg(u, .82, .95))
        bu(T, t, lt, b, .0, .60, .08, z=h, look=(.3 * q * (1 - k), -.4 + 1.3 * k), wide=.4 + .6 * k, brow=1. - 1.6 * k, nod=.10 - .16 * k, tilt=.08 * q * (1 - k), arms=(1.5 + .8 * k, 1.5 + .8 * k), blink=lt - .8)
        bpy.context.view_layer.update()
        c, d = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        g = (c + d) / 2 + Vector((.05 * q, -.10, .02))
        tp = Vector((0, .55, h + 1.42))
        p = g.lerp(tp, ease(k)) + Vector((0, -.25 * math.sin(PI * k), .75 * math.sin(PI * k)))
        E.location, E.scale = p, (.17 * (1 + .10 * q * (1 - k)), .17, .17 * (1 - .10 * q * (1 - k) - .22 * math.sin(PI * up)))
        L_.location = p + Vector((0, -.22, 0))
        cam((lerp(.9, -.5, ease(u)), lerp(-1.6, -1.8, u), h + lerp(.85, 1.15, u)), (.0, .55, h + lerp(.72, .95, u)), 25, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_nuclei(S, T):
    """These are nuclei. Our cell has one; he has thousands. Ziad holds a small clear ball with one lamp; behind him the whole tunnel fills with them up to the ceiling."""
    inside(.9)
    V_ = Y.Vein(3., -8, 40, seed=6, lamps=20)
    r, b, z, put = crew(.1)
    b.location = (0, -30, 0)
    n = 1500
    q = np.random.default_rng(4)
    a, rr, yy, z0 = q.uniform(0, 6.28, n), np.sqrt(q.uniform(.02, 1, n)) * 2.6, q.uniform(2.2, 34, n), q.uniform(0, 6.28, n)
    ND = W.Dots(n, (1, .50, .10), 2.0, "nd")
    CE = K.empty("ce", (0, 0, 0))
    K.prim("uv_sphere", "ce", K.pbr("y_ce1", (.50, .80, .62), .04, coat=1., alpha=.30), CE, radius=.165, segments=50, ring_count=30)
    K.prim("uv_sphere", "ce", K.pbr("y_nk", (1, .66, .24), .4, emit=(1, .58, .16), es=2.6), CE, loc=(.02, 0, .01), radius=.050, segments=24, ring_count=14)

    def anim(t, lt, u):
        s = lt * .8
        V_.set(t, s)
        h = put(t, V_, 0, .6, s)
        W_ = T.lines[7]["words"]
        k = ease(seg(t, W_[-3]["t0"] - .3, W_[-1]["t1"]))
        on = np.clip(k * 40 - (yy - 2.2), 0, 1)
        ND.set(np.column_stack([V_.cx(yy) + rr * np.cos(a + .1 * np.sin(lt + z0)), yy + .3 * np.sin(lt * .8 + z0), .85 + .84 * rr * np.sin(a) + .08 * np.sin(lt * 1.6 + z0)]), (.055 + .035 * np.sin(z0 * 7)) * on + 1e-6)
        z.location, z.rotation_euler = (-.30, .55, h), (0, 0, .15)
        p = math.sin(lt * 2.2)
        w = ease(seg(t, W_[-3]["t0"] - .3, W_[-2]["t0"]))
        zi(T, t, z, (.26, -.40, 1.28 + .02 * p, .1, .9), (lerp(-.34, -.52, w), lerp(-.22, -.05, w), lerp(1.05, 1.42, w), lerp(-.2, -.8, w), .2), ease(seg(u, .0, .08)), yaw=.10 - .3 * w, brows=.8, blink=lt - 1.1)
        bpy.context.view_layer.update()
        CE.location = z.matrix_basis @ Vector((.22, -.46, 1.44 + .02 * p))
        CE.rotation_euler.z = lt
        cam((lerp(.9, -.2, ease(u)), lerp(-1.4, -2.0, ease(u)), h + lerp(1.35, 1.15, u)), (lerp(-.05, .0, u), .8, h + lerp(1.25, 1.20, u)), lerp(27, 21, ease(u)), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_when(S, T):
    """And when does he arrive at work? Burghi on the raft with a giant pocket watch; he shakes it, listens to it, gold runs out of it."""
    inside()
    V_ = Y.Vein(3., -8, 36, seed=7)
    r, b, z, put = crew(.1)
    z.location = (0, -30, 0)
    WA = K.empty("wa", (0, 0, 0))
    V.lathe("wa", [(0, -.03), (.17, -.03), (.19, 0), (.17, .03), (.155, .02)], Y.GOLD(), WA, n=80).rotation_euler.x = PI / 2
    K.prim("cylinder", "wa", A.CREAM(), WA, loc=(0, -.018, 0), rot=(PI / 2, 0, 0), radius=.155, depth=.01, vertices=70)
    K.prim("torus", "wa", Y.GOLD(), WA, loc=(0, 0, .225), rot=(PI / 2, 0, 0), major_radius=.032, minor_radius=.008)
    for i in range(12):
        c = i * PI / 6
        K.prim("cube", "wa", Y.INK(), WA, loc=(.135 * math.cos(c), -.026, .135 * math.sin(c)), rot=(0, -c, 0), scale=(.012, .002, .004), size=2)
    HA = [K.empty("h", (0, -.028, 0), WA) for _ in range(2)]
    K.tube("wa", [(0, 0, 0), (0, 0, .05), (0, 0, .11)], .005, Y.INK(), HA[0])
    K.tube("wa", [(0, 0, 0), (0, 0, .03), (0, 0, .07)], .007, Y.RUST(), HA[1])
    DR = [K.prim("uv_sphere", "dr", Y.SLIME(), None, segments=20, ring_count=12) for _ in range(6)]

    def anim(t, lt, u):
        s = -lt * .7
        V_.set(t, s)
        h = put(t, V_, 0, .6, s)
        sh = math.sin(lt * 24) * seg(u, .30, .34) * (1 - seg(u, .52, .56))
        k = ease(seg(u, .58, .72))
        bu(T, t, lt, b, .0, .62, .05, z=h, look=(.3, -.6 + .5 * k), wide=.4, brow=-.5, tilt=.20 * k, nod=.12 * (1 - k), arms=(.4, 1.55 + .10 * sh + .5 * k), blink=lt - .7)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation
        WA.location = c + Vector((-.06, -.10, .16 + .02 * sh))
        WA.rotation_euler = (-.1, .25 * sh, .15)
        HA[0].rotation_euler.y, HA[1].rotation_euler.y = lt * 9, lt * .9
        for i, o in enumerate(DR):
            f = (lt * 1.1 + i / 6) % 1 if u > .3 else 0
            o.location = WA.location + Vector((.02 * math.sin(i * 4), -.03, -.17 - .9 * f * f))
            o.scale = (.016, .016, .026) if u > .3 else (1e-4,) * 3
        cam((lerp(-.8, .75, ease(u)), lerp(-1.6, -1.4, u), h + lerp(1.25, .95, u)), (.08, .5, h + lerp(.80, .86, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_centimetre(S, T):
    """One centimetre in an hour, and if he hurries, four! A ruler as a race track; the yellow foot creeps from line to line past a yawning snail; Ziad with a small flag; then four marks at once."""
    A.air("plain", 1.6)
    A.ground((60, 60), 16, .02, 3, Y.AGAR())
    K.prim("cube", "ru", mat("y_ru2", (.52, .30, .10), .5, coat=.6, bump=.2, bscale=6), None, loc=(.8, .55, .06), scale=(3.4, .50, .06), size=2, bevel=.02)
    for i in range(51):
        x = -2.5 + .13 * i
        K.prim("cube", "tk", Y.INK(), None, loc=(x, .12 if i % 10 else .19, .122), scale=(.006, .055 if i % 10 else .13, .002), size=2)
        if i % 10 == 0:
            o = V.digits(str(i // 10), Y.INK(), .24, .002, .0, None, (x, .36, .123))
            o.rotation_euler = (0, 0, 0)
    B = Y.Blob((-2.5, .62, .12), None, False, 4, 1)
    TR = Y.Blob((-2.6, .62, .12), None, False, 8, 0)
    z = Y.ziad((0, 0, 0), 0)
    FG = K.empty("fg", (0, 0, 0))
    K.tube("fg", [(0, 0, -.2), (0, 0, .1), (0, 0, .42)], .010, A.WOOD(), FG)
    FS = K.mesh("fg", [(i * .045, 0, .20 + .20 * j) for j in range(2) for i in range(8)], [(i, i + 1, 9 + i, 8 + i) for i in range(7)], Y.SAFF(), FG)
    FS.modifiers.new("s", "SOLIDIFY").thickness = .004
    CK = Y.Clock((1.6, 2.3, 1.7), .9, (1,))
    A.key(1.35, (0, .5, .9))

    def anim(t, lt, u):
        W_ = T.lines[9]["words"]
        a = seg(t, T.w(9) - .3, W_[-3]["t0"])
        f = ease(seg(t, W_[-3]["t0"], W_[-1]["t1"] + .3))
        x = -2.5 + 1.3 * ease(a) + 3.6 * f
        B.E.location.x = x
        B.set(t, .30, .17, (.12, 0), [(.34 + .05 * math.sin(lt * 6), 0, .16 + .06 * math.sin(lt * 5))], .16)
        TR.E.location.x = (x - 2.6) / 2
        TR.set(t, max(.05, (x + 2.6) / 2), .025, (0, 0), None, .04, pw=5.)
        v = np.empty(len(TR.o.data.vertices) * 3, np.float32)
        TR.o.data.vertices.foreach_get("co", v)
        v = v.reshape(-1, 3)
        v[:, 1] *= .10 / max(.05, (x + 2.6) / 2)
        A.put(TR.o, v)
        z.location, z.rotation_euler = (lerp(-1.6, .9, ease(seg(u, .3, 1))), 1.45, .015 * abs(math.sin(lt * 6))), (0, 0, .1)
        q = math.sin(lt * 5)
        g = (.42, -.22, 1.38 + .05 * q * f, -.9, .3)
        zi(T, t, z, g, (-.30, -.19, .98, 1.05, .35), ease(seg(u, 0, .08)), yaw=-.3 + .4 * f, pitch=.10, brows=.7, blink=lt - 1.2)
        bpy.context.view_layer.update()
        FG.location = z.matrix_basis @ Vector((.44, -.27, 1.42 + .05 * q * f))
        FG.rotation_euler = (0, .3 * q * f, 0)
        for i, vv in enumerate(FS.data.vertices):
            vv.co.y = .03 * math.sin(lt * 8 - (i % 8) * .8) * (i % 8) / 7
        FS.data.update()
        cam((lerp(-1.7, 1.0, ease(u)), lerp(-1.9, -2.2, u), lerp(.75, 1.15, u)), (lerp(-1.5, .55, ease(u)), .9, lerp(.60, .78, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_post(S, T):
    """Faster than the post office! Burghi beside a red post box covered with cobwebs; a letter falls out, yellow with age; the yellow foot passes behind it and wins."""
    A.air("plain", 1.6)
    A.ground((60, 60), 16, .02, 3, Y.AGAR())
    P = K.empty("pb", (.55, .95, 0))
    V.lathe("pb", [(0, 1.42), (.12, 1.40), (.26, 1.32), (.31, 1.22), (.27, 1.20), (.27, .16), (.31, .14), (.31, 0), (0, 0)], Y.RUST(), P, n=90)
    K.prim("cube", "pb", A.BLACK(), P, loc=(0, -.262, 1.04), scale=(.14, .02, .022), size=2, bevel=.006)
    K.prim("cube", "pb", A.CREAM(), P, loc=(0, -.262, .74), scale=(.13, .012, .10), size=2, bevel=.006)
    web = mat("y_cw", (.70, .66, .50), .9)
    for i in range(6):
        a = -2.4 + i * .30
        K.tube("cw", [(.27 * math.cos(a), .27 * math.sin(a), 1.18), (.42 * math.cos(a), .42 * math.sin(a) - .06, .80), (.62 * math.cos(a) - .3, .60 * math.sin(a), .02)], .0035, web, P)
    for j in range(4):
        K.tube("cw", [((.27 + .09 * j) * math.cos(-2.4 + i * .30) - .06 * j, (.27 + .09 * j) * math.sin(-2.4 + i * .30), 1.12 - .27 * j - .04 * (i % 2)) for i in range(6)], .003, web, P)
    b = Y.burghi()
    LT = K.prim("cube", "lt", mat("y_old", (.50, .34, .12), .9, bump=.4, bscale=12), None, scale=(.13, .004, .085), size=2)
    B = Y.Blob((-2, 1.9, 0), None, True, 5, 2)
    A.key(1.35, (0, .5, .9))

    def anim(t, lt, u):
        q = math.sin(lt * 4)
        bu(T, t, lt, b, -.30, .60, .35, z=.03, look=(.6, .1 - .7 * seg(u, .5, .7)), wide=.3, brow=1., tilt=.07 * q, nod=.10 * seg(u, .5, .7), arms=(.6, 1.6 + .1 * q), blink=lt - 1.)
        f = seg(u, .35, .75)
        LT.location = (.55 + .10 * math.sin(f * 9), .95 - .29 - .10 * f, lerp(1.04, .02, f ** 1.6))
        LT.rotation_euler = (.2 + 1.35 * f, .3 * math.sin(f * 11), .2 * f)
        B.E.location.x = lerp(-2.4, 2.3, u)
        B.set(t, .26, .36, (.10, 0), ((-.20, .0, .34 + .05 * q), (.34, .0, .30 - .05 * q)), .14, pw=3.)
        cam((lerp(-.9, .8, ease(u)), lerp(-2.0, -1.8, u), lerp(1.25, .95, u)), (.12, .8, lerp(.72, .74, u)), 24, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_food(S, T):
    """If he finds food he beats faster, so the river runs towards it. From above: a yellow star of veins; at one arm lies a flake: that arm pulses quick, thickens, and all the others flow over into it."""
    A.air("plain", 1.5)
    A.ground((60, 60), 10, .02, 3, Y.AGAR())
    q = np.random.default_rng(8)
    P, E_, par, dep, br = [(0, 0)], [], [-1], [0], [0]
    for k in range(6):
        a = k * PI / 3 + .2
        last = 0
        for j in range(1, 8):
            a += q.uniform(-.22, .22)
            P.append((P[last][0] + .30 * math.cos(a), P[last][1] + .30 * math.sin(a)))
            E_.append((last, len(P) - 1)); dep.append(j); br.append(k); par.append(last)
            last = len(P) - 1
            if j > 2:
                for s in (-1, 1):
                    P.append((P[last][0] + .22 * math.cos(a + s * .8), P[last][1] + .22 * math.sin(a + s * .8)))
                    E_.append((last, len(P) - 1)); dep.append(j + 1); br.append(k); par.append(last)
    d = np.array([dep[b_] for _, b_ in E_], float)
    k_ = np.array([br[b_] for _, b_ in E_])
    WB = Y.Web(np.column_stack([np.array(P), np.full(len(P), .03)]), E_)
    HB = Y.Blob((0, 0, 0), None, False, 3, 0)
    tip = Vector((*P[[i for i in range(len(P)) if br[i] == 0 and dep[i] == 7][0]], 0))
    Y.oat(None, tuple(tip * 1.12), .30, 2)
    z = Y.ziad((0, 0, 0), 0)
    z.scale = (.62,) * 3
    A.key(1.35, (.6, .3, .5))

    def anim(t, lt, u):
        g = ease(seg(u, .30, .95))
        w = np.where(k_ == 0, 1., 0.)
        ph = np.where(k_ == 0, lt * lerp(2.5, 9., seg(u, .2, .5)), lt * 2.5) - d * .8
        r = .075 * (1 - .07 * d) * (1 + .22 * np.sin(ph)) * (1 + .95 * g * w - .72 * g * (1 - w) * np.clip(d / 3, 0, 1))
        WB.set(np.maximum(r, .008))
        c = tip * .55 * g
        HB.E.location = (c.x, c.y, 0)
        HB.set(t, .42, .22, (0, 0), None, .2)
        z.location, z.rotation_euler = (tip.x * 1.12 + .62, tip.y + .30, 0), (0, 0, -.5)
        zi(T, t, z, None, (-.44, -.30, 1.05, .3, .3), ease(seg(u, .05, .18)), yaw=-.35, pitch=.18, brows=.8, blink=lt - 1.5)
        cam((lerp(-.6, 1.5, ease(u)), lerp(-2.6, -2.2, u), lerp(2.6, 1.35, ease(u))), (lerp(.2, 1.7, ease(u)), .25, lerp(.10, .42, u)), 23, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_kitchen(S, T):
    """I too run towards the kitchen! Burghi races down the tunnel on his wheel over the gold with knife, fork and napkin; his wake sprays."""
    inside()
    V_ = Y.Vein(3., -8, 40, seed=9, grains=1300)
    b = Y.burghi()
    b.scale = (1.1,) * 3
    K.prim("cone", "np", A.CREAM(), bpy.data.objects["b_body"], loc=(0, -.265, .30), rot=(.15, 0, 0), scale=(1, .15, 1), radius1=.02, radius2=.17, depth=.28, vertices=40)
    FK, KN = K.empty("fk", (0, 0, 0)), K.empty("kn", (0, 0, 0))
    K.tube("fk", [(0, 0, -.12), (0, 0, .05), (0, 0, .16)], .010, Y.STEEL(), FK)
    for x in (-.024, 0, .024):
        K.tube("fk", [(x * .4, 0, .15), (x, 0, .18), (x, 0, .27)], .005, Y.STEEL(), FK)
    K.tube("kn", [(0, 0, -.12), (0, 0, .02), (0, 0, .08)], .012, Y.WALN(), KN)
    K.prim("cube", "kn", Y.STEEL(), KN, loc=(0, 0, .18), scale=(.004, .018, .10), size=2, bevel=.003)
    n = 160
    q = np.random.default_rng(3)
    SP = W.Dots(n, (1, .56, .06), .8, "spr")
    a, vv, ph = q.uniform(-1, 1, n), q.uniform(.5, 1.3, n), q.uniform(0, 1, n)

    def anim(t, lt, u):
        s = lt * 6
        V_.set(t, s, 1.)
        y = lerp(4.6, .5, ease(u))
        j = abs(math.sin(lt * 9))
        x = .25 * math.sin(lt * 2.4)
        h = float(V_.h(x, y, t, s)) + .02 + .10 * j
        bu(T, t, lt, b, x, y, .06, z=h, look=(0, .2), wide=.9, brow=1., nod=.12, tilt=.08 * math.sin(lt * 9), arms=(2.1 + .2 * j, 2.1 - .2 * j), blink=lt - 1.1)
        bpy.context.view_layer.update()
        for i, E in ((-1, FK), (1, KN)):
            E.location = bpy.data.objects["b_hand.%d" % i].matrix_world.translation + Vector((0, -.02, .06))
            E.rotation_euler = (-.1, .15 * i, 0)
        f = (ph + lt * 1.8) % 1
        SP.set(np.column_stack([x + a * .75 * f, y + .15 + .5 * f, h + .02 + 1.5 * vv * f - 1.9 * f * f]), .022 * (1 - f) + 1e-6)
        cam((lerp(.8, -.45, u), lerp(-2.1, -1.7, u), h + lerp(.55, .95, u)), (x * .6, y, h + .80), 23, roll=lerp(.08, -.08, u))
        return {}
    return anim
