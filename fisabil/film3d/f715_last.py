"""FILM 7, scene 15: the last ring. The first case is closed with three words, a secret is almost kept, and somebody has left wet marks on the floor.

Lines: 0 B and the first case? what do we write in it? | 1 Z after it, these trees became protected | 2 B I will write: she forgave us | 3 B and is any of her family left? | 4 Z yes. a tree of her age, alive. and its place is a secret |
5 B I know its place! it is in... | 6 Z Burghi! | 7 B secret. secret | 8 Z and you, if this year of yours had a ring, would it be wide, or thin? | (drip. drip. round wet marks cross the floor) | 9 B Ziad... why is the floor wet? | 10 Z this is the tank of the octopus |
11 B and where is the octopus? | 12 Z follow us. we shall chase the cleverest fugitive in the sea!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from f703_rings import sleeper                                                       # noqa: F401
    from f705_chain import Eyes
    from f713_jump import amber                                                          # noqa: F401
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "Smithsonian Magazine"), (4, 4, "Star Tribune")]


def shots(T):
    w = T.w
    g = T.we(8) + .25
    return [dict(t0=0, f=live(s_sun)), dict(t0=w(1) - .3, f=live(s_guard)), dict(t0=w(2) - .3, f=live(s_leaf)), dict(t0=w(3) - .3, f=live(s_family)), dict(t0=w(4) - .3, f=live(s_secret)), dict(t0=w(5) - .3, f=live(s_map)),
            dict(t0=w(6) - .3, f=live(s_burghi)), dict(t0=w(7) - .3, f=live(s_shh)), dict(t0=w(8) - .3, f=live(s_you)), dict(t0=g, f=live(s_drip)), dict(t0=w(9) - .3, f=live(s_wet)), dict(t0=w(10) - .3, f=live(s_tank)),
            dict(t0=w(11) - .3, f=live(s_where)), dict(t0=w(12) - .3, f=live(s_follow))]


def gallery(k=1., slab=True, y=3.0):
    """A museum hall at closing time: deep teal walls, a polished stone floor with wooden inlays, and one round golden sun on the wall."""
    K.world((.030, .085, .105), 1.05 * k)
    K.light("AREA", (-3.4, -3.4, 3.4), 130 * k, (1, .74, .46), 1.1, (0, 0, 1))
    K.light("AREA", (3.6, -2.2, 2.8), 85 * k, (.35, .70, 1), 1.4, (0, 0, 1))
    K.prim("cube", "wl", K.pbr("gwl", (.035, .20, .22), .85, bump=.12, bscale=30), None, loc=(0, y, 2.4), scale=(9, .05, 2.6), size=2)
    K.prim("cube", "wl", K.pbr("gwd", (.36, .15, .05), .4, bump=.3, bscale=6, coat=.4), None, loc=(0, y - .06, .22), scale=(9, .05, .22), size=2)
    fl, il = K.pbr("gfl", (.10, .22, .22), .12, coat=.9, bump=.03, bscale=4), K.pbr("gil", (.72, .40, .14), .2, coat=.8)
    K.prim("cube", "fl", fl, None, loc=(0, 0, -.05), scale=(9, 7, .05), size=2)
    for i in range(1, 9):                                                                # rings, even in the floor
        K.prim("torus", "fl", il, None, loc=(.4, .6, .001), scale=(1, 1, .05), major_radius=.62 * i, minor_radius=.022, major_segments=110, minor_segments=8)
    if slab:
        E, m = O.slab(None, 1.22, .14, 26, 101., (.75, y - .10, 1.90), (PI / 2, 0, 0), wob=.05, light=(1, .50, .10), dark=(.36, .11, .015))
        K.prim("torus", "gr", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(.75, y - .06, 1.90), rot=(PI / 2, 0, 0), major_radius=1.34, minor_radius=.05, major_segments=110)
        K.light("AREA", (.75, y - 1.9, 3.7), 42 * k, (1, .72, .36), .8, (.75, y, 1.9))
        return E
    return None


def folder(par=None, s=1.):
    """The case file: a thick orange folder with an elastic band. Returns (E, cover)."""
    E = K.empty("fo", (0, 0, 0), par)
    E.scale = (s,) * 3
    c = K.pbr("fcv", (.92, .42, .10), .7, bump=.15, bscale=30)
    K.prim("cube", "f", c, E, loc=(0, .02, 0), scale=(.17, .008, .23), size=2, bevel=.006)
    K.prim("cube", "f", K.pbr("ppw", (.96, .95, .92), .7), E, loc=(.005, .006, 0), scale=(.155, .010, .21), size=2)
    H = K.empty("fh", (-.17, -.008, 0), E)
    K.prim("cube", "f", c, H, loc=(.17, 0, 0), scale=(.17, .005, .23), size=2, bevel=.004)
    K.prim("cube", "f", K.pbr("fkr", (.76, .06, .04), .6), H, loc=(.25, -.008, 0), scale=(.012, .004, .23), size=2)
    return E, H


def s_sun(S, T):
    """The hall is empty. On the wall hangs the end of the oldest story, and it shines like a sun."""
    gallery()
    z, b = O.ziad((-1.10, .30, 0), .6), O.burghi()
    F, H = folder(None, 1.15)

    def anim(t, lt, u):
        place(b, .10, -.25, 0, lerp(-.5, -.15, u))
        C.act(t, T.amp(t, "B"), look=(-.3, .1), wide=.4, brow=.5, tilt=.10, arms=(1.35, 1.75), blink=lt - 1.1)
        O.hold(F, .10, .08)
        H.rotation_euler.z = -.5 * (.5 + .5 * math.sin(lt * 2))
        hands(z, HANG, ((.34, -.30, 1.05, .1, .6), (-.36, -.32, 1.08, .1, .6)), 1)
        K.face(z, brows=.2, lids=.10, jaw=0, yaw=lerp(.45, .30, u), pitch=.02, blink=lt - .7)
        S3.wear(z)
        cam((lerp(2.0, -.3, ease(u)), lerp(-4.6, -4.2, u), lerp(.8, 1.5, u)), (.10, .3, lerp(1.36, 1.28, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def elder(*a, **k):
    """A bristlecone whose bare wood is grey-brown and furrowed from top to bottom."""
    T = O.bristle(*a, **k)
    m = bpy.data.materials.get("elderbark")
    if not m:
        m = K.pbr("elderbark", (.17, .115, .065), .95)
        nt = m.node_tree
        N, L = nt.nodes.new, nt.links.new
        b, tc, mp, n, r, bp = nt.nodes["Principled BSDF"], N("ShaderNodeTexCoord"), N("ShaderNodeMapping"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB"), N("ShaderNodeBump")
        mp.inputs["Scale"].default_value = (16, 16, 1.1)
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 1.6, 6
        e = r.color_ramp.elements
        e[0].position, e[0].color, e[1].position, e[1].color = .38, (.050, .030, .018, 1), .64, (.30, .215, .125, 1)
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 1., .05
        L(tc.outputs["Object"], mp.inputs[0])
        L(mp.outputs[0], n.inputs["Vector"])
        L(n.outputs[0], r.inputs[0])
        L(n.outputs[0], bp.inputs["Height"])
        L(r.outputs[0], b.inputs["Base Color"])
        L(bp.outputs[0], b.inputs["Normal"])
    for o in bpy.data.objects:
        for sl in getattr(o, "material_slots", ()):
            if sl.material and sl.material.name.startswith("brw"):
                sl.material = m
    return T


def ridge(k=1., night=False, seed=3):
    """The high place where they live: pale stone, thin air. Returns h."""
    if night:
        K.world((.030, .050, .14), 1.05 * k)
        K.light("SUN", (4, 6, 7), 1.3 * k, (.50, .68, 1), .04, (0, 0, 0))
        K.light("AREA", (-3.4, -3.4, 3.0), 75 * k, (1, .70, .42), 1.1, (0, 0, 1))
        K.light("AREA", (3.4, -2.6, 2.8), 70 * k, (.35, .58, 1), 1.4, (0, 0, 1))
        O.peaks(seed, 26, (.05, .08, .20), (.45, .55, .80))
        return O.ground(seed + 40., 3.5, col=(.20, .20, .28), col2=(.13, .13, .20), amp=1.2)
    K.world((.96, .60, .42), .85 * k)
    K.light("SUN", (-6, 5, 4), 3.0 * k, (1, .62, .30), .05, (0, 0, 0))
    K.light("AREA", (-3.4, -3.6, 3.2), 110 * k, (1, .80, .54), 1.2, (0, 0, 1))
    K.light("AREA", (3.6, -2.8, 2.8), 75 * k, (.45, .62, 1), 1.5, (0, 0, 1))
    O.peaks(seed, 26, (.40, .26, .36), (1, .84, .76))
    return O.ground(seed + 40., 3.5, col=(.62, .46, .32), col2=(.44, .30, .22), amp=1.2)


def s_guard(S, T):
    """Sunrise on the ridge. A small fence, a warm scarf, and a ranger one metre tall."""
    h = ridge()
    TR = elder((1.05, .95, h(1.05, .95)), 1.0, 5)
    wd = K.pbr("fnc", (.94, .90, .80), .7, bump=.2, bscale=14)
    for i in range(15):
        a = PI * .95 + 1.10 * PI * i / 14
        x, y = 1.05 + 1.15 * math.cos(a), .95 + 1.05 * math.sin(a)
        K.prim("cube", "fn", wd, None, loc=(x, y, h(x, y) + .24), rot=(0, 0, a + PI / 2), scale=(.055, .016, .26), size=2, bevel=.008)
    for z_ in (.16, .36):
        K.tube("fn", [(1.05 + 1.13 * math.cos(PI * .95 + 1.10 * PI * i / 20), .95 + 1.03 * math.sin(PI * .95 + 1.10 * PI * i / 20), z_) for i in range(21)], .018, wd)
    sc = K.pbr("scfr", (.86, .12, .08), 1., bump=.8, bscale=50, sss=.1)
    K.prim("torus", "sc", sc, None, loc=(1.05 + .16, .93, 1.02), rot=(.12, .1, 0), scale=(1, 1, 1.5), major_radius=.40, minor_radius=.085, major_segments=70, minor_segments=20)
    SC = K.tube("sc", [(1.35, .55, 1.0), (1.42, .46, .80), (1.40, .46, .55)], .075, sc, None, [1, 1.1, 1.2])
    z, b = O.ziad((-1.25, -.25, h(-1.2, -.2)), .5), O.burghi()
    for o in bpy.data.objects["stk"].children_recursive:
        o.hide_render = True
    ft = K.pbr("rgh", (.46, .34, .16), .85)                                              # the ranger's hat
    HT = K.empty("rh", (0, .0, .30), bpy.data.objects["b_head"])
    V.lathe("r", [(.44, .03), (.43, .0), (.26, .02), (.25, .16), (.16, .26), (.05, .22), (0, .22)], ft, HT, n=60)
    K.prim("torus", "r", K.pbr("trs", (.30, .14, .06), .3, coat=.7), HT, loc=(0, 0, .06), scale=(1, 1, 1.8), major_radius=.262, minor_radius=.016, major_segments=60)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, k), -.34, lerp(1.05, 1.34, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .4, .5 + .5 * math.sin(lt * 1.2)), blink=lt - 1.5)
        S3.wear(z)
        s = ease(seg(lt, .7, 1.0))                                                       # he salutes
        place(b, .02, -.55, h(0, -.5), lerp(-.4, .1, s))
        C.act(t, 0, look=(0, .1), wide=.7, brow=-.5, tilt=.05, nod=-.06 * s, arms=(1.0, lerp(1.1, 2.45, s)), blink=lt - 2.)
        cam((lerp(-1.7, .5, ease(u)), lerp(-4.2, -4.8, u), lerp(.8, 1.6, u)), (.15, .1, lerp(1.22, 1.30, u)), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_leaf(S, T):
    """He writes with his tongue out. From the golden wood on the wall, after sixty years, a small green thing has come to look."""
    gallery(1.05)
    F, H = folder(None, 1.5)
    H.rotation_euler.z = -2.9
    pn = K.empty("pn", (0, 0, 0))
    K.prim("cylinder", "p", K.pbr("pcl", (1, .72, .05), .35, coat=.6), pn, loc=(0, 0, .17), radius=.018, depth=.30, vertices=6)
    K.prim("cone", "p", K.pbr("chp", (.86, .56, .26), .8), pn, loc=(0, 0, .0), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.05, vertices=16)
    b = O.burghi()
    gn = K.pbr("spr1", (.22, .62, .10), .5, sss=.3, coat=.3)
    SP = K.empty("sp", (.92, 2.72, 1.12))
    K.tube("s", [(0, 0, 0), (.02, -.10, .06), (.0, -.18, .20), (.03, -.20, .36)], .022, gn, SP, [1.2, 1, .9, .5])
    LF = []
    for i, (z_, a) in enumerate(((.20, -.9), (.27, .9), (.36, -.4), (.37, .5))):
        E = K.empty("lf", (.01, -.19, z_), SP)
        v = [(0, 0, 0)] + [(.055 * math.sin(PI * j / 8) * (1 if s else -1), -.01, .20 * j / 8) for s in (0, 1) for j in range(1, 8)] + [(0, 0, .21)]
        K.mesh("l", v, [tuple([0] + list(range(1, 8)) + [15] + list(range(14, 7, -1)))], gn, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
        E.rotation_euler = (.3, a, 0)
        LF.append((E, a))
    K.light("POINT", (1.0, 2.1, 1.6), 9, (.7, 1, .5), .2)

    def anim(t, lt, u):
        g = ease(seg(lt, .9, 1.7))
        SP.scale = (max(.001, 1.5 * g),) * 3
        for E, a in LF:
            E.rotation_euler = (.3, a + .10 * math.sin(lt * 4 + a * 3), 0)
        k = ease(seg(lt, 1.2, 1.5))
        w = math.sin(lt * 15) * (1 - k)
        place(b, -.25, -.20, 0, lerp(.10, -.05, k))
        C.act(t, T.amp(t, "B"), look=(.2 * w, lerp(-.7, .1, k)), wide=lerp(.3, .7, k), brow=lerp(-.2, .9, k), tilt=.12, nod=lerp(.12, 0, k), arms=(1.45, 1.55 + .05 * w), blink=lt - 1.6)
        bpy.context.view_layer.update()
        P = sorted((bpy.data.objects["b_hand.%d" % s].matrix_world.translation.copy() for s in (1, -1)), key=lambda p: p.x)
        F.location, F.rotation_euler = P[0] + Vector((.02, -.12, .16)), (-.25, 0, -.15)
        pn.location, pn.rotation_euler = P[1] + Vector((-.06 + .02 * w, -.08, .03)), (.2, .45 + .10 * w, 0)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.1, -3.5, u), lerp(1.6, 1.3, u)), (.10, .1, lerp(1.10, 1.22, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_family(S, T):
    """He has brought a photograph of her and holds it up beside every tree he meets."""
    h = ridge(1.)
    TR = [elder((x, y, h(x, y)), s, i + 11, r) for i, (x, y, s, r) in enumerate(((1.45, .95, .95, .4), (-1.7, 1.3, .85, 2.), (.1, 3.2, .9, 4.), (3.4, 2.8, 1., 1.), (-3.8, 3.4, 1., 3.)))]
    b = O.burghi()
    PH = K.empty("ph", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "p", go, PH, scale=(.17, .015, .21), size=2, bevel=.012)
    K.prim("cube", "p", K.pbr("phs", (.98, .72, .50), .7, emit=(1, .6, .35), es=.10), PH, loc=(0, -.014, 0), scale=(.145, .005, .185), size=2)
    e = elder((0, 0, 0), .12, 5)
    e.parent, e.location, e.scale = PH, (0, -.022, -.17), (.12, .02, .12)

    def anim(t, lt, u):
        k = ease(seg(lt, .7, 1.1))
        place(b, -.10, -.25, 0, lerp(-.35, .55, k))
        C.act(t, T.amp(t, "B"), look=(lerp(-.4, .6, k), .1), wide=.7, brow=.6, tilt=lerp(-.12, .14, k), arms=(1.1, 1.75), blink=lt - .6)
        O.hold(PH, .14, .06 * math.sin(lt * 5))
        cam((lerp(-1.2, .8, ease(u)), lerp(-3.3, -3.6, u), lerp(1.0, 1.4, u)), (.10, .1, lerp(1.16, 1.22, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_secret(S, T):
    """Night, and a hundred trees that all look the same. Then one of them opens an eye, looks left, looks right, and shuts it."""
    h = ridge(1., True, 6)
    q = random.Random(9)
    TR = []
    for i, (x, y) in enumerate(((1.10, 1.10), (-.35, 2.5), (2.75, 2.2), (-2.9, 2.0), (1.3, 4.4), (-1.8, 4.6), (4.2, 4.2), (-4.6, 4.3), (3.0, 6.6), (-.2, 7.0), (-3.6, 7.2), (6.0, 6.6))):
        TR.append(elder((x, y, h(x, y)), 1.0 + .1 * q.random(), 5, .2 * (i > 0) * i))
    st = K.pbr("sta", (1, 1, 1), .5, emit=(.9, .95, 1), es=3.)
    for i in range(90):
        K.prim("ico_sphere", "st", st, None, loc=(q.uniform(-22, 22), 38, q.uniform(6, 22)), subdivisions=1, radius=q.uniform(.03, .09))
    E0 = K.empty("e0", (1.16, .74, 1.42))                                                 # shut, the bark shows no trace of them
    y0 = Eyes(E0, (0, 0, 0), .095, 1.15, (.20, .11, .05))
    z, b = O.ziad((-1.20, -.25, h(-1.2, -.2)), .45), O.burghi()
    nw = len(T.lines[4]["words"])
    a = T.w(4, max(0, nw - 2)) - T.w(4)

    def anim(t, lt, u):
        g = lt - a
        op = ease(seg(g, -.5, -.3)) * (1 - ease(seg(g, .9, 1.05)))
        y0.look(.9 * math.sin(max(0, g + .2) * 5), 0, .55 * (1 - op))
        E0.scale = (max(.001, min(1, op * 3)), 1, max(.001, op))
        k = ease(seg(lt, .1, .5))
        s = ease(seg(g, -.2, .1))                                                        # a finger to the lips
        hands(z, HANG, ((lerp(.36, lerp(.54, .10, s), k), lerp(-.34, -.30, s), lerp(1.05, lerp(1.30, 1.50, s), k), .1, lerp(.8, .3, s)), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=lerp(.5, .9, s), lids=.05, jaw=T.amp(t, "Z") * lerp(1, .6, s), yaw=lerp(.35, .0, s), blink=lt - 1.3)
        S3.wear(z)
        place(b, .12, -.45, h(0, -.4), lerp(-.5, .6, ease(seg(g, .0, .3))))
        C.act(t, 0, look=(lerp(-.4, .5, ease(seg(g, 0, .3))), .3), wide=1, brow=.4, arms=(1.2, 1.2), blink=lt - 1.9)
        cam((lerp(1.9, -.2, ease(u)), lerp(-4.2, -4.6, u), lerp(1.6, 1.4, u)), (.10, .2, lerp(1.30, 1.28, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_map(S, T):
    """He unrolls a map as wide as a bed, and takes a very deep breath."""
    gallery(1.05)
    b = O.burghi()
    n, m = 60, 20
    pa = K.pbr("mpp", (.95, .84, .60), .85, bump=.2, bscale=6, sss=.1, col2=(.84, .68, .42), cscale=1.4)
    MP = K.mesh("mp", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], pa)
    MP.modifiers.new("t", "SOLIDIFY").thickness = .008
    ri, gn, rd = K.pbr("mri", (.12, .45, .62), .7), K.pbr("mgn", (.28, .52, .20), .7), K.pbr("rdk", (.90, .03, .03), .5, emit=(1, .05, .03), es=.5)
    MK = []
    q = random.Random(4)
    for i in range(9):
        MK.append((K.prim("cone", "mk", gn if i % 2 else K.pbr("mbr", (.60, .34, .18), .7), None, radius1=.05, radius2=.004, depth=.10, vertices=4), q.uniform(-.85, .85), q.uniform(-.20, .20)))
    X = K.empty("x", (0, 0, 0))
    for s in (-1, 1):
        K.prim("cube", "x", rd, X, rot=(0, s * PI / 4, 0), scale=(.085, .012, .018), size=2, bevel=.005)
    rv = K.tube("rv", [(0, 0, 0)] * 6, .012, ri)

    def F(x, z, lt, op):
        return Vector((x * op * .84, -.68 + .10 * math.cos(x * 2.4) + .03 * math.sin(x * 6 + lt * 5), .78 + z + .02 * math.sin(x * 4 + lt * 4)))

    def anim(t, lt, u):
        op = ease(seg(lt, .0, .45))
        for j in range(m + 1):
            for i in range(n + 1):
                MP.data.vertices[j * (n + 1) + i].co = F(lerp(-1.05, 1.05, i / n), lerp(-.30, .30, j / m), lt, max(.05, op))
        MP.data.update()
        for o, x, z in MK:
            o.location = F(x, z, lt, max(.05, op)) + Vector((0, -.012, 0))
            o.scale = (1, .2, 1)
        for i, bp in enumerate(rv.data.splines[0].bezier_points):
            bp.co = F(-1.0 + .4 * i, .12 * math.sin(i * 1.7), lt, max(.05, op)) + Vector((0, -.008, 0))
            bp.handle_left_type = bp.handle_right_type = "AUTO"
        X.location = F(.52, .03, lt, max(.05, op)) + Vector((0, -.02, 0))
        X.scale = (1 + .25 * abs(math.sin(lt * 7)),) * 3
        g = seg(lt, .5, 1.0)
        place(b, 0, -.10, .05 * abs(math.sin(lt * 7)), .12 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.2, lerp(-.4, .3, g)), wide=1, brow=.8, tilt=.10 * math.sin(lt * 4), nod=lerp(.06, -.12, g), arms=(1.65, 1.65), blink=lt - 1.3)
        cam((lerp(-1.0, .7, ease(u)), lerp(-3.1, -3.4, u), lerp(1.6, 1.2, u)), (.0, 0, lerp(1.12, 1.18, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_burghi(S, T):
    """A hand arrives, and behind it, Ziad, at speed."""
    gallery(1.1)
    z = O.ziad((0, 0, 0), .10)
    b = O.burghi()

    def anim(t, lt, u):
        k = 1 - (1 - seg(lt, .0, .32)) ** 3
        z.location = (lerp(-2.4, -.30, k), .05, .03 * math.sin(PI * k))
        hands(z, HANG, ((lerp(.36, .44, k), lerp(-.30, -.46, k), lerp(1.05, 1.36, k), .1, 1.), (lerp(-.36, -.44, k), lerp(-.30, -.40, k), lerp(1.05, 1.28, k), .1, 1.)), 1)
        K.face(z, brows=1, lids=.0, jaw=T.amp(t, "Z"), yaw=lerp(.7, .40, k), blink=9)
        S3.wear(z)
        place(b, .85, -.05, .10 * math.exp(-max(0, lt - .3) * 6) * abs(math.sin(lt * 14)), -.45)
        C.act(t, 0, look=(-.7, .1), wide=1, brow=.9, tilt=-.10, arms=(2.0, 2.0), blink=9)
        cam((lerp(.9, -.3, ease(u)), lerp(-2.9, -2.6, u), lerp(1.25, 1.45, u)), (.18, 0, lerp(1.26, 1.32, u)), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_shh(S, T):
    """The map goes in. All of it. He chews. A corner is still showing."""
    gallery(1.)
    b = O.burghi()
    hd = bpy.data.objects["b_head"]
    pa, ri = K.pbr("mpp", (.95, .84, .60), .85, bump=.2, bscale=6, sss=.1, col2=(.84, .68, .42), cscale=1.4), K.pbr("mri", (.12, .45, .62), .7)
    CR = K.empty("cr", (.0, -.33, .03), hd)
    q = random.Random(6)
    v = []
    n, m = 16, 14
    for j in range(m + 1):
        for i in range(n + 1):
            x, k = i / n - .5, j / m
            v.append((x * (.14 + .34 * k) + .02 * math.sin(k * 14 + i), -.02 - .10 * math.sin(k * 2.4) + .025 * math.sin(i * 1.9 + k * 7), -.30 * k + .018 * math.sin(i * 2.3)))
    P = K.mesh("c", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], pa, CR)
    P.modifiers.new("t", "SOLIDIFY").thickness = .006
    for i in range(3):
        K.prim("cone", "c", K.pbr("mgn", (.28, .52, .20), .7), CR, loc=(-.08 + .08 * i, -.14, -.16 - .03 * (i % 2)), radius1=.028, radius2=.003, depth=.055, vertices=4)

    def anim(t, lt, u):
        c = abs(math.sin(lt * 9))
        CR.scale = (1, 1, lerp(1.25, .45, ease(seg(lt, .1, 1.3))) * (1 + .06 * c))
        CR.rotation_euler = (0, .12 * math.sin(lt * 9), 0)
        place(b, 0, -.20, .02 * c, .10 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 4), .1), wide=.8, brow=.7, tilt=.06 * math.sin(lt * 9), arms=(2.15, 1.0), blink=lt - .8)
        cam((lerp(.8, -.5, ease(u)), lerp(-2.6, -2.4, u), lerp(1.0, 1.35, u)), (0, 0, lerp(1.20, 1.24, u)), 29, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_you(S, T):
    """Two rings hang in the dark, a wide gold one and a hair-thin blue one, and he asks you, straight."""
    K.world((.055, .028, .085), 1.05)
    K.light("AREA", (-3.2, -3.4, 3.0), 105, (1, .74, .48), 1.1, (0, 0, 1))
    K.light("AREA", (3.2, -2.6, 2.6), 75, (.40, .62, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 4, 4), 170, (.90, .40, .55), 1.8, (0, 0, 1))
    K.prim("cube", "fl", K.pbr("spf", (.10, .06, .16), .2, coat=.6), None, loc=(0, 1, -.05), scale=(9, 7, .05), size=2)
    A, ma = O.slab(None, .80, .12, 5, 111., (-1.22, .75, 1.45), (PI / 2, 0, 0), wob=.05, light=(1, .66, .26), dark=(.42, .15, .04), glow=(.52, .10, (1, .50, .08)), es=1.)
    B, mb = O.slab(None, .80, .12, 44, 113., (1.22, .75, 1.45), (PI / 2, 0, 0), wob=.05, light=(.80, .50, .26), dark=(.30, .10, .04), glow=(.52, .012, (.10, .75, 1)), es=1.)
    z = O.ziad((0, -.30, 0), 0)
    nw = len(T.lines[8]["words"])
    a, c = T.w(8, max(0, nw - 3)) - T.w(8), T.w(8, nw - 1) - T.w(8)
    q = random.Random(5)
    MO = [(K.prim("ico_sphere", "mo", K.pbr("mote", (1, .8, .4), .4, emit=(1, .66, .25), es=1.6), None, subdivisions=2, radius=q.uniform(.008, .022)), [q.random() for _ in range(4)]) for _ in range(60)]

    def anim(t, lt, u):
        for o, r in MO:
            o.location = (lerp(-3, 3, r[0]) + .2 * math.sin(lt + r[1] * 9), lerp(-.8, 2, r[1]), .1 + 2.8 * ((r[2] + .05 * lt) % 1))
        ka, kb = ease(seg(lt, a - .1, a + .2)), ease(seg(lt, c - .1, c + .2))
        O.ring_glow(ma, .10 + 1.1 * ka * (1 - .5 * kb))
        O.ring_glow(mb, .10 + 2.6 * kb)
        A.location.z, B.location.z = 1.45 + .04 * math.sin(lt * 1.6) + .05 * ka, 1.45 + .04 * math.sin(lt * 1.6 + 2) + .05 * kb
        A.rotation_euler.y, B.rotation_euler.y = .10 * lt, -.10 * lt
        k = ease(seg(lt, .1, .6))
        hands(z, HANG, ((lerp(.34, lerp(.40, .60, kb), k), lerp(-.32, -.40, k), lerp(1.05, lerp(1.10, 1.32, kb), k), .1, .9), (lerp(-.34, lerp(-.40, -.60, ka), k), lerp(-.32, -.40, k), lerp(1.05, lerp(1.10, 1.32, ka * (1 - .6 * kb)), k), .1, .9)), k)
        K.face(z, brows=.5, lids=.06, jaw=T.amp(t, "Z"), yaw=-.18 * ka * (1 - kb) + .18 * kb, blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-1.1, .25, ease(u)), lerp(-3.9, -3.3, u), lerp(1.2, 1.5, u)), (0, 0, lerp(1.26, 1.34, u)), 27, roll=lerp(-.05, .02, u))
        return {}
    return anim


def arm(par=None, n=34, r=.085, name="oa", col=(.90, .22, .10)):
    """One arm of an octopus, with two rows of suckers. Returns lay(path, phase): path(s) for s = 0 (root) .. 1 (tip), and 'up' the side of the suckers."""
    m, su = K.pbr("oct", col, .22, coat=1., sss=.25, bump=.25, bscale=18, col2=(.62, .08, .14), cscale=3.), K.pbr("ocs2", (1, .72, .60), .3, coat=.8, sss=.3)
    B = [K.prim("ico_sphere", name, m, par, subdivisions=4, radius=r * lerp(1., .16, (i / (n - 1)) ** 1.15)) for i in range(n)]
    U = [(K.prim("torus", name, su, par, major_radius=r * .32 * lerp(1, .25, i / n), minor_radius=r * .13 * lerp(1, .25, i / n), major_segments=20, minor_segments=8), i, q) for i in range(1, n - 2) for q in (-1, 1)]

    def lay(path, side=Vector((0, -1, 0))):
        P = [Vector(path(i / (n - 1))) for i in range(n)]
        for o, p in zip(B, P):
            o.location = p
        for o, i, q in U:
            d = (P[i + 1] - P[i - 1]).normalized()
            s = (side - d * side.dot(d)).normalized()
            w = d.cross(s)
            rr = r * lerp(1., .16, (i / (n - 1)) ** 1.15)
            v = (s * .86 + w * q * .45).normalized()
            o.location = P[i] + v * rr * .98
            o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
    return lay


def puddles():
    """The road of the fugitive: round wet marks in pairs, curving across the floor."""
    q = random.Random(3)
    out = []
    for i in range(22):
        k = i / 21
        x, y = lerp(-2.7, 2.9, k), .25 + .75 * math.sin(k * 4.2) - .35 * k
        out.append((x + .09 * (1 if i % 2 else -1) * .4, y + .15 * (1 if i % 2 else -1), q.uniform(.075, .125)))
    return out


def wet(P):
    m = K.pbr("wet", (.55, .85, .95), .02, coat=1., alpha=.55)
    O_ = []
    for x, y, r in P:
        a = K.prim("uv_sphere", "wt", m, None, loc=(x, y, .004), scale=(r, r, .010), segments=40, ring_count=16)
        b = K.prim("torus", "wt", K.pbr("wtr", (.85, .97, 1), .03, coat=1.), None, loc=(x, y, .006), scale=(1, 1, .35), major_radius=r * .98, minor_radius=.012, major_segments=40)
        O_.append((a, b, r))
    return O_


def s_drip(S, T):
    """Nobody in the hall. Plip. Plip. Round marks walk across the floor by themselves, and round the corner goes the tip of something orange."""
    gallery(.80)
    wd = K.pbr("gwd", (.36, .15, .05), .4, bump=.3, bscale=6, coat=.4)
    K.prim("cube", "cw", K.pbr("gwl", (.035, .20, .22), .85, bump=.12, bscale=30), None, loc=(3.05, .35, 2.4), scale=(.55, .55, 2.6), size=2)
    K.prim("cube", "cw", wd, None, loc=(3.05, .35, .22), scale=(.58, .58, .22), size=2)
    P = puddles()
    W_ = wet(P)
    lay = arm(None, 120, .085)
    dr = K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    DP = [K.prim("uv_sphere", "dp", dr, None, segments=20, ring_count=12) for _ in P]
    dur = max(2.2, T.w(9) - .3 - T.we(8) - .25)

    def anim(t, lt, u):
        f = lt / dur * 24.                                                               # the marks that have been made so far
        for i, ((a, b, r), (x, y, _), d) in enumerate(zip(W_, P, DP)):
            g = (f - i) * dur / 24.
            k = ease(seg(g, 0, .14))
            for o in (a, b):
                o.hide_render = g < 0
            a.scale = (r * k + .0001, r * k + .0001, .010)
            b.scale = (k + .25 * math.exp(-max(0, g) * 6) * k + .0001,) * 2 + (.35,)
            h = seg(g, -.22, 0)
            d.hide_render = not 0 < h < 1
            d.location, d.scale = (x, y, .55 * (1 - h * h) + .02), (.018, .018, .032)
        x1 = lerp(-2.4, 3.3, ease(seg(lt, dur * .12, dur * .95)))                        # its owner is already round the corner; only the tip still follows

        def path(s):
            x = lerp(4.4, x1, s)
            k = max(0, min(1, (x + 2.7) / 5.6))
            y = .25 + .75 * math.sin(k * 4.2) * (1 - k ** 6) + 1.5 * k ** 5
            q = min(1, 2.2 * s)
            return (x, y + .06 * math.sin(s * 14 - lt * 7) * q, .07 * lerp(1, .3, s) + .10 * max(0, math.sin(s * 16 - lt * 7)) * q)
        lay(path, Vector((0, 0, -1)))
        cam((lerp(-1.6, .9, ease(u)), lerp(-2.6, -3.0, u), lerp(.32, .80, u)), (lerp(-.5, 1.0, ease(u)), .3, lerp(.32, .46, u)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_wet(S, T):
    """His wheel squeaks. He lifts it, looks at it, and it drips."""
    gallery(1.)
    W_ = wet([(-.55, -.05, .12), (-.20, -.42, .11), (.22, -.18, .12), (.62, -.50, .11), (1.00, -.22, .12), (1.45, -.50, .10), (1.9, -.15, .12), (-1.0, -.40, .11), (-1.5, -.1, .12)])
    b = O.burghi()
    dr = K.pbr("wtr", (.85, .97, 1), .03, coat=1.)
    D = [K.prim("uv_sphere", "dp", dr, None, segments=20, ring_count=12) for _ in range(3)]

    def anim(t, lt, u):
        k = ease(seg(lt, .2, .5)) * (1 - ease(seg(lt, 1.7, 2.0)))
        place(b, -.05, -.22, .22 * k + .015 * math.sin(lt * 20) * k, lerp(.35, -.10, ease(u)))
        C.act(t, T.amp(t, "B"), look=(.1, lerp(-.9, .0, ease(seg(lt, 1.0, 1.4)))), wide=.9, brow=-.5, tilt=lerp(.05, .20, k), nod=.12 * (1 - seg(lt, 1.0, 1.4)), arms=(1.55, 1.55), blink=lt - 1.2)
        for i, o in enumerate(D):
            h = (lt * 1.8 + i / 3) % 1
            o.location, o.scale = (-.05 + .03 * i, -.24, .22 * k * (1 - h * h) + .01), (.015, .015, .026)
            o.hide_render = k < .3
        cam((lerp(1.1, -.4, ease(u)), lerp(-3.0, -2.9, u), lerp(.45, 1.15, u)), (.05, 0, lerp(.98, 1.12, u)), 27.5, roll=lerp(-.09, .05, u))
        return {}
    return anim


def tank(x=.85, y=.85, w=1.25, h=1.55):
    """A big aquarium with its lid pushed open. Returns (water surface mover, bubbles mover)."""
    st, go = K.pbr("tks", (.10, .12, .14), .35, .8), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "tk", K.pbr("gwd", (.36, .15, .05), .4, bump=.3, bscale=6, coat=.4), None, loc=(x, y, .24), scale=(w + .08, .62, .24), size=2, bevel=.03)
    gl = K.pbr("tkg", (.55, .90, 1), .02, coat=1., alpha=.13)
    K.prim("cube", "tk", gl, None, loc=(x, y - .55, .50 + h / 2), scale=(w, .012, h / 2), size=2).visible_shadow = False
    for q in (-1, 1):
        K.prim("cube", "tk", gl, None, loc=(x + q * w, y, .50 + h / 2), scale=(.012, .55, h / 2), size=2).visible_shadow = False
        K.prim("cube", "tk", st, None, loc=(x + q * w, y - .55, .50 + h / 2), scale=(.03, .03, h / 2), size=2, bevel=.008)
    K.prim("cube", "tk", K.pbr("tkb", (.02, .30, .42), .7, emit=(.02, .38, .55), es=.55), None, loc=(x, y + .55, .50 + h / 2), scale=(w, .012, h / 2), size=2)
    for z in (.50, .50 + h):
        K.prim("cube", "tk", st, None, loc=(x, y - .56, z), scale=(w + .03, .035, .035), size=2, bevel=.01)
    LD = K.empty("ld", (x + w * .25, y, .56 + h))
    K.prim("cube", "tk", st, LD, scale=(w, .58, .025), size=2, bevel=.01)
    LD.rotation_euler, LD.location = (.04, -.20, .16), (x + w * .42, y + .05, .74 + h)
    n = 40
    wa = K.pbr("tkw", (.10, .62, .78), .03, coat=1., alpha=.55, emit=(.05, .5, .65), es=.25)
    WS = K.mesh("ws", [(lerp(x - w, x + w, i / n), y + (-.54 if j == 0 else .54), 0) for j in (0, 1) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], wa)
    q = random.Random(4)
    sa = K.pbr("tsa", (.92, .74, .44), .95, bump=.8, bscale=20)
    K.prim("cube", "sa", sa, None, loc=(x, y, .55), scale=(w - .02, .53, .05), size=2)
    for i in range(7):
        xx = x + q.uniform(-w * .85, w * .85)
        K.prim("ico_sphere", "sa", K.pbr("trk", (.40, .22, .34), .9, bump=.8, bscale=8), None, loc=(xx, y + q.uniform(-.1, .4), .62), scale=(1.3, 1, .8), subdivisions=3, radius=q.uniform(.08, .16))
    WD = []
    for i in range(9):
        xx = x + q.uniform(-w * .85, w * .85)
        o = K.tube("sw", [(0, 0, 0), (.05, 0, .25), (-.04, 0, .50), (.05, 0, .72 + .3 * q.random())], .028, K.pbr("swd%d" % (i % 2), ((.10, .55, .25), (.85, .25, .45))[i % 2], .5, sss=.3), None, [1.2, 1.1, .9, .2])
        o.location = (xx, y + .30, .58)
        WD.append((o, i))
    BB = [(K.prim("ico_sphere", "bb", K.pbr("bbt", (.85, .98, 1), .03, coat=1., alpha=.5), None, subdivisions=3, radius=q.uniform(.012, .035)), [q.random() for _ in range(3)]) for _ in range(30)]
    K.light("AREA", (x, y - .1, .50 + h - .05), 45, (.35, .90, 1), .9, (x, y, .5))

    def move(t):
        for j in (0, 1):
            for i in range(n + 1):
                WS.data.vertices[j * (n + 1) + i].co.z = .50 + h * .88 + .022 * math.sin(i * .45 + t * 3) + .012 * math.sin(i * .9 - t * 4)
        WS.data.update()
        for o, i in WD:
            o.rotation_euler.y = .14 * math.sin(t * 1.3 + i)
        for o, r in BB:
            k = (t * (.22 + .15 * r[0]) + r[1]) % 1
            o.location = (x + (r[2] - .5) * 1.7 * w + .03 * math.sin(k * 20), y - .1, .62 + h * .80 * k)
    return move


def s_tank(S, T):
    """The tank is lit, clean, comfortable and completely empty. The lid is on crooked."""
    gallery(.85, False)
    mv = tank()
    W_ = wet([(-.55, -.35, .11), (-.15, -.05, .12), (.25, -.30, .11), (.65, -.05, .12), (-1.0, -.65, .11), (-.1, -.75, .10)])
    z, b = O.ziad((-1.25, -.20, 0), .5), O.burghi()
    TY = K.empty("ty", (.95, 1.0, .74))                                                  # a toy submarine, still rocking
    K.prim("ico_sphere", "t", K.pbr("tys", (1, .72, .05), .35, coat=.6), TY, scale=(1.7, 1, 1), subdivisions=4, radius=.10)
    K.prim("cylinder", "t", K.pbr("tys", (1, .72, .05), .35, coat=.6), TY, loc=(0, 0, .10), radius=.035, depth=.10, vertices=24)
    K.prim("uv_sphere", "t", K.pbr("5k", (.01, .01, .02), .04, coat=1.), TY, loc=(.02, -.09, .0), scale=(.035, .02, .035))

    def anim(t, lt, u):
        mv(t)
        TY.rotation_euler = (0, .20 * math.sin(lt * 3), .1)
        TY.location.z = .78 + .02 * math.sin(lt * 3)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .56, k), -.34, lerp(1.05, 1.36, k), .1, .85), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.0, .42, ease(seg(lt, .4, .8))), blink=lt - 1.2)
        S3.wear(z)
        place(b, 2.35, -.45, 0, lerp(-.5, -2.4, ease(seg(lt, .8, 1.3))))
        C.act(t, 0, look=(-.4, .1), wide=.9, brow=.3, arms=(1.2, 1.2), blink=lt - .7)
        cam((lerp(-1.6, .5, ease(u)), lerp(-4.0, -4.6, u), lerp(.9, 1.5, u)), (.25, .1, lerp(1.18, 1.24, u)), 26.5, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_where(S, T):
    """He presses his nose to the glass and searches the empty water. Above his head, an arm with excellent manners takes his cap."""
    gallery(.85, False)
    mv = tank(.55, 1.05, 1.5, 1.6)
    b = O.burghi()
    lay = arm(None, 34, .085)
    CP = bpy.data.objects["stk"]
    p0, r0, par = CP.location.copy(), CP.rotation_euler.copy(), CP.parent

    def anim(t, lt, u):
        mv(t)
        place(b, -.05, -.10, 0, lerp(.55, .25, u))
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 5), -.2), wide=1, brow=.2, tilt=.10 * math.sin(lt * 2.5), arms=(1.7, 1.7), blink=lt - 1.5)
        k = ease(seg(lt, .3, .8))                                                        # down it comes
        g = ease(seg(lt, .95, 1.6))                                                      # and up it goes
        CP.location = p0 + Vector((.10 * g, 0, 1.05 * g))
        CP.rotation_euler = (r0[0], r0[1] + .5 * g + .10 * math.sin(lt * 9) * g, r0[2])
        bpy.context.view_layer.update()
        c = CP.matrix_world.translation
        tip = Vector((c.x + .02, c.y - .02, lerp(3.3, c.z + .13, k)))

        def path(s):
            a = Vector((.95, .15, 3.6))
            p = a.lerp(tip, min(1, s * 1.18))
            w = math.sin(PI * min(1, s * 1.18))
            p += Vector((.30 * math.sin(s * 5 + lt * 2) * w, 0, -.10 * w))
            if s > .85:                                                                  # the tip curls round the button
                q = (s - .85) / .15 * 4.5
                p = tip + Vector((.075 * math.sin(q), -.06 * math.cos(q) + .02, -.02 * q / 4.5))
            return p
        lay(path)
        cam((lerp(-1.0, .6, ease(u)), lerp(-3.0, -3.3, u), lerp(1.0, 1.5, u)), (.12, 0, lerp(1.20, 1.42, ease(u))), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_follow(S, T):
    """Ziad, to you. Behind him, on top of the tank, one orange arm in a tweed cap waves goodbye and slides out of the picture."""
    gallery(1.)
    mv = tank(1.05, 1.55, 1.15, 1.35)
    z, b = O.ziad((-.70, -.35, 0), .12), O.burghi()
    lay = arm(None, 34, .080)
    CP = bpy.data.objects["stk"]
    CP.parent = None
    CP.scale = (1.0,) * 3
    e = max(1.6, T.we(12) - T.w(12))

    def anim(t, lt, u):
        mv(t)
        g = ease(seg(lt, e + .1, e + .9))                                                # it leaves
        k = ease(seg(lt, .5, 1.1))
        x0 = 1.75 + .30 * g
        w = math.sin(lt * 8)

        def path(s):
            zz = 1.45 + lerp(-1.4, .0, k) - 2.8 * g + 1.40 * s
            return (x0 - .28 * math.sin(s * 3.0) + .16 * w * s * s, 2.42 - .15 * s, zz)
        lay(path)
        p = Vector(path(1.))
        CP.location, CP.rotation_euler = p + Vector((0, 0, .02)), (0, .25 * w, 0)
        q = ease(seg(lt, .05, .5))
        hands(z, HANG, ((lerp(.36, .50, q), -.40, lerp(1.05, 1.22 + .06 * math.sin(lt * 2.2), q), .1, .9), (lerp(-.36, -.44, q), -.36, lerp(1.08, 1.12, q), .1, .8)), q)
        K.face(z, brows=.6, lids=.04, jaw=T.amp(t, "Z"), yaw=lerp(.12, .0, ease(u)), blink=lt - 1.7)
        S3.wear(z)
        n = ease(seg(lt, 1.3, 1.6))
        place(b, .42, -.45, .10 * abs(math.sin(lt * 9)) * n, lerp(.0, 2.4, n))           # bare-headed, he turns round
        C.act(t, 0, look=(.3 * math.sin(lt * 4), .4), wide=1, brow=-.6, arms=(lerp(1.3, 2.4, n),) * 2, tilt=.08, blink=lt - .8)
        cam((lerp(1.3, -.15, ease(u)), lerp(-3.8, -4.3, u), lerp(1.0, 1.5, u)), (.18, .1, lerp(1.30, 1.38, u)), 26, roll=lerp(-.06, .02, u))
        return {}
    return anim
