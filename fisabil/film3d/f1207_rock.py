"""FILM 12, scene 7: K2-141 b, an ocean of molten rock where the rain is stone.

Lines: 0 B umbrella number three. Iron does not break it! | 1 Z here the sea is molten rock | 2 B and their rain, of what is it? | 3 Z stones. The rock turns to vapour, then it comes back and falls | 4 B did somebody make this sky angry? | 5 Z nobody. It is a cycle, like the water cycle with us |
6 B we have vapour, then a cloud, then water. And they have vapour, then a cloud, then a stone! | 7 Z well done, Burghi! That is the idea | 8 B Ziad... where is my umbrella? | 9 Z it is under the stone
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
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_falls",)
SOURCES = [(1, 1, "McGill University"), (3, 6, "McGill University")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_three)), dict(t0=w(1) - .3, f=live(s_sea)), dict(t0=w(2) - .3, f=live(s_what)), dict(t0=w(3) - .3, f=live(s_falls)), dict(t0=w(3, 1) - .3, f=live(s_rise)), dict(t0=w(4) - .3, f=live(s_angry)), dict(t0=w(5) - .3, f=live(s_nobody)),
            dict(t0=w(6) - .3, f=live(s_ours)), dict(t0=w(6, 5) - .3, f=live(s_theirs)), dict(t0=w(7) - .3, f=live(s_well)), dict(t0=w(8) - .3, f=live(s_where)), dict(t0=w(9) - .3, f=live(s_under))]


def coast(k=1., isle=True, y=34, sky=True, es=1.7, key=(-2.8, -3.8, 3.0)):
    """Black sky with stars, a red glow on the rim, the ocean; a small black island for the actors. Returns move(t) of the lava."""
    K.world((.035, .012, .006), 1)
    if sky:
        G.H_.gradient((0, 62, -20), (330, 120), [(0, (.80, .20, .02)), (.17, (.95, .30, .04)), (.24, (.34, .07, .012)), (.42, (.05, .022, .016)), (1, (.004, .008, .010))], 1.)
        R.stars(260, 4)
    mv = R.lava((130, 84), y, -.32, .50, es=es)
    if isle:
        o = R.rock(None, 1., 3, sub=6)
        o.scale, o.location = (2.5, 1.7, .62), (0, .1, -.62)
        o.data.materials[0] = K.pbr("bas", (.050, .036, .030), .75, bump=1., bscale=5, col2=(.11, .060, .035), cscale=1.4)
        me = o.data
        for v in me.vertices:                                # a flat top to stand on
            v.co.z = min(v.co.z, .98)
    K.light("SUN", (0, 0, 9), 1.6 * k, (1, .74, .48), .03, None).rotation_euler = (-.75, -.7, 0)
    K.light("AREA", key, 125 * k, (1, .84, .62), 1.8, (0, 0, 1.1)).visible_glossy = False
    K.light("AREA", (1.5, -1.8, -.25), 60 * k, (1, .28, .04), 1.6, (0, 0, 1.0)).visible_glossy = False
    K.light("AREA", (2.6, 2.6, 2.2), 70 * k, (.35, .85, .75), 1.4, (0, 0, 1.2)).visible_glossy = False
    return mv


class Stones:
    """Stones that fall and splash. L = [(x, y, r, t0)]; speed grows as it should. set(lt)."""

    def __init__(self, L, z0=-.3, g=9.8, h=9., seed=1):
        self.L, self.z0, self.g, self.h = L, z0, g, h
        p = [R.rock(None, 1., seed + i, sub=4) for i in range(4)]
        for q in p:
            q.hide_render = True
        self.O = []
        for i, (x, y, r, t0) in enumerate(L):
            o = bpy.data.objects.new("sto", p[i % 4].data)
            K.link(o)
            o.scale = (r,) * 3
            self.O.append(o)
        self.D = W.Dots(len(L) * 26, (1, .40, .05), 3., "spl")
        q = np.random.default_rng(seed)
        a = q.uniform(0, 6.28, len(L) * 26)
        self.v = np.stack([np.cos(a) * q.uniform(.3, 1.5, len(a)), np.sin(a) * q.uniform(.3, 1.5, len(a)), q.uniform(1.6, 4.6, len(a))], 1)
        self.r = q.uniform(.02, .07, len(a))

    def set(self, lt):
        T_ = math.sqrt(2 * self.h / self.g)
        P, Rr = np.zeros((len(self.L), 3)), np.zeros(len(self.L))
        for i, (o, (x, y, r, t0)) in enumerate(zip(self.O, self.L)):
            f = lt - (t0 - T_)
            z = self.z0 + self.h - .5 * self.g * max(0, f) ** 2
            s = lt - t0
            o.location = (x, y, z if s < 0 else self.z0 - .9 * s) if f > 0 else (x, y, 60)
            o.rotation_euler = (f * 3 + i, f * 2, i)
            P[i], Rr[i] = (x, y, self.z0), (s if s > 0 else -1)
        s = np.repeat(Rr, 26)
        X = np.repeat(P, 26, 0) + self.v * np.repeat([l[2] for l in self.L], 26)[:, None] ** .5 * 1.5 * np.clip(s, 0, 9)[:, None]
        X[:, 2] -= 4.9 * np.clip(s, 0, 9) ** 2
        self.D.set(X, np.where((s > 0) & (X[:, 2] > self.z0 - .1), self.r, 0))


def s_three(S, T):
    """Umbrella number three. Iron does not break it! A monster of an umbrella, plates riveted on it, so heavy that he hangs from it more than he holds it; behind him the red sea breathes."""
    mv = coast()
    b = R.burghi()
    U = R.Um(4, .74, .90)
    for i in range(24):
        a, r = i * 2.4, .10 + .55 * (i / 24) ** .7
        K.prim("uv_sphere", "um", R.GOLD(), U.o, loc=(r * math.cos(a), r * math.sin(a), -.02 - .46 * (r / .74) ** 2 + .015), scale=(.022, .022, .014), segments=16, ring_count=10)
    d = T.we(0) - T.w(0) + .3

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        g = seg(lt, d * .74, d * .80)
        w = math.exp(-5 * max(0, lt - d * .8)) * math.sin(max(0, lt - d * .8) * 24) * (lt > d * .8)
        place(b, -.15, 0, .02 * w, .15 + .10 * math.sin(lt * 3))
        C.act(t, s, look=(.5, .5), wide=.4, brow=lerp(.9, -.4, g), tilt=.06 * math.sin(lt * 4) + .1 * g, arms=(1.6, 2.0), blink=lt - 1.3)
        R.hold(b, U.E, 1, rot=(.05 + .1 * g, .10 + .30 * g + .05 * w, .3))
        cam((lerp(-1.4, .7, ease(u)), lerp(-3.6, -3.2, u), lerp(.6, 1.2, u)), (.08, 0, 1.36), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_sea(S, T):
    """Here the sea is molten rock. The umbrella ship glides low over glowing waves; crusts crack, islands of slag drift, a fountain jumps; the light climbs the red belly of the ship."""
    mv = coast(1., False, 30, es=1.9)
    H = R.Ship((0, 6, 1.5), .8)
    z = R.ziad((0, 0, 0), .4)
    z.scale = (.8,) * 3
    b = R.burghi()
    b.scale = (.8,) * 3
    q = np.random.default_rng(5)
    F = W.Dots(160, (1, .42, .05), 3., "fo")
    ph, v = q.uniform(0, 1, 160), np.stack([q.normal(0, .8, 160), q.normal(0, .5, 160), q.uniform(3.5, 6.5, 160)], 1)
    K.light("POINT", (0, 6, -.1), 220, (1, .30, .04), 1., None)

    def anim(t, lt, u):
        mv(t)
        H.set(t)
        x = lerp(-3.4, 1.4, ease(u))
        H.E.location, H.E.rotation_euler = (x, 6, 1.35 + .12 * math.sin(lt * 1.6)), (0, .06 * math.sin(lt * 1.3), 0)
        z.location = (x - .2, 5.4, H.E.location.z)
        place(b, x + .5, 5.4, H.E.location.z, .3)
        C.act(t, 0, look=(0, -.8), wide=.8, brow=-.4, nod=.15, arms=(1.4, 1.4), blink=lt - 1.0)
        hands(z, HANG, ((.52, -.40, 1.12, .3, .2), (-.36, -.10, 1.0, .2, .5)), 1)
        K.face(z, brows=.3, jaw=T.amp(t, "Z"), yaw=.2, pitch=.1)
        S3.wear(z)
        s = (ph + lt * .55) % 1 * 1.4
        P = np.array((3.4, 12, -.3)) + v * s[:, None]
        P[:, 2] -= 4.6 * s * s
        F.set(P, np.where(P[:, 2] > -.4, .05 + .05 * (1 - s / 1.4), 0))
        cam((lerp(-1.8, 1.2, ease(u)), lerp(-2.4, -1.4, u), lerp(.35, .9, u)), (lerp(-1.6, .9, ease(u)), 6, lerp(2.0, 2.4, u)), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_what(S, T):
    """And their rain, of what is it? He tips the umbrella back, looks up into the black, and a pebble, tock, falls on his visor."""
    mv = coast()
    b = R.burghi()
    U = R.Um(4, .74, .90)
    PB = R.rock(None, .045, 5, sub=3)
    d = T.we(2) - T.w(2) + .3
    h = d * .80

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        g = lt - h
        k = math.exp(-6 * g) * math.sin(g * 30) if g > 0 else 0
        place(b, -.10, 0, 0, .05)
        C.act(t, s, look=(0, .95), wide=.5, brow=.2, nod=-.24 + .08 * k, tilt=.05 * k, arms=(1.3, 1.6), blink=g if g > 0 else lt - .8)
        R.hold(b, U.E, 1, rot=(.0, .85, .3))
        z0 = 1.47
        PB.location = (-.06, -.32, z0 - 7 * g) if g < 0 else (-.06 + .5 * g, -.36 - .9 * g, z0 + 1.6 * g - 4.9 * g * g)
        PB.rotation_euler = (lt * 9, lt * 6, 0)
        cam((lerp(.8, .1, ease(u)), lerp(-3.0, -2.5, u), lerp(1.0, 1.15, u)), (.02, 0, lerp(1.45, 1.40, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_falls(S, T):
    """Stones. They come out of the black sky, small, then as large as houses, and strike the sea: crowns of fire."""
    mv = coast(1., False, 30)
    q = random.Random(3)
    ST = Stones([(q.uniform(-7, 7), q.uniform(5, 18), q.uniform(.25, 1.0), .30 + .16 * i) for i in range(14)] + [(1.0, 4.2, .75, .85)], h=11, seed=2)
    H = R.Ship((-3.6, 9, 2.0), .5)

    def anim(t, lt, u):
        mv(t)
        ST.set(lt)
        H.set(t)
        H.E.location.x = -3.4 + .4 * math.sin(lt * 5)
        H.E.rotation_euler.y = .16 * math.sin(lt * 5)
        sh = .03 * math.sin(lt * 41)
        cam((lerp(-.8, .3, ease(u)) + sh, lerp(-2.6, -2.0, u), lerp(.5, .9, u) + sh), (.2, 8, lerp(3.2, 1.8, ease(u))), 18, roll=lerp(-.08, .05, u))
        return {}
    return anim


def smoke(n=500, seed=1, col=(1, .34, .05), es=1.1):
    q = np.random.default_rng(seed)
    return W.Dots(n, col, es, "sm%d" % seed), q.uniform(0, 1, n), q.uniform(0, 6.28, n), q.normal(0, 1, (n, 3))


def s_rise(S, T):
    """The rock turns to vapour, then it comes back and falls. The whole wheel in one picture: from the bright sea on the left glowing haze climbs, drifts over, thickens to a dark cloud on the right, and the cloud drops stones."""
    mv = coast(1., False, 30)
    D, ph, wv, N = smoke(900, 2)
    CL = R.clouds(((.05, .035, .03), (.52, .24, .10)), y=(10,), z=(5.0,), a=(1.0,), glow=.3, name="rcl")
    m = K.pbr("rcm", (.20, .10, .06), .95, bump=.8, bscale=2, col2=(.34, .15, .06), cscale=1, emit=(.8, .20, .03), es=.12)
    for o in CL:
        o.hide_render = True
    q = random.Random(4)
    PU = []
    for i in range(16):
        o = K.prim("ico_sphere", "rcp", m, None, loc=(3.4 + q.uniform(-2.4, 2.4), 9 + q.uniform(-.8, .8), 4.6 + q.uniform(-.35, .7)), scale=(q.uniform(.7, 1.3), .9, q.uniform(.5, .8)), subdivisions=4)
        PU.append((o, o.scale.copy()))
    ST = Stones([(3.4 + q.uniform(-2.2, 2.2), 9 + q.uniform(-1, 1), q.uniform(.14, .36), 1.3 + .17 * i) for i in range(16)], h=4.6, seed=6)

    def anim(t, lt, u):
        mv(t)
        s = (ph + lt * .20) % 1
        P = np.array((-4.4, 9, -.3)) + np.stack([7.6 * s ** 1.6, 0 * s, 5.0 * np.sin(np.clip(s * 1.05, 0, 1) * PI / 2)], 1) + N * (.25 + .45 * s)[:, None] * (1.3, .6, .5) + np.stack([.2 * np.sin(s * 14 + wv), 0 * s, 0 * s], 1)
        D.set(P, .055 * (1 - .75 * s))
        for i, (o, c) in enumerate(PU):
            g = ease(seg(u, .10 + .02 * i, .40 + .02 * i))
            o.scale = c * max(.001, g) * (1 + .04 * math.sin(lt * 2 + i))
        ST.set(lt)
        cam((lerp(-3.4, 1.8, ease(u)), lerp(-3.6, -3.0, u), lerp(1.0, 2.0, u)), (lerp(-2.6, 1.6, ease(u)), 9, lerp(1.8, 2.5, u)), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_angry(S, T):
    """Did somebody make this sky angry? He bows to the sky, hat in his claw, as before a teacher; a stone as big as a melon lands where the hat was."""
    mv = coast()
    b = R.burghi()
    HT = bpy.data.objects["boater"]
    p0, r0 = HT.location.copy(), HT.rotation_euler.copy()
    ST = R.rock(None, .22, 7, sub=4)
    h = 1.55

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .15, .5))
        g = lt - h
        place(b, -.10, 0, 0, .15)
        C.act(t, s, look=(lerp(0, .9, seg(g, 0, .15)), lerp(.7, -.4, seg(g, 0, .15))), wide=.4 + .6 * (g > 0), brow=-.8, nod=-.06 + .2 * k * (g < 0), tilt=.05, arms=(1.2, 1.9), blink=lt - .7, shake=.4 * (g > 0))
        HT.location = p0.lerp(Vector((.62, -.25, .05)), k)
        HT.rotation_euler = (r0[0] - .8 * k, r0[1], 0)
        ST.location = (.82, -.35, .22 - 9 * g) if g < 0 else (.82 + .05 * math.exp(-5 * g), -.35, .10)
        ST.rotation_euler = (min(lt, h) * 5, min(lt, h) * 3, 0)
        sh = .04 * math.exp(-6 * g) * math.sin(g * 50) if g > 0 else 0
        cam((lerp(-.9, .4, ease(u)), lerp(-3.4, -3.0, u), lerp(1.3, 1.0, u) + sh), (.15, 0, 1.12 + sh), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def wheel(col, loc, r=.44):
    """A ring of three arrows."""
    E = K.empty("cy", loc)
    m = K.pbr("cy%.2f" % col[0], col, .5, emit=col, es=1.0)
    for i in range(3):
        a0 = 2 * PI * i / 3
        P = [(r * math.cos(a), 0, r * math.sin(a)) for a in np.linspace(a0 + .32, a0 + 1.72, 12)]
        K.tube("cy", P, .022, m, E)
        a = a0 + 1.72
        c = K.prim("cone", "cy", m, E, loc=(r * math.cos(a), 0, r * math.sin(a)), rot=(0, -a, 0), radius1=.07, radius2=0, depth=.13, vertices=24)
    return E


def s_nobody(S, T):
    """Nobody. It is a cycle, like the water cycle with us. Ziad draws two circles in the air with both hands, a teal one and an orange one, and sets them turning."""
    mv = coast(1., False, 34)
    H = R.Ship((0, 0, 0))
    z = R.ziad((0, .05, 0), 0)
    A, B = wheel((.03, .62, .56), (-.72, -.55, 1.55)), wheel((1, .36, .04), (.72, -.55, 1.55))

    def anim(t, lt, u):
        mv(t)
        H.set(t)
        a, k = lt * 3.2, ease(seg(lt, .7, 1.2))
        hands(z, HANG, ((.46 + .10 * math.cos(a), -.32, 1.36 + .10 * math.sin(a), .2, .3), (-.46 + .10 * math.cos(a), -.32, 1.36 + .10 * math.sin(a), .2, .3)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, jaw=T.amp(t, "Z"), yaw=.25 * math.sin(lt * 1.6), blink=lt - 1.3)
        S3.wear(z)
        for E in (A, B):
            E.scale = (max(.001, k * .9),) * 3
            E.rotation_euler.y = -lt * 1.5
        cam((lerp(-.8, .5, ease(u)), lerp(-3.1, -2.8, u), lerp(1.25, 1.5, u)), (0, 0, 1.42), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim




def s_ours(S, T):
    """We have vapour, then a cloud, then water. On his flat claw a small round sea of teal; mist climbs, curls to a white cloud no larger than a hat, and it rains on his wheel; he counts on his other claw."""
    mv = coast()
    b = R.burghi()
    BO = K.empty("bo", (0, 0, 0))
    V.lathe("bo", [(0, 0), (.16, .01), (.24, .08), (.25, .09), (.22, .07), (0, .05)], R.GOLD(), BO, n=60)
    K.prim("cylinder", "bo", K.pbr("wtr", (.01, .26, .28), .03, coat=1., bump=.2, bscale=14, emit=(.01, .30, .30), es=.2), BO, loc=(0, 0, .072), radius=.225, depth=.006, vertices=60)
    CL = K.empty("cl", (0, 0, 0))
    m = K.pbr("clw", (.90, .92, .86), .95, sss=.4, bump=.4, bscale=5)
    q = random.Random(3)
    for i in range(10):
        a = 2.4 * i
        K.prim("ico_sphere", "cl", m, CL, loc=(.17 * math.cos(a) * (i / 10) ** .5 * 1.3, .10 * math.sin(a) * (i / 10) ** .5, q.uniform(-.02, .06)), scale=(q.uniform(.07, .11),) * 3, subdivisions=4)
    D, ph, wv, N = smoke(220, 4, (.70, .92, .88), .5)
    DR = R.Drops(60, ((-.2, .2), (-.1, .1), (-.55, -.03)), (.45, .88, .88), .5, (.007, .011), 2.4, 2, "wd")
    d = max(1.2, T.w(6, 5) - T.w(6))

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        place(b, -.38, 0, 0, .32)
        C.act(t, s, look=(.7, lerp(-.2, .5, u)), wide=.4, brow=.6, yaw=.15, tilt=.06 * math.sin(lt * 5), arms=(1.7 + .3 * abs(math.sin(lt * 5)), 1.75), blink=lt - .9)
        R.hold(b, BO, 1, (.12, -.12, -.03), (0, 0, 0))
        c = np.array(BO.location)
        s_ = (ph + lt * .9) % 1
        D.set(c + np.stack([(.18 * (1 - s_) + .05) * np.cos(wv + s_ * 5), (.12 * (1 - s_) + .03) * np.sin(wv + s_ * 5), .08 + .58 * s_], 1), .010 * (1 - .5 * s_) * (1 - seg(lt, d * .75, d)))
        k = ease(seg(lt, d * .28, d * .55))
        CL.location, CL.scale = tuple(c + (0, 0, .70)), (max(.001, k * 1.25),) * 3
        P = DR.pos(lt, 1.8) + c + (0, 0, .68)
        DR.set(lt, P=P, k=seg(lt, d * .58, d * .68))
        cam((lerp(-.6, .5, ease(u)), lerp(-2.9, -2.6, u), lerp(1.3, 1.45, u)), (.10, 0, 1.34), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_theirs(S, T):
    """And they have vapour, then a cloud, then a stone! The same trick with a bowl of lava: red haze, a brown cloud, and out of it, plop, one fat stone that breaks the bowl."""
    mv = coast()
    b = R.burghi()
    BO = K.empty("bo", (0, 0, 0))
    V.lathe("bo", [(0, 0), (.16, .01), (.24, .08), (.25, .09), (.22, .07), (0, .05)], R.GOLD(), BO, n=60)
    K.prim("cylinder", "bo", K.pbr("lvb", (.9, .16, .01), .4, emit=(1, .24, .015), es=2.2, bump=.3, bscale=14), BO, loc=(0, 0, .072), radius=.225, depth=.006, vertices=60)
    CL = K.empty("cl", (0, 0, 0))
    m = K.pbr("rcm", (.20, .10, .06), .95, bump=.8, bscale=5, col2=(.34, .15, .06), cscale=3)
    q = random.Random(3)
    for i in range(10):
        a = 2.4 * i
        K.prim("ico_sphere", "cl", m, CL, loc=(.17 * math.cos(a) * (i / 10) ** .5 * 1.3, .10 * math.sin(a) * (i / 10) ** .5, q.uniform(-.02, .06)), scale=(q.uniform(.07, .11),) * 3, subdivisions=4)
    D, ph, wv, N = smoke(220, 5, (1, .32, .04), 1.6)
    ST = R.rock(None, .135, 9, sub=4)
    SP = W.Dots(80, (1, .40, .05), 3., "sp")
    a_, v_ = np.random.default_rng(2).uniform(0, 6.28, 80), np.random.default_rng(3).uniform(.4, 1.6, 80)
    d = T.we(6) - T.w(6, 5) + .4
    h = d * .80

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        g = lt - h
        place(b, -.38, 0, 0, .32)
        C.act(t, s, look=(.7, lerp(-.2, .5, u) if g < 0 else -.7), wide=.4 + .6 * (g > 0), brow=.6 if g < 0 else -.8, yaw=.15, tilt=.06 * math.sin(lt * 5), arms=(1.7 + .3 * abs(math.sin(lt * 5)), 1.75 - .7 * seg(g, 0, .12)), blink=lt - 1.0)
        R.hold(b, BO, 1, (.12, -.12, -.03), (.0, .7 * seg(g, 0, .15), 0))
        c0 = np.array((.36, -.42, 1.12))
        c = np.array(BO.location)
        s_ = (ph + lt * .9) % 1
        D.set(c + np.stack([(.18 * (1 - s_) + .05) * np.cos(wv + s_ * 5), (.12 * (1 - s_) + .03) * np.sin(wv + s_ * 5), .08 + .58 * s_], 1), .010 * (1 - .5 * s_) * (1 - seg(lt, h - .2, h)))
        k = ease(seg(lt, d * .28, d * .52))
        if g < 0:
            CL.location = tuple(c + (0, 0, .70))
        CL.scale = (max(.001, k * 1.25),) * 3
        z = CL.location.z - .10 - 4.9 * max(0, g + .33) ** 2
        ST.location = (CL.location.x, CL.location.y, z) if g > -.33 else (0, 0, -20)
        ST.rotation_euler = (lt * 4, 0, 0)
        gg = max(0, g)
        SP.set(np.array((CL.location.x, CL.location.y, CL.location.z - .62)) + np.stack([np.cos(a_) * v_ * gg, np.sin(a_) * v_ * gg, 2.2 * v_ * gg - 4.9 * gg * gg], 1), .014 * (gg > 0) * math.exp(-1.2 * gg))
        cam((lerp(.7, -.3, ease(u)), lerp(-2.8, -2.5, u), lerp(1.4, 1.25, u)), (.10, 0, 1.30), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_well(S, T):
    """Well done, Burghi! That is the idea. Ziad claps behind the glass; sparks of the sea fly up in time."""
    mv = coast(1., False, 34)
    H = R.Ship((0, 0, 0))
    z = R.ziad((.08, -.30, 0), -.05)
    D, ph, wv, N = smoke(200, 7, (1, .48, .08), 3.)

    def anim(t, lt, u):
        mv(t)
        H.set(t)
        c = abs(math.cos(lt * 9)) if lt < 1.5 else 1.
        q = lerp(.045, .26, c)
        hands(z, HANG, ((q, -.42, 1.26, -1.4 * 0 + .2, .2), (-q, -.42, 1.26, .2, .2)), ease(seg(lt, 0, .25)))
        K.face(z, brows=.9, jaw=T.amp(t, "Z"), yaw=.10 * math.sin(lt * 3), blink=lt - 1.1)
        S3.wear(z)
        s = (ph + lt * .5) % 1
        D.set(np.stack([3.6 * np.cos(wv) * 1.2, 4 + 2.5 * np.sin(wv), -.3 + 4 * s], 1) + N * .3, .035 * (1 - s))
        cam((lerp(.8, -.4, ease(u)), lerp(-2.7, -2.3, u), lerp(1.3, 1.5, u)), (.04, 0, 1.42), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_where(S, T):
    """Ziad... where is my umbrella? He stands there with the crook in his claw, only the crook; looks at it, looks behind, looks up."""
    mv = coast()
    b = R.burghi()
    CR = K.empty("cr", (0, 0, 0))
    K.tube("cr", [(0, 0, .24), (0, 0, -.05), (.012, 0, -.12), (.055, 0, -.15), (.095, 0, -.115), (.10, 0, -.07)], .021, R.WOOD(), CR)

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        a = [.0, .9, -.9, 0][min(3, int(lt / .62))]
        k = ease(seg(lt % .62, 0, .2))
        place(b, 0, 0, 0, .10)
        C.act(t, s, look=(a, .3 if lt < 1.9 else .9), wide=.8, brow=-.7, yaw=.45 * a * k, tilt=.08 * a, arms=(1.5, 2.1), blink=lt - 1.2)
        R.hold(b, CR, 1, (0, -.06, .02), (0, .1 * math.sin(lt * 3), 0))
        cam((lerp(-.8, .3, ease(u)), lerp(-3.0, -2.6, u), lerp(1.2, 1.35, u)), (.05, 0, 1.28), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_under(S, T):
    """It is under the stone. Slow turn round a boulder as high as a house; at its foot a rag of teal and orange cloth and one bent rib that still tries to open; both look at it."""
    mv = coast()
    o = R.rock(None, 1.35, 13, sub=6)
    o.location = (.55, 1.0, 1.05)
    CB = R.Um(4, .74, .90, o=1.)
    CB.E.location, CB.E.rotation_euler, CB.E.scale = (.10, -.15, .02), (1.35, 0, .4), (1, .35, 1)
    b = R.burghi()
    RB = K.tube("rb", [(0, 0, 0), (-.15, -.1, .15), (-.38, -.12, .20)], .012, R.GOLD())
    RB.location = (-.30, -.35, .06)
    d = T.we(9) - T.w(9)

    def anim(t, lt, u):
        mv(t)
        place(b, -.95, -.25, 0, .9)
        C.act(t, 0, look=(.5, -.7), wide=.5, brow=-1., nod=.18, tilt=-.10, arms=(1.0, 1.0), blink=lt - d)
        RB.rotation_euler = (0, .35 * abs(math.sin(lt * 5)) * (1 - seg(u, .75, .8)), 0)
        cam((lerp(1.6, -.9, ease(u)), lerp(-3.7, -3.4, u), lerp(.7, 1.3, u)), (.0, .2, lerp(.75, 1.0, u)), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim
