"""FILM 8, scene 10: the actor. A theatre on the sand of Sulawesi, a curtain of kelp, an audience of fish; one octopus plays a snake, a lionfish and a jellyfish.

Lines: 0 Z he has a relative in Indonesia who does not hide. he acts! | 1 B an actor?! and where is the stage? | 2 Z the sea floor. and this fish wants to chase him away | 3 B he will run! | 4 Z no. he hides six arms in the sand, and stretches out two, striped | 5 B a snake! a sea snake! |
6 Z and this snake eats that fish! | 7 B he knows what frightens his enemy! | 8 Z and he becomes a lionfish... then a jellyfish! | 9 B applaud him! give him the prize! | 10 Z where is the prize? | 11 B it was here...
The arm of Inky: takes the golden trophy.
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
FULL = ("s_quick",)
SOURCES = [(0, 0, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "National Geographic"), (8, 8, "National Geographic")]
PALE, BROWN = (.93, .78, .52), (.16, .045, .015)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_curtain)), dict(t0=w(1) - .3, f=live(s_seats)), dict(t0=w(2) - .3, f=live(s_angry)), dict(t0=w(3) - .3, f=live(s_bet)), dict(t0=w(4) - .3, f=live(s_bury)), dict(t0=w(5) - .3, f=live(s_snake)),
            dict(t0=w(6) - .3, f=live(s_chase)), dict(t0=w(7) - .3, f=live(s_rack)), dict(t0=w(8) - .3, f=live(s_quick)), dict(t0=w(9) - .3, f=live(s_bravo)), dict(t0=w(10) - .3, f=live(s_where)), dict(t0=w(11) - .3, f=live(s_was))]


def stripes(name, axis=0, freq=34., a=PALE, b=BROWN, glow=0.):
    """A skin with bands: axis 0 runs along an arm, axis 2 up the body."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    A_, L = m.node_tree.nodes.new, m.node_tree.links.new
    I = m.node_tree.nodes["Principled BSDF"].inputs
    I["Roughness"].default_value, I["Coat Weight"].default_value, I["Subsurface Weight"].default_value = .38, .4, .15
    I["Subsurface Radius"].default_value = (.12, .06, .04)
    at, sx, mu, si, mr, mx = A_("ShaderNodeAttribute"), A_("ShaderNodeSeparateXYZ"), A_("ShaderNodeMath"), A_("ShaderNodeMath"), A_("ShaderNodeMapRange"), A_("ShaderNodeMix")
    at.attribute_name = "rest"
    L(at.outputs["Vector"], sx.inputs[0])
    mu.operation, si.operation = "MULTIPLY", "SINE"
    mu.inputs[1].default_value = freq
    L(sx.outputs[axis], mu.inputs[0])
    L(mu.outputs[0], si.inputs[0])
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = -.25, .25
    L(si.outputs[0], mr.inputs[0])
    mx.data_type = "RGBA"
    mx.inputs[6].default_value, mx.inputs[7].default_value = (*a, 1), (*b, 1)
    L(mr.outputs[0], mx.inputs[0])
    L(mx.outputs[2], I["Base Color"])
    if glow:
        L(mx.outputs[2], I["Emission Color"])
        I["Emission Strength"].default_value = glow
    return m


def mimic(s=.8, loc=(0, 0, 0), rot=0.):
    """The actor: long thin arms, brown and white bands."""
    O = Q.Octo(s, PALE, BROWN, .5, (1, .92, .78), "mm", 1.45, None, (1, .92, .60), 2.)
    O.R.location, O.R.rotation_euler.z = loc, rot
    ma, mb = stripes("mma"), stripes("mmb", 2, 26.)
    for a in O.arms:
        a.o.data.materials[0] = ma
    O.body.data.materials[0] = mb
    return O


def shell(par=None, loc=(0, 0, 0), s=1., col=(1, .62, .34)):
    """A scallop, opens towards -y."""
    E = K.empty("shl", loc, par)
    E.scale = (s,) * 3
    n, m = 36, 10
    V_ = []
    for j in range(m + 1):
        r = j / m
        for i in range(n + 1):
            a = PI * (i / n)
            q = 1 + .06 * abs(math.sin(i * PI * 9 / n))
            V_.append((.16 * r * q * math.cos(a), .055 * (1 - r * r) + .012 * math.sin(i * PI * 18 / n) * r, .17 * r * q * math.sin(a)))
    F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]
    K.mesh("sh", V_, F, K.pbr("shm%.2f" % col[1], col, .4, sss=.4, coat=.4), E).modifiers.new("s", "SOLIDIFY").thickness = .008
    return E


def stage(k=1., open_=1., wide=2.7, seats=False, floor=(.80, .58, .32)):
    """The theatre on the sand: driftwood posts, a curtain of kelp, painted waves, footlights in shells. Returns move(t, open)."""
    K.world((.004, .045, .075), 1)
    K.Fog(8, 26, (.006, .07, .12), .85)
    K.terrain("tsd", K.pbr("snd", floor, .95, bump=.5, bscale=14, col2=tuple(c * .78 for c in floor), cscale=1.2), (26, 18), 110, lambda x, y: .015 * math.sin(3 * y + 6 * K.fbm(x * .3, y * .3, 2, 2)) + .5 * max(0, math.hypot(x, y) - 6.5) * .3).location = (0, 0, 0)
    dw, go = K.pbr("drw", (.34, .19, .10), .85, bump=.9, bscale=8), K.pbr("gol", (1, .66, .22), .22, 1.)
    y = 1.9
    for q in (-1, 1):
        K.tube("po", [(q * wide, y, -.1), (q * (wide + .08), y, 1.2), (q * (wide - .03), y, 2.4), (q * (wide + .05), y, 3.35)], .13, dw, None, [1.4, 1., .9, 1.1])
        for i in range(5):
            shell(None, (q * wide, y - .16, .5 + i * .62), 1., ((1, .62, .34), (1, .86, .60))[i % 2]).rotation_euler.y = q * .3 * (-1) ** i
    K.tube("po", [(-wide - .3, y, 3.05), (-1.2, y, 3.22), (0, y, 3.30), (1.2, y, 3.22), (wide + .3, y, 3.05)], .15, dw, None, [.8, 1, 1.15, 1, .8])
    big_ = shell(None, (0, y - .20, 3.05), 3.2, (1, .60, .26))
    K.prim("uv_sphere", "prl", K.pbr("prlm", (1, .94, .82), .10, coat=1.), None, loc=(0, y - .32, 3.16), radius=.12, segments=36, ring_count=24)
    WV = []
    for j, (c, z, yy) in enumerate((((.02, .16, .30), 1.15, 3.4), ((.02, .28, .36), .85, 3.1), ((.04, .42, .42), .55, 2.8))):    # painted waves on sticks
        n = 80
        P = [(x, 0, -.2) for x in np.linspace(-4, 4, n)] + [(x, 0, z + .16 * abs(math.sin(x * 2.2 + j)) ** .7) for x in np.linspace(-4, 4, n)]
        o = K.mesh("wv", P, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], K.pbr("wvm%d" % j, c, .7), None, smooth=False, loc=(0, yy, 0))
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
        K.tube("wv", [(x, -.02, z + .16 * abs(math.sin(x * 2.2 + j)) ** .7) for x in np.linspace(-4, 4, n)], .018, go, o)
        WV.append((o, j))
    K.prim("cube", "bd", K.pbr("bdp", (.95, .40, .08), .8, emit=(.95, .36, .06), es=.12), None, loc=(0, 3.8, 1.8), scale=(4.5, .04, 2.0), size=2)
    K.prim("cylinder", "bd", K.pbr("bds", (1, .84, .45), .7, emit=(1, .75, .35), es=.35), None, loc=(.9, 3.72, 2.1), rot=(PI / 2, 0, 0), radius=.62, depth=.05, vertices=70)
    q_ = random.Random(4)
    CU = []
    kc = [K.pbr("klp%d" % i, c, .5, sss=.3, coat=.3) for i, c in enumerate(((.16, .30, .03), (.28, .34, .04), (.10, .22, .05)))]
    for i in range(26):
        s = -1 if i < 13 else 1
        x = s * (.10 + (i % 13) * (wide - .15) / 12.5)
        E = K.empty("kp", (x, y + .22 + .10 * (i % 3), 3.2))
        K.tube("kp", [(0, 0, 0), (.04, 0, -.9), (-.04, 0, -1.9), (.02, 0, -3.08)], .030, kc[i % 3], E, [1, 1.1, 1, .5])
        for j in range(9):
            z, sd = -.22 - j * .32, (-1) ** j
            o = K.prim("uv_sphere", "kp", kc[(i + j) % 3], E, loc=(sd * .11, 0, z - .06), rot=(0, sd * .75, 0), scale=(.045, .012, .19), segments=16, ring_count=12)
        CU.append((E, x, s, i))
    LP = []
    for i in range(9):
        x = -2.2 + i * .55
        shell(None, (x, -.62, .0), 1.05, (1, .70, .40)).rotation_euler.x = -.25
        LP.append(K.prim("uv_sphere", "fl", K.pbr("flb", (1, .85, .5), .3, emit=(1, .72, .30), es=5.), None, loc=(x, -.52, .07), radius=.04, segments=16, ring_count=10))
        if i % 2 == 0:
            K.light("POINT", (x, -.45, .16), 9 * k, (1, .74, .40), .08)
    K.light("SPOT", (-2.0, -3.2, 4.2), 620 * k, (1, .88, .64), .25, (0, .3, .5), angle=44, blend=.5)
    K.light("AREA", (2.8, -3.4, 2.6), 70 * k, (.35, .85, 1), 1.6, (0, 0, .8))
    K.light("AREA", (0, 2.4, 4.4), 160 * k, (1, .66, .34), 2., (0, .4, .4))
    bb = A.bubbles(24, ((-3.4, 3.4), (-.4, 2.4), (0, 3.6)), seed=4)

    def move(t, o=open_):
        for E, x, s, i in CU:
            f = abs(x) / wide
            E.location.x = lerp(x, s * (wide * (.74 + .28 * f)), o)
            E.rotation_euler = (0, .035 * math.sin(t * 1.4 + i * .5) + s * .10 * math.sin(PI * o), .3 * math.sin(t + i))
        for w, j in WV:
            w.location.x, w.location.z = .18 * math.sin(t * .9 + j * 2), .03 * math.sin(t * 1.6 + j)
        bb(t)
    return move


def crowd(n=8, rows=2, y=-1.9, dy=-.55, x0=.52, col=True):
    """The audience: fish on stones, seen from behind (they look at the stage). Returns move(t, joy)."""
    q = random.Random(9)
    cs = (((1, .55, .05), (.02, .10, .35)), ((.05, .55, .45), (1, .85, .3)), ((.90, .14, .05), (1, .90, .7)), ((.10, .22, .60), (1, .70, .10)))
    L = []
    for r in range(rows):
        for i in range(n):
            x = (i - (n - 1) / 2) * x0 + .22 * (r % 2)
            E, m = A.fish(None, *cs[(i * 3 + r) % 4], q.uniform(1.25, 1.6), i + r * 9)
            E.location, E.rotation_euler.z = (x, y + r * dy, .32), -PI / 2 + q.uniform(-.2, .2)
            L.append((E, m, .30 + .02 * r, q.uniform(0, 6), E.rotation_euler.z))

    def f(t, joy=0.):
        for E, m, z, p, a in L:
            E.location.z = z + .02 * math.sin(t * 2 + p) + joy * .22 * abs(math.sin(t * 7 + p))
            E.rotation_euler = (.0, joy * .3 * math.sin(t * 9 + p), a)
            m(t, .5 + 1.4 * joy)
    return f


def trophy(par=None, s=1.):
    E = K.empty("trp", (0, 0, 0), par)
    E.scale = (s,) * 3
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "tp", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(0, 0, .035), scale=(.085, .085, .035), size=2, bevel=.008)
    V.lathe("tp", [(.0, .07), (.07, .07), (.05, .10), (.022, .15), (.022, .20), (.06, .24), (.125, .34), (.145, .47), (.135, .47), (.10, .33), (0, .26)], go, E, n=60)
    for q in (-1, 1):
        K.tube("tp", [(q * .13, 0, .43), (q * .22, 0, .42), (q * .21, 0, .30), (q * .095, 0, .28)], .013, go, E)
    K.mesh("tp", [(0, -.135, .38)] + [((.05 if k % 2 == 0 else .022) * math.sin(PI * k / 5), -.128, .38 + (.05 if k % 2 == 0 else .022) * math.cos(PI * k / 5)) for k in range(10)], [(0, k + 1, (k + 1) % 10 + 1) for k in range(10)], K.pbr("trd", (.62, .03, .02), .7), E, smooth=False)
    return E


def s_curtain(S, T):
    """The kelp parts. The star of Sulawesi stands in the light, lifts his top hat, and bows to every shell."""
    mv = stage(1., 0)
    O = mimic(.78, (.20, .55, 0))
    z = A.ziad((-1.75, .25, 0), .35)
    TH = K.empty("thh", (0, 0, 0))
    bk = K.pbr("thm", (.015, .015, .03), .4, coat=.6)
    V.lathe("th", [(.30, .0), (.31, .015), (.19, .02), (.18, .32), (.20, .36), (0, .365)], bk, TH, n=60)
    K.prim("torus", "th", K.pbr("trd", (.62, .03, .02), .7), TH, loc=(0, 0, .06), scale=(1, 1, 2.2), major_radius=.188, minor_radius=.016, major_segments=50)
    nw = len(T.lines[0]["words"])
    a = T.w(0, max(0, nw - 2)) - T.w(0) + .3
    d = T.w(1) - .3

    def anim(t, lt, u):
        mv(t, ease(seg(lt, .4, 1.8)))
        b = math.sin(PI * seg(lt, a, a + 1.0))
        g = ease(seg(lt, a - .5, a - .1))
        O.pose(t, look=(-.1 + .5 * math.sin(lt * 1.5), .1), lid=.30, low=.3, tilt=.18 - .55 * b, side=.12 * math.sin(lt * 2), blink=lt - 2.4,
               arms={2: dict(to=(.62, -.05, lerp(1.35, 1.72, g)), via=(.62, .1, .8), hook=.25), 7: dict(first=.4, up=.4, curl=.35, floor=False, len=.75), 5: dict(first=.4, up=.5, curl=.3, floor=False, len=.7)})
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale)
        TH.location = (M @ Vector((.0, .22, 1.24))).lerp(M @ Vector((.52, -.08, 1.62)), g)
        TH.rotation_euler = (-.1 * (1 - g), lerp(.12, .7, g), 0)
        hands(z, HANG, ((.52, -.34, 1.40, .1, .7), HANG[1]), ease(seg(lt, .5, 1.0)))
        K.face(z, brows=.6, lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(-.05, .40, ease(seg(lt, a - .4, a))), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(.8, -.2, ease(u)), lerp(-5.0, -4.2, u), lerp(1.1, 1.45, u)), (lerp(.0, -.22, u), .4, lerp(1.35, 1.12, u)), 25, roll=lerp(.05, -.03, u))
        return {}
    return anim


def corn(par=None):
    """A cone of popcorn."""
    E = K.empty("crn", (0, 0, 0), par)
    for i in range(12):
        a0, a1 = 2 * PI * i / 12, 2 * PI * (i + 1) / 12
        K.mesh("cn", [(.05 * math.cos(a0), .05 * math.sin(a0), 0), (.05 * math.cos(a1), .05 * math.sin(a1), 0), (.10 * math.cos(a1), .10 * math.sin(a1), .22), (.10 * math.cos(a0), .10 * math.sin(a0), .22)], [(0, 1, 2, 3)], K.pbr("cnp%d" % (i % 2), ((.88, .08, .03), (1, .92, .74))[i % 2], .6), E, smooth=False)
    q = random.Random(3)
    for i in range(26):
        r, a = .085 * math.sqrt(q.random()), q.uniform(0, 6.3)
        K.prim("ico_sphere", "cn", K.pbr("pop", (1, .90, .62), .8, sss=.3, bump=.6, bscale=30), E, loc=(r * math.cos(a), r * math.sin(a), .225 + .035 * q.random()), subdivisions=2, radius=q.uniform(.020, .030))
    return E


def s_seats(S, T):
    """Burghi in the third row, popcorn on his knee (if he had one), looks for a stage: left, right, under the fish in front."""
    K.world((.004, .045, .075), 1)
    K.Fog(6, 20, (.006, .07, .12), .85)
    K.prim("cube", "sf", K.pbr("snd", (.80, .58, .32), .95, bump=.5, bscale=14, col2=(.62, .45, .25), cscale=1.2), None, loc=(0, 0, -.05), scale=(9, 8, .05), size=2)
    b = A.burghi(hat=False)
    cs = (((1, .55, .05), (.02, .10, .35)), ((.05, .55, .45), (1, .85, .3)), ((.90, .14, .05), (1, .90, .7)), ((.10, .22, .60), (1, .70, .10)))
    F = []
    for r, (y, z) in enumerate(((-.75, .46), (.15, .62), (1.1, .78), (2.0, .95))):
        for i in range(8):
            x = (i - 3.5) * .72 + .3 * (r % 2)
            if r == 1 and abs(x) < .55:
                continue
            E, m = A.fish(None, *cs[(i * 3 + r) % 4], 1.75, i + r * 5)
            E.location, E.rotation_euler.z = (x, y, z), PI / 2 - .15 * math.sin(i * 3 + r)
            K.prim("ico_sphere", "st", K.pbr("rkm", (.30, .19, .14), .85, bump=.9, bscale=7, col2=(.62, .44, .20), cscale=2.6), None, loc=(x, y, z - .40), scale=(.22, .2, .16), subdivisions=4, radius=1)
            F.append((E, m, z, i + r * 2.))
    PC = corn()
    K.light("AREA", (0, -3.6, 2.8), 170, (1, .82, .50), 2.0, (0, .3, .8))
    K.light("AREA", (-3.4, 1.5, 2.8), 90, (.30, .80, 1), 1.4, (0, .3, .8))
    K.light("AREA", (3.2, 2.5, 3.0), 120, (1, .52, .20), 1.4, (0, .3, .8))
    bb = A.bubbles(20, ((-3, 3), (-.4, 2.4), (0, 3)), seed=7)

    def anim(t, lt, u):
        bb(t)
        for E, m, z, p in F:
            E.location.z = z + .02 * math.sin(t * 2.2 + p)
            m(t, .5)
        x = math.sin(lt * 3.0)
        place(b, .05 * x, .15, .22 + .05 * abs(math.sin(lt * 6)), 0)
        C.act(t, T.amp(t, "B"), look=(.9 * x, .1), wide=.5, brow=.3, yaw=.55 * x, tilt=.12 * x, arms=(1.4, 1.7), blink=lt - 1.0)
        bpy.context.view_layer.update()
        PC.location, PC.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.06, -.06)), (.08, 0, 0)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.0, -3.4, u), lerp(1.9, 1.45, u)), (0, .1, lerp(1.0, 1.02, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def bully(s=2.1):
    """The damselfish: round, yellow and blue, in a very bad mood."""
    E, m = A.fish(None, (.03, .20, .62), (1, .72, .05), s, 3)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    B = [K.tube("bw", [(-.135, q * .070, .050), (-.085, q * .068, .078)], .010, bk, E) for q in (-1, 1)]
    return E, m


def s_angry(S, T):
    """Act one, the sea floor. A blue fish with thick eyebrows comes from the left and says that this is HIS sand."""
    mv = stage()
    O = mimic(.72, (.85, .45, 0), -.55)
    F, fm = bully()
    z = A.ziad((-2.05, .55, 0), .5)
    d = T.w(3) - T.w(2)
    nw = len(T.lines[2]["words"])
    a = T.w(2, min(3, nw - 1)) - T.w(2) + .3

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, a - .3, a + .4))
        dash = .28 * max(0, math.sin(lt * 7)) * k
        F.location = (lerp(-3.4, -.55, k) + dash, .25, .72 + .06 * math.sin(lt * 4))
        F.rotation_euler = (0, -.15 * math.sin(lt * 7), PI)
        fm(t, 1.8)
        O.R.location.x = .85 + .12 * dash * 3
        O.pose(t, look=(-.8, .1), lid=.05, wide=.8 * k, tilt=.35 + .25 * k, side=.10 * k, spread=lerp(.85, .68, k), blink=lt - 1.0, arms={6: dict(first=.5, up=.6 * k, curl=.4, floor=False, len=.6)} if k > .1 else {})
        hands(z, HANG, ((.48, -.38, 1.26, .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.08, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(1.4, -.2, ease(u)), lerp(-4.0, -4.3, u), lerp(.6, 1.1, u)), (lerp(.1, -.22, u), .4, lerp(1.02, 1.0, u)), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_bet(S, T):
    """In the third row the bets are open. Burghi puts three pieces of popcorn on the fish. His neighbour, a crab, takes the bet."""
    mv = stage(.75)
    b = A.burghi(hat=False)
    cr, cm = A.crab(None, (1, .22, .05), 2.0)
    cr.location, cr.rotation_euler = (.85, -1.7, .30), (0, 0, -.7)
    st = K.pbr("rkm", (.30, .19, .14), .85, bump=.9, bscale=7, col2=(.62, .44, .20), cscale=2.6)
    K.prim("ico_sphere", "st", st, None, loc=(.85, -1.7, .08), scale=(.36, .32, .24), subdivisions=4, radius=1)
    PC = corn()
    K.light("AREA", (-1.6, -4.6, 2.2), 70, (1, .82, .55), 1.2, (0, -1.7, .9))

    def anim(t, lt, u):
        mv(t)
        place(b, -.15, -1.75, .03 * abs(math.sin(lt * 8)), .40)
        C.act(t, T.amp(t, "B"), look=(.8, -.2), wide=.3, brow=1, yaw=.15, nod=.08, tilt=.10 * math.sin(lt * 6), arms=(1.3, 1.6 + .15 * math.sin(lt * 12)), blink=lt - .7)
        cm(t, .6 + .4 * math.sin(lt * 10), 1.5)
        bpy.context.view_layer.update()
        PC.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.06, -.06))
        cam((lerp(1.6, .1, ease(u)), lerp(-4.2, -4.6, u), lerp(1.7, 1.35, u)), (.22, -1.2, lerp(.92, .95, u)), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_bury(S, T):
    """No. One, two, three, four, five, six arms go down into the sand like trains into a tunnel. Two stay, stretch, left and right, and wake up as something else."""
    mv = stage()
    O = mimic(.80, (0, .45, 0))
    MD = K.prim("uv_sphere", "mnd", K.pbr("snd", (.80, .58, .32), .95, bump=.5, bscale=14, col2=(.62, .45, .25), cscale=1.2), None, loc=(0, .45, -.02), scale=(.62, .55, .30), segments=70, ring_count=40)
    z = A.ziad((-1.95, 1.0, 0), .45)
    nw = len(T.lines[4]["words"])
    a = T.w(4, max(0, nw - 3)) - T.w(4) + .2
    DS = splash(40, "ds", (.88, .66, .38), .022, 4)

    def anim(t, lt, u):
        mv(t)
        ar = {}
        for j, i in enumerate((0, 7, 3, 4, 2, 5)):
            k = ease(seg(lt, .5 + .22 * j, .9 + .22 * j))
            ar[i] = dict(len=lerp(1, .22, k), first=lerp(-.45, -1.2, k), up=-.6 * k, curl=.1, floor=k < .05)
        g = ease(seg(lt, a - .3, a + .5))
        for i, s in ((1, 1), (6, -1)):
            ar[i] = dict(len=lerp(.9, 1.35, g), az=0 if s > 0 else PI, first=lerp(-.45, 1.25, g), up=lerp(0, .42, g), curl=lerp(.15, -.10, g), side=.10 * math.sin(lt * 3) * s, wave=lerp(.4, 1.0, g), floor=g < .02)
        s = ease(seg(lt, .6, 2.0))
        O.R.location.z = lerp(0, -.16, s)
        MD.scale = (.40 + .30 * s, .34 + .28 * s, .02 + .24 * s)
        DS((0, .1, .1), lt - .7, (0, -.2, .7), .8)
        O.pose(t, look=(.6 * math.sin(lt * 1.2), .2), lid=lerp(.2, .55, g), tilt=.25, squash=.35 * s, arms=ar, blink=lt - 1.6)
        hands(z, HANG, ((.50, -.36, 1.30, .1, .7), (-.42, -.36, 1.30, .1, .7)), ease(seg(lt, a - .4, a)))
        K.face(z, brows=.6, lids=.08, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.0, -3.5, u), lerp(1.3, 1.1, u)), (lerp(-.2, -.28, u), .4, lerp(.80, .84, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_snake(S, T):
    """Two banded arms, one light, and on the painted sky behind them the shadow of a snake as long as the theatre. Burghi has left his seat, upwards."""
    mv = stage(.55)
    O = mimic(.80, (.35, .60, -.16))
    K.prim("uv_sphere", "mnd", K.pbr("snd", (.80, .58, .32), .95, bump=.5, bscale=14, col2=(.62, .45, .25), cscale=1.2), None, loc=(.35, .60, -.02), scale=(.70, .60, .26), segments=70, ring_count=40)
    b = A.burghi(hat=False)
    PC = corn()
    X = splash(46, "pcx", (1, .90, .62), .030, 6)
    SE = K.empty("she", (0, 3.60, 2.25))
    SE.scale.y = .10
    sm = K.pbr("shk", (.10, .02, .01), .9)
    SH = Q.arm(SE, sm, sm, .20, 6.2, 0, "shs")
    HD = K.prim("uv_sphere", "shs", K.pbr("shk", (.10, .02, .01), .9), SE, scale=(.42, .03, .25), segments=40, ring_count=20)
    JW = K.prim("uv_sphere", "shs", K.pbr("shk", (.10, .02, .01), .9), SE, scale=(.34, .03, .12), segments=40, ring_count=20)

    def anim(t, lt, u):
        mv(t)
        w = lambda x: .34 * math.sin(x * 1.7 - lt * 5)
        xs = np.linspace(2.75, -3.6, Q.N)
        SH.set(np.stack([xs, 0 * xs, .34 * np.sin(xs * 1.7 - lt * 5)], 1), np.tile((0., 0., -1.), (Q.N, 1)))
        o_ = .5 + .5 * math.sin(lt * 6)
        HD.location, HD.rotation_euler = (2.85, 0, w(2.7) + .10), (0, -.25 - .2 * o_, 0)
        JW.location, JW.rotation_euler = (2.80, 0, w(2.7) - .12 - .10 * o_), (0, .20 + .25 * o_, 0)
        ar = {i: dict(len=.2, first=-1.2, up=-.6, floor=False) for i in range(8)}
        for i, s in ((1, 1), (6, -1)):
            ar[i] = dict(len=1.4, az=0 if s > 0 else PI, first=1.25, up=.45, curl=-.10, side=.15 * math.sin(lt * 5) * s, wave=1.2, floor=False)
        O.pose(t, look=(-.6, .2), lid=.5, tilt=.25, squash=.35, arms=ar)
        j = seg(lt, .05, .9)
        place(b, -1.25, -.75, .75 * math.sin(PI * min(1, j)) + .03 * abs(math.sin(lt * 20)), .30)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=1, brow=-1, tilt=.06 * math.sin(lt * 30), arms=(2.3, 2.3), blink=9, shake=1)
        X((-1.45, -.95, 1.0), lt - .12, (0, -.1, 1.1), 1.5)
        PC.location, PC.rotation_euler = (-1.75 - .4 * j, -1.0, max(.06, .9 + 1.1 * j - 3.0 * j * j)), (2.2 * j, 1.2 * j, 0)
        cam((lerp(1.5, -.1, ease(u)), lerp(-4.0, -4.5, u), lerp(.7, 1.2, u)), (lerp(.0, -.10, u), .5, lerp(1.40, 1.36, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_chase(S, T):
    """And that snake has only one favourite dish: blue, round, with eyebrows. The dish has just understood that, too."""
    mv = stage()
    O = mimic(.80, (.95, .60, -.16), 0)
    K.prim("uv_sphere", "mnd", K.pbr("snd", (.80, .58, .32), .95, bump=.5, bscale=14, col2=(.62, .45, .25), cscale=1.2), None, loc=(.95, .60, -.02), scale=(.70, .60, .26), segments=70, ring_count=40)
    F, fm = bully()
    z = A.ziad((-1.95, .85, 0), .4)
    SW = W.Dots(9, (.75, .95, 1), .5, "sw")
    d = T.w(7) - T.w(6)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, d * .45, d * .95))
        F.location = (lerp(-.42, -3.6, k * k), .15 + .05 * math.sin(lt * 9), .85 + .03 * math.sin(lt * 21) + .5 * k)
        F.rotation_euler = (0, .06 * math.sin(lt * 25), lerp(PI, 0, ease(seg(lt, d * .36, d * .48))))
        fm(t, 1 + 3 * k)
        q = (np.arange(9) / 9 + lt * 1.1) % 1
        SW.set(np.stack([F.location.x + .18 * np.sin(np.arange(9) * 2.4) , np.full(9, F.location.y - .1), F.location.z + .22 + .30 * q], 1), .018 * np.sin(PI * q) * (1 if k < .1 else 0) + .0005)
        ar = {i: dict(len=.2, first=-1.2, up=-.6, floor=False) for i in range(8)}
        st = .5 + .5 * math.sin(lt * 3.2)
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
        tip = Vector((lerp(-.02, -.9, k) - .10 * st, .10, .92 + .10 * math.sin(lt * 4)))
        ar[6] = dict(to=tuple(M @ tip), via=tuple(M @ Vector((.25, .30 + .2 * math.sin(lt * 4), 1.25))), hook=0)
        ar[1] = dict(len=1.4, az=0, first=1.25, up=.45, curl=-.10, side=.2 * math.sin(lt * 4), wave=1.1, floor=False)
        O.pose(t, look=(-.8, .1), lid=.45, low=.25, tilt=.25, squash=.35, arms=ar)
        hands(z, HANG, ((.46, -.40, 1.22, .1, .8), (-.36, -.34, 1.40, -1.0, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.8, lids=.05, jaw=T.amp(t, "Z"), yaw=.25, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.2, .6, ease(u)), lerp(-3.3, -3.6, u), lerp(1.4, 1.05, u)), (lerp(-.30, -.25, u), .4, lerp(.92, .92, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def jelly(par=None, col=(1, .62, .22), s=1.):
    """A jellyfish costume: a bell with a frill."""
    E = K.empty("jly", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("jlm%.2f" % col[1], col, .15, coat=1., sss=.4, alpha=.72, emit=col, es=.18)
    V.lathe("jl", [(.0, .34), (.14, .32), (.28, .22), (.35, .06), (.36, .0), (.32, .02), (.24, .14), (0, .22)], m, E, n=80, wave=.05, k=12)
    return E


def s_rack(S, T):
    """Backstage: a rail with costumes. A snake, a lionfish, a jellyfish, a rock. Burghi goes through them like through his own wardrobe."""
    K.world((.05, .025, .012), 1)
    K.prim("cube", "bk", K.pbr("bkw", (.30, .13, .05), .8, bump=.4, bscale=6), None, loc=(0, 1.6, 2), scale=(7, .05, 3), size=2)
    K.prim("cube", "bk", K.pbr("snd", (.80, .58, .32), .95, bump=.5, bscale=14, col2=(.62, .45, .25), cscale=1.2), None, loc=(0, 0, -.05), scale=(7, 4, .05), size=2)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for q in ([(-2.1, .7, 0), (-2.1, .7, 1.2), (-2.1, .7, 2.35)], [(-2.1, .7, 2.35), (0, .7, 2.35), (2.1, .7, 2.35)], [(2.1, .7, 2.35), (2.1, .7, 1.2), (2.1, .7, 0)]):
        K.tube("rl", q, .030, go)
    for q in (-2.1, 2.1):
        K.prim("uv_sphere", "rl", go, None, loc=(q, .7, 2.35), radius=.06)
    H = []

    def hang(x):
        E = K.empty("hg", (x * 1.08, .7, 2.35))
        E.scale = (1.12,) * 3
        K.tube("hg", [(0, 0, .02), (.03, 0, -.03), (0, 0, -.08)], .008, go, E)
        K.tube("hg", [(-.20, 0, -.20), (0, 0, -.08), (.20, 0, -.20)], .012, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), E)
        H.append(E)
        return E
    a = hang(-1.45)                                                                       # the snake
    ms = stripes("rks", 0, 34.)
    r = Q.arm(a, ms, K.pbr("mmc", (1, .92, .78), .5), .10, 1.7, 0, "rs")
    s = np.linspace(0, 1, Q.N)
    r.set(np.stack([.12 * np.sin(s * 14), 0 * s, -.18 - 1.25 * s], 1), np.tile((0, 1, 0), (Q.N, 1)))
    b_ = hang(-.55)                                                                       # the lionfish
    for i in range(13):
        g = PI * i / 12
        K.tube("lf", [(0, 0, -.62), (.34 * math.cos(g), .0, -.62 + .34 * math.sin(g)), (.60 * math.cos(g), .0, -.62 + .60 * math.sin(g) * .8)], .020, K.pbr("lfs%d" % (i % 2), ((.72, .10, .03), (1, .88, .66))[i % 2], .6, sss=.2), b_, [1.2, 1, .2])
    K.prim("uv_sphere", "lf", K.pbr("lfb", (.72, .10, .03), .5, coat=.4), b_, loc=(0, -.04, -.66), scale=(.26, .10, .15), segments=36, ring_count=22)
    for i in range(4):
        K.prim("torus", "lf", K.pbr("lfs1", (1, .88, .66), .6, sss=.2), b_, loc=(-.14 + .09 * i, -.04, -.66), rot=(0, PI / 2, 0), scale=(1, .7, 1), major_radius=(.125, .148, .142, .110)[i], minor_radius=.010, major_segments=36)
    c = hang(.40)                                                                         # the jellyfish
    j = jelly(c, s=1.0)
    j.location = (0, 0, -.62)
    for i in range(8):
        K.tube("jt", [(-.26 + .075 * i, 0, -.60), (-.24 + .075 * i, .02, -.95), (-.28 + .075 * i, 0, -1.25)], .012, K.pbr("jlm0.62", (1, .62, .22), .15), c)
    e = hang(1.35)                                                                        # the rock
    from f809_reef import rock
    k_ = rock((0, 0, -.62), .42, 5)
    k_.parent = e
    b = A.burghi(hat=False)
    K.light("AREA", (-2.4, -3.6, 3.2), 150, (1, .84, .58), 1.6, (0, .4, 1))
    K.light("AREA", (2.8, -2.2, 2.2), 70, (.40, .90, 1), 1.3, (0, .4, 1))
    K.light("SPOT", (0, -.4, 4.2), 300, (1, .8, .5), .2, (0, .7, 1), angle=60)

    def anim(t, lt, u):
        x = lerp(-1.05, .45, ease(seg(lt, .2, 2.2)))
        place(b, x, -.45, .03 * abs(math.sin(lt * 9)), .25 * math.sin(lt * 4))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 4), .4), wide=.8, brow=.6, nod=-.06, arms=(1.2 + .4 * math.sin(lt * 6), 2.2), blink=lt - .9)
        for i, E in enumerate(H):
            f = math.exp(-((E.location.x - x) / .5) ** 2)
            E.rotation_euler = (0, .05 * math.sin(lt * 3 + i) + .20 * f * math.sin(lt * 7), .5 * f * math.sin(lt * 5))
        cam((lerp(1.6, -.4, ease(u)), lerp(-3.7, -4.2, u), lerp(.7, 1.35, u)), (0, .3, lerp(1.28, 1.24, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_quick(S, T):
    """The quick change. Drum roll: a lionfish, all spines and stripes, sails across the stage. A turn, a cloud of sand: a jellyfish goes up into the lamps."""
    mv = stage(1.1)
    O = mimic(.80, (0, .5, .9))
    z = A.ziad((-2.0, .75, 0), .4)
    X = splash(70, "dsx", (.95, .80, .55), .030, 8)
    nw = len(T.lines[8]["words"])
    a = T.w(8, max(0, nw - 3)) - T.w(8) + .15
    d = T.w(9) - T.w(8)
    JL = jelly(O.B, (.98, .84, .60), 1.18)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, a - .12, a + .25))
        sp = 2 * PI * ease(seg(lt, a - .35, a + .35))
        x = lerp(-.55, .55, ease(seg(lt, 0, a))) if lt < a else lerp(.55, .35, seg(lt, a, d))
        z0 = .95 + .08 * math.sin(lt * 3)
        O.R.location = (x, .5, lerp(z0, 1.05 + .55 * seg(lt, a, d) + .06 * math.sin(lt * 5), k))
        O.R.rotation_euler = (lerp(.95, 0, k), .10 * math.sin(lt * 4), sp)
        ar = {}
        for i in range(8):
            f = .12 * math.sin(lt * 9 + i * 1.3)
            az = Q.Octo.AZ[i]
            ar[i] = dict(len=lerp(.62, 1.0, k), first=lerp(.05, -1.15, k), up=lerp(.10 + f, -.25, k), curl=lerp(-.02, -.05 + .04 * math.sin(lt * 5 + i), k), wave=lerp(.15, .7, k), side=0, floor=False)
        O.pose(t, look=(.3, lerp(.6, 0, k)), lid=.25, tilt=lerp(.1, 0, k), squash=.45 * k, breath=.05 + .16 * math.sin(lt * 5) * k, arms=ar)
        JL.scale = (max(.001, 1.18 * k * (1 + .08 * math.sin(lt * 5))),) * 2 + (max(.001, 1.18 * k * (1 - .10 * math.sin(lt * 5))),)
        JL.location = (0, .02, .42)
        X((x, .3, 1.0), lt - a + .05, (0, -.2, .3), 1.4)
        hands(z, HANG, ((.48, -.38, lerp(1.26, 1.62, k), .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=.25, pitch=-.10 * k, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.4, .4, ease(u)), lerp(-4.0, -4.3, u), lerp(.8, 1.3, u)), (lerp(-.10, -.18, u), .4, lerp(1.10, 1.26, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_bravo(S, T):
    """The house gets up. Fish jump, starfish fly, Burghi whistles on two claws. The actor bows, and bows, and bows."""
    mv = stage(1.1)
    O = mimic(.78, (0, .55, 0))
    cw = crowd(8, 2, -1.75, -.62)
    b = A.burghi(hat=False)
    q = random.Random(12)
    ST = []
    for i in range(14):
        c = ((1, .45, .05), (.92, .10, .04), (1, .78, .20))[i % 3]
        P = [(0, -.02, 0)] + [((.10 if k % 2 == 0 else .045) * math.sin(PI * k / 5), 0, (.10 if k % 2 == 0 else .045) * math.cos(PI * k / 5)) for k in range(10)]
        o = K.mesh("sf", P, [(0, k + 1, (k + 1) % 10 + 1) for k in range(10)], K.pbr("sfm%d" % (i % 3), c, .7, bump=.5, bscale=30, sss=.2), None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .025
        ST.append((o, q.uniform(-2, 2), q.uniform(-1.3, 1.3), q.uniform(-.1, .8), q.uniform(0, 1.6), q.uniform(-6, 6)))
    K.light("AREA", (-1.0, -5.0, 2.6), 80, (1, .80, .50), 1.5, (0, -2, .6))

    def anim(t, lt, u):
        mv(t)
        cw(t, 1)
        w = max(0, math.sin(lt * 4.4))
        O.pose(t, look=(.5 * math.sin(lt * 2), -.1), lid=.4, low=.4, tilt=.2 - .6 * w, arms={i: dict(first=.6, up=.6 + .2 * math.sin(lt * 6 + i), curl=.25, floor=False, len=.8) for i in (1, 2, 5, 6)})
        for o, x0, x1, y1, p, r in ST:
            k = seg(lt, p, p + .9)
            o.location = (lerp(x0, x1, k), lerp(-2.4, y1, k), lerp(.4, .06, k) + 1.7 * math.sin(PI * k)) if k > 0 else (0, 0, -9)
            o.rotation_euler = (r * k, r * .6 * k, r * k) if k < 1 else (PI / 2, 0, r)
        place(b, 1.25, -1.35, .16 * abs(math.sin(lt * 8)), -.75)
        C.act(t, T.amp(t, "B"), look=(-.5, .2), wide=.8, brow=.7, tilt=.12 * math.sin(lt * 8), arms=(2.3 + .4 * math.sin(lt * 16), 2.3 - .4 * math.sin(lt * 16)), blink=lt - .9)
        cam((lerp(-1.6, .4, ease(u)), lerp(-4.9, -5.3, u), lerp(1.1, 1.7, u)), (lerp(.1, .10, u), -.4, lerp(.95, 1.02, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def stand(loc):
    """The stand for the prize: a red cushion under a small lamp."""
    V.lathe("sd", [(0, 0), (.30, 0), (.30, .05), (.17, .10), (.15, .78), (.27, .85), (.27, .90), (0, .90)], K.pbr("tbk", (.02, .10, .30), .25, coat=.8), None, n=70).location = loc
    E = K.empty("sdc", (loc[0], loc[1], loc[2] + .90))
    cushion(E, (0, 0, .05), (.20, .20, .055), K.pbr("trd", (.62, .03, .02), .7, bump=.3, bscale=20), 3.2)
    return E


def s_where(S, T):
    """The prize, please. Ziad reaches for it without looking. He reaches again. Above his head something golden leaves by the roof."""
    mv = stage(.9)
    z = A.ziad((-.35, -.15, 0), .05)
    stand((.55, -.05, 0))
    TR = trophy(None, 1.05)
    L = Q.loose(None, r=.085, length=1.9)
    d = T.w(11) - T.w(10)

    def anim(t, lt, u):
        mv(t)
        o_ = ease(seg(lt, .0, d * .55))
        tip = Vector((.62, .0, 1.52)).lerp(Vector((1.5, .5, 3.0)), o_)
        L.set(*Q.reach((2.4, .9, 3.3), (-.4, -.3, -.4), tip, via=(tip.x + .45, .5, tip.z + .40), hook=.6, under=(-.5, 0, -1)))
        TR.location, TR.rotation_euler = tip + Vector((-.06, -.04, -.46)), (0, .25 * math.sin(lt * 7), .3)
        g = .5 + .5 * math.sin(lt * 9)
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((.62 + .05 * g, -.20, 1.06 + .05 * g, .1, .3), HANG[1]), k)
        s = ease(seg(lt, .75, 1.05))
        K.face(z, brows=.9 * s, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .65, s), pitch=.18 * s, blink=lt - .6)
        S3.wear(z)
        cam((lerp(1.5, .0, ease(u)), lerp(-3.3, -3.8, u), lerp(1.0, 1.4, u)), (.16, 0, lerp(1.30, 1.36, u)), 26, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_was(S, T):
    """It was here. Burghi lifts the cushion. He looks under it, under himself, and into the crab. Behind the curtain somebody polishes something."""
    mv = stage(.9)
    b = A.burghi(hat=False)
    CU = stand((.42, -.25, 0))
    TR = trophy(None, 1.05)
    L, L2 = Q.loose(None, r=.080, length=1.6), Q.loose(None, r=.075, length=1.6, name="lb")
    d = max(2.6, (T.dur - T.w(11) + .3) if hasattr(T, "dur") else 3.4)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .25, .7))
        CU.location = (.42 - .12 * k, -.25 - .10 * k, .90 + .42 * k)
        CU.rotation_euler = (0, -.9 * k, 0)
        s = ease(seg(lt, d * .45, d * .65))
        place(b, -.32, -.30, 0, lerp(.60, .0, s))
        C.act(t, T.amp(t, "B"), look=(lerp(.8, 0, s), lerp(.0, .1, s)), wide=.5 + .4 * s, brow=-.9, tilt=.16 * s, arms=(lerp(1.2, .5, s), 1.5 + .5 * k), blink=lt - d * .7)
        g = ease(seg(lt, d * .30, d * .55))
        c = Vector((lerp(2.7, 1.55, g), 1.2, 1.75))
        TR.location, TR.rotation_euler = c + Vector((0, 0, -.25)), (0, .10 * math.sin(lt * 9), .4 * math.sin(lt * 3))
        L.set(*Q.reach((3.2, 1.8, .4), (-.3, 0, 1), c + Vector((.0, .02, -.05)), via=(c.x + .7, 1.5, 1.3), hook=.5, under=(-1, 0, 0)))
        L2.set(*Q.reach((3.0, 1.8, 2.9), (-.4, 0, -.2), c + Vector((.12 * math.sin(lt * 14), -.12, .22)), via=(c.x + .6, 1.3, 2.5), hook=0, under=(0, 0, -1)))
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.4, -3.9, u), lerp(1.7, 1.35, u)), (lerp(.05, .28, ease(u)), .1, lerp(1.08, 1.14, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim
