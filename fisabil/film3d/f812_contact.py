"""FILM 8, scene 12: first contact. A barrel lands in the dark like a capsule; plankton for stars; an eye opens; a claw and an arm meet half way.

Lines: 0 B Ziad? where are we? is this space? | 1 Z do not move. somebody is looking at you | 2 B he has three hearts... and blue blood... and arms that taste. Ziad! an alien! | 3 Z no, he is from our sea. but his mind was built another way | 4 Z stretch out your hand. slowly. | (an arm comes out of the dark) | 5 B he greets me! | 6 Z he is tasting you | 7 B and what does he think? | 8 Z oil... and popcorn | 9 B he does not bite. and does not shout. why do we chase him? | 10 Z that is a good question
The arm of Inky: takes the last popcorn.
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
    from f807_otto import splash
    from f811_nut import b_vis, peep, tub
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "Scientific American"), (6, 6, "OIST")]
SKIN, DOT = (.86, .16, .055), (.42, .03, .03)


def put(b, x, y, z=0., yaw=0., roll=0.):
    place(b, x, y, z, yaw)
    b.rotation_euler.y = roll


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_land)), dict(t0=w(1) - .3, f=live(s_eye)), dict(t0=w(2) - .3, f=live(s_list)), dict(t0=w(3) - .3, f=live(s_tree)), dict(t0=w(4) - .3, f=live(s_reach)), dict(t0=w(5) - .3, f=live(s_shake)),
            dict(t0=w(6) - .3, f=live(s_taste)), dict(t0=w(7) - .3, f=live(s_verdict)), dict(t0=w(8) - .3, f=live(s_menu)), dict(t0=w(9) - .3, f=live(s_beside)), dict(t0=w(10) - .3, f=live(s_good))]


def nebula(loc=(0, 9, 2.5), size=(16, 9), seed=1., cols=((.002, .010, .035), (.006, .050, .110), (.020, .210, .200), (.55, .22, .04)), k=1.):
    """Glowing water far away, like a cloud between the stars."""
    m = bpy.data.materials.new("neb")
    m.use_nodes = True
    nt = m.node_tree
    A_, L = nt.nodes.new, nt.links.new
    tc, mp, n1, n2, ad, rp, em = A_("ShaderNodeTexCoord"), A_("ShaderNodeMapping"), A_("ShaderNodeTexNoise"), A_("ShaderNodeTexNoise"), A_("ShaderNodeMath"), A_("ShaderNodeValToRGB"), A_("ShaderNodeEmission")
    mp.inputs["Location"].default_value = (seed * 3.1, seed, seed * 1.7)
    mp.inputs["Scale"].default_value = (.13, .13, .20)
    n1.inputs["Detail"].default_value, n1.inputs["Distortion"].default_value = 6, .9
    n1.inputs["Scale"].default_value, n2.inputs["Scale"].default_value = 1.6, 5.
    ad.operation = "MULTIPLY_ADD"
    ad.inputs[1].default_value = .82
    L(tc.outputs["Object"], mp.inputs[0])
    L(mp.outputs[0], n1.inputs["Vector"])
    L(mp.outputs[0], n2.inputs["Vector"])
    s = A_("ShaderNodeMath")
    s.operation = "MULTIPLY"
    s.inputs[1].default_value = .18
    L(n2.outputs[0], s.inputs[0])
    L(n1.outputs[0], ad.inputs[0])
    L(s.outputs[0], ad.inputs[2])
    e = rp.color_ramp
    e.elements[0].position, e.elements[1].position = .40, .72
    e.elements[0].color, e.elements[1].color = (*cols[0], 1), (*cols[3], 1)
    for p, c in ((.50, cols[1]), (.61, cols[2])):
        e.elements.new(p).color = (*c, 1)
    L(ad.outputs[0], rp.inputs[0])
    L(rp.outputs[0], em.inputs[0])
    em.inputs[1].default_value = 1.4 * k
    L(em.outputs[0], nt.nodes["Material Output"].inputs[0])
    o = K.mesh("nbp", [(-size[0], 0, -size[1]), (size[0], 0, -size[1]), (size[0], 0, size[1]), (-size[0], 0, size[1])], [(0, 1, 2, 3)], m, None, smooth=False, loc=loc)
    o.visible_shadow = False
    return o


def deep(k=1., seed=1., floor=True, n=130, tgt=(0, 0, .9), box=((-6, 6), (.5, 8), (.1, 5.5))):
    """Night water that looks like space: clouds of light, living stars, a dark sea floor. Returns move(t, wake) : wake = a point the stars flee from."""
    K.world((.003, .010, .026), 1)
    nebula(seed=seed, k=k)
    if floor:
        K.terrain("sdn", K.pbr("snn", (.05, .13, .18), .9, bump=.7, bscale=12, col2=(.02, .06, .10), cscale=1.4), (30, 24), 120, lambda x, y: .10 * K.fbm(x * .5, y * .5, seed, 3) * min(1, max(0, math.hypot(x, y) - 1.2)) + .5 * max(0, y - 4) * .35)
    q = np.random.RandomState(int(seed * 10))
    P = np.stack([q.uniform(*box[0], n), q.uniform(*box[1], n), q.uniform(*box[2], n)], 1)
    ph, r = q.uniform(0, 6.3, n), q.uniform(.006, .022, n)
    D = [W.Dots(n // 3, c, 3.4, "st%d" % i) for i, c in enumerate(((1, .80, .40), (.45, 1, .70), (1, .52, .18)))]
    K.light("AREA", (-2.8, -3.6, 3.0), 150 * k, (1, .80, .54), 1.4, tgt)
    K.light("AREA", (3.0, -1.6, 2.4), 48 * k, (.20, .85, .95), 1.4, tgt)
    K.light("AREA", (.4, 2.8, 3.6), 190 * k, (.15, .70, .90), 1.8, tgt)

    def move(t):
        X = P + .10 * np.stack([np.sin(t * .5 + ph), np.cos(t * .4 + 2 * ph), np.sin(t * .6 + 3 * ph)], 1)
        R = r * (.55 + .45 * np.sin(t * 2.2 + ph * 5))
        for i, d in enumerate(D):
            m = n // 3
            d.set(X[i * m:(i + 1) * m], R[i * m:(i + 1) * m])
    return move


def beam(b, k=1.):
    """The lamp in Burghi's forehead."""
    H = bpy.data.objects["b_head"]
    l = K.light("SPOT", (0, -.36, .22), 90 * k, (1, .88, .60), .06, None, H, angle=34, blend=.7)
    l.rotation_euler = (PI / 2 - .12, 0, 0)
    return l


def cheeks(O, k=1.):
    """A soft light that keeps the face of the octopus alive."""
    return K.light("POINT", (0, -.75, .55), 9 * k, (1, .62, .32), .2, None, O.R)


def s_land(S, T):
    """The barrel comes down like a capsule on a moon nobody knows. Dust. A hiss. The lid lifts, and a round head with a lamp says something historic."""
    mv = deep(1.1, 1.)
    G = K.empty("cap", (0, 0, 0))
    TB, f = tub(G)
    TP, f2 = tub(None)
    see = peep(TP, .40, f2(.40), True)
    b = A.burghi(hat=False)
    beam(b)
    z = A.ziad((-1.55, .35, 0), .55)
    X = splash(70, "ds", (.30, .62, .66), .035, 4)
    BB = A.bubbles(30, ((-.5, .5), (-.1, .5), (0, 3.4)), seed=8)
    JT = W.Dots(24, (.8, 1, .9), .6, "jt")
    R = np.random.RandomState(8).rand(24, 4)

    def anim(t, lt, u):
        mv(t)
        BB(t)
        k = seg(lt, 0, .62)
        z0 = 2.4 * (1 - k) ** 1.4 + .10 * math.sin(PI * seg(lt, .62, .95))
        G.location, G.rotation_euler = (0, 0, z0), (0, .12 * (1 - k) * math.sin(lt * 9), 0)
        X((0, 0, .05), lt - .60, (0, -.1, .25), 1.7)
        o_ = ease(seg(lt, .80, 1.15))
        put(b, 0, 0, z0 + .06 + .12 * o_, 0, 0)
        b_vis(b, lt > .80)
        TP.location, TP.rotation_euler = (-.10 * o_, .06, 1.49 + z0 + .52 * o_ + .015 * math.sin(lt * 40) * (lt < 1.2)), (.15 * o_, PI + .30 * o_, 0)
        see(0, 0, 0)
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 1.9), .5), wide=.9, brow=-.8, yaw=.45 * math.sin(lt * 1.9 - .3), arms=(1.0, 1.0), blink=lt - 2.0)
        q = R[:, 3]
        a = q * 6.3
        s = np.maximum(0, lt - .8)
        JT.set(np.stack([(.5 + 1.1 * s * R[:, 0]) * np.cos(a), (.5 + 1.1 * s * R[:, 0]) * np.sin(a), .76 + z0 + .1 * R[:, 1] + .3 * s * R[:, 2]], 1), .030 * math.exp(-s * 1.6) * (lt > .8) + .0004)
        hands(z, HANG, ((.34, -.40, 1.22, .1, .8), (-.36, -.40, 1.22, .1, .8)), ease(seg(lt, .4, .8)))
        K.face(z, brows=.6, lids=.15, jaw=0, yaw=.35, pitch=-.06, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(1.6, .3, ease(u)), lerp(-3.9, -3.4, u), lerp(.45, 1.15, u)), (lerp(-.1, -.12, u), .1, lerp(1.0, 1.22, u)), 25, roll=lerp(.08, -.03, u))
        return {}
    return anim


def bigeye(loc, r=1.5):
    """An octopus eye as big as a door. Returns look(x, y, open)."""
    E = K.empty("be", loc)
    m, f = Q.skin("bes", SKIN, DOT, .7)
    bl = K.prim("uv_sphere", "be", K.pbr("bei", (.95, .36, .04), .10, coat=1., emit=(1, .42, .05), es=.12, bump=.5, bscale=9, col2=(1, .62, .12), cscale=3.), E, scale=(r, r * .55, r), segments=90, ring_count=60)
    a = np.linspace(0, 2 * PI, 22)
    for q, w, y in ((1.24, .36, .10), (1.62, .50, .55)):                                      # the folds of skin round it
        g = K.tube("bf", [(q * r * math.cos(x), y * r, q * r * math.sin(x) * .92) for x in a], w * r, m, E)
        g.visible_shadow = False
    PU = K.empty("bp", (0, 0, 0), E)
    n = 60
    P = []
    for i in range(n):
        a = 2 * PI * i / n
        P.append((.62 * r * abs(math.cos(a)) ** .75 * math.copysign(1, math.cos(a)), 0, .17 * r * abs(math.sin(a)) ** .9 * math.copysign(1, math.sin(a)) + .07 * r * math.cos(2 * a)))
    K.mesh("bp", P + [(0, 0, 0)], [(i, (i + 1) % n, n) for i in range(n)], K.pbr("5k", (.01, .01, .02), .04, coat=1.), PU, smooth=False)
    L = []
    for s in (1, -1):
        V_, F = [], []
        a_, b_ = 60, 16
        for j in range(b_ + 1):
            for i in range(a_ + 1):
                p, t = PI * j / b_ / 2, PI * i / a_
                V_.append((1.16 * r * math.cos(t), -.72 * r * math.sin(t) * math.cos(p) - .0, 1.16 * r * math.sin(t) * math.sin(p) * s))
        F = [(j * (a_ + 1) + i, j * (a_ + 1) + i + 1, (j + 1) * (a_ + 1) + i + 1, (j + 1) * (a_ + 1) + i) for j in range(b_) for i in range(a_)]
        o = K.mesh("bl", V_, F, m, E)
        o.modifiers.new("s", "SOLIDIFY").thickness = .10
        at = o.data.attributes.new("rest", "FLOAT_VECTOR", "POINT")
        at.data.foreach_set("vector", (np.array(V_, np.float32) * .35).ravel())
        L.append((o, s))

    def look(x, y, op):
        PU.location = (x * r * .22, -.56 * r, y * r * .2)
        PU.scale = (1, 1, 1)
        for o, s in L:
            o.rotation_euler.x = -s * lerp(.0, .60, op)
    return look


def s_eye(S, T):
    """Do not move, says Ziad. Behind the capsule the night opens one eye. It is higher than the capsule."""
    mv = deep(.75, 2.)
    E = bigeye((.55, 2.7, 1.55), 1.25)
    K.light("AREA", (.4, -1.0, 3.6), 60, (1, .66, .36), 1.2, (.55, 2.2, 1.6))
    TB, f = tub()
    TB.location = (.75, -.35, 0)
    b = A.burghi(hat=False)
    z = A.ziad((-.95, -.25, 0), .35)

    def anim(t, lt, u):
        mv(t)
        o_ = ease(seg(lt, .45, 1.5))
        bl = 1 - math.sin(PI * seg(lt, 2.0, 2.22))
        E(lerp(-.5, .1, u) + .3 * math.sin(lt * 1.3), -.2, o_ * bl)
        put(b, .75, -.35, .12, -.1)
        C.act(t, 0, look=(lerp(-.7, .5, seg(lt, 1.4, 1.7)), .1), wide=.8, brow=-1, arms=(.9, .9), yaw=-.3, blink=lt - .9, shake=1.2 * seg(lt, 1.5, 1.8))
        hands(z, HANG, ((.46, -.42, 1.08, -.4, 1.0), (-.36, -.36, 1.20, -.6, .9)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.9, lids=.35, jaw=T.amp(t, "Z") * .8, yaw=lerp(.45, .30, u), blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-.9, .3, ease(u)), lerp(-3.3, -3.7, u), lerp(1.0, 1.3, u)), (lerp(-.05, .0, u), .3, lerp(1.34, 1.42, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def heartpts(n=26, s=.26):
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    return np.stack([s * np.sin(a) ** 3, 0 * a, s * (13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)) / 16], 1)


def s_list(S, T):
    """Burghi writes the evidence in the sky, with stars: three hearts, a blue drop, an arm with a tongue on it. The sum, underlined twice: a creature from space."""
    mv = deep(.8, 3., n=90)
    b = A.burghi(hat=False)
    beam(b)
    K.light("AREA", (-.2, -2.4, 2.2), 40, (1, .86, .62), 1.0, (-.9, 0, .8))
    nw = len(T.lines[2]["words"])
    w = lambda i: T.w(2, min(i, nw - 1)) - T.w(2) + .3
    H = heartpts()
    red, blue, or_ = W.Dots(78, (1, .16, .05), 3.2, "h3"), W.Dots(40, (.05, .35, 1), 3.4, "dr"), W.Dots(90, (1, .62, .15), 3.0, "ar")
    a = np.linspace(0, 2 * PI, 40, endpoint=False)
    drop = np.stack([.24 * np.sin(a) * (np.sin(a / 2)) ** 1.2, 0 * a, .36 * np.cos(a)], 1)
    s = np.linspace(0, 1, 60)
    arm_ = np.stack([.95 * s - .45 + .10 * np.sin(s * 8), 0 * s, .55 * np.sin(s * 3.6) * s], 1)
    tg = np.linspace(0, 2 * PI, 30, endpoint=False)
    tongue = np.stack([.10 * np.cos(tg) + arm_[-1, 0] + .06, 0 * tg, .15 * np.sin(tg) + arm_[-1, 2] - .12], 1)
    ALL = np.concatenate([arm_, tongue])
    U = K.empty("ufo", (0, 0, 0))
    V.lathe("uf", [(0, -.10), (.30, -.08), (.62, .0), (.30, .08), (0, .09)], K.pbr("ufm", (.50, .54, .50), .18, 1.), U, n=70)
    K.prim("uv_sphere", "uf", K.pbr("ufg", (.6, 1, .8), .03, coat=1., alpha=.22), U, loc=(0, 0, .06), scale=(.30, .30, .26), segments=40, ring_count=24)
    for i in range(10):
        q = 2 * PI * i / 10
        K.prim("uv_sphere", "ul", K.pbr("ulm%d" % (i % 2), ((1, .6, .1), (.4, 1, .3))[i % 2], .3, emit=((1, .6, .1), (.4, 1, .3))[i % 2], es=4), U, loc=(.50 * math.cos(q), .50 * math.sin(q), -.03), radius=.030, segments=14, ring_count=10)
    O = Q.Octo(.30, SKIN, DOT, .6, name="uo")
    O.R.parent = U
    O.R.location = (0, 0, .02)

    def anim(t, lt, u):
        mv(t)
        for D, P, c, w0, n in ((blue, drop, (.55, .9, 2.15), w(4), 40),):
            k = np.clip((lt - w0) * 2.6 - np.linspace(0, 1, n), 0, 1)
            D.set(P + np.array(c), .024 * k * (1 + .3 * np.sin(lt * 6 + np.arange(n))) + .0003)
        P3 = np.concatenate([H * (1 + .10 * math.sin(lt * 7 - i)) + np.array(((-.75, .9, 2.25), (-.18, .9, 2.42), (-.22, .9, 1.80))[i]) for i in range(3)])
        k = np.clip((lt - w(1)) * 2.4 - np.linspace(0, 1, 78), 0, 1)
        red.set(P3, .022 * k + .0003)
        k = np.clip((lt - w(6)) * 2.2 - np.linspace(0, 1, 90), 0, 1)
        X = ALL.copy()
        X[:, 2] += .05 * np.sin(lt * 5 + X[:, 0] * 5)
        or_.set(X + np.array((1.45, .9, 2.0)), .020 * k + .0003)
        g = ease(seg(lt, w(nw - 3) - .1, w(nw - 3) + .5))
        U.location, U.rotation_euler = (lerp(3.4, 1.15, g), .3, 1.05 + .06 * math.sin(lt * 4)), (.12, .16 * math.sin(lt * 3), lt * .8)
        O.pose(t, look=(0, 0), lid=.1, wide=.5, height=.0, arms={i: dict(len=.35, first=.8, up=.6, curl=.6, floor=False) for i in range(8)})
        O.R.rotation_euler.z = -lt * .8
        put(b, -.95, .0, .02 * abs(math.sin(lt * 7)) + .10 * g, .35, .04 * math.sin(lt * 5))
        C.act(t, T.amp(t, "B"), look=(.6, .8 - .7 * g), wide=.6 + .4 * g, brow=lerp(.2, -1, g), yaw=.25, nod=-.12 * (1 - g), arms=(2.2 + .25 * math.sin(lt * 9), 1.0 + 1.2 * g), blink=lt - 1.5)
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.6, -4.1, u), lerp(.8, 1.2, u)), (lerp(.05, .22, u), .3, lerp(1.45, 1.40, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_tree(S, T):
    """Not from space. One old root, two branches of light: at the end of the left one a boy, at the end of the right one an octopus. Two ways to build a mind."""
    mv = deep(.55, 4., floor=False, n=90)
    z = A.ziad((-1.22, .1, .74), .30)
    O = Q.Octo(.74, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (1.22, .1, .74), -.25
    for x in (-1.22, 1.22):
        K.prim("cylinder", "ds", K.pbr("dsk", (.02, .14, .18), .3, coat=.8, emit=(.05, .5, .5), es=.15), None, loc=(x, .15, .70), radius=.62, depth=.06, vertices=70, bevel=.02)
    base = np.array((0, .3, -.62))
    LL = [[tuple(base), (0, .3, -.30), (0, .3, .02), (s * .35, .28, .30), (s * .95, .22, .42), (s * 1.22, .15, .66)] for s in (-1, 1)]
    for i, (L, c) in enumerate(zip(LL, (W.TEAL, W.AMBER))):
        K.tube("br", L, .055, K.pbr("brm%d" % i, c, .3, emit=c, es=.55, coat=.5), None, [2.0, 1.4, 1.1, .9, .9, 1.4])
        q = random.Random(i + 3)
        for j in range(9):
            p = W.line(L, np.array([q.uniform(.45, .98)]))[0]
            e = p + np.array((q.uniform(-.35, .35), q.uniform(-.1, .2), -q.uniform(.15, .45)))
            K.tube("bt", [tuple(p), tuple((p + e) / 2 + np.array((.05, 0, .05))), tuple(e)], .016, K.pbr("brm%d" % i, c, .3), None, [1.2, .7, .2])
    D = [W.Dots(16, (1, .92, .60), 6., "sp%d" % i) for i in range(2)]
    # what is inside: one brain on the left, eight little towns on the right
    B1 = W.Dots(40, (.45, 1, .85), 4., "b1")
    R = np.random.RandomState(5).normal(0, 1, (40, 3))
    R = R / np.linalg.norm(R, axis=1)[:, None]
    B2 = W.Dots(96, (1, .66, .18), 4., "b2")
    WO = K.empty("wm", tuple(base))
    K.tube("wm", [(-.20, -.10, 0), (-.08, -.12, .06), (.06, -.12, -.02), (.20, -.10, .05)], .055, K.pbr("wmm", (1, .40, .18), .35, sss=.4, coat=.5), WO, [.5, 1, 1, .6])
    for q in (-1, 1):
        K.prim("uv_sphere", "wm", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), WO, loc=(.19 + .02 * q, -.16, .10 + .012 * q), radius=.022, segments=16, ring_count=10)

    def anim(t, lt, u):
        mv(t)
        s = (np.arange(16) / 16 + lt * .45) % 1
        for d, L in zip(D, LL):
            d.set(W.line(L, s) + np.array((0, -.06, 0)), .032 * np.sin(PI * s) + .004)
        hands(z, HANG, ((.30, -.40, 1.18, .1, .8), (-.26, -.36, 1.48, -1.2, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.08, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - 1.2)
        S3.wear(z)
        O.pose(t, look=(-.5, .2), lid=.3, low=.3, tilt=.25, blink=lt - 1.7, spread=.62)
        B1.set(np.array((-1.22, .16, 2.46)) + R * (.20 + .02 * np.sin(lt * 3 + R[:, :1] * 9)) * np.array((1, .8, .8)), .016 + .010 * np.sin(lt * 8 + np.arange(40) * 2.4))
        C_ = []
        for i in range(8):
            a = Q.Octo.AZ[i]
            q = np.linspace(.35, 1, 12)
            C_.append(np.stack([1.22 + .78 * q * math.cos(a), .1 + .60 * q * math.sin(a) - .05, 1.04 + .10 * np.sin(q * 6 + lt * 3 + i) - .12 * q], 1))
        B2.set(np.concatenate(C_), .010 + .012 * np.abs(np.sin(lt * 6 - np.tile(np.arange(12), 8) * .6 + np.repeat(np.arange(8), 12))))
        WO.rotation_euler = (0, .15 * math.sin(lt * 4), 0)
        cam((lerp(1.0, -.4, ease(u)), lerp(-4.3, -4.7, u), lerp(.4, 1.3, u)), (0, .2, lerp(.80, .86, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_reach(S, T):
    """A claw goes out into the dark. It trembles. After a long time an arm comes from the other side. Between the two tips: a hand's breadth, a finger's breadth, nothing."""
    mv = deep(.9, 5., n=110)
    TB, f = tub()
    TB.location = (-1.35, .1, 0)
    b = A.burghi(hat=False)
    z = A.ziad((-2.3, .6, 0), .75)
    O = Q.Octo(.95, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (2.25, 1.0, 0), -.75
    KL = K.light("SPOT", (.6, -1.6, 3.6), 160, (1, .84, .56), .2, (.1, .1, 1.0), angle=34, blend=.8)
    cheeks(O, .8)
    d = T.w(5) - T.w(4)
    a = T.we(4) - T.w(4) + .5
    SP = W.Dots(18, (1, .85, .45), 6., "tch")
    R = np.random.RandomState(3).normal(0, 1, (18, 3))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .6, a + .4))
        put(b, -1.35, .1, .12, .30)
        C.act(t, 0, look=(.8, .0), wide=.7, brow=-.7, yaw=.45, arms=(.2 + .5 * k, .5), blink=lt - 1.3, shake=.7 * k)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation if "b_hand.1" in bpy.data.objects else Vector((-.8, -.1, .95))
        g = seg(lt, a - .2, d - .15)
        g = ease(min(1, g * 1.0)) * .97 + .03 * g
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
        tip = Vector((1.7, .5, .75)).lerp(c + Vector((.10, -.02, .02)), g) + Vector((0, .02 * math.sin(lt * 3), .05 * math.sin(lt * 2.2) * (1 - g)))
        O.pose(t, look=(-.7, .2), lid=.25, tilt=.30, blink=lt - 2.4, arms={6: dict(to=tuple(M @ tip), via=tuple(M @ Vector((lerp(1.7, .55, g), .3, 1.55 - .2 * g))), hook=0)})
        q = seg(lt, d - .32, d + .4)
        SP.set(np.array(tip) + R * .35 * q, .018 * (q > 0) * (1 - q) + .0003)
        hands(z, HANG, ((.40, -.42, 1.10, .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.15, jaw=T.amp(t, "Z") * .8, yaw=.25, blink=lt - 1.8)
        S3.wear(z)
        cam((lerp(.9, -.2, ease(u)), lerp(-4.3, -3.6, u), lerp(1.4, 1.15, u)), (lerp(.0, -.10, u), .2, lerp(.98, 1.02, u)), lerp(24, 25, u), roll=lerp(.05, -.03, u))
        return {}
    return anim


def held(O, i, c, lt, big=.10, turns=1.35, up=(0, 0, 1)):
    """The arm i of O goes to the claw at c (world) and curls round it."""
    M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
    return dict(to=tuple(M @ (c + Vector((big, -.02, .05)))), via=tuple(M @ (c + Vector((.75, .15, .45 + .05 * math.sin(lt * 2))))), hook=turns)


def s_shake(S, T):
    """He says hello! Up, down, up, down. Burghi's whole head joins in. Sparks jump, the plankton claps."""
    mv = deep(1.05, 6., n=110)
    b = A.burghi(hat=False)
    O = Q.Octo(.92, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (1.02, .45, 0), -.45
    cheeks(O)
    K.light("AREA", (-1.4, -2.8, 2.0), 44, (1, .86, .60), 1.0, (-.5, 0, .9))
    HT = W.Dots(5 * 26, (1, .20, .06), 3., "hh")
    H = heartpts(26, .10)

    def anim(t, lt, u):
        mv(t)
        w = math.sin(lt * 9)
        put(b, -.72, -.05, .04 * abs(w), .32, .03 * w)
        C.act(t, T.amp(t, "B"), look=(.6, .1), wide=.6, brow=.9, yaw=.20, nod=.05 * w, tilt=.10 * math.sin(lt * 4.5), arms=(.95 + .22 * w, 1.9 + .3 * math.sin(lt * 12)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation.copy()
        O.pose(t, look=(-.7, .1), lid=.35, low=.45, tilt=.30, side=.03 * w, blink=lt - 1.4, arms={6: held(O, 6, c, lt)})
        P = []
        for i in range(5):
            q = (lt * .5 + i / 5) % 1
            P.append(H * (.6 + .8 * q) + np.array((c.x + .25 * math.sin(i * 2.6), -.05, c.z + .25 + 1.2 * q)))
        HT.set(np.concatenate(P), .011 * np.repeat([math.sin(PI * ((lt * .5 + i / 5) % 1)) for i in range(5)], 26) + .0003)
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.3, -3.6, u), lerp(.8, 1.15, u)), (lerp(.15, .18, u), .2, lerp(.92, .95, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_taste(S, T):
    """So close that the suckers are plates: each one presses, lets go, and lights up with what it found: oil, salt, brass, popcorn."""
    K.world((.006, .020, .040), 1)
    nebula((0, 6, 1), (12, 7), 7., k=.9)
    go, ir = K.pbr("orx", (1, .42, .06), .25, coat=.8), K.pbr("irx", (.72, .74, .70), .18, 1.)
    G = K.empty("clw", (-.55, .05, .92))                                                    # the claw, very big
    K.tube("cl", [(-2.4, 0, -.30), (-1.3, 0, -.12), (-.35, 0, 0)], .27, ir, G, [1, 1, 1])
    for i in range(5):
        K.prim("torus", "cl", go, G, loc=(-2.0 + .36 * i, 0, -.24 + .05 * i), rot=(0, PI / 2, 0), major_radius=.285, minor_radius=.045, major_segments=50)
    K.prim("uv_sphere", "cl", go, G, radius=.40, segments=60, ring_count=40)
    CL = []
    for s in (1, -1):
        J = K.empty("cj", (.18, 0, .10 * s), G)
        K.tube("cl", [(0, 0, .10 * s), (.40, 0, .46 * s), (.92, 0, .42 * s), (1.12, 0, .14 * s)], .15, go, J, [1.25, 1.1, .85, .45])
        CL.append((J, s))
    m, f = Q.skin("bas", SKIN, DOT, .6, scale=14.)
    cm = K.pbr("bac", (1, .56, .30), .42, sss=.25, coat=.4)
    AR = Q.arm(None, m, cm, .30, 5.2, 2., "ba")
    pl = [K.pbr("pl%d" % i, c, .3, emit=c, es=3.) for i, c in enumerate(((1, .62, .10), (.35, 1, .25), (1, .28, .06), (.20, .85, .90)))]
    LG = [K.prim("torus", "lg", pl[i % 4], None, major_radius=.105, minor_radius=.016, major_segments=40) for i in range(6)]
    K.light("AREA", (-2.4, -3.0, 3.0), 120, (1, .82, .56), 1.2, (0, 0, .9))
    K.light("AREA", (2.6, -2.4, .6), 60, (.25, .85, 1), 1.2, (0, 0, .9))
    K.light("AREA", (.3, 2.4, 3.4), 170, (1, .55, .22), 1.4, (0, 0, .9))
    D = W.Dots(50, (1, .8, .4), 3., "dd")
    R = np.random.RandomState(4).rand(50, 4)

    def anim(t, lt, u):
        G.rotation_euler = (0, .03 * math.sin(lt * 9), 0)
        for J, s in CL:
            J.rotation_euler.y = s * (.05 + .03 * math.sin(lt * 5))
        s = np.linspace(0, 1, Q.N)
        a = 2.6 - s * 6.4 - .12 * math.sin(lt * 1.6)                                           # it lies in a loop round the claw
        r = .62 + .95 * np.maximum(0, .42 - s) ** 1.0 * 2.2 - .10 * s
        c = np.array((.05, 0, .92))
        P = c + np.stack([r * np.cos(a) * 1.0 + 1.9 * np.maximum(0, .30 - s) * 2, -.50 + .95 * s + 0 * s, r * np.sin(a)], 1)
        U = c - P
        U[:, 1] = -.55
        U = U / np.linalg.norm(U, axis=1)[:, None]
        AR.set(P, U)
        for i, o in enumerate(LG):
            j = int(Q.N * (.24 + .085 * i))
            n = Vector(U[j])
            k = .5 + .5 * math.sin(lt * 5 - i * 1.1)
            o.location = Vector(P[j]) + n * (.29 * (1 - s[j]) ** .8 + .06 + .22 * ((lt * .9 + i * .3) % 1))
            o.rotation_euler = n.to_track_quat("Z", "Y").to_euler()
            o.scale = (.4 + 1.0 * ((lt * .9 + i * .3) % 1),) * 3
        D.set(np.stack([R[:, 0] * 6 - 3, R[:, 1] * 3 + .4, (R[:, 2] * 3 + lt * .10) % 3 - .4], 1), .008 + .010 * np.abs(np.sin(lt * 3 + R[:, 3] * 30)))
        cam((lerp(-.9, .6, ease(u)), lerp(-3.2, -2.7, u), lerp(1.5, 1.05, u)), (.10, 0, .95), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_verdict(S, T):
    """The gourmet thinks. He has a napkin. Burghi leans forward so far that he stands on his toes, and he has no toes."""
    mv = deep(1., 7., n=100)
    b = A.burghi(hat=False)
    O = Q.Octo(1.0, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (.85, .35, 0), -.35
    cheeks(O)
    NP = K.mesh("np", [(x * .30 * (1 - .75 * v) , -.02 - .03 * math.sin(v * 3), -.34 * v) for v in np.linspace(0, 1, 9) for x in np.linspace(-1, 1, 9)], [(j * 9 + i, j * 9 + i + 1, j * 9 + i + 10, j * 9 + i + 9) for j in range(8) for i in range(8)], K.pbr("npk", (.95, .85, .62), .8, bump=.2, bscale=40), O.B)
    NP.modifiers.new("s", "SOLIDIFY").thickness = .012
    for i in range(3):
        K.prim("cube", "np", K.pbr("npr", (.78, .10, .03), .8), NP, loc=(0, -.045, -.05 - .09 * i), scale=(.27 - .06 * i, .006, .014), size=2)
    K.light("AREA", (-1.4, -2.8, 2.0), 44, (1, .86, .60), 1.0, (-.5, 0, .9))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .1, .6))
        put(b, lerp(-.95, -.62, k), -.10, .05 * k, .45, .22 * k)
        C.act(t, T.amp(t, "B"), look=(.8, .1), wide=.7, brow=-.3 + .4 * math.sin(lt * 4), yaw=.25, tilt=.05, arms=(1.5, 1.5), blink=lt - 1.1)
        NP.location, NP.rotation_euler = (0, -.25, .40), (-.45, 0, 0)
        g = .5 + .5 * math.sin(lt * 3)
        O.pose(t, look=(.1, .7), lid=.45, low=.2, tilt=.40, side=.05 * math.sin(lt * 1.5), arms={2: dict(to=(.24, -.30, .34 + .03 * g), via=(.70, -.15, .30), hook=0), 5: dict(first=.4, up=.5, curl=.5, floor=False, len=.7)})
        cam((lerp(1.0, -.2, ease(u)), lerp(-3.3, -3.6, u), lerp(1.4, 1.1, u)), (lerp(.12, .05, u), .15, lerp(.92, .95, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_menu(S, T):
    """The result of the tasting, served in two bubbles: an oil can, one piece of popcorn. Meanwhile an arm takes the real popcorn out of Burghi's belt."""
    mv = deep(.9, 8., n=100)
    z = A.ziad((-1.40, .25, 0), .35)
    b = A.burghi(hat=False)
    BU = []
    for i in range(2):
        E = K.empty("bbl", (0, 0, 0))
        K.prim("uv_sphere", "bb", K.pbr("bbg", (.75, 1, .95), .02, coat=1., alpha=.12), E, radius=.40, segments=60, ring_count=40)
        BU.append(E)
    cn = K.pbr("ocn", (.90, .22, .03), .3, coat=.7)
    V.lathe("oc", [(0, -.20), (.17, -.20), (.17, .02), (.05, .12), (.035, .15), (0, .15)], cn, BU[0], n=60)
    K.tube("oc", [(0, 0, .13), (.10, 0, .20), (.24, 0, .24)], .016, K.pbr("gol", (1, .66, .22), .22, 1.), BU[0], [1.5, 1, .6])
    K.tube("oc", [(-.16, 0, .0), (-.28, 0, -.02), (-.26, 0, -.16), (-.16, 0, -.17)], .016, cn, BU[0])
    DR = K.prim("uv_sphere", "oc", K.pbr("oil", (.10, .05, .01), .05, coat=1.), BU[0], scale=(.022, .022, .032), segments=20, ring_count=14)
    pp = K.pbr("pop", (1, .90, .62), .8, sss=.3, bump=.6, bscale=30)
    q = random.Random(4)

    def corn1(par, s):
        for _ in range(9):
            v = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized() * .11 * s
            K.prim("ico_sphere", "pc", pp, par, loc=v, subdivisions=3, radius=q.uniform(.075, .11) * s)
        K.prim("ico_sphere", "pc", K.pbr("ppk", (.75, .30, .04), .5), par, loc=(0, -.10 * s, -.05 * s), subdivisions=3, radius=.06 * s)
    corn1(BU[1], 1.)
    RL = K.empty("rl", (0, 0, 0))
    corn1(RL, .42)
    L = Q.loose(None, r=.075, length=1.7)
    K.light("AREA", (.4, -3.0, 2.4), 60, (1, .88, .64), 1.2, (.2, 0, 1.2))
    nw = len(T.lines[8]["words"])
    a = T.w(8, nw - 1) - T.w(8) + .3

    def anim(t, lt, u):
        mv(t)
        for i, (E, t0) in enumerate(zip(BU, (.15, a - .1))):
            k = ease(seg(lt, t0, t0 + .4))
            E.location, E.scale = ((-.38, .95)[i], .2, 1.86 + .04 * math.sin(lt * 3 + i)), (max(.001, k * (1 + .06 * math.sin(lt * 9) * (1 - k) * 4)),) * 3
            E.rotation_euler.z = .5 * math.sin(lt * 1.6 + i)
        dr = (lt * 1.3) % 1
        DR.location = (.24, 0, .22 - .30 * dr * dr)
        put(b, .35, -.05, .02 * abs(math.sin(lt * 5)), -.1)
        C.act(t, 0, look=(lerp(-.4, .5, seg(lt, a, a + .3)), .7), wide=.5, brow=lerp(-.2, .8, seg(lt, a, a + .3)), nod=-.10, arms=(.7, .9), blink=lt - 1.2)
        g = ease(seg(lt, a - .6, a + .5))
        tip = Vector((.86, -.12, .55)).lerp(Vector((1.9, .2, .75)), ease(seg(lt, a - .1, a + .8))) if lt > a - .6 else Vector((lerp(1.7, .86, ease(seg(lt, .1, a - .7))), -.05, .55))
        L.set(*Q.reach((2.5, .7, .3), (-.3, -.3, .3), tip, via=(tip.x + .55, .1, tip.z + .30), hook=.55, under=(-.6, 0, -1)))
        RL.location = tip + Vector((-.02, -.05, .03)) if lt > a - .5 else Vector((.80, -.18, .56))
        hands(z, HANG, ((.30, -.44, 1.30, .1, .8), (-.22, -.42, lerp(1.0, 1.34, seg(lt, a - .2, a)), .1, .8)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.8, lids=.02, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.0, .4, ease(u)), lerp(-3.7, -4.0, u), lerp(1.7, 1.25, u)), (lerp(-.05, .05, u), .1, 1.20), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_beside(S, T):
    """They sit side by side and look up. A pair of cuffs lies in an open claw; he turns it over, and he does not know what it is for any more."""
    mv = deep(1., 9., n=180)
    b = A.burghi(hat=False)
    O = Q.Octo(1.0, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (.62, .25, 0), -.15
    cheeks(O)
    K.prim("ico_sphere", "rk", K.pbr("rkn", (.12, .20, .22), .85, bump=.9, bscale=7, col2=(.30, .30, .16), cscale=2.6), None, loc=(-.55, .10, .0), scale=(.55, .45, .24), subdivisions=5, radius=1)
    CF = A.cuff(None, .085)
    CF2 = A.cuff(None, .085)
    K.light("AREA", (-1.4, -2.8, 2.0), 44, (1, .86, .60), 1.0, (-.5, 0, .9))
    ST = W.Dots(6, (1, .9, .6), 6., "sh")
    d = T.w(10) - T.w(9)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, d * .42, d * .55))                                                  # first he looks at his friend, then at the cuffs
        put(b, -.55, .0, .22, .15)
        C.act(t, T.amp(t, "B"), look=(lerp(.8, .1, k), lerp(.2, -.8, k)), wide=.2, brow=-.6, yaw=lerp(.40, -.05, k), nod=lerp(0, .16, k), tilt=-.06, arms=(.55, lerp(.6, 1.45, k)), blink=lt - 1.6)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        w = .25 * math.sin(lt * 2.2)
        CF.location, CF.rotation_euler = h + Vector((0, -.04, -.10)), (0, 0, w)
        CF2.location, CF2.rotation_euler = h + Vector((.10 * math.sin(w), -.04, -.29)), (0, .3 + w, 1.2 + w)
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
        O.pose(t, look=(lerp(-.7, .0, seg(lt, d * .6, d * .7)), lerp(.1, .6, seg(lt, d * .6, d * .7))), lid=.35, low=.25, tilt=.42, side=-.05, blink=lt - 2.3, breath=.07 * math.sin(lt * 1.6),
               arms={6: dict(to=tuple(M @ Vector((-.62, .22, .98))), via=tuple(M @ Vector((.05, .55, 1.25))), hook=0)})                 # an arm round his shoulder
        q = seg(lt, d * .15, d * .45)
        s = np.linspace(0, .10, 6)
        ST.set(np.stack([2.6 - 3.8 * (q - s), 3 + 0 * s, 3.1 - .9 * (q - s)], 1), np.linspace(.035, .004, 6) * math.sin(PI * q) + .0003)
        cam((lerp(.9, -.4, ease(u)), lerp(-3.2, -4.0, u), lerp(1.0, 1.35, u)), (lerp(.02, .05, u), .2, lerp(.95, 1.10, u)), 25, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_good(S, T):
    """A good question. Ziad says it very quietly. The picture goes far back: three small friends, one lamp, and a sky that is alive."""
    mv = deep(1., 10., n=240, box=((-7, 7), (.2, 8), (.2, 6)))
    b = A.burghi(hat=False)
    beam(b, .8)
    O = Q.Octo(.95, SKIN, DOT, .6, name="oc")
    O.R.location, O.R.rotation_euler.z = (.95, .2, 0), -.2
    cheeks(O)
    z = A.ziad((-1.15, .1, 0), .25)

    def anim(t, lt, u):
        mv(t)
        put(b, -.05, .0, .03 * abs(math.sin(lt * 2)), -.15)
        C.act(t, 0, look=(-.6, .3), wide=.1, brow=-.3, yaw=-.35, tilt=.06, arms=(.5, .6), blink=lt - .8)
        O.pose(t, look=(-.6, .3), lid=.35, low=.35, tilt=.35, blink=lt - 1.3)
        hands(z, HANG, ((.30, -.34, 1.10, .1, .8), HANG[1]), ease(seg(lt, .0, .4)))
        K.face(z, brows=.4, lids=-.10, jaw=T.amp(t, "Z") * .8, yaw=.30, pitch=.04, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-.4, .3, u), lerp(-3.0, -5.4, ease(u)), lerp(1.4, 1.2, u)), (lerp(-.35, .0, u), .2, lerp(1.32, 1.70, u)), 25, roll=lerp(-.03, .02, u))
        return {}
    return anim
