"""FILM 8, scene 11: the house you carry. Noon in a lagoon; an octopus on tiptoe with two halves of a coconut, a scientist who laughs into his mask, and Burghi, who moves into a barrel at the top of a slope.

Lines: 0 B Ziad... a coconut is walking | 1 Z he carries his house! two halves of a coconut | 2 B on the tips of his arms! like a ballerina! | 3 Z when he is afraid, he goes in and shuts the door! | 4 Z a scientist saw him, and nearly laughed under water, and his mask filled! | 5 B a house without rent! I want one! | (a shrimp) | 6 B it is comfortable! | 7 Z Burghi... this place slopes. | 8 B why does the house turn?!
The arm of Inky: takes the diving mask.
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
    from f806_hearts import cushion
    from f807_otto import splash
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def put(b, x, y, z=0., yaw=0., roll=0.):
    place(b, x, y, z, yaw)
    b.rotation_euler.y = roll

FULL = ("s_roll",)
SOURCES = [(1, 1, "Finn et al. 2009"), (3, 3, "National Geographic"), (4, 4, "National Geographic")]
LAGOON = (.02, .42, .46)
VEIN, VDOT = (.50, .12, .03), (.12, .02, .01)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_tiptoe)), dict(t0=w(1) - .3, f=live(s_carry)), dict(t0=w(2) - .3, f=live(s_ballet)), dict(t0=w(3) - .3, f=live(s_door)), dict(t0=w(4) - .3, f=live(s_laugh)), dict(t0=w(5) - .3, f=live(s_street)),
            dict(t0=T.we(5) + .2, f=live(s_barrel)), dict(t0=w(6) - .3, f=live(s_cosy)), dict(t0=w(7) - .3, f=live(s_slope)), dict(t0=w(8) - .5, f=live(s_roll))]


def weed(h, n=70, seed=5):
    """Sea grass in three greens."""
    q = random.Random(seed)
    ms = [K.pbr("wd%d" % i, c, .5, sss=.3) for i, c in enumerate(((.10, .34, .05), (.26, .44, .06), (.05, .26, .12)))]
    for i in range(n):
        c = q.choice((-3.6, -2.5, 2.6, 3.7, .4)) + q.gauss(0, .30), 2.1 + abs(q.gauss(0, .7))
        b, H_ = q.uniform(-.25, .25), q.uniform(.35, .95)
        K.tube("wd", [(c[0], c[1], h(*c) - .03), (c[0] + b * .4, c[1], h(*c) + H_ * .5), (c[0] + b, c[1] - .05, h(*c) + H_)], .022, ms[i % 3], None, [1, .8, .1])


def lagoon(k=1., tgt=(0, 0, .7), flat=30, amp=1., far=55, floor=True):
    """Shallow water at noon: pale sand, shafts of sun, a net of light that swims over the floor."""
    h = A.sea(LAGOON, .60 * k, sand=(1, .66, .26), flat=flat, seed=5., tgt=tgt, amp=amp, far=far, floor=floor)
    if floor:
        A.reef(17, h, 7, ((-6, 6), (2.6, 8)), 1.4)
        weed(h)
    sh = A.shoal(9, (0, 4.4, 2.4), (4.4, 1.0, .6), .6, 5, 1.2, (((1, .60, .05), (.02, .10, .35)), ((.95, .16, .05), (1, .90, .7)), ((1, .85, .2), (.05, .45, .40))))
    m = K.pbr("lgr", (1, 1, .8), .5, alpha=.07, emit=(.9, 1, .75), es=.25)
    R = [K.prim("cone", "ry", m, None, loc=(x, 5.5 + (i % 2), 3.4), rot=(0, .32, 0), radius1=.55 + .2 * (i % 3), radius2=.12, depth=8, vertices=40, end_fill_type="NOTHING") for i, x in enumerate((-4.2, -2.2, .4, 2.3, 4.4))]
    cs = K.pbr("cst", (1, 1, .8), .5, alpha=.22, emit=(1, 1, .72), es=.30)
    N_ = []
    q = random.Random(6)
    for i in range(16):
        r, c = q.uniform(.35, .75), (q.uniform(-3.4, 3.4), q.uniform(-1.6, 3.4))
        P = [(r * (1 + .35 * math.sin(3 * a + i)) * math.cos(a), .75 * r * (1 + .3 * math.sin(2 * a + 2 * i)) * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 14)]
        o = K.tube("cs", P, .006, cs, None)
        o.location = (*c, h(*c) + .022)
        o.visible_shadow = False
        N_.append((o, c, q.uniform(0, 6)))
    bb = A.bubbles(16, ((-3.4, 3.4), (.4, 3), (0, 3.4)), seed=8)

    def move(t):
        bb(t)
        sh(t)
        for i, o in enumerate(R):
            o.rotation_euler.y = .32 + .05 * math.sin(t * .7 + i)
        for o, c, p in N_:
            o.location.x, o.location.y = c[0] + .12 * math.sin(t * .9 + p), c[1] + .10 * math.sin(t * 1.1 + 2 * p)
            o.scale = (1 + .14 * math.sin(t * 1.6 + p), 1 + .14 * math.sin(t * 1.3 + p + 2), 1)
    return move, h


def nut(par=None, s=1.):
    """Half a coconut, the opening up. Radius .30."""
    E = K.empty("nut", (0, 0, 0), par)
    E.scale = (s,) * 3
    a = np.linspace(0, PI / 2, 14)
    br, wh = K.pbr("ntb", (.28, .12, .035), .85, bump=1., bscale=26, col2=(.48, .24, .08), cscale=9.), K.pbr("ntw", (1, .90, .68), .45, sss=.4, coat=.3)
    V.lathe("nt", [(.30 * math.sin(x), .28 - .28 * math.cos(x)) for x in a] + [(.285, .285)], br, E, n=60)
    V.lathe("nt", [(.285, .285), (.255, .28)] + [(.245 * math.sin(x), .28 - .235 * math.cos(x)) for x in a[::-1]], wh, E, n=60)
    q = random.Random(2)
    for i in range(26):
        x, b = q.uniform(.5, 1.45), q.uniform(0, 6.3)
        P = [(.305 * math.sin(x + d) * math.cos(b + e), .305 * math.sin(x + d) * math.sin(b + e), .28 - .285 * math.cos(x + d)) for d, e in ((0, 0), (.12, .05), (.26, .16))]
        K.tube("nh", P, .0035, K.pbr("ntf", (.60, .34, .13), .9), E)
    return E


def veined(s=.62, loc=(0, 0, 0), rot=0., name="ve", length=1.25):
    O = Q.Octo(s, VEIN, VDOT, .60, (1, .90, .70), name, length, None, (1, .84, .36), 1.6)
    O.R.location, O.R.rotation_euler.z = loc, rot
    return O


STILT = (1, 3, 4, 6)                                       # these four are legs, the other four hold the house


def stilts(t, ph=0., h=.62, sp=5., step=.20, rad=.42):
    """Arms for a walk on tiptoe, the body at height h, the bowl under it."""
    ar = {}
    for i in range(8):
        az = Q.Octo.AZ[i]
        c = Vector((math.cos(az), math.sin(az), 0))
        if i in STILT:
            p = t * sp + ph + (0 if i in (1, 4) else PI)
            f = c * rad + Vector((step * math.cos(p), 0, max(0, math.sin(p)) * .13 + .015))
            ar[i] = dict(to=tuple(f), via=tuple(c * (rad + .16) * 1.35 + Vector((0, 0, h * .62))), hook=0, lift=-.1, under=tuple(-c))
        else:
            ar[i] = dict(to=tuple(c * .43 + Vector((0, 0, h - .24))), via=tuple(c * .60 + Vector((0, 0, h - (.02 if i in (2, 5) else .16)))), hook=0, lift=.1, under=tuple(-c))
    return ar


def walker(s=.62, **k):
    """The octopus with two halves of a coconut under him. Returns (O, go(t, ...))."""
    O = veined(s, **k)
    B1, B2 = nut(O.R, 1.35), nut(O.R, 1.20)

    def go(t, h=.62, sp=5., ph=0., step=.20, rad=.42, **kw):
        z = h + .035 * abs(math.sin(t * sp + ph))
        B1.location, B2.location = (0, 0, z - .50), (0, 0, z - .43)
        B1.rotation_euler = B2.rotation_euler = (.05 * math.sin(t * sp), .07 * math.sin(t * sp + 1), 0)
        O.pose(t, height=z - .06, arms={**stilts(t, ph, z, sp, step, rad), **kw.pop("arms", {})}, **kw)
    return O, go


def s_tiptoe(S, T):
    """A holiday picture: sun, pale sand, two friends. Between them, from right to left, a coconut walks by. On tiptoe. It nods."""
    mv, h = lagoon()
    z = A.ziad((-1.15, .55, 0), .3)
    b = A.burghi(hat=False)
    O, go = walker(.60, rot=-.4)
    d = T.w(1) - .3

    def anim(t, lt, u):
        mv(t)
        x = lerp(2.5, -.25, seg(lt, 0, d))
        O.R.location, O.R.rotation_euler.z = (x, -.75, 0), -.55
        go(t, look=(.4 * math.sin(lt * 2.2), .15), lid=.35, low=.3, tilt=.3, blink=lt - 1.9)
        k = ease(seg(lt, .7, 1.0))
        put(b, .55, .45, .10 * max(0, math.sin(PI * seg(lt, .7, 1.0))), lerp(.25, .10, k))
        C.act(t, T.amp(t, "B"), look=(lerp(.9, .1, seg(lt, .5, d)), -.6 * k), wide=k, brow=-.7 * k, nod=.12 * k, yaw=lerp(.5, -.1, seg(lt, .5, d)), arms=(.5, lerp(.6, 1.9, k)), blink=lt - 2.2, shake=.4 * k)
        hands(z, HANG, (HANG[0], (-.30, -.40, 1.30, -.8, .9)), 1)
        K.face(z, brows=.3, lids=.05, jaw=0, yaw=.35, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.4, -.2, ease(u)), lerp(-4.3, -4.7, u), lerp(.55, .95, u)), (.0, 0, lerp(.86, .84, u)), 27, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_carry(S, T):
    """The house, close: two half coconuts, one inside the other, under one very busy owner. Ziad walks along on his knees, nearly."""
    mv, h = lagoon(.95)
    O, go = walker(.86)
    z = A.ziad((-1.30, .75, 0), .55)

    def anim(t, lt, u):
        mv(t)
        x = lerp(1.0, .25, u)
        O.R.location, O.R.rotation_euler.z = (x, .1, 0), -.35
        go(t, look=(-.4, .1 + .3 * math.sin(lt * 2)), lid=.30, low=.3, tilt=.3, blink=lt - 1.5)
        hands(z, HANG, ((.50, -.42, 1.02, .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.10, jaw=T.amp(t, "Z"), yaw=.35, pitch=.16, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.7, .3, ease(u)), lerp(-2.9, -3.4, u), lerp(.35, .85, u)), (lerp(.35, -.15, u), .2, lerp(.72, .86, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def tutu(par, r=.62, z=0., col=(1, .52, .10)):
    """A ballet skirt: three frills."""
    E = K.empty("ttu", (0, 0, z), par)
    for i, (k, c) in enumerate(((1, col), (.86, (1, .74, .24)), (.70, (1, .88, .56)))):
        n, m = 120, 5
        V_ = [((.18 + (r * k - .18) * j / m) * math.cos(a), (.18 + (r * k - .18) * j / m) * math.sin(a), .035 * i + .06 * (j / m) * math.sin(14 * a + i) - .05 * (j / m) ** 2) for j in range(m + 1) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
        F = [(j * n + q, j * n + (q + 1) % n, (j + 1) * n + (q + 1) % n, (j + 1) * n + q) for j in range(m) for q in range(n)]
        K.mesh("tt", V_, F, K.pbr("ttm%d" % i, c, .5, sss=.4, alpha=.9, emit=c, es=.10), E).modifiers.new("s", "SOLIDIFY").thickness = .004
    return E


def s_ballet(S, T):
    """The same walk, seen with Burghi's eyes: a spotlight, an orange tutu, a pirouette on the tip of one arm. And Burghi, who has a tutu too."""
    K.world((.010, .030, .060), 1)
    K.Fog(6, 22, (.012, .05, .09), .8)
    K.prim("cylinder", "fl", K.pbr("mfl", (.02, .10, .16), .08, coat=1.), None, loc=(0, 0, -.03), radius=9, depth=.06, vertices=90)
    cu = K.pbr("vcu", (.40, .03, .02), .7, coat=.1)
    n = 160
    P = [(x, 2.6 + .16 * math.sin(x * 7) + .04 * math.sin(x * 17), z) for z in (0, 5) for x in np.linspace(-6, 6, n)]
    K.mesh("cur", P, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], cu)
    O = veined(.74, (-.62, .2, 0))
    b = A.burghi(hat=False)
    tutu(O.R, .62, .74)
    TB = tutu(None, .60)
    for x, c in ((-.7, (1, .86, .55)), (.9, (1, .70, .36))):
        K.light("SPOT", (x * 2.2, -2.6, 5.0), 620, c, .15, (x, .2, .3), angle=24, blend=.35)
    K.light("AREA", (-2.6, -3.8, 2.6), 90, (1, .84, .62), 1.4, (0, .2, .9))
    K.light("AREA", (2.8, 1.6, 3.4), 110, (.25, .80, 1), 1.4, (0, .2, .9))
    D = W.Dots(60, (1, .84, .45), 3., "gd")
    R = np.random.RandomState(4).rand(60, 4)

    def anim(t, lt, u):
        sp = 2 * PI * ease(seg(lt, .5, 1.7)) + 2 * PI * ease(seg(lt, 1.7, 2.8))
        O.R.rotation_euler = (0, .06 * math.sin(lt * 4), sp)
        O.R.location.z = .05 + .05 * abs(math.sin(lt * 4))
        ar = {}
        for i in range(8):
            az = Q.Octo.AZ[i]
            c = Vector((math.cos(az), math.sin(az), 0))
            if i == 1:
                ar[i] = dict(to=(.02, 0, .0), via=(.12, 0, .4), hook=0, lift=-1)
            elif i in (2, 5):
                ar[i] = dict(to=tuple(c * .10 + Vector((0, 0, 1.72 + .05 * math.sin(lt * 4)))), via=tuple(c * .72 + Vector((0, 0, 1.25))), hook=0, lift=.4)
            elif i == 6:
                ar[i] = dict(to=tuple(c * .86 + Vector((0, 0, .52))), via=tuple(c * .5 + Vector((0, 0, .30))), hook=0, lift=-.2)
            else:
                ar[i] = dict(to=tuple(c * .13 + Vector((0, 0, .18))), via=tuple(c * .42 + Vector((0, 0, .42))), hook=.2, lift=-.4)
        O.pose(t, height=.55, look=(.2, .2), lid=.65, low=.45, tilt=.12, arms=ar)
        g = lt * 5
        put(b, .78, .15, .05 * abs(math.sin(g)), .6 * math.sin(lt * 2.2), .07 * math.sin(lt * 2.2))
        C.act(t, T.amp(t, "B"), look=(-.6, .3), wide=.3, brow=.8, tilt=.18 * math.sin(lt * 2.2), arms=(2.75, 2.75), blink=lt - 1.4)
        TB.location = (.78, .15, .66 + .05 * abs(math.sin(g)))
        TB.rotation_euler = (0, .07 * math.sin(lt * 2.2), lt * 1.2)
        q = (R[:, 3] + lt * .22) % 1
        D.set(np.stack([R[:, 0] * 5 - 2.5 + .1 * np.sin(lt + R[:, 3] * 9), R[:, 1] * 2.4 - .8, 3.2 * (1 - q)], 1), .008 + .012 * R[:, 2] * np.abs(np.sin(lt * 5 + R[:, 3] * 40)))
        cam((lerp(-1.6, .6, ease(u)), lerp(-3.7, -4.1, u), lerp(.5, 1.3, u)), (.08, .2, lerp(1.02, .96, u)), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_door(S, T):
    """A shadow passes. Bang: the lower shell is on the sand, the owner is inside, the roof comes down. After a second the roof opens again, two eyes wide."""
    mv, h = lagoon(.9)
    O = veined(.60, (.45, 0, .02))
    L, U = nut(None, 1.75), nut(None, 1.75)
    L.location = (.45, 0, 0)
    z = A.ziad((-1.25, .65, 0), .5)
    a = T.we(3) - T.w(3) - .35
    SH = K.empty("shk", (0, 0, 0))                                                          # a big shape overhead, far, only a silhouette
    bd = K.pbr("shb", (.03, .14, .19), .6)
    K.prim("uv_sphere", "sk", bd, SH, scale=(1.5, .30, .36), segments=50, ring_count=30)
    for P in ([(-.1, 0, .25), (.35, 0, .85), (.42, 0, .25)], [(1.2, 0, 0), (2.0, 0, .62), (1.72, 0, .0)], [(1.2, 0, 0), (1.72, 0, .0), (1.9, 0, -.40)], [(-.3, -.1, -.2), (.35, -.8, -.45), (.2, -.1, -.2)]):
        K.mesh("sk", P, [(0, 1, 2)], bd, SH, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .06
    P = K.light("SPOT", (1.2, -3.0, 4.6), 300, (1, .90, .62), .3, (.45, 0, .3), angle=36)

    def anim(t, lt, u):
        mv(t)
        SH.location = (lerp(5.0, -5.6, seg(lt, -.4, a + 1.3)), 3.4, 2.35 + .06 * math.sin(lt * 2))
        SH.rotation_euler.z = .10 * math.sin(lt * 5)
        k = ease(seg(lt, a - .30, a - .05))
        o_ = ease(seg(lt, a + .55, a + .9)) * .20
        O.R.scale = (.60 * lerp(1, .60, k),) * 3
        O.R.location.z = lerp(.50, .16, k)
        O.pose(t, look=(lerp(-.2, .6 * math.sin(lt * 5), k), .2), lid=0, wide=1, squash=.55 * k + .1, tilt=.2, arms={i: dict(len=lerp(.8, .30, k), first=lerp(.3, 1.0, k), up=.6 * k + .2 * math.sin(lt * 9 + i) * (1 - k), curl=.6, floor=False) for i in range(8)})
        f = ease(seg(lt, a - .16, a))
        U.location = (.45 + .9 * (1 - f), .1 * (1 - f), lerp(1.55, 1.0, f) + .38 * o_ / .2 * .55)
        U.rotation_euler = (PI + 1.2 * o_, .9 * (1 - f), 0)
        sh = .02 * math.sin(lt * 60) * math.exp(-max(0, lt - a) * 6) * (lt > a)
        L.location.x, L.location.z = .45 + sh, .0
        hands(z, HANG, ((.44, -.40, 1.20, .1, .8), (-.42, -.38, 1.24, .1, .8)), ease(seg(lt, a - .3, a)))
        K.face(z, brows=.6, lids=.08, jaw=T.amp(t, "Z"), yaw=.35, pitch=.10, blink=lt - .9)
        S3.wear(z)
        cam((lerp(1.5, .1, ease(u)), lerp(-3.2, -3.7, u), lerp(.6, 1.0, u)), (lerp(.1, -.15, u), .2, lerp(.92, .90, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_laugh(S, T):
    """What happened to the scientist, played by Ziad with the mask down: he sees it, he laughs, and the sea comes in, up to the chin, the nose, the eyebrows."""
    mv, h = lagoon(.9)
    z = C.ziad((-.42, .1, 0), .15)
    m, m2 = K.pbr("z_suit", (.02, .16, .46), .38, bump=.05, bscale=60, coat=.35), K.pbr("z_suit2", (.012, .03, .10), .42, coat=.3)
    for o in bpy.data.objects:
        if o.type == "MESH":
            nm = o.name.lower()
            if "shirt" in nm or "pants" in nm or "trouser" in nm or "jean" in nm:
                for sl in o.material_slots:
                    sl.material = m if "shirt" in nm else m2
    bpy.context.view_layer.update()
    HB = z.pose.bones["FK-Head"].matrix.inverted()
    MK = K.empty("msk2", (0, 0, 0))                                                         # a big old round diving mask
    V.lathe("mr", [(.150, -.02), (.172, -.02), (.178, .02), (.165, .055), (.148, .055), (.146, .0)], K.pbr("mkr2", (1, .46, .04), .35, coat=.5), MK, n=70).rotation_euler = (PI / 2, 0, 0)
    K.prim("uv_sphere", "mg", K.pbr("mgl", (.8, 1, 1), .02, coat=.15, alpha=.05), MK, loc=(0, -.040, 0), scale=(.150, .030, .150), segments=50, ring_count=26)
    n = 40
    wm = K.pbr("mwt", (.10, .62, .74), .05, coat=.3, alpha=.42, emit=(.10, .62, .74), es=.10)
    WT = K.mesh("mw", [(0, 0, 0)] * (2 * n), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], wm, MK)
    O, go = walker(.52, name="v2")
    d = T.w(5) - .3 - T.w(4) + .3
    a = T.we(4) - T.w(4)
    BB = W.Dots(26, (.85, 1, 1), .6, "lb")
    R = np.random.RandomState(3).rand(26, 4)
    L = Q.loose(None, r=.07, length=1.6)
    K.light("AREA", (.4, -2.6, 2.3), 34, (1, .92, .78), .8, (-.35, 0, 1.6))

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, 1.0, a))
        ha = .5 + .5 * math.sin(lt * 13)
        j = seg(lt, 1.2, 1.6)
        hands(z, HANG, ((.24, -.30, 1.12 + .02 * ha * j, .3, 1.2), (-.24, -.30, 1.14 + .02 * ha * j, .3, 1.2)), ease(seg(lt, 1.0, 1.4)))
        K.face(z, brows=.8, lids=lerp(.1, -.35, j), jaw=max(T.amp(t, "Z"), .55 * ha * seg(lt, a - .1, a + .1)), yaw=.10 + .05 * math.sin(lt * 5), pitch=.06 * math.sin(lt * 13) * j, blink=lt - .6)
        bpy.context.view_layer.update()
        M = z.matrix_world @ z.pose.bones["FK-Head"].matrix @ HB @ Matrix.Translation((0, -.150, 1.640))
        MK.matrix_world = M
        lv = lerp(-.150, .105, k)
        xs = np.linspace(-.148, .148, n)
        lo = -np.sqrt(np.maximum(0, .148 ** 2 - xs ** 2))
        up = np.clip(lv + .010 * np.sin(xs * 40 + lt * 9), lo, -lo)
        P = np.concatenate([np.stack([xs, 0 * xs - .035, lo], 1), np.stack([xs, 0 * xs - .035, up], 1)])
        WT.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        WT.data.update()
        O.R.location, O.R.rotation_euler.z = (lerp(1.9, .95, u), 1.0, 0), -.4
        go(t, look=(-.6, .5), lid=.35, tilt=.3)
        q = (R[:, 3] + lt * .8) % 1
        BB.set(np.stack([-.40 + np.where(R[:, 0] > .5, .24, -.24) + .10 * (R[:, 0] - .5), .05 + .1 * R[:, 1], 1.58 + 1.5 * q], 1), (.010 + .02 * R[:, 2]) * j + .0003)
        cam((lerp(1.0, .0, ease(u)), lerp(-2.6, -2.1, u), lerp(1.2, 1.5, u)), (lerp(.12, -.06, u), .05, lerp(1.26, 1.42, u)), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_street(S, T):
    """A street where nobody pays: a crab in a snail's shell, a fish in a boot, a coconut with a lamp in it. Burghi walks past the doors like a man with a suitcase."""
    mv, h = lagoon(.95)
    b = A.burghi(hat=False)
    # the boot
    bt = K.pbr("bot", (.80, .34, .01), .45, coat=.3)
    B = K.empty("bt", (-1.85, .55, 0))
    B.rotation_euler.z = 1.0
    V.lathe("bt", [(.0, .02), (.24, .02), (.26, .10), (.22, .30), (.22, .85), (.245, .88), (.245, .93), (.20, .93), (.19, .3), (0, .2)], bt, B, n=60)
    K.prim("uv_sphere", "bt", bt, B, loc=(.0, -.24, .14), scale=(.22, .36, .17), segments=40, ring_count=24)
    K.prim("cube", "bt", K.pbr("bts", (.05, .03, .03), .8), B, loc=(0, -.14, .02), scale=(.25, .44, .03), size=2, bevel=.05)
    F, fm = A.fish(None, (.05, .55, .45), (1, .85, .3), 1.5, 2)
    # the snail
    SN = K.empty("sn", (1.78, .55, .34))
    q = [(.30 * math.exp(-.16 * a) * math.cos(a), -.10 * a / 6, .30 * math.exp(-.16 * a) * math.sin(a)) for a in np.linspace(0, 14, 60)]
    K.tube("sn", q, .17, K.pbr("snm", (.95, .50, .16), .3, coat=.7, bump=.3, bscale=18, col2=(1, .84, .55), cscale=7.), SN, [1.0, .85, .7, .5, .38, .26, .16, .08])
    cr, cm = A.crab(None, (1, .20, .05), 1.2)
    # the coconut
    N1, N2 = nut(None, 1.7), nut(None, 1.7)
    N1.location, N2.location, N2.rotation_euler = (.52, .9, .0), (.52, .82, .98), (PI - .75, 0, 0)
    O = veined(.42, (.52, .85, .22))
    K.light("POINT", (.52, .6, .62), 2, (1, .66, .25), .1)
    d = T.we(5) - T.w(5) + .5

    def anim(t, lt, u):
        mv(t)
        x = lerp(-1.0, -.50, ease(u))
        put(b, x, -.35, .03 * abs(math.sin(lt * 9)), lerp(.35, -.10, u))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 3), .1), wide=.7, brow=.8, nod=.03, tilt=.10 * math.sin(lt * 5), arms=(1.6 + .4 * math.sin(lt * 5), .7), blink=lt - 1.1)
        F.location, F.rotation_euler = (-1.90, .50, 1.06 + .06 * math.sin(lt * 4)), (0, .15, 2.2)
        fm(t)
        cr.location, cr.rotation_euler = (1.46, .28, .10 + .03 * abs(math.sin(lt * 8))), (0, 0, -.3)
        cm(t, .6, 1.)
        O.pose(t, look=(.6 * math.sin(lt * 1.5), .1), lid=.3, low=.4, tilt=.2, squash=.4, arms={i: dict(len=.35, first=.9, up=.7, curl=.5, floor=False) for i in range(8)})
        N2.rotation_euler.x = PI - .75 + .06 * math.sin(lt * 3)
        cam((lerp(-1.7, .6, ease(u)), lerp(-3.6, -4.0, u), lerp(1.4, 1.0, u)), (lerp(-.25, .20, ease(u)), .3, lerp(.86, .84, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def tub(par=None, r=.50, hh=.74, hole=False):
    """Half a barrel, the opening up."""
    E = K.empty("tub", (0, 0, 0), par)
    wd = K.pbr("brw", (.46, .20, .06), .65, bump=.5, bscale=9, col2=(.30, .11, .03), cscale=5., coat=.2)
    f = lambda z: r * (.80 + .20 * math.sin(PI / 2 * min(1, z / hh)))
    V.lathe("tb", [(0, 0), (f(0), 0)] + [(f(z), z) for z in np.linspace(.03, hh, 9)] + [(f(hh) - .045, hh), (f(0) - .05, .05), (0, .05)], wd, E, n=72)
    dk = K.pbr("brd", (.10, .035, .01), .9)
    for i in range(18):
        a = 2 * PI * i / 18
        K.tube("tb", [((f(z) + .001) * math.cos(a), (f(z) + .001) * math.sin(a), z) for z in (0, hh * .5, hh)], .006, dk, E)
    for z in (.10, hh - .10):
        K.prim("torus", "tb", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, 0, z), scale=(1, 1, 2.6), major_radius=f(z) + .004, minor_radius=.013, major_segments=70)
    return E, f


def peep(E, z, r, flip=False):
    """A bung hole with two eyes in it. Returns see(x, y, lid)."""
    H = K.empty("pp", (0, -r - .004, z), E)
    if flip:
        H.rotation_euler = (0, PI, 0)
    K.prim("cylinder", "pp", K.pbr("ppd", (.008, .006, .012), .9), H, rot=(PI / 2, 0, 0), scale=(1.5, 1, 1), radius=.115, depth=.012, vertices=60)
    K.prim("torus", "pp", K.pbr("gol", (1, .66, .22), .22, 1.), H, rot=(PI / 2, 0, 0), scale=(1.5, 1, 1), major_radius=.120, minor_radius=.012, major_segments=60)
    L = []
    for q in (-1, 1):
        e = K.prim("uv_sphere", "pp", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), H, loc=(q * .072, -.012, 0), scale=(.058, .030, .070), segments=30, ring_count=20)
        p = K.prim("uv_sphere", "pp", K.pbr("5k", (.01, .01, .02), .04, coat=1.), H, scale=(.024, .010, .030), segments=20, ring_count=12)
        L.append((e, p, q))

    def see(x, y, lid=0.):
        for e, p, q in L:
            e.scale.z = .070 * (1 - .92 * lid)
            p.scale.z = .030 * (1 - .92 * lid)
            p.location = (q * .072 + .022 * x, -.040, .026 * y)
    return see


def shrimp(s=1.):
    """A small shrimp with a big opinion."""
    E = K.empty("shr", (0, 0, 0))
    E.scale = (s,) * 3
    m, m2 = K.pbr("spm", (1, .34, .06), .25, coat=.7, sss=.3), K.pbr("spm2", (1, .82, .55), .3, coat=.5)
    for i in range(9):
        a = i * .30
        K.prim("uv_sphere", "sp", (m, m2)[i % 2], E, loc=(.16 * math.sin(a), 0, .16 * math.cos(a)), rot=(0, a, 0), scale=(.05, .055 - .004 * i, .070 - .005 * i), segments=24, ring_count=16)
    for q in (-1, 1):
        K.prim("uv_sphere", "sp", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), E, loc=(-.07, q * .045, .20), radius=.026, segments=20, ring_count=14)
        K.prim("uv_sphere", "sp", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(-.090, q * .050, .20), radius=.013, segments=16, ring_count=10)
        K.tube("sp", [(-.05, q * .02, .17), (-.25, q * .08, .32), (-.42, q * .16, .20)], .005, m, E)
        for i in range(4):
            K.tube("sp", [(.01 + .035 * i, q * .03, .11), (-.01 + .035 * i, q * .06, .05), (.01 + .035 * i, q * .07, 0)], .006, m, E)
    return E


def s_barrel(S, T):
    """The move. Burghi on tiptoe, one half of a barrel under him, the other on his head. A shrimp says: boo. The house is closed before the shrimp has finished."""
    mv, h = lagoon(.95)
    b = A.burghi(hat=False)
    TB, f = tub()
    TP, f2 = tub()
    see = peep(TP, .40, f2(.40), True)
    SP = shrimp(1.7)
    d = T.w(6) - .3 - T.we(5) - .2
    a = d * .58
    X = splash(40, "sds", (1, .84, .55), .026, 4)

    def anim(t, lt, u):
        mv(t)
        x = lerp(-1.5, .10, seg(lt, 0, a - .25))
        k = ease(seg(lt, a, a + .22))
        g = lt * 9
        j = math.sin(PI * seg(lt, a - .25, a + .05))
        z0 = lerp(.26 + .05 * abs(math.sin(g)), 0, k) + .22 * j
        put(b, x, 0, z0 + .06 * k, .45 * (1 - k), .05 * math.sin(g) * (1 - k))
        b_vis(b, lt < a + .10)
        TB.location, TB.rotation_euler = (x, 0, z0 - .02 if k < 1 else 0), (0, .06 * math.sin(g) * (1 - k), 0)
        TP.location, TP.rotation_euler = (x, 0, lerp(2.35 + z0, 1.50, k) + .02 * math.sin(lt * 70) * math.exp(-max(0, lt - a - .2) * 5) * (k >= 1)), (0, PI + .10 * math.sin(g + 1) * (1 - k), 0)
        C.act(t, 0, look=(.7, -.3), wide=seg(lt, a - .3, a - .15), brow=lerp(.6, -1, seg(lt, a - .3, a - .15)), nod=.02, arms=(lerp(2.7, 2.9, k), 2.7), blink=lt - .6)
        see(.8 * math.sin(lt * 6) * seg(lt, a + .5, a + .6), 0, 1 - seg(lt, a + .45, a + .55))
        SP.location = (1.15, -.35, .02 + .20 * math.sin(PI * seg(lt, a - .45, a - .15)))
        SP.rotation_euler = (0, .1 * math.sin(lt * 8), .2)
        X((x, 0, .05), lt - a - .18, (0, -.2, .45), 1.3)
        cam((lerp(-1.4, .7, ease(u)), lerp(-3.9, -4.1, u), lerp(.9, 1.2, u)), (lerp(-.35, .30, ease(u)), 0, lerp(1.32, 1.05, u)), 21, roll=lerp(.06, -.04, u))
        return {}
    return anim


def b_vis(b, on):
    """Hide the whole robot once the lid is on."""
    def go(o):
        o.hide_render = not on
        for c in o.children:
            go(c)
    go(b)


def s_cosy(S, T):
    """Inside: a candle of plankton, a very small picture, one happy robot folded like a deck chair. The shrimp looks in."""
    K.world((.02, .008, .003), 1)
    wd = K.pbr("brw", (.46, .20, .06), .65, bump=.5, bscale=9, col2=(.30, .11, .03), cscale=5., coat=.2)
    n = 26
    for i in range(n):                                                                      # the staves from inside
        a = 2 * PI * i / n
        P = [(1.25 * (1 + .18 * math.sin(PI * s)) * math.cos(a), .4 + 1.25 * (1 + .18 * math.sin(PI * s)) * math.sin(a), 2.1 * s) for s in np.linspace(0, 1, 9)]
        if math.sin(a) > -.62:
            o = K.tube("sv", P, .15, wd, None)
            o.scale = (1, 1, 1)
    K.prim("cylinder", "bf", wd, None, loc=(0, .4, 0), radius=1.4, depth=.06, vertices=70)
    K.prim("cylinder", "bf", wd, None, loc=(0, .4, 2.14), radius=1.5, depth=.06, vertices=70)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    b = A.burghi(hat=False)
    fr = K.empty("pf", (.62, 1.44, 1.42))
    K.prim("cube", "pf", go, fr, scale=(.21, .02, .26), size=2, bevel=.012)
    K.prim("cube", "pf", K.pbr("pfb", (.95, .72, .30), .7), fr, loc=(0, -.022, 0), scale=(.17, .008, .22), size=2)
    K.prim("uv_sphere", "pf", K.pbr("pft", (.02, .32, .32), .5), fr, loc=(0, -.035, .05), scale=(.10, .01, .085), segments=30, ring_count=18)
    for q in (-1, 1):
        K.prim("uv_sphere", "pf", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), fr, loc=(q * .040, -.046, .06), scale=(.030, .006, .036), segments=20, ring_count=12)
        K.prim("uv_sphere", "pf", K.pbr("5k", (.01, .01, .02), .04, coat=1.), fr, loc=(q * .036, -.052, .06), scale=(.012, .004, .015), segments=14, ring_count=8)
    K.prim("uv_sphere", "pf", K.pbr("pft", (.02, .32, .32), .5), fr, loc=(0, -.035, -.12), scale=(.075, .01, .075), segments=30, ring_count=18)
    jar = K.empty("jr", (-.72, .50, .03))
    V.lathe("jr", [(0, 0), (.12, 0), (.14, .05), (.14, .24), (.10, .29), (.10, .33), (.0, .33)], K.pbr("jrg", (.7, 1, .9), .03, coat=1., alpha=.22), jar, n=50)
    D = W.Dots(24, (.55, 1, .25), 7., "pk")
    R = np.random.RandomState(8).rand(24, 4)
    K.light("POINT", (-.72, .25, .30), 26, (.60, 1, .40), .15)
    K.light("AREA", (.8, -2.0, 2.2), 60, (1, .72, .38), .9, (0, .3, .9))
    K.light("POINT", (0, .9, 1.95), 22, (1, .62, .26), .2)
    SP = shrimp(1.3)
    cushion(None, (0, .3, .10), (.42, .36, .10), K.pbr("cpr", (.62, .06, .03), .8, bump=.4, bscale=24), 3.)

    def anim(t, lt, u):
        put(b, .02, .35, .10 + .02 * math.sin(lt * 3), -.10, .06 * math.sin(lt * 1.8))
        C.act(t, T.amp(t, "B"), look=(.1 + .3 * math.sin(lt * 2), .1), wide=0, brow=.8, tilt=.14 * math.sin(lt * 1.8), arms=(2.0 + .1 * math.sin(lt * 4), 2.0), blink=lt - .8)
        a = lt * 1.4 + R[:, 3] * 40
        D.set(np.stack([-.72 + .09 * np.cos(a) * R[:, 0], .50 + .09 * np.sin(a) * R[:, 0], .06 + .18 * R[:, 1] + .02 * np.sin(lt * 3 + R[:, 2] * 9)], 1), .010 + .006 * np.sin(lt * 6 + R[:, 2] * 30))
        fr.rotation_euler.y = .06 * math.sin(lt * 2.2)
        SP.location, SP.rotation_euler = (lerp(1.6, .80, ease(seg(lt, .3, .8))), .05, .05), (0, .1 * math.sin(lt * 5), .3)
        cam((lerp(.9, -.4, ease(u)), lerp(-2.7, -3.0, u), lerp(1.5, 1.15, u)), (0, .4, lerp(.98, 1.0, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def cliff(k=1.):
    """The end of the shallow: the sand tips over into the dark blue."""
    K.world((.008, .16, .24), 1)
    K.Fog(7, 24, (.006, .11, .19), .95)
    K.terrain("sd", K.pbr("snd", (1, .66, .26), .95, bump=.5, bscale=14, col2=(.74, .46, .18), cscale=1.2), (30, 26), 190,
              lambda x, y: -4.6 * ease(seg(x + .5 * K.fbm(0, y * .5, 1, 2), .5, 8.5)) - .06 * max(0, x) + .018 * math.sin(3 * y + 7 * K.fbm(x * .3, y * .3, 2, 2)))
    K.light("SUN", (0, 0, 9), 1.5 * k, (1, .95, .80), .06, None).rotation_euler = (.35, .28, 0)
    K.light("AREA", (-2.8, -4.2, 3.6), 110 * k, (1, .86, .68), 1.8, (0, 0, .8))
    K.light("AREA", (2.8, 2.8, 3.4), 120 * k, (.25, .85, 1), 1.8, (0, 0, .8))
    H_ = lambda x, y=0: -4.6 * ease(seg(x, .5, 8.5)) - .06 * max(0, x)
    A.reef(24, lambda x, y: H_(x) - .08, 9, ((-5, 9), (1.8, 6)), .5)
    return lambda x: -4.6 * ease(seg(x, .5, 8.5)) - .06 * max(0, x)


def s_slope(S, T):
    """Ziad stands beside the new house, on the edge of the shallow water, and looks at the ground. The ground goes down. The house begins to lean."""
    H = cliff()
    G = K.empty("hs", (.55, 0, 0))
    TB, f = tub(G)
    TP, f2 = tub(G)
    TP.location, TP.rotation_euler = (0, 0, 1.49), (0, PI, 0)
    see = peep(TP, .40, f2(.40), True)
    z = A.ziad((-.55, .25, 0), .35)
    SP = shrimp(1.5)
    bb = A.bubbles(20, ((-3, 4), (.4, 3), (-1, 3.4)), seed=8)
    a = T.we(7) - T.w(7) + .15
    e = T.w(8) - .5 - T.w(7) + .3

    def anim(t, lt, u):
        bb(t)
        k = seg(lt, a, e)
        w = .03 * math.sin(lt * 5) * (1 + 2 * seg(lt, 1.0, a))
        th = w * (1 - k) + 1.15 * k * k
        G.location = (.55 + .42 * (1 - math.cos(min(th, 1.5))), 0, .40 * math.sin(max(0, th)))     # it tips over its rim
        G.rotation_euler = (0, th, 0)
        see(-.8 + 1.6 * k, .3, 1 if 0 < lt - 1.2 < .15 else 0)
        hands(z, HANG, ((.36, -.36, 1.12, .1, .8), (-.10, -.38, 1.42, -1.2, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.9, lids=.15, jaw=T.amp(t, "Z"), yaw=.45, pitch=.14 * seg(lt, .6, 1.0), blink=lt - .8)
        S3.wear(z)
        SP.location, SP.rotation_euler = (1.65, -.45, H(1.65) + .02), (0, .1 * math.sin(lt * 8), .2)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.7, -4.1, u), lerp(1.6, 1.15, u)), (lerp(.05, .35, u), .1, lerp(.98, .90, u)), 26, roll=lerp(-.05, .07, u))
        return {}
    return anim


def s_roll(S, T):
    """Down. The barrel rolls, the picture rolls with it, two eyes come past again and again, and at the bottom there is no bottom."""
    H = cliff(1.1)
    G = K.empty("hs", (0, 0, 0))
    I = K.empty("hi", (0, 0, -.745), G)
    TB, f = tub(I)
    TP, f2 = tub(I)
    TP.location, TP.rotation_euler = (0, 0, 1.49), (0, PI, 0)
    G2 = K.empty("he", (0, 0, 0), G)
    G2.rotation_euler.x = -PI / 2
    see = peep(G2, 0, .745)
    F, fm = A.fish(None, (1, .55, .05), (.02, .10, .35), 2.0, 2)
    bb = A.bubbles(30, ((-3, 7), (.4, 3), (-5, 3.4)), seed=8)
    X = [splash(26, "sd%d" % i, (1, .84, .55), .030, i) for i in range(4)]
    z = A.ziad((-1.3, .6, 0), 1.0)
    L = Q.loose(None, r=.085, length=1.8)
    MK = A.mask(None)
    MK.scale = (1.7,) * 3
    d = (T.dur if hasattr(T, "dur") else T.we(8) + 1.0) - T.w(8) + .5

    def anim(t, lt, u):
        bb(t)
        x = .9 + 1.0 * lt + .85 * lt * lt
        G.location = (x, 0, H(x) + .52 + .10 * abs(math.sin(lt * 7)))
        G.rotation_euler = (PI / 2, (x - .9) / .5, 0)                                        # lies on its side: the axis points at us, it rolls down
        see(.6 * math.sin(lt * 11), .5 * math.cos(lt * 11))
        for i, s in enumerate(X):
            t0 = .25 + .45 * i
            xx = .9 + 1.0 * t0 + .85 * t0 * t0
            s((xx, 0, H(xx) + .05), lt - t0, (-.3, -.2, .6), 1.2, floor=H(xx) - .5)
        F.location, F.rotation_euler.z = (3.4, -.55, H(3.4) + 1.35 + .5 * seg(lt, .8, 1.3)), 0
        fm(t, 2)
        hands(z, HANG, ((.40, -.46, 1.36, .1, 1.), (-.40, -.40, 1.40, .1, .9)), 1)
        K.face(z, brows=1, lids=.3, jaw=.5, yaw=.2)
        S3.wear(z)
        g = ease(seg(lt, .3, 1.0))
        tip = Vector((-1.2, .35, 1.75)).lerp(Vector((-2.6, .9, 2.7)), g)
        L.set(*Q.reach((-3.4, 1.2, 2.9), (.4, -.2, .2), tip, via=(tip.x - .3, .8, tip.z + .5), hook=.5))
        MK.location = tip + Vector((0, 0, -.08))
        cx = lerp(.4, x - .4, ease(seg(lt, .1, .9)))
        cam((cx + lerp(.9, -1.0, ease(u)), lerp(-4.2, -4.6, u), H(cx) + lerp(1.8, 1.7, u)), (cx + .25, 0, H(cx) + .90), 23, roll=lerp(.05, .24, u))
        return {}
    return anim
