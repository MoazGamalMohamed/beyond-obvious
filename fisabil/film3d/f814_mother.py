"""FILM 8, scene 14: the mother. Fourteen hundred metres down a mother sits on her eggs for four years and five months, takes nothing, and lets a thousand little lamps go.

Lines: 0 Z come, we go deeper: one thousand four hundred metres | 1 B who is she? | 2 Z a mother. she guards her eggs | 3 B since when? | 4 Z the scientists came back to her, time after time, and she was always here | 5 B a week? a month? | 6 Z four years and five months | 7 B and what did she eat? | 8 Z they offered her a crab. she did not take it. | (the eggs open) | 9 Z then the little ones came out. and nobody saw her after that | 10 B and how long does an octopus live? | 11 Z most of them live a year, or two | 12 B and Inky... wanted to live it in the sea
The arm of Inky: takes the crab that the mother did not want.
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from f809_reef import clone
    from f812_contact import beam
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "National Geographic 2014"), (4, 4, "National Geographic 2014"), (6, 6, "National Geographic 2014"), (8, 9, "National Geographic 2014"), (11, 11, "Countryfile")]
MUM, MDOT = (.55, .34, .24), (.28, .13, .09)
TILT = .52                                                  # the slope she sits on


def put(b, x, y, z=0., yaw=0., roll=0.):
    place(b, x, y, z, yaw)
    b.rotation_euler.y = roll


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_down)), dict(t0=w(1) - .3, f=live(s_who)), dict(t0=w(2) - .3, f=live(s_mother)), dict(t0=w(3) - .3, f=live(s_since)), dict(t0=w(4) - .3, f=live(s_again)), dict(t0=w(5) - .3, f=live(s_week)),
            dict(t0=w(6) - .3, f=live(s_four)), dict(t0=w(7) - .3, f=live(s_eat)), dict(t0=w(8) - .3, f=live(s_offer)), dict(t0=T.we(8) + .2, f=live(s_hatch)), dict(t0=w(9) - .3, f=live(s_gone)),
            dict(t0=w(10) - .3, f=live(s_long)), dict(t0=w(11) - .3, f=live(s_year)), dict(t0=w(12) - .3, f=live(s_inky))]


def black(k=1., n=150, seed=1, glow=True, tgt=(0, 0, .9), box=((-4, 4), (-1.4, 5), (-.4, 4.4)), v=.10):
    """Fourteen hundred metres down: black water, slow snow, a few living lamps. Returns move(t)."""
    K.world((.0012, .004, .009), 1)
    K.Fog(5, 17, (.001, .006, .014), .95)
    q = np.random.RandomState(seed)
    P, ph, r = np.stack([q.uniform(*b, n) for b in box], 1), q.uniform(0, 6.3, n), q.uniform(.004, .013, n)
    SN = W.Dots(n, (.75, .72, .60), .35, "sn")
    LV = W.Dots(9, (.25, 1, .75), 5., "lv")
    X = np.stack([q.uniform(-5, 5, 9), q.uniform(3.5, 6, 9), q.uniform(.6, 4.2, 9)], 1)
    K.light("AREA", (.4, 2.6, 4.2), 44 * k, (.10, .50, .70), 1.8, tgt)
    H_ = box[2][1] - box[2][0]

    def move(t, dz=0.):
        Y = P.copy()
        Y[:, 2] = box[2][0] + (P[:, 2] - box[2][0] - t * v + dz) % H_
        Y[:, 0] += .10 * np.sin(t * .5 + ph)
        SN.set(Y, r)
        LV.set(X + .3 * np.stack([np.sin(t * .4 + X[:, 0]), 0 * X[:, 0], np.cos(t * .5 + X[:, 0])], 1), (.020 + .016 * np.sin(t * 1.5 + X[:, 0] * 7)) * glow + .0003)
    return move


def slope(y0=.0, seed=1.):
    """A steep rock, black and rusty; the ground in front is flat."""
    h = lambda x, y: math.tan(TILT) * max(0, y - y0) + .30 * K.fbm(x * .9 + seed, y * .9, seed, 5) * min(1, max(0, abs(x) - .75) + max(0, y - y0 - 1.3)) + .03 * K.fbm(x * 3, y * 3, seed, 3)
    K.terrain("rw", K.pbr("rwm", (.16, .13, .12), .85, bump=1., bscale=9, col2=(.30, .15, .07), cscale=1.7), (16, 12), 170, lambda x, y: h(x, y + 1.5)).location = (0, 1.5, 0)
    return h


def eggs(n=34, seed=2):
    """Eggs like drops of milk glass, every one with two dark eyes in it, on the slope. Returns (set(t, glow, open), places)."""
    q = random.Random(seed)
    G = K.empty("eg", (0, .62, .345))
    G.rotation_euler.x = TILT
    m = K.pbr("egm", (1, .80, .50), .12, coat=1., sss=.6, emit=(1, .62, .24), es=.35, alpha=.80)
    dk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    L = []
    for i in range(n):
        a, r = i * 2.4, .43 * math.sqrt((i + .5) / n)
        c = (r * 1.45 * math.cos(a), r * .80 * math.sin(a) - .30, 0)
        E = K.empty("eg", c, G)
        E.rotation_euler = (q.uniform(-.25, .25), q.uniform(-.3, .3), q.uniform(-.5, .5))
        V.lathe("eg", [(0, 0), (.018, .01), (.040, .05), (.052, .10), (.044, .145), (.020, .172), (0, .178)], m, E, n=26)
        for s in (-1, 1):
            K.prim("uv_sphere", "ee", dk, E, loc=(s * .018, -.048, .112), radius=.0085, segments=12, ring_count=8)
        L.append((E, q.uniform(0, 6), i))
    b = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    PL = K.light("POINT", (0, .10, .42), 5, (1, .66, .30), .25)
    d = PL.data if hasattr(PL, "data") else PL

    def f(t, glow=.35, gone=None):
        b.default_value = glow * (.85 + .15 * math.sin(t * 2))
        d.energy = 14 * glow
        for E, p, i in L:
            k = 1 if gone is None else 1 - .75 * ease(seg(gone, i * .045, i * .045 + .25))
            E.scale = (1 + .03 * math.sin(t * 2.4 + p), 1, k)
    return f, [G, L]


def mother(s=1.02, pale=0.):
    """She sits on the slope with her arms round the eggs. Returns (O, sit(t, **kw))."""
    c = tuple(lerp(a, b, pale) for a, b in zip(MUM, (.80, .68, .54)))
    O = Q.Octo(s, c, MDOT, .4 * (1 - .6 * pale), (.95, .74, .54), "mo", 1.05, None, (.95, .62, .22))
    O.R.location, O.R.rotation_euler = (0, 1.02, .585), (TILT, 0, 0)
    ang = {0: -1.95, 7: -1.19, 1: -.45, 6: PI + .45, 2: .1, 5: PI - .1, 3: .8, 4: PI - .8}
    AZ = Q.Octo.AZ

    def sit(t, k=1., **kw):
        ar = {}
        for i in range(8):
            a = AZ[i]
            if math.sin(a) < .15:                                                           # the front arms close round the nest
                s_ = 1 if math.cos(a) > 0 else -1
                w = abs(math.cos(a))
                ar[i] = dict(to=(s_ * (.10 + .42 * w), -1.02 + .50 * w + .015 * math.sin(t * 1.2 + i), .07), via=(s_ * (.62 + .25 * w), -.55 + .2 * w, .16), hook=0, lift=.1)
            else:
                ar[i] = dict(len=.85, curl=.05, wave=.10)
        d = dict(look=(.10 * math.sin(t * .5), -.35), lid=.22, low=.42, wide=.25, tilt=.30, breath=.07 * math.sin(t * 1.1), wave=.2)
        d.update(kw)
        ar.update(d.pop("arms", {}))
        O.pose(t, arms=ar, **d)
        for e, p, up, lo, q in O.E:                                                       # a soft look: the lids fall towards the temples
            up.rotation_euler.y = q * .42
    return O, sit


def rov(s=1.):
    """The scientists' diving robot: an orange float, a black frame, two lamps, one careful hand. Faces -y... turn it. Returns (E, lamps, hand)."""
    E = K.empty("rov", (0, 0, 0))
    E.scale = (s,) * 3
    og, bk = K.pbr("rvo", (1, .40, .02), .35, coat=.6), K.pbr("rvb", (.02, .025, .03), .5, coat=.3)
    K.prim("cube", "rv", og, E, loc=(0, 0, .62), scale=(.40, .52, .14), size=2, bevel=.07)
    K.prim("cube", "rv", K.pbr("rvw", (1, .86, .60), .5), E, loc=(0, 0, .62), scale=(.41, .20, .05), size=2, bevel=.01)
    for x in (-.36, .36):
        for y in (-.46, .46):
            K.tube("rv", [(x, y, .52), (x, y, .26), (x, y, .02)], .026, bk, E)
        K.tube("rv", [(x, -.52, .02), (x, 0, .0), (x, .52, .02)], .030, bk, E)
    K.prim("cube", "rv", bk, E, loc=(0, .05, .28), scale=(.27, .36, .15), size=2, bevel=.03)
    L = []
    for x in (-.24, .24):
        K.prim("cylinder", "rv", bk, E, loc=(x, -.56, .44), rot=(PI / 2, 0, 0), radius=.075, depth=.12, vertices=40)
        K.prim("uv_sphere", "rl", K.pbr("rvl", (1, .95, .8), .1, emit=(1, .88, .62), es=2.6), E, loc=(x, -.63, .44), scale=(.062, .02, .062), segments=24, ring_count=12)
        l = K.light("SPOT", (x, -.70, .44), 60, (1, .90, .70), .05, None, E, angle=46, blend=.6)
        l.rotation_euler = (PI / 2 - .10, 0, 0)
        L.append(l)
    K.prim("uv_sphere", "rv", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(0, -.44, .30), radius=.085, segments=30, ring_count=20)
    K.prim("torus", "rv", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, -.50, .30), rot=(PI / 2, 0, 0), major_radius=.070, minor_radius=.010, major_segments=36)
    H = K.empty("rh", (.10, -.5, .10), E)
    return E, L, H


def grip(name="rg"):
    """The hand of the diving robot: set(base, tip) in the world."""
    m = K.pbr("irx", (.72, .74, .70), .18, 1.)
    A_ = [K.prim("cylinder", name, m, None, radius=.028, depth=1, vertices=24) for _ in range(2)]
    J = K.prim("uv_sphere", name, K.pbr("rvb", (.02, .025, .03), .5, coat=.3), None, radius=.048, segments=24, ring_count=16)
    F = [K.tube(name, [(0, 0, 0), (s * .06, 0, .06), (s * .02, 0, .15)], .014, m, None) for s in (-1, 1)]

    def bar(o, a, b):
        d = b - a
        o.location, o.scale = (a + b) / 2, (1, 1, max(.01, d.length))
        o.rotation_mode, o.rotation_quaternion = "QUATERNION", d.to_track_quat("Z", "Y")

    def f(a, b):
        a, b = Vector(a), Vector(b)
        e = (a + b) / 2 + Vector((0, 0, .22))
        bar(A_[0], a, e)
        bar(A_[1], e, b)
        J.location = e
        for o in F:
            o.location, o.rotation_mode, o.rotation_quaternion = b, "QUATERNION", (b - e).to_track_quat("Z", "Y")
    return f


def key(x=-2.2, k=1., tgt=(0, .6, .7)):
    """One warm lamp from the front, one cold from the side."""
    K.light("SPOT", (x, -3.0, 2.8), 420 * k, (1, .84, .58), .25, tgt, angle=40, blend=.8)
    K.light("AREA", (2.8, -1.8, 1.6), 26 * k, (.20, .75, .95), 1.3, tgt)


def s_down(S, T):
    """Down. The last green goes out above them. Two friends sink with a lantern, feet first; the numbers of the depth pass by like floors behind a lift."""
    K.world((.001, .006, .012), 1)
    mv = black(1.6, n=190, seed=3, box=((-4, 4), (-1.4, 5), (-3, 5)))
    z = A.ziad((-.55, .1, 0), .25)
    b = A.burghi(hat=False)
    beam(b, .6)
    LN = K.prim("uv_sphere", "ln", K.pbr("lng", (1, .74, .30), .1, emit=(1, .60, .16), es=6.), None, scale=(.055, .055, .07), segments=24, ring_count=16)
    LI = K.light("POINT", (0, 0, 0), 42, (1, .68, .34), .08)
    K.light("AREA", (-.2, -.4, 4.6), 130, (.10, .75, .70), 1.6, (0, .1, 1))
    K.light("AREA", (-1.6, -3.2, 1.6), 60, (1, .80, .54), 1.2, (0, .1, 1))
    nm = K.pbr("dpt", (1, .78, .36), .4, emit=(1, .66, .22), es=.30)
    N_ = [V.digits(s, nm, .78, .06, .01, None, (1.55, 1.3, 0)) for s in ("\u0664\u0660\u0660", "\u0668\u0660\u0660", "\u0661\u0662\u0660\u0660", "\u0661\u0664\u0660\u0660")]
    d = T.w(1) - .3
    RL = [K.tube("rl", [(2.4, 1.35, 0), (2.62, 1.35, 0), (2.85, 1.35, 0)], .012, nm) for _ in range(14)]
    BB = A.bubbles(24, ((-1.2, 1.2), (-.2, 1), (-1, 4)), seed=8)

    def anim(t, lt, u):
        s = 1 - (1 - min(1, lt / d)) ** 1.8                                                  # fast at first, then slowly
        mv(t, s * 14)
        BB(t * 2.4)
        for i, o in enumerate(N_):
            o.location.z = 1.15 + (s * 9.0 - (2.0, 4.6, 7.0, 9.0)[i])
        for i, o in enumerate(RL):
            o.location.z = (i * .5 + s * 9.0) % 7.0 - 2.2
        put(b, .48, .05, .22 + .05 * math.sin(lt * 1.7), -.15, .08 * math.sin(lt * 1.4))
        C.act(t, 0, look=(.3, -.8), wide=.6, brow=-.8, nod=.12, arms=(1.8 + .1 * math.sin(lt * 3), 1.8 - .1 * math.sin(lt * 3)), blink=lt - 2.0)
        z.location.z, z.rotation_euler.y = .16 + .05 * math.sin(lt * 1.5 + 1), .05 * math.sin(lt * 1.2)
        hands(z, HANG, ((.42, -.40, 1.30, .1, .7), (-.46, -.20, 1.16 + .04 * math.sin(lt * 2), .2, .5)), 1)
        K.face(z, brows=.4, lids=.05, jaw=T.amp(t, "Z"), yaw=.15, pitch=.10, blink=lt - 1.5)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = (z.matrix_world @ z.pose.bones["IK-MSTR-Wrist.L"].matrix).translation
        LN.location = LI.location = h + Vector((.02, -.07, -.17))
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.7, -4.2, u), lerp(2.2, 1.0, u)), (lerp(.10, .40, u), .1, 1.10), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_who(S, T):
    """The lamp in Burghi's forehead slides over the rock, over nothing, over nothing, and stops. Somebody sits there."""
    mv = black(.8, seed=4)
    h = slope(.1)
    O, sit = mother()
    f, _ = eggs()
    b = A.burghi(hat=False)
    l = K.light("SPOT", (0, 0, 0), 170, (1, .88, .62), .10, None, None, angle=21, blend=.5)
    K.light("AREA", (-2.4, -2.8, 2.2), 24, (1, .82, .58), 1.2, (-1.3, -.7, .8))
    z = A.ziad((-2.35, -.2, 0), .7)

    def anim(t, lt, u):
        mv(t)
        f(t, .10)
        sit(t, lid=.30)
        k = ease(seg(lt, .0, .75))
        tgt = Vector((lerp(2.6, .05, k) + .04 * math.sin(lt * 2), 1.0, lerp(1.8, .75, k)))
        put(b, -1.25, -.85, .02, .75)
        C.act(t, T.amp(t, "B") * .7, look=(.6, .1), wide=.8, brow=-.8, yaw=lerp(.7, .28, k), nod=lerp(-.2, .02, k), arms=(.6, .6), blink=lt - 1.4)
        bpy.context.view_layer.update()
        l.location = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.42, .22))
        l.rotation_mode, l.rotation_quaternion = "QUATERNION", (tgt - l.location).to_track_quat("-Z", "Y")
        hands(z, HANG, HANG, 1)
        K.face(z, brows=.5, lids=.1, yaw=.5, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.6, -.5, ease(u)), lerp(-4.0, -4.2, u), lerp(1.6, 1.25, u)), (lerp(-.5, -.35, u), .4, lerp(.92, .88, u)), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_mother(S, T):
    """A mother. Very near: her arms lie round the eggs like a hedge, and in every egg two tiny eyes look out."""
    mv = black(1., seed=5)
    slope(.1, 2.)
    O, sit = mother()
    f, _ = eggs()
    key(-2.0, .9, (0, .6, .5))

    def anim(t, lt, u):
        mv(t)
        f(t, .35 + .15 * math.sin(lt * 1.5))
        sit(t, blink=lt - 1.3)
        cam((lerp(1.1, -.3, ease(u)), lerp(-1.7, -2.6, ease(u)), lerp(.75, 1.25, u)), (lerp(.05, 0, u), .55, lerp(.42, .66, u)), 27, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_since(S, T):
    """Since when? He whispers so softly that only a bubble comes out. Between two stones the sand has the shape of her."""
    mv = black(1., seed=6)
    slope(.1, 3.)
    O, sit = mother()
    f, _ = eggs()
    b = A.burghi(hat=False)
    key(-1.6, .8)
    BB = K.prim("uv_sphere", "bb", K.pbr("bbg", (.75, 1, .95), .02, coat=1., alpha=.2), None, radius=1, segments=30, ring_count=20)

    def anim(t, lt, u):
        mv(t)
        f(t, .3)
        sit(t, look=(-.4, .1), blink=lt - .9)
        put(b, -1.05, -.65, .0, .60, .10)
        C.act(t, T.amp(t, "B") * .7, look=(.6, -.2), wide=.4, brow=-.7, yaw=.2, nod=.10, arms=(.7, 1.9), blink=lt - .6)
        q = seg(lt, .4, 2.2)
        BB.location, BB.scale = (-.86 + .05 * math.sin(lt * 6), -1.1, 1.0 + 1.6 * q), (.05 * min(1, q * 8) + .0002,) * 3
        cam((lerp(.9, -.3, ease(u)), lerp(-3.4, -3.7, u), lerp(1.4, 1.1, u)), (lerp(-.35, -.42, u), .3, lerp(.84, .86, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_again(S, T):
    """The robot comes. It looks. It goes. It comes from the other side, with other weather in the water. It goes. Only one thing in the picture never moves."""
    mv = black(1., seed=7)
    slope(.1, 4.)
    O, sit = mother()
    f, _ = eggs()
    E, L, H = rov(.92)
    key(-2.4, .35)
    d = T.w(5) - T.w(4)

    def anim(t, lt, u):
        mv(t + 40 * int(lt / d * 3), 0)
        f(t, .25)
        v = lt / d * 3                                                                       # three visits
        n, q = int(v), v - int(v)
        s = (1, -1, 1)[n % 3]
        k = ease(min(1, q / .35)) - ease(max(0, (q - .72) / .28))
        E.location = (s * lerp(3.9, 1.35, k), lerp(-1.6, -.45, k), lerp(1.7, .95, k) + .04 * math.sin(lt * 3))
        E.rotation_euler = (.0, .10 * s * (1 - k), -s * lerp(1.7, 2.3, k))
        for l in L:
            (l.data if hasattr(l, "data") else l).energy = 150 * k + 6
        O.skin(col=tuple(lerp(a, b, .30 * n) for a, b in zip(MUM, (.80, .68, .54))))
        sit(t, lid=.24 + .07 * n)
        cam((lerp(-.5, .5, u), lerp(-3.9, -4.2, u), lerp(1.7, 1.35, u)), (0, .4, lerp(.95, .98, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_week(S, T):
    """A week? A month? Burghi counts with a calendar, page by page; the pages float up into the dark, and he has none left."""
    mv = black(1.1, seed=8)
    slope(.4, 5.)
    b = A.burghi(hat=False)
    key(-1.8, .9, (-.1, 0, .9))
    pg, rd = K.pbr("pgc", (1, .88, .62), .8, sss=.2), K.pbr("trd", (.62, .03, .02), .7)
    q = random.Random(6)
    P = []
    for i in range(16):
        E = K.empty("pg", (0, 0, 0))
        V_ = [(x * .13, .03 * math.cos(v * 4 + i), .30 * v) for v in np.linspace(0, 1, 7) for x in (-1, -.33, .33, 1)]
        K.mesh("pg", V_, [(j * 4 + k, j * 4 + k + 1, j * 4 + k + 5, j * 4 + k + 4) for j in range(6) for k in range(3)], pg, E).modifiers.new("s", "SOLIDIFY").thickness = .004
        K.prim("cube", "pg", rd, E, loc=(0, .02, .27), scale=(.13, .018, .028), size=2)
        P.append((E, q.uniform(-1, 1), q.uniform(-.5, .6), q.uniform(-2, 2), i))
    d = T.w(6) - T.w(5)

    def anim(t, lt, u):
        mv(t)
        put(b, -.15, -.1, .03 * abs(math.sin(lt * 9)), .10)
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 8), lerp(.1, .8, seg(lt, d * .5, d))), wide=lerp(.2, .9, u), brow=lerp(.1, -1, u), tilt=.08 * math.sin(lt * 5), nod=lerp(.05, -.10, u), arms=(1.6 + .5 * math.sin(lt * 14), 1.6), blink=lt - .8)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        for E, a, c, r, i in P:
            t0 = i / 16 * d * .75
            k = lt - t0
            if k < 0:
                E.location, E.rotation_euler = h + Vector((-.03 + .004 * i, -.05 - .006 * (16 - i), -.12)), (0, 0, .1)
            else:
                E.location = h + Vector((a * (.5 * k + .25 * k * k), c * k, .9 * k + .12 * math.sin(k * 5 + i)))
                E.rotation_euler = (r * k, a * 2 * k, r * k * .6)
        cam((lerp(-.9, .4, ease(u)), lerp(-2.9, -3.5, u), lerp(.8, 1.15, u)), (lerp(-.1, .0, u), .0, lerp(1.0, 1.18, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_four(S, T):
    """Four years: four small suns go up over her, one after another. And five months: five moons. She does not look up."""
    mv = black(1.2, seed=9, glow=False)
    slope(.1, 6.)
    O, sit = mother(pale=.35)
    f, _ = eggs()
    key(-2.2, .55)
    nw = len(T.lines[6]["words"])
    w = lambda i: T.w(6, min(i, nw - 1)) - T.w(6) + .3
    SU = []
    sm, mm = K.pbr("snc", (1, .55, .10), .4, emit=(1, .46, .06), es=1.2), K.pbr("mnc", (1, .92, .70), .5, emit=(1, .85, .55), es=1.1, bump=.5, bscale=8)
    for i in range(4):
        E = K.empty("su", (0, 0, 0))
        K.prim("uv_sphere", "su", sm, E, radius=.17, segments=40, ring_count=26)
        for j in range(12):
            a = 2 * PI * j / 12
            K.tube("su", [(.21 * math.cos(a), 0, .21 * math.sin(a)), (.26 * math.cos(a), 0, .26 * math.sin(a)), ((.31 + .03 * (j % 2)) * math.cos(a), 0, (.31 + .03 * (j % 2)) * math.sin(a))], .018, sm, E, [1.2, 1, .3])
        SU.append((E, -.98 + .65 * i, 2.02 + (.0, .18, .18, .0)[i], w(0) + .10 + .24 * i))
    for i in range(5):
        E = K.empty("mo", (0, 0, 0))
        K.prim("uv_sphere", "mo", mm, E, radius=.085, segments=36, ring_count=24)
        SU.append((E, -.70 + .35 * i, 1.50 + (.0, .07, .10, .07, .0)[i], w(2) + .10 + .18 * i))
    PL = K.light("POINT", (0, .2, 1.9), 1, (1, .60, .22), .5)
    pd = PL.data if hasattr(PL, "data") else PL

    def anim(t, lt, u):
        mv(t)
        f(t, .3)
        sit(t, blink=lt - 2.2)
        n = 0
        for i, (E, x, z_, t0) in enumerate(SU):
            k = seg(lt, t0, t0 + .45)
            e = 1 - (1 - k) ** 3
            E.location = (x, .75, lerp(.6, z_, e) + .02 * math.sin(lt * 2 + i))
            E.scale = (max(.0002, min(1, k * 2) * (1 + .15 * math.sin(PI * k))),) * 3
            E.rotation_euler.y = lt * .5
            n += k * (1 if i < 4 else .3)
        pd.energy = 9 * n
        cam((lerp(.9, -.4, ease(u)), lerp(-3.3, -4.1, u), lerp(1.0, 1.35, u)), (0, .5, lerp(1.10, 1.32, ease(u))), 25, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_eat(S, T):
    """And what did she eat? He turns his belly out: a candy, a bolt, half a biscuit. He would give her everything."""
    mv = black(1., seed=10)
    slope(.1, 7.)
    O, sit = mother(pale=.35)
    f, _ = eggs()
    b = A.burghi(hat=False)
    key(-1.6, .85)
    cd = K.empty("cd", (0, 0, 0))
    K.prim("uv_sphere", "cd", K.pbr("cdm", (.95, .30, .03), .2, coat=1.), cd, scale=(.05, .04, .04), segments=24, ring_count=16)
    for s in (-1, 1):
        K.prim("cone", "cd", K.pbr("cdw", (1, .85, .4), .3, coat=.8), cd, loc=(s * .075, 0, 0), rot=(0, -s * PI / 2, 0), radius1=.035, radius2=.005, depth=.05, vertices=20)
    bi = K.prim("cylinder", "cd", K.pbr("bsc", (.78, .44, .14), .8, bump=.6, bscale=30), None, radius=.07, depth=.025, vertices=30)

    def anim(t, lt, u):
        mv(t)
        f(t, .3)
        sit(t, look=(-.4, .05))
        put(b, -1.0, -.70, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, .0), wide=.3, brow=-.8, yaw=.12, tilt=-.08, arms=(1.35, 1.35 + .1 * math.sin(lt * 4)), blink=lt - .9)
        bpy.context.view_layer.update()
        cd.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.04, .08))
        cd.rotation_euler = (0, .3 * math.sin(lt * 3), .4)
        bi.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.04, .06))
        bi.rotation_euler = (1.2, .2, 0)
        cam((lerp(-1.1, .1, ease(u)), lerp(-3.2, -3.6, u), lerp(.8, 1.15, u)), (lerp(-.45, -.38, u), .3, lerp(.84, .88, u)), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_offer(S, T):
    """The robot holds out a crab, politely, like a waiter. She turns her eyes away, and puts one more arm over the eggs. From the dark an orange arm takes the crab. It is not a mother."""
    mv = black(1., seed=11)
    slope(.1, 8.)
    O, sit = mother(pale=.45)
    f, _ = eggs()
    E, L, H = rov(.92)
    g = grip()
    cr, cm = A.crab(None, (1, .20, .05), 1.0)
    key(-2.4, .55)
    LO = Q.loose(None, r=.075, length=2.0)
    nw = len(T.lines[8]["words"])
    a = T.w(8, nw - 1) - T.w(8) + .3
    d = T.we(8) + .2 - T.w(8) + .3

    def anim(t, lt, u):
        mv(t)
        f(t, .3)
        k = ease(seg(lt, .1, 1.0))
        E.location = (lerp(2.6, 1.72, k), -.35, .80 + .03 * math.sin(lt * 2))
        E.rotation_euler = (0, 0, -1.95)
        for l in L:
            (l.data if hasattr(l, "data") else l).energy = 60
        tip = Vector((lerp(1.5, .72, ease(seg(lt, .6, 1.5))), -.12, .92 + .03 * math.sin(lt * 3)))
        g((1.42, -.45, .92), tip)
        q = ease(seg(lt, a + .05, d))
        cr.location, cr.rotation_euler = tip.lerp(Vector((2.2, .2, 2.7)), q) + Vector((-.05, 0, -.02)), (0, .2 * math.sin(lt * 9), -.5)
        cm(t, .7, 2.)
        e = ease(seg(lt, 1.6, 2.1))
        sit(t, look=(lerp(.7, -.7, e), lerp(.2, -.3, e)), lid=lerp(.20, .45, e))
        s = ease(seg(lt, a - .7, a))
        tp = Vector((1.6, .5, 2.9)).lerp(tip + Vector((.02, .02, .10)), s) if lt < a + .05 else tip.lerp(Vector((2.2, .2, 2.7)), q) + Vector((.02, .02, .10))
        LO.set(*Q.reach((2.4, .9, 3.3), (-.3, -.3, -.3), tp, via=(tp.x + .35, .4, tp.z + .55), hook=.45))
        cam((lerp(-.9, .3, ease(u)), lerp(-3.4, -3.9, u), lerp(1.3, 1.25, u)), (lerp(.25, .35, u), .3, lerp(.86, 1.02, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


BABY = (1, .72, .36)


def babies(n=90, seed=3):
    """Little lights with eight threads. set(t, k): k = seconds since the first egg opened."""
    q = np.random.RandomState(seed)
    m = K.pbr("bbm", (1, .80, .48), .3, sss=.5, emit=(1, .50, .12), es=.75)
    dk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    B0 = K.empty("by", (0, 0, -90))
    K.prim("uv_sphere", "by", m, B0, loc=(0, 0, .030), scale=(.028, .028, .036), segments=16, ring_count=12)
    for s in (-1, 1):
        K.prim("uv_sphere", "by", dk, B0, loc=(s * .014, -.026, .024), radius=.0075, segments=10, ring_count=6)
    for i in range(6):
        a = 2 * PI * i / 6
        K.tube("by", [(.012 * math.cos(a), .012 * math.sin(a), .005), (.030 * math.cos(a), .030 * math.sin(a), -.02), (.026 * math.cos(a + .3), .026 * math.sin(a + .3), -.055)], .0055, m, B0, [1.2, .8, .2])
    BS = [clone(B0)[0] for _ in range(n)]
    P0 = np.stack([q.uniform(-.55, .55, n), q.uniform(.05, .45, n), q.uniform(.12, .40, n)], 1)
    t0, sp, ph, dr = np.sort(q.uniform(0, 2.2, n)), q.uniform(.45, .85, n), q.uniform(0, 6.3, n), q.uniform(-1, 1, (n, 2))

    def f(t, k, s=1.):
        for i, B in enumerate(BS):
            v = k - t0[i]
            if v < 0:
                B.location = (0, 0, -90)
                continue
            r = .35 + .30 * v
            pu = .06 * math.sin(v * 7 + ph[i])
            B.location = (P0[i, 0] + dr[i, 0] * .55 * v + .10 * math.sin(v * 2 + ph[i]), P0[i, 1] + (dr[i, 1] * .5 - .35) * v * .6, P0[i, 2] + sp[i] * v + pu)
            B.scale = (min(1, v * 3) * s * (1 - .15 * math.sin(v * 7 + ph[i])),) * 2 + (min(1, v * 3) * s * (1 + .2 * math.sin(v * 7 + ph[i])),)
            B.rotation_euler = (.3 * math.sin(v * 2 + ph[i]), .3 * math.cos(v * 2 + ph[i]), ph[i] * .1)
    return f


def s_hatch(S, T):
    """Nobody speaks. The first egg opens, then ten, then all of them. A rain of little lamps goes up, and her whole face is gold."""
    mv = black(1.2, seed=12)
    slope(.1, 9.)
    O, sit = mother(pale=.6)
    f, _ = eggs()
    by = babies()
    key(-2.2, .45)
    PL = K.light("POINT", (0, -.2, 1.0), 1, (1, .62, .24), .5)
    pd = PL.data if hasattr(PL, "data") else PL

    def anim(t, lt, u):
        mv(t)
        k = lt - .3
        by(t, k * 1.25, 1.15)
        f(t, lerp(1.1, .15, seg(k, 0, 2.6)), k)
        pd.energy, PL.location.z = 70 * math.sin(PI * min(1, .1 + seg(k, 0, 3.4) * .8)), lerp(.5, 2.0, u)
        sit(t, look=(.15 * math.sin(lt), lerp(-.4, .9, seg(lt, .6, 2.2))), lid=lerp(.3, .08, seg(lt, .4, 1.2)), low=.50, tilt=lerp(.25, .45, u), blink=lt - 2.0)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.6, -4.0, ease(u)), lerp(.8, 1.2, u)), (0, .5, lerp(.62, 1.30, ease(u))), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_gone(S, T):
    """The little ones are a new sky, far above. The robot comes back and shines on the rock: empty shells of eggs, and the place where she sat. That is all."""
    mv = black(1., seed=13)
    slope(.1, 9.)
    f, _ = eggs()
    E, L, H = rov(.92)
    by = babies(60, 5)
    K.light("AREA", (-2.4, -2.8, 2.4), 16, (1, .80, .56), 1.2, (0, .5, .5))
    m = K.pbr("shd", (.05, .035, .03), .95)

    def anim(t, lt, u):
        mv(t)
        by(t, 3.2 + lt * .8, 1.2)
        f(t, .06, 99)
        E.location = (lerp(-2.4, -1.45, ease(u)), -.75, 1.0 + .04 * math.sin(lt * 1.6))
        E.rotation_euler = (.0, 0, 2.3 - .25 * u)
        for l in L:
            (l.data if hasattr(l, "data") else l).energy = 190 + 8 * math.sin(lt * 13)
        cam((lerp(.8, .1, ease(u)), lerp(-3.5, -4.6, ease(u)), lerp(1.1, 1.5, u)), (lerp(-.05, -.10, u), .5, lerp(.75, 1.35, ease(u))), 25, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_long(S, T):
    """One of the small lamps has come back. It sits down on Burghi's claw. He does not dare to breathe, and he never breathed anyway."""
    mv = black(1.1, seed=14)
    slope(.6, 3.)
    b = A.burghi(hat=False)
    by = babies(1, 5)
    B0 = bpy.data.objects["by"]
    key(-1.8, .75, (-.05, 0, .9))
    PL = K.light("POINT", (0, 0, 0), 5, (1, .62, .24), .08)

    def anim(t, lt, u):
        mv(t)
        by(t, -1)
        put(b, .05, .0, 0, .0)
        C.act(t, T.amp(t, "B") * .8, look=(.55, lerp(.4, -.25, seg(lt, 0, .7))), wide=.4, brow=-.5, yaw=.25, nod=.08, tilt=.10, arms=(.3, 1.75), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        q = ease(seg(lt, 0, .8))
        B0.location = h + Vector((lerp(.5, .0, q), -.03, lerp(.9, .15, q) + .015 * math.sin(lt * 4)))
        B0.scale, B0.rotation_euler = (2.0, 2.0, 2.0 + .25 * math.sin(lt * 5)), (0, .2 * math.sin(lt * 2), .3 * math.sin(lt * 1.3))
        PL.location = B0.location + Vector((0, -.12, .05))
        cam((lerp(1.0, .1, ease(u)), lerp(-2.5, -2.8, u), lerp(1.3, 1.1, u)), (lerp(.18, .14, u), .0, lerp(.98, 1.0, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_year(S, T):
    """A year, or two. Along an arc of light: a spark, a child, a hunter, a mother; and one sun, two suns behind them. The arc is short, and very bright."""
    mv = black(1.3, seed=15, glow=False)
    K.prim("cylinder", "fl", K.pbr("mfl2", (.01, .05, .08), .08, coat=1.), None, loc=(0, 0, -.03), radius=9, depth=.06, vertices=90)
    s = np.linspace(0, 1, 9)
    AP = [(-2.1 + 4.2 * x, .3, .40 + 1.05 * math.sin(PI * x)) for x in s]
    K.tube("arc", AP, .020, K.pbr("arm2", (1, .55, .14), .3, emit=(1, .50, .10), es=.45), None, [.3, .8, 1, 1.2, 1.3, 1.2, 1, .8, .3])
    O = [Q.Octo(q, c, d, .55, name="y%d" % i) for i, (q, c, d) in enumerate(((.26, (1, .66, .30), (.7, .3, .05)), (.52, (1, .40, .10), (.55, .08, .02)), (.74, (.80, .16, .05), (.4, .03, .02)), (.62, (.70, .50, .36), (.4, .22, .14))))]
    XS = (.07, .34, .64, .93)
    sm = K.pbr("snc", (1, .55, .10), .4, emit=(1, .46, .06), es=2.0)
    SU = [K.prim("uv_sphere", "su", sm, None, loc=(x, 2.6, 2.4), radius=.30, segments=50, ring_count=30) for x in (-.95, .95)]
    nw = len(T.lines[11]["words"])
    w = lambda i: T.w(11, min(i, nw - 1)) - T.w(11) + .3
    z = A.ziad((-2.5, -.3, 0), .5)
    K.light("AREA", (-2.9, -3.0, 2.2), 50, (1, .84, .60), 1.0, (-2.5, 0, 1.1))
    D = W.Dots(30, (1, .88, .55), 5., "tr")
    key(-1.8, .8, (0, .2, 1.0))
    K.light("AREA", (.6, -3.4, 2.8), 60, (1, .82, .58), 1.6, (.3, .2, 1.1))

    def at(x):
        return Vector((-2.1 + 4.2 * x, .3, .43 + 1.05 * math.sin(PI * x)))

    def anim(t, lt, u):
        mv(t)
        g = lerp(-.02, 1.02, ease(seg(lt, .2, w(nw - 1) + .4)))
        for o, x in zip(O, XS):
            k = ease(seg(g, x - .10, x + .02))
            o.R.location = at(x) + Vector((0, 0, .04 * math.sin(lt * 2 + x * 9)))
            o.R.scale = (max(.001, k * o_s[o]),) * 3
            o.pose(t, look=(.6 * math.cos(PI * x), .1), lid=.2 + .4 * (x > .9), spread=.75, arms={i: dict(first=.2, up=-.3, curl=-.10, floor=False, len=.7) for i in range(8)})
        for i, o in enumerate(SU):
            k = ease(seg(lt, w((nw - 2, nw - 1)[i]) - .1, w((nw - 2, nw - 1)[i]) + .3))
            o.scale = (max(.001, k * (1 + .03 * math.sin(lt * 3))),) * 3
        q = g - np.arange(30) / 30 * .22
        q = np.clip(q, 0, 1)
        D.set(np.stack([-2.1 + 4.2 * q, 0 * q + .22, .43 + 1.05 * np.sin(PI * q)], 1), np.linspace(.040, .004, 30) * (g < 1.01))
        hands(z, HANG, ((.42, -.42, 1.24, .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.3, lids=0, jaw=T.amp(t, "Z") * .85, yaw=.40, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.4, .6, ease(u)), lerp(-4.3, -4.7, u), lerp(1.0, 1.4, u)), (lerp(-.35, -.05, u), .2, lerp(1.12, 1.20, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    o_s = {o: q for o, q in zip(O, (.26, .52, .74, .62))}
    return anim


def s_inky(S, T):
    """Burghi looks up. Far above, one thin shaft of morning. He says it to himself, and for the first time he says: Inky."""
    mv = black(1.4, seed=16, n=200)
    slope(.8, 4.)
    b = A.burghi(hat=False)
    z = A.ziad((-1.05, .25, 0), .25)
    m = K.pbr("lgr2", (1, .9, .6), .5, alpha=.06, emit=(1, .80, .42), es=.5)
    R = [K.prim("cone", "ry", m, None, loc=(.35 + .25 * i, 1.2 + .3 * i, 2.6), rot=(0, .16 - .1 * i, 0), radius1=.75 + .2 * i, radius2=.12, depth=6.5, vertices=50, end_fill_type="NOTHING") for i in range(3)]
    SP = K.light("SPOT", (.55, -.3, 5.2), 700, (1, .82, .50), .25, (.15, .0, .6), angle=24, blend=.8)
    key(-2.0, .55, (-.3, 0, .9))
    by = babies(26, 9)

    def anim(t, lt, u):
        mv(t)
        by(t, 2.5 + lt * .5, 1.2)
        for i, o in enumerate(R):
            o.rotation_euler.y = .16 - .1 * i + .02 * math.sin(lt * .8 + i)
        k = ease(seg(lt, .3, 1.5))
        put(b, .30, -.05, 0, -.05)
        C.act(t, T.amp(t, "B") * .85, look=(.1, lerp(-.2, .9, k)), wide=.3, brow=lerp(-.8, .2, k), nod=lerp(.10, -.22, k), arms=(.5, .7), blink=lt - 2.0)
        hands(z, HANG, ((.34, -.32, 1.16, .1, .5), HANG[1]), ease(seg(lt, .8, 1.4)))
        K.face(z, brows=.3, lids=-.05, jaw=0, yaw=lerp(.35, .15, k), pitch=lerp(.05, -.12, k), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(.8, -.1, ease(u)), lerp(-3.0, -3.9, u), lerp(1.2, .75, u)), (lerp(-.10, -.15, u), .1, lerp(1.05, 1.45, ease(u))), 25, roll=lerp(.04, -.03, u))
        return {}
    return anim
