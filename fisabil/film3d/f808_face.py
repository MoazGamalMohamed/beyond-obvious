"""FILM 8, scene 8: he knows your face. A harbour at the golden hour, two guards in one and the same uniform, a tray of crabs, a bristly stick.

Lines: 0 Z do not make him angry. he knows faces | 1 B my face? | 2 Z in Seattle came two people, in the same clothes | 3 B and what did they do? | 4 Z one feeds him, and one annoys him with a stick | 5 B I know whom he will hate! | 6 Z and after two weeks he told them apart! |
7 B impossible. I will try it myself | (2.4 s: the jet) | 8 B he knew me | 9 Z give him a crab. quickly! | 10 B here you are, your highness! I am your friend!
The arm of Inky: takes the cap of one of the twins.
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
    from wire import Folk
    from f806_hearts import cushion
    from f807_otto import jet, splash
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_jet",)
SOURCES = [(0, 0, "Anderson et al. 2010"), (2, 2, "Anderson et al. 2010"), (4, 4, "Anderson et al. 2010"), (6, 6, "Anderson et al. 2010")]
BIG = dict(col=(.62, .085, .03), dots=(.95, .50, .22), name="gp", cup=(1, .82, .56), eye=(1, .82, .30), seed=9., amount=.45)
UNI, TRO, CAP = (.90, .50, .05), (.03, .15, .20), (.03, .30, .28)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_album)), dict(t0=w(1) - .3, f=live(s_mirror)), dict(t0=w(2) - .3, f=live(s_pier)), dict(t0=w(3) - .3, f=live(s_twins)), dict(t0=w(4) - .3, f=live(s_feed)), dict(t0=w(5) - .3, f=live(s_buzz)),
            dict(t0=w(6) - .3, f=live(s_weeks)), dict(t0=w(7) - .3, f=live(s_dress)), dict(t0=T.we(7) + .15, f=live(s_jet)), dict(t0=w(8) - .3, f=live(s_wet)), dict(t0=w(9) - .3, f=live(s_quick)), dict(t0=w(10) - .3, f=live(s_friend))]


def cap(par, s=1., loc=(0, 0, 0)):
    E = K.empty("cap", loc, par)
    E.scale = (s,) * 3
    m, go = K.pbr("capm", CAP, .6, bump=.2, bscale=30, coat=.2), K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("cp", [(.235, 0), (.245, .05), (.30, .13), (.29, .165), (.15, .185), (0, .19)], m, E, n=60)
    K.prim("torus", "cp", go, E, loc=(0, 0, .035), major_radius=.243, minor_radius=.013, major_segments=60)
    K.prim("uv_sphere", "cp", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(0, -.21, .005), rot=(.30, 0, 0), scale=(.18, .13, .014), segments=40, ring_count=16)
    K.prim("cylinder", "cp", go, E, loc=(0, -.262, .085), rot=(PI / 2 - .2, 0, 0), radius=.042, depth=.014, vertices=6)
    return E


def guard(kind, loc=(0, 0, 0), rot=0., s=1.):
    """One of the two: other face, other moustache, the same uniform to the last button."""
    f = Folk(kind, loc, rot, s)
    for o in list(f.R.children_recursive):
        n = o.name.split(".")[0]
        if n in ("hm", "hml", "fc", "vs", "st", "f7"):
            o.hide_render = True
        if o.type == "MESH" or o.type == "CURVE":
            for sl in o.material_slots:
                if sl.material and sl.material.name.startswith("fc" + kind):
                    sl.material = K.pbr("unm", UNI, .75, bump=.3, bscale=60)
                elif sl.material and sl.material.name.startswith("fp" + kind):
                    sl.material = K.pbr("unt", TRO, .8, bump=.3, bscale=45)
    f.cap = cap(f.H, 1., (0, .0, .375))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for i in range(3):
        K.prim("uv_sphere", "bt", go, f.B, loc=(0, -.248 * f.w * (1 - .10 * i), (.54 + .09 * i) * f.h), scale=(.018, .010, .018), segments=16, ring_count=10)
    return f


def pier(k=1., deck=True, sky=(.95, .42, .12), sea=(.02, .20, .24)):
    """A harbour at the golden hour: a big sun, a tower like a needle, cranes, a ferris wheel, planks. Returns move(t)."""
    K.world(tuple(.55 * c for c in sky), 1)
    K.Fog(16, 70, tuple(.62 * c for c in sky), .42)
    m = bpy.data.materials.new("skyg")                                                    # orange at the horizon, deep teal above
    m.use_nodes = True
    N_, L_ = m.node_tree.nodes, m.node_tree.links.new
    N_.clear()
    tc, sx, cr, em, ou = N_.new("ShaderNodeTexCoord"), N_.new("ShaderNodeSeparateXYZ"), N_.new("ShaderNodeValToRGB"), N_.new("ShaderNodeEmission"), N_.new("ShaderNodeOutputMaterial")
    L_(tc.outputs["Generated"], sx.inputs[0])
    L_(sx.outputs[2], cr.inputs[0])
    L_(cr.outputs[0], em.inputs[0])
    L_(em.outputs[0], ou.inputs[0])
    E = cr.color_ramp.elements
    E[0].position, E[0].color = .0, (1, .40, .07, 1)
    E[1].position, E[1].color = 1., (.004, .06, .12, 1)
    for p_, c_ in ((.17, (.95, .30, .06, 1)), (.31, (.42, .18, .12, 1)), (.45, (.03, .15, .20, 1))):
        E.new(p_).color = c_
    K.prim("cube", "skb", m, None, loc=(0, 52, 20), scale=(95, .1, 22), size=2)
    K.prim("cube", "sea", K.pbr("hse", sea, .08, coat=1., bump=.55, bscale=3.5), None, loc=(0, 26, -.75), scale=(50, 24, .05), size=2)
    K.prim("cylinder", "sun", K.pbr("sun", (1, .80, .40), .5, emit=(1, .70, .28), es=2.2), None, loc=(-4.5, 44, 7.5), rot=(PI / 2, 0, 0), radius=3.4, depth=.1, vertices=90)
    q = random.Random(4)
    cl = K.pbr("cld", (1, .66, .34), .9, emit=(1, .46, .16), es=.35)
    CL = []
    for i in range(9):
        E = K.empty("cl", (q.uniform(-20, 20), 40, q.uniform(9, 17)))
        for j in range(5):
            K.prim("uv_sphere", "cl", cl, E, loc=((j - 2) * 1.2, 0, q.uniform(-.15, .15)), scale=(q.uniform(1.0, 1.9), .2, q.uniform(.22, .5)), segments=30, ring_count=18)
        CL.append((E, E.location.x))
    far, wn = K.pbr("sky", (.045, .05, .09), .8), K.pbr("skw", (1, .75, .4), .5, emit=(1, .66, .25), es=1.8)
    for i in range(26):
        x, w, h = -21 + i * 1.7 + q.uniform(-.4, .4), q.uniform(.5, .95), q.uniform(1.5, 6.0)
        K.prim("cube", "bd", far, None, loc=(x, 36, h / 2 - .7), scale=(w, .8, h / 2), size=2)
        for _ in range(5):
            K.prim("cube", "bd", wn, None, loc=(x + q.uniform(-.7, .7) * w, 35.17, q.uniform(.0, h - 1.1)), scale=(.10, .02, .13), size=2)
    V.lathe("ndl", [(1.1, -.7), (.28, 3.0), (.22, 5.2), (.40, 7.2), (1.5, 7.7), (1.6, 7.85), (1.0, 8.2), (.45, 8.5), (.07, 8.9), (.03, 11.0)], K.pbr("ndt", (.86, .68, .46), .5), None, n=50).location = (7.5, 33, 0)
    WH = K.empty("whl", (-11.5, 33, 3.2))
    st = K.pbr("wst", (.80, .70, .55), .4)
    K.prim("torus", "wh", st, WH, rot=(PI / 2, 0, 0), major_radius=3.2, minor_radius=.09, major_segments=90)
    for i in range(12):
        a = 2 * PI * i / 12
        K.tube("wh", [(0, 0, 0), (3.2 * math.cos(a), 0, 3.2 * math.sin(a))], .035, st, WH)
        K.prim("uv_sphere", "wh", K.pbr("whg%d" % (i % 3), ((.85, .10, .04), (.05, .45, .38), (1, .66, .10))[i % 3], .4), WH, loc=(3.45 * math.cos(a), 0, 3.45 * math.sin(a)), radius=.26, segments=20, ring_count=14)
    if deck:
        wd = [K.pbr("pk%d" % i, c, .55, bump=.5, bscale=9) for i, c in enumerate(((.26, .17, .12), (.19, .12, .085), (.33, .23, .16)))]
        for i in range(-13, 30):
            K.prim("cube", "pk", wd[q.randrange(3)], None, loc=(0, -2.6 + i * .24 + 1.2, -.05), scale=(8, .114, .05), size=2, bevel=.006)
        ro, po = K.pbr("rpe", (.86, .66, .36), .9, bump=.8, bscale=30), K.pbr("pst", (.24, .12, .055), .8, bump=.6, bscale=8)
        for i in range(-4, 5):
            V.lathe("ps", [(.10, -.6), (.10, .85), (.12, .87), (.12, .95), (0, .98)], po, None, n=30).location = (i * 1.7, 5.0, 0)
            if i < 4:
                K.tube("rp", [(i * 1.7, 4.9, .78), (i * 1.7 + .85, 4.9, .55), (i * 1.7 + 1.7, 4.9, .78)], .026, ro)
    K.light("AREA", (-3.0, -4.0, 3.4), 170 * k, (1, .84, .62), 1.8, (0, 0, .9))
    K.light("AREA", (3.2, -2.6, 2.4), 70 * k, (.45, .85, 1), 1.6, (0, 0, .9))
    K.light("AREA", (-2.6, 4.2, 3.4), 330 * k, (1, .52, .16), 1.6, (0, 0, .8))
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.visible_glossy = False

    def move(t):
        WH.rotation_euler.y = t * .18
        for E, x in CL:
            E.location.x = x + t * .10
    return move


def pool(x=0., y=.6, r=1.05, h=.50):
    """A round pool of stones, the wall is low, the water nearly full. Returns move(t), the height of the water."""
    q = random.Random(7)
    V.lathe("pl", [(r - .02, 0), (r + .02, 0), (r + .02, h - .04), (r - .10, h - .02), (r - .10, .05), (0, .05)], K.pbr("plw", (.10, .13, .14), .7), None, n=70).location = (x, y, 0)
    for j in range(3):
        n = 22
        for i in range(n):
            a = 2 * PI * (i + .5 * (j % 2)) / n
            c = q.choice(((.55, .42, .30), (.42, .30, .22), (.68, .54, .38), (.30, .30, .28)))
            K.prim("ico_sphere", "ps", K.pbr("pst%.2f" % c[0], c, .75, bump=.5, bscale=9), None, loc=(x + r * math.cos(a), y + r * math.sin(a), .09 + j * .165), rot=(0, 0, a), scale=(.10, .155, .088), subdivisions=4, radius=1)
    wa = K.pbr("plq", (.02, .34, .36), .04, coat=1., alpha=.80, bump=.3, bscale=7)
    n, m = 60, 12
    P = [(r * .93 * j / m * math.cos(2 * PI * i / n), r * .93 * j / m * math.sin(2 * PI * i / n), 0) for j in range(1, m + 1) for i in range(n)] + [(0, 0, 0)]
    F = [((j - 1) * n + i, j * n + i, j * n + (i + 1) % n, (j - 1) * n + (i + 1) % n) for j in range(1, m) for i in range(n)] + [(m * n, i, (i + 1) % n) for i in range(n)]
    WS = K.mesh("pw", P, F, wa, None, loc=(x, y, h - .07))
    A0 = np.array(P)
    R0 = np.hypot(A0[:, 0], A0[:, 1])

    def move(t, a=1.):
        B = A0.copy()
        B[:, 2] = a * (.012 * np.sin(R0 * 16 - t * 5) * np.exp(-R0) + .006 * np.sin(A0[:, 0] * 9 + t * 2))
        WS.data.vertices.foreach_set("co", B.astype(np.float32).ravel())
        WS.data.update()
    return move, h - .07


def big(s=.92, loc=(0, .6, .22), rot=0.):
    O = Q.Octo(s, **BIG)
    O.R.location, O.R.rotation_euler.z = loc, rot
    return O


def brush():
    """The bristly stick."""
    E = K.empty("brs", (0, 0, 0))
    K.tube("bs", [(0, 0, 0), (0, 0, 1.05)], .020, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), E)
    bm = K.pbr("brm", (.95, .80, .46), .8)
    for j in range(7):
        for i in range(14):
            a = 2 * PI * (i + .5 * (j % 2)) / 14
            K.tube("bs", [(0, 0, .84 + j * .040), (.10 * math.cos(a), .10 * math.sin(a), .85 + j * .040)], .005, bm, E, [1, .7])
    return E


def hold(E, a, b):
    """A stick from a (the grip) towards b."""
    E.location = a
    E.rotation_euler = (Vector(b) - Vector(a)).to_track_quat("Z", "Y").to_euler()


def s_album(S, T):
    """His private photo album, wall size: every face that ever passed by, with a tick or a cross. He has just hung up a new one."""
    K.world((.02, .10, .10), 1)
    K.prim("cube", "aw", K.pbr("alw", (.03, .22, .21), .7, bump=.15, bscale=8), None, loc=(0, 1.5, 2), scale=(7, .05, 3), size=2)
    K.prim("cube", "af", K.pbr("alf", (.36, .15, .05), .35, bump=.2, bscale=9, coat=.4), None, loc=(0, 0, -.05), scale=(7, 4, .05), size=2)
    q = random.Random(2)
    pa, go = K.pbr("php", (.98, .92, .76), .7), K.pbr("gol", (1, .66, .22), .22, 1.)
    skins = ((.78, .46, .30), (.36, .19, .11), (.58, .34, .21), (.85, .60, .46))
    PH = []
    for j in range(3):
        for i in range(8):
            E = K.empty("ph", (-2.8 + i * .80 + q.uniform(-.04, .04), 1.42, .62 + j * .78 + q.uniform(-.04, .04)))
            E.rotation_euler.y = q.uniform(-.10, .10)
            K.prim("cube", "ph", pa, E, scale=(.27, .010, .33), size=2)
            c = q.choice(((.95, .55, .08), (.05, .42, .36), (.80, .16, .05), (.10, .26, .50)))
            K.prim("cube", "ph", K.pbr("phb%.2f" % c[0], c, .7), E, loc=(0, -.012, .035), scale=(.225, .003, .235), size=2)
            if (i, j) == (4, 1):
                PH.append(E)
                tl = K.pbr("b_teal", (.0, .36, .40), .25, coat=.8)
                K.prim("uv_sphere", "pf", tl, E, loc=(0, -.025, .04), scale=(.155, .02, .12), segments=36, ring_count=24)
                for s in (-1, 1):
                    K.prim("uv_sphere", "pf", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), E, loc=(s * .055, -.045, .055), scale=(.05, .008, .055), segments=24, ring_count=16)
                    K.prim("uv_sphere", "pf", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(s * .055 + .01, -.053, .055), scale=(.02, .005, .023), segments=20, ring_count=12)
                K.prim("cylinder", "pf", go, E, loc=(0, -.03, .17), rot=(0, 0, 0), radius=.04, depth=.03, vertices=24)
                continue
            sk = K.pbr("phs%d" % (i % 4), skins[(i + j) % 4], .5, sss=.2)
            ha = K.pbr("phh%d" % ((i * 3 + j) % 4), ((.05, .03, .02), (.42, .16, .04), (.70, .62, .5), (.12, .07, .04))[(i * 3 + j) % 4], .7)
            K.prim("uv_sphere", "pf", sk, E, loc=(0, -.022, .02), scale=(.115, .020, .14), segments=30, ring_count=20)
            K.prim("uv_sphere", "pf", ha, E, loc=(0, -.018, .10 + .01 * (i % 3)), scale=(.128, .021, .085 + .02 * (j % 2)), segments=30, ring_count=20)
            K.prim("uv_sphere", "pf", sk, E, loc=(0, -.036, .005), scale=(.105, .014, .115), segments=30, ring_count=20)
            for s in (-1, 1):
                K.prim("uv_sphere", "pf", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(s * .04, -.052, .025), scale=(.012, .005, .017), segments=14, ring_count=10)
            K.tube("pf", [(-.04, -.050, -.045), (0, -.052, -.060 - .01 * (-1) ** i), (.04, -.050, -.045)], .006, K.pbr("5k", (.01, .01, .02), .04, coat=1.), E)
            if (i + 2 * j) % 3 == 0:
                rd = K.pbr("rdx", (.88, .05, .02), .5)
                K.tube("px", [(-.17, -.06, -.17), (.17, -.06, .22)], .015, rd, E)
                K.tube("px", [(.17, -.06, -.17), (-.17, -.06, .22)], .015, rd, E)
            K.prim("uv_sphere", "pn", go, E, loc=(0, -.02, .30), radius=.018, segments=14, ring_count=10)
    O = big(1.0, (1.05, .35, 0), -.55)
    z = A.ziad((-1.25, -.25, 0), .45)
    K.light("AREA", (-2.6, -3.8, 3.4), 190, (1, .86, .62), 1.7, (0, .4, 1))
    K.light("AREA", (3.0, -2.2, 2.4), 80, (.45, 1, .88), 1.5, (0, .4, 1))
    nw = len(T.lines[0]["words"])
    a = T.w(0, max(0, nw - 3)) - T.w(0) + .2
    BR = K.tube("pb", [(0, 0, 0), (0, 0, .30)], .014, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.empty("pbe", (0, 0, 0))).parent
    K.prim("cone", "pb", K.pbr("rdx", (.88, .05, .02), .5), BR, loc=(0, 0, .33), radius1=.022, radius2=.003, depth=.08, vertices=20)

    def anim(t, lt, u):
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
        tip = Vector((.62 + .06 * math.sin(lt * 5), 1.20, 1.42 + .08 * math.cos(lt * 4)))
        O.pose(t, look=(-.8, .5 - .5 * seg(lt, a, a + .3)), lid=.42, tilt=.35, blink=lt - 1.3, arms={5: dict(to=tuple(M @ tip), via=tuple(M @ Vector((.75, .9, 1.7))), hook=.35), 6: dict(first=.4, up=.4, curl=.5, floor=False, len=.8)})
        hold(BR, tip + Vector((.04, -.03, -.1)), tip + Vector((-.08, .22, .2)))
        hands(z, HANG, ((.46, -.42, 1.24, .1, .9), (-.26, -.36, 1.48, -1.2, .9)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .10, ease(seg(lt, a - .3, a))), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.2, -3.9, u), lerp(1.7, 1.45, u)), (lerp(.25, -.05, u), .5, lerp(1.26, 1.20, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_mirror(S, T):
    """My face? He studies it in a hand mirror: from the left, from the right, and with the brows up. It is not a bad face."""
    K.world((.30, .12, .02), 1)
    for i in range(16):                                                                   # a fan of rays behind him
        a = PI * i / 15
        K.mesh("ry", [(0, 0, 0), (9 * math.cos(a - .07), 0, 9 * math.sin(a - .07)), (9 * math.cos(a + .07), 0, 9 * math.sin(a + .07))], [(0, 1, 2)], K.pbr("ray", (1, .62, .12), .8, emit=(1, .5, .08), es=.35), None, smooth=False, loc=(0, 2.6, .9))
    K.prim("cube", "bk", K.pbr("rbk", (.92, .36, .05), .8, emit=(.9, .3, .04), es=.15), None, loc=(0, 2.7, 2), scale=(9, .03, 5), size=2)
    b = A.burghi(hat=False)
    MI = K.empty("mir", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "mi", go, MI, rot=(PI / 2, 0, 0), scale=(1, 1.15, 1), major_radius=.20, minor_radius=.026, major_segments=60)
    K.prim("cylinder", "mi", K.pbr("mig", (.80, .92, 1), .015, 1.), MI, rot=(PI / 2, 0, 0), scale=(1, 1.15, 1), radius=.195, depth=.012, vertices=60)
    K.tube("mi", [(0, 0, -.24), (0, 0, -.50)], .026, go, MI, [1, 1.3])
    K.light("AREA", (-2.2, -3.6, 3.0), 120, (1, .92, .78), 1.5, (0, 0, 1))
    K.light("AREA", (2.8, -2.4, 2.0), 60, (.6, .9, 1), 1.3, (0, 0, 1))

    def anim(t, lt, u):
        place(b, .15, 0, .0, -.95)
        x = math.sin(lt * 5)
        C.act(t, T.amp(t, "B"), look=(-.5, .1), wide=.4, brow=.7 + .3 * x, yaw=.35 * x, tilt=.18 * math.sin(lt * 4), arms=(1.95, .4), blink=lt - .9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        MI.location, MI.rotation_euler = h + Vector((-.06, -.02, .40)), (-.05, .12 * x, -.45 + .1 * x)
        cam((lerp(-1.6, -.5, ease(u)), lerp(-2.7, -2.4, u), lerp(1.4, 1.15, u)), (lerp(-.05, -.02, u), 0, 1.10), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_pier(S, T):
    """The harbour of Seattle at the golden hour. Two men come along the pier: the same cap, the same jacket, the same buttons, the same step."""
    mv = pier()
    G = [guard("mason"), guard("miner2")]
    z = A.ziad((-1.75, -.55, 0), .55)

    def anim(t, lt, u):
        mv(t)
        for i, g in enumerate(G):
            x, w = lerp(1.6, .45, u) + .75 * i, lt * 8.2
            g.R.location = (x, .55 - .15 * i, .035 * abs(math.sin(w)))
            g.R.rotation_euler = (0, .05 * math.sin(w), -.62)
            s = math.sin(w)
            g.pose(t, look=(-.4, .1), brow=.1, blink=lt - 1.1, a=(-.36, -.10 - .16 * s, .48), b=(.36, -.10 + .16 * s, .48))
        hands(z, HANG, ((.50, -.40, 1.28, .1, .8), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.4, lids=.08, jaw=T.amp(t, "Z"), yaw=.18, blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(-1.2, .7, ease(u)), lerp(-4.1, -4.4, u), lerp(.7, 1.25, u)), (lerp(.0, -.05, u), .4, lerp(1.10, 1.06, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_twins(S, T):
    """Burghi inspects them with a magnifying glass. They turn their heads at the same time. One of the caps goes away by itself."""
    mv = pier()
    G = [guard("mason", (-.78, .30, 0), .15), guard("miner2", (.78, .30, 0), -.15)]
    b = A.burghi(hat=False)
    MG = K.empty("mgg", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "mg", go, MG, rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.016, major_segments=50)
    K.prim("cylinder", "mg", K.pbr("mng", (.8, .95, 1), .02, coat=1., alpha=.16), MG, rot=(PI / 2, 0, 0), radius=.125, depth=.01, vertices=40)
    K.tube("mg", [(0, 0, -.14), (0, 0, -.36)], .020, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), MG)
    L = Q.loose(None, r=.075, length=1.7)
    d = T.w(4) - T.w(3)
    CP = G[1].cap
    M0 = None

    def anim(t, lt, u):
        mv(t)
        k = math.sin(lt * 3.2)
        for g in G:
            g.pose(t, look=(.7 * k, -.2), yaw=.45 * k, brow=.2, blink=lt - 1.2)
        g_, o_ = ease(seg(lt, .15, d * .42)), ease(seg(lt, d * .50, d * .85))
        bpy.context.view_layer.update()
        top = G[1].H.matrix_world @ Vector((0, 0, .56))
        tip = Vector((2.7, 1.1, 2.6)).lerp(top + Vector((.03, .02, .06)), g_).lerp(Vector((2.6, 1.0, 2.7)), o_)
        L.set(*Q.reach((3.0, 1.5, 1.2), (-.3, 0, 1), tip, via=(tip.x + .45, 1.0, tip.z + .55), hook=.45, under=(0, 0, -1)))
        CP.location = (0, 0, .375) if o_ <= 0 else tuple(G[1].H.matrix_world.inverted() @ (tip + Vector((-.03, -.02, -.25))))
        place(b, .06 * k, -.55, 0, .45 * k)
        C.act(t, T.amp(t, "B"), look=(.6 * k, .4), wide=.5, brow=.4, tilt=.10 * k, arms=(1.4, 1.95), blink=lt - .8)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        MG.location, MG.rotation_euler = h + Vector((-.03, -.05, .30)), (0, -.15, .2)
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.5, -4.1, u), lerp(1.7, 1.3, u)), (0, 0, lerp(1.10, 1.10, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_feed(S, T):
    """Left: a tray of crabs, one after another. Right: a bristly stick, again and again. In the middle an octopus who is taking notes."""
    mv = pier()
    pm, wz = pool(0, .55)
    O = big(.85, (0, .55, .20))
    G = [guard("mason", (-1.38, .25, 0), .75), guard("miner2", (1.38, .25, 0), -.75)]
    CR = [A.crab(None, (1, .14 + .1 * i, .05), .8) for i in range(3)]
    TR = V.lathe("try", [(0, 0), (.24, 0), (.27, .04), (.255, .04), (.23, .012), (0, .012)], K.pbr("b_st", (.5, .53, .56), .28, 1.), None, n=50)
    BS = brush()
    nw = len(T.lines[4]["words"])
    a = T.w(4, min(2, nw - 1)) - T.w(4) + .2

    def anim(t, lt, u):
        mv(t)
        pm(t, 1.5)
        TR.location = (-.98, .02, .82)
        k = ease(seg(lt, .25, .85))
        for i, (E, m) in enumerate(CR):
            m(t, .3, 1.2)
            E.location = (-1.04 + .12 * (i % 2), -.02 + .1 * (i - 1), .845)
            E.rotation_euler.z = .5 * i
        p = Vector((-1.0, .0, .845)).lerp(Vector((-.16, .16, .72)), k)
        CR[2][0].location = p + Vector((0, 0, .32 * math.sin(PI * k)))
        pk = max(0, math.sin(lt * 9)) * (lt > a - .2)
        f = ease(seg(lt, a - .3, a))
        O.pose(t, look=(lerp(-.8, .9, f), -.1), lid=lerp(.12, .55, f), low=lerp(.3, 0, f), wide=.0, tilt=.25, side=-.10 * pk * f, spread=.62, floor=.30,
               arms={6: dict(to=(-.36, -.44, .60 + .05 * math.sin(lt * 5)), via=(-.40, -.30, .60), hook=.3)})
        O.skin(col=tuple(lerp(x, y, f * .8) for x, y in zip(BIG["col"], (.30, .02, .01))))
        G[0].pose(t, look=(.5, -.1), brow=-.3, yaw=.1, talk=.3, blink=lt - 1.3, a=(-.20, -.42, .72), b=(.28, -.44, .74))
        G[1].pose(t, look=(-.5, -.1), brow=.9, yaw=-.1, blink=lt - 1.0, a=(-.28, -.40 - .08 * pk, .76), b=(.02, -.40 - .05 * pk, .66))
        bpy.context.view_layer.update()
        h1, h2 = G[1].B.matrix_world @ Vector((.02, -.42 - .05 * pk, .66)), G[1].B.matrix_world @ Vector((-.28, -.42 - .08 * pk, .76))
        dr = (Vector((.20 + .16 * (1 - pk), .32, .86)) - h1).normalized()
        hold(BS, h1 - dr * .10, h1 + dr)
        cam((lerp(-1.4, .8, ease(u)), lerp(-3.4, -3.9, u), lerp(1.2, 1.75, u)), (lerp(-.15, .08, u), .2, lerp(.86, .84, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_buzz(S, T):
    """Burghi, contestant number one, hits the buzzer so hard that the desk jumps."""
    K.world((.02, .09, .10), 1)
    for i in range(9):
        for j in range(5):
            c = ((.95, .45, .05), (.05, .55, .46), (.80, .12, .03))[(i + j) % 3]
            K.prim("uv_sphere", "bl", K.pbr("blb%d" % ((i + j) % 3), c, .4, emit=c, es=1.4), None, loc=(-3.6 + i * .9, 2.4, .3 + j * .75), radius=.13, segments=24, ring_count=16)
    K.prim("cube", "bw", K.pbr("bzw", (.02, .17, .20), .4, coat=.5), None, loc=(0, 2.6, 2), scale=(7, .05, 3), size=2)
    K.prim("cube", "bf", K.pbr("bzf", (.02, .10, .12), .10, coat=1.), None, loc=(0, 0, -.05), scale=(7, 5, .05), size=2)
    DK = K.empty("dsk", (0, -.42, 0))
    cushion(DK, (0, 0, .36), (.62, .22, .38), K.pbr("dkm", (.92, .36, .04), .3, coat=.8), 6)
    K.prim("torus", "dk", K.pbr("gol", (1, .66, .22), .22, 1.), DK, loc=(0, -.0, .74), scale=(1.25, .46, 1), major_radius=.44, minor_radius=.02, major_segments=70)
    BZ = K.prim("uv_sphere", "bz", K.pbr("bzr", (.95, .05, .02), .2, coat=1., emit=(1, .06, .02), es=.8), DK, loc=(.16, 0, .77), scale=(.13, .13, .07), segments=40, ring_count=24)
    V.digits("?", K.pbr("dkq", (1, .88, .55), .5), .52, .02, .004, DK, (0, -.235, .18)).scale.x = -1
    b = A.burghi(hat=False)
    K.light("AREA", (-2.2, -3.6, 3.0), 130, (1, .92, .78), 1.4, (0, 0, 1))
    K.light("AREA", (2.8, -2.4, 2.0), 60, (.5, 1, .9), 1.3, (0, 0, 1))
    K.light("SPOT", (0, 1.8, 4.0), 500, (1, .8, .5), .2, (0, 0, .9), angle=50)
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.visible_glossy = False

    def anim(t, lt, u):
        h = max(0, math.sin(min(PI, max(0, (lt - .10) * 13)))) if lt < .4 else .5 * max(0, math.sin(lt * 14))
        place(b, 0, .02, .10 + .05 * abs(math.sin(lt * 7)), 0)
        C.act(t, T.amp(t, "B"), look=(.0, .1), wide=.7, brow=.9, tilt=.10 * math.sin(lt * 7), arms=(2.75 + .2 * math.sin(lt * 14), 1.2 + .5 * (1 - h)), blink=lt - .9)
        DK.location.z = .03 * h
        BZ.scale = (.13, .13, .07 - .04 * h)
        cam((lerp(-1.3, .4, ease(u)), lerp(-2.8, -3.1, u), lerp(.6, 1.15, u)), (0, 0, lerp(1.0, .98, u)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_weeks(S, T):
    """Fourteen suns and moons run over the pool. When they stop, the octopus gives one guard an arm, and the other one a shower."""
    mv = pier(.95)
    pm, wz = pool(0, .55)
    O = big(.85, (0, .55, .20))
    G = [guard("mason", (-1.38, .25, 0), .75), guard("miner2", (1.45, .25, 0), -.75)]
    SM = []
    for i in range(6):
        E = K.empty("sm", (0, 0, 0))
        if i % 2 == 0:
            K.prim("uv_sphere", "sm", K.pbr("sm0", (1, .72, .18), .5, emit=(1, .62, .12), es=2.), E, radius=.15, segments=36, ring_count=24)
            for j in range(10):
                a = 2 * PI * j / 10
                K.prim("cone", "sm", K.pbr("sm0", (1, .72, .18), .5, emit=(1, .62, .12), es=2.), E, loc=(.215 * math.cos(a), 0, .215 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.035, radius2=.0, depth=.07, vertices=14)
        else:
            o = K.prim("uv_sphere", "sm", K.pbr("sm1", (.90, .93, .85), .6, emit=(.7, .85, .9), es=.8, bump=.4, bscale=9), E, radius=.15, segments=36, ring_count=24)
            for x, z, r in ((-.05, .05, .035), (.05, -.03, .045), (.0, -.09, .02)):
                K.prim("uv_sphere", "sm", K.pbr("smc", (.55, .60, .58), .8), E, loc=(x, -.142, z), scale=(r, .008, r), segments=20, ring_count=12)
        SM.append((E, i))
    J, X = jet(70), splash(60, "gx")
    nw = len(T.lines[6]["words"])
    a = T.w(6, min(2, nw - 1)) - T.w(6) + .3
    d = T.w(7) - T.w(6)

    def anim(t, lt, u):
        mv(t)
        pm(t, 1.5)
        ph = 2.2 * PI * ease(seg(lt, 0, a)) * 1.15
        fade = 1 - ease(seg(lt, a + .1, a + .5))
        for E, i in SM:
            q = ph + i * PI / 3
            E.location = (1.75 * math.cos(q), 1.2, .95 + 1.55 * math.sin(q))
            E.scale = (max(.001, fade),) * 3
        sh = a + (d - a) * .42
        rc = math.exp(-((lt - sh) / .08) ** 2)
        f = seg(lt, sh - .45, sh - .15)
        O.R.rotation_euler.z = lerp(-.35, .75, ease(f))
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale)
        g = ease(seg(lt, a - .2, a + .25))
        O.pose(t, look=(lerp(-.6, .6, f), .3), lid=lerp(.12, .5, f), low=lerp(.35, 0, f), tilt=.25 + .15 * rc, breath=.05 + .2 * f * (lt < sh) - .1 * rc, spread=.62, floor=.30,
               arms={5: dict(to=tuple(M.inverted() @ Vector((-1.05, .02, lerp(.8, 1.12, g) + .04 * math.sin(lt * 6)))), via=tuple(M.inverted() @ Vector((-.75, .2, 1.05))), hook=.35)})
        G[0].pose(t, look=(.5, .1), brow=-.4, talk=.5, wide=.3, blink=lt - 1.6, a=(-.30, -.20, .52), b=(.10, -.42, .98))
        b_ = G[1].H.matrix_world @ Vector((0, -.24, .22))
        J(M @ Vector((.27, -.26, .34)), b_, max(0, lt - sh) / .18, t, .14)
        X(b_, lt - sh - .14, (.2, -.7, .4), 1.5)
        w = seg(lt, sh + .12, sh + .3)
        G[1].pose(t, look=(-.5, .1), wide=.9 * w, brow=lerp(.6, -1, w), nod=-.25 * w, a=(-.30, -.36, lerp(.5, 1.05, w)), b=(.30, -.36, lerp(.5, 1.05, w)), blink=9)
        cam((lerp(1.2, -.5, ease(u)), lerp(-3.9, -4.1, u), lerp(1.0, 1.5, u)), (lerp(.0, .06, u), .3, lerp(1.12, .96, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_dress(S, T):
    """Impossible! He puts the cap on (it is somebody else's), takes the stick, and marches off to science."""
    mv = pier()
    b = A.burghi(hat=False)
    CP = cap(None, 1.12)
    BS = brush()
    pm, wz = pool(2.0, .9, .85)

    def anim(t, lt, u):
        mv(t)
        pm(t)
        x = lerp(-.9, .15, ease(seg(lt, .5, 2.6)))
        place(b, x, -.05, .03 * abs(math.sin(lt * 11)), lerp(.1, .75, ease(seg(lt, .6, 1.1))))
        C.act(t, T.amp(t, "B"), look=(.4, .1), wide=.3, brow=1, tilt=.08 * math.sin(lt * 11), arms=(1.4, 1.85), blink=lt - 1.0)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        k = ease(seg(lt, .0, .45))
        CP.location = H @ Vector((0, .0, lerp(1.2, .47, k)))
        CP.rotation_euler = (0, .16, b.rotation_euler.z)
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        hold(BS, h + Vector((0, 0, -.38)), h + Vector((.10, -.05, .6)))
        cam((lerp(.9, -.5, ease(u)), lerp(-3.0, -3.6, u), lerp(.6, 1.2, u)), (lerp(-.5, .15, ease(u)), 0, lerp(1.0, 1.02, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_jet(S, T):
    """He leans over the pool. Two eyes come up. They look at him for one long second. Then: water, exactly in the face."""
    mv = pier()
    pm, wz = pool(.55, .45)
    O = big(.85, (.65, .5, -.3), -.95)
    b = A.burghi(hat=False)
    CP = cap(None, 1.12)
    BS = brush()
    J, X, X2 = jet(110), splash(90, "gx", r=.034), splash(50, "gy", seed=11)
    d = T.w(8) - .3 - T.we(7) - .15

    def anim(t, lt, u):
        mv(t)
        k = lt / d
        pm(t, 1 + 3 * math.exp(-((k - .2) / .1) ** 2))
        up = ease(seg(k, .08, .32))
        hit = d * .60
        rc = math.exp(-((lt - hit + .1) / .10) ** 2)
        O.R.location.z = lerp(-.42, .22, up)
        O.pose(t, look=(-.35, .55), lid=lerp(.65, .28, seg(k, .30, .44)), wide=.0, tilt=.22 + .2 * rc, breath=.05 + .24 * ease(seg(k, .40, .55)) * (lt < hit) - .12 * rc, spread=.62, floor=.30)
        pk = max(0, math.sin(lt * 10)) * (k < .30)
        w = seg(lt, hit, hit + .12)
        place(b, -.78 - .18 * ease(seg(lt, hit, hit + .4)), -.18, .16 * math.sin(PI * seg(lt, hit, hit + .5)), .80)
        b.rotation_euler.x = lerp(.16, -.28 * math.exp(-max(0, lt - hit - .3) * 2), w)
        C.act(t, 0, look=(.5, -.1), wide=1. * seg(k, .32, .5) * (1 - .6 * w), brow=lerp(1, -1, seg(k, .32, .5)), arms=(1.4 + .8 * w, 1.6 + .1 * pk + .9 * w), blink=(lt - hit) * .5 if lt > hit else 9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        f_ = lt - hit - .02
        CP.location = H @ Vector((0, 0, .47)) if f_ <= 0 else (H @ Vector((0, 0, .47))) * 0 + Vector((-.90 - 1.3 * f_, -.05 + .8 * f_, 1.52 + 2.8 * f_ - 4 * f_ * f_))
        CP.rotation_euler = (0, .16 - 7 * max(0, f_), .8)
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        dr = Vector((.75, .35, .10 - .15 * pk)).normalized()
        if f_ <= 0:
            hold(BS, h - dr * .12, h + dr)
        else:
            BS.location, BS.rotation_euler = (h.x + .1, h.y - .4 * f_, max(.03, .75 - 3 * f_ * f_)), (1.2 + f_ * 2, .3, .5)
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale)
        c = H @ Vector((0, -.26, .24))
        J(M @ Vector((.20, -.30, .34)), c, max(0, lt - hit + .14) / .15 if lt < hit + .35 else 1 + (lt - hit - .35) / .2, t, .05, .042)
        X(c, lt - hit, (-.7, -.5, .5), 2.0)
        X2(c, lt - hit - .22, (-.4, -.8, .7), 1.6)
        q = .03 * math.exp(-max(0, lt - hit) * 6) * (lt > hit) * math.sin(lt * 80)
        cam((lerp(1.1, -.3, ease(u)) + q, lerp(-3.2, -3.6, u), lerp(.8, 1.3, u) + q), (lerp(.05, -.12, u), .1, lerp(.92, 1.0, u)), 28, roll=lerp(.07, -.05, u) + q)
        return {}
    return anim


def s_wet(S, T):
    """He drips. From the brows, from the claws, from the screw. A small fish looks out of his mouth."""
    mv = pier(.95)
    b = A.burghi(hat=False)
    PD = V.lathe("pud", [(0, .010), (.55, .010), (.62, .0)], K.pbr("pdm", (.25, .45, .48), .02, coat=1., alpha=.55), None, n=70, wave=.10, k=5)
    D = W.Dots(28, (.65, .92, 1), .45, "dp")
    q = random.Random(4)
    src = [(q.uniform(-.34, .34), q.uniform(-.24, -.05), q.choice((.75, 1.0, 1.35, .62))) for _ in range(28)]
    ph = np.array([q.random() for _ in range(28)])
    P0 = np.array(src)
    F, fm = A.fish(None, (1, .52, .05), (.02, .18, .34), .62, 2)
    B_ = W.Dots(22, (.75, .95, 1), .30, "bd")
    HP = np.array([(.33 * math.sin(a) * c, -.27 * math.cos(a) * c, .22 + .25 * s) for a, c, s in ((q.uniform(-1.3, 1.3), math.cos(e), math.sin(e)) for e in (q.uniform(-.2, 1.3) for _ in range(22)))])

    def anim(t, lt, u):
        mv(t)
        place(b, 0, 0, 0, .10)
        sh = 1 if .2 < lt < .55 else 0
        C.act(t, .6 * T.amp(t, "B"), look=(0, -.1), wide=.0, brow=-.5, nod=.08, yaw=.30 * math.sin(lt * 40) * sh, arms=(.25, .25), blink=lt - .9)
        k = (ph + lt * 1.5) % 1
        P = P0.copy()
        P[:, 2] = np.maximum(.012, P[:, 2] * (1 - k * k * 1.05))
        D.set(P, .014 * (1 - .3 * k))
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        B_.set(np.array([tuple(H @ Vector(p)) for p in HP]), .013)
        F.location = H @ Vector((0, -.36, .125))
        F.rotation_euler = (0, .1 * math.sin(lt * 9), 1.35)
        fm(t, 1.6)
        PD.scale = (.6 + .4 * u, .6 + .4 * u, 1)
        cam((lerp(-.7, .4, ease(u)), lerp(-3.2, -2.2, ease(u)), lerp(1.0, 1.12, u)), (0, 0, lerp(.92, 1.08, u)), 28, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_quick(S, T):
    """Ziad runs in with the first aid: a crab, on a silver plate, under a silver bell. Behind him the pool begins to boil."""
    mv = pier()
    pm, wz = pool(1.15, 1.5, .95)
    O = big(.85, (1.15, 1.5, .20), .1)
    z = A.ziad((-.35, -.2, 0), .15)
    sl = K.pbr("b_st", (.5, .53, .56), .28, 1.)
    PT = K.empty("plt", (0, 0, 0))
    V.lathe("pt", [(0, 0), (.24, 0), (.30, .03), (.28, .035), (.23, .012), (0, .012)], sl, PT, n=60)
    BL = K.empty("cll", (0, 0, 0))
    V.lathe("cl", [(.225, 0), (.22, .06), (.16, .18), (.05, .23), (0, .235)], sl, BL, n=60)
    K.prim("uv_sphere", "cl", K.pbr("gol", (1, .66, .22), .22, 1.), BL, loc=(0, 0, .255), radius=.028, segments=20, ring_count=14)
    cr, cm = A.crab(None, (1, .14, .05), .95)

    def anim(t, lt, u):
        mv(t)
        pm(t, 4)
        O.pose(t, look=(-.7, -.2), lid=.62, tilt=.25, side=.03 * math.sin(lt * 30), spread=.62, floor=.30, arms={2: dict(first=.7, up=.7, curl=.3, floor=False, len=.8), 3: dict(first=.8, up=.8, curl=.3, floor=False, len=.8), 4: dict(first=.8, up=.8, curl=.3, floor=False, len=.8)})
        O.skin(col=(.40, .02, .01))
        x = lerp(-1.3, -.35, ease(seg(lt, 0, .5)))
        z.location = (x, -.2, .03 * abs(math.sin(lt * 14)) * (lt < .5))
        k = ease(seg(lt, .55, .85))
        hands(z, ((.20, -.46, 1.10, .1, 1.3), (-.16, -.46, 1.10, .1, 1.3)), ((.22, -.48, 1.12, .1, 1.3), (-.36, -.36, 1.62, .1, .9)), k)
        K.face(z, brows=.9, lids=.0, jaw=T.amp(t, "Z"), yaw=lerp(.45, -.05, k), blink=lt - 1.2)
        S3.wear(z)
        M = z.matrix_world
        bpy.context.view_layer.update()
        M = z.matrix_world
        PT.location = M @ Vector((.03, -.60, 1.12))
        BL.location = M @ (Vector((.03, -.60, 1.145)).lerp(Vector((-.36, -.50, 1.40)), k))
        BL.rotation_euler = (0, -.6 * k, 0)
        cr.location, cr.rotation_euler.z = PT.location + Vector((0, 0, .015)), .1
        cr.scale = ((.5 + .45 * k),) * 3                                               # it fits under the cover, then it stands up
        cm(t, k * (.6 + .4 * math.sin(lt * 12)), 1.5)
        cam((lerp(1.3, -.2, ease(u)), lerp(-3.2, -3.4, u), lerp(1.7, 1.45, u)), (lerp(.1, .18, u), 0, lerp(1.16, 1.18, u)), 27, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_friend(S, T):
    """On one knee (he has a wheel, but he tries), with a crab on a cushion. The prince looks at the crab. Then at him. Then at the crab."""
    mv = pier()
    pm, wz = pool(.75, .55)
    O = big(.95, (.70, .55, .22), -.75)
    b = A.burghi(hat=False)
    CU = K.empty("cus", (0, 0, 0))
    cushion(CU, (0, 0, .05), (.20, .15, .055), K.pbr("trd", (.62, .03, .02), .7, bump=.3, bscale=20), 3.4)
    cr, cm = A.crab(CU, (1, .30, .05), .85)
    cr.location = (0, 0, .09)
    d = max(2., (T.dur - T.w(10) + .3) if hasattr(T, "dur") else 3.)

    def anim(t, lt, u):
        mv(t)
        pm(t)
        place(b, -.72, -.15, -.04, .85)
        b.rotation_euler.x = .24 + .04 * math.sin(lt * 5)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=.8, brow=-.7, nod=-.10, arms=(1.55, 1.55), blink=lt - .9)
        bpy.context.view_layer.update()
        h = sum((bpy.data.objects["b_hand.%d" % s].matrix_world.translation for s in (-1, 1)), Vector()) / 2
        k = ease(seg(lt, d * .62, d * .82))
        CU.location = h + Vector((.06, -.02, .02))
        cm(t, .5 + .5 * math.sin(lt * 11), 1.4)
        M = Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), O.R.scale).inverted()
        g = ease(seg(lt, d * .35, d * .58))
        c = CU.location + Vector((0, 0, .20))
        tip = Vector((.10, .05, 1.35)).lerp(c, g).lerp(Vector((.45, .1, 1.15)), k)
        if k > 0:
            cr.location = CU.matrix_world.inverted() @ (tip + Vector((0, 0, -.12))) if False else (tip + Vector((0, 0, -.12)) - CU.location)
        ly = lerp(-.5, .2, .5 + .5 * math.sin(lt * 2.6))
        O.pose(t, look=(-.4, ly), lid=lerp(.55, .15, g), low=.35 * k, tilt=.22, spread=.62, floor=.30, blink=lt - 1.7, arms={7: dict(to=tuple(M @ tip), via=tuple(M @ (tip + Vector((.30, .15, .30)))), hook=.35)})
        cam((lerp(-1.4, .4, ease(u)), lerp(-3.1, -3.6, u), lerp(1.5, 1.15, u)), (lerp(.05, .02, u), .15, lerp(.96, .92, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim
