"""FILM 18, scene 3: the night that did not darken.

Lines: 0 Z and the strangest thing happened very far away, in London | 1 B what fell in London? | 2 Z nothing fell; but the night did not darken! | 3 B a night without dark? and how do the owls sleep? | 4 Z people read the newspapers at midnight, without a lamp! | 5 B and did they know the reason? |
6 Z no; nobody linked their bright night with a wood that fell at the end of the world | 7 B a sky that shines, a chair that flies, a wood that sleeps... I hate this file! | 8 Z and the instruments wrote down the shaking of the earth, even in England | 9 B something shook the whole earth! so who went to look?
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Scientific American"), (4, 4, "Scientific American"), (8, 8, "Royal Museums Greenwich")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_globe)), dict(t0=w(1) - .3, f=live(s_umbrella)), dict(t0=w(2) - .3, f=live(s_clock)), dict(t0=w(3) - .3, f=live(s_owl)), dict(t0=w(4) - .3, f=live(s_paper)), dict(t0=w(4) + .55 * (e(4) - w(4)), f=live(s_lamp)),
            dict(t0=w(5) - .3, f=live(s_shrug)), dict(t0=w(6) - .3, f=live(s_thread)), dict(t0=w(7) - .3, f=live(s_file)), dict(t0=w(8) - .3, f=live(s_needle)), dict(t0=w(9) - .3, f=live(s_who))]


def brick():
    return R.mat("brk", (.33, .115, .045), .9, bump=.7, bscale=14, col2=(.20, .070, .030), cscale=3)


def pale():
    return R.mat("pls", (.60, .48, .28), .8, bump=.3, bscale=20)


def _house(v, w, fl):
    """One of five town houses, built once per shot, copied afterwards. Front faces -y, origin at the middle of its front."""
    nm = "hs%d%d" % (v, fl)
    a = bpy.data.objects.get(nm)
    E = K.empty(nm if a is None else "hsc", (0, 0, 0))
    if a is not None:
        for o in list(a.children):
            c = o.copy()
            bpy.context.collection.objects.link(c)
            c.parent = E
        return E
    E.name = nm
    q = random.Random(v + 3)
    h = .95 * fl + .15 * (v % 2)
    K.prim("cube", "tr", brick(), E, loc=(0, 1.2, h / 2 + .2), scale=(w / 2 - .01, 1.2, h / 2 + .2), size=2, bevel=.015)
    K.prim("cube", "tr", pale(), E, loc=(0, 0, h + .40), scale=(w / 2, .10, .06), size=2, bevel=.015)
    K.prim("cube", "tr", pale(), E, loc=(0, -.02, 1.12), scale=(w / 2, .05, .035), size=2, bevel=.01)
    K.prim("cube", "tr", R.mat("slt", (.085, .085, .060), .8, bump=.5, bscale=12), E, loc=(0, 1.2, h + .62), scale=(w / 2, 1.05, .20), size=2, bevel=.12)
    for k in range(3):
        V.lathe("cp", [(.065, 0), (.075, .05), (.055, .08), (.05, .26), (.06, .30), (.04, .30)], A.RUST(), E, n=20).location = (-.5 + .16 * k, 1.1, h + 1.32)
    K.prim("cube", "tr", brick(), E, loc=(-.34, 1.1, h + .95), scale=(.30, .20, .40), size=2, bevel=.02)
    for f in range(fl):
        for s in ((-.40, .40) if f else (.40,)):
            z_ = .95 * f + .78
            on = q.random() < .28
            K.prim("cube", "wd", R.mat("wdl" if on else "wdd", (.8, .5, .15) if on else (.10, .13, .08), .1, coat=1., emit=(1, .55, .16) if on else (0, 0, 0), es=.9 if on else 0), E, loc=(s, -.01, z_), scale=(.17, .02, .28), size=2)
            for dz, (a_, b_, c_) in ((-.31, (.22, .05, .025)), (.31, (.20, .04, .035))):
                K.prim("cube", "wd", pale(), E, loc=(s, -.03, z_ + dz), scale=(a_, b_, c_), size=2, bevel=.006)
            K.prim("cube", "wd", pale(), E, loc=(s, -.035, z_), scale=(.009, .008, .28), size=2)
            K.prim("cube", "wd", pale(), E, loc=(s, -.035, z_), scale=(.17, .008, .009), size=2)
    K.prim("cube", "do", R.mat("dr%d" % (v % 3), ((.04, .18, .07), (.40, .16, .02), (.22, .030, .010))[v % 3], .25, coat=1.), E, loc=(-.40, -.02, .62), scale=(.19, .03, .42), size=2, bevel=.01)
    K.prim("uv_sphere", "do", A.BRASS(), E, loc=(-.28, -.06, .62), radius=.02, segments=14, ring_count=8)
    for j in range(2):
        K.prim("cube", "do", pale(), E, loc=(-.40, -.12 - .10 * j, .15 - .08 * j), scale=(.25, .12, .05), size=2, bevel=.01)
    return E


def terrace(x, y, n=4, seed=1, w=1.7, fl=3):
    """A row of brick town houses; front faces -y."""
    E = K.empty("tr", (x, y, 0))
    for i in range(n):
        e = _house((i * 2 + seed) % 5, w, fl)
        e.parent, e.location = E, (i * w, 0, 0)
    return E


def lamp(loc, par=None, s=1.):
    """A gas lamp, not lit."""
    E = K.empty("gl", loc, par)
    E.scale = (s,) * 3
    V.lathe("gl", [(.14, 0), (.14, .08), (.07, .14), (.06, .5), (.035, .55), (.030, 1.9), (.06, 1.94), (.03, 1.98), (.03, 2.02)], A.BLACK(), E, n=24)
    K.tube("gl", [(-.20, 0, 1.86), (.20, 0, 1.86)], .012, A.BLACK(), E)
    V.lathe("gl", [(.07, 2.02), (.13, 2.36)], K.pbr("glg", (.95, 1, .85), .02, coat=1., alpha=.22), E, n=4)
    V.lathe("gl", [(.16, 2.36), (.05, 2.50), (.02, 2.52), (.02, 2.58), (0, 2.60)], A.BLACK(), E, n=4)
    for i in range(4):
        a = i * PI / 2
        K.tube("gl", [(.07 * math.cos(a), .07 * math.sin(a), 2.02), (.13 * math.cos(a), .13 * math.sin(a), 2.36)], .008, A.BLACK(), E)
    return E


def tower(loc=(0, 0, 0), s=1., par=None):
    """The clock tower. The face is at z = 5.2, radius .62."""
    E = K.empty("tw", loc, par)
    E.scale = (s,) * 3
    st = R.mat("twr", (.52, .36, .15), .85, bump=.5, bscale=14)
    K.prim("cube", "tw", st, E, loc=(0, 0, 2.2), scale=(.72, .72, 2.2), size=2, bevel=.02)
    for x in np.linspace(-.6, .6, 5):
        for (a, b, r) in ((x, -.73, 0), (.73, x, 1), (-.73, x, 1)):
            K.prim("cube", "tw", pale(), E, loc=(a, b, 2.3), scale=(.03, .03, 2.0), size=2, bevel=.008)
    K.prim("cube", "tw", st, E, loc=(0, 0, 5.2), scale=(.86, .86, .86), size=2, bevel=.03)
    for z_ in (4.35, 6.08):
        K.prim("cube", "tw", pale(), E, loc=(0, 0, z_), scale=(.93, .93, .06), size=2, bevel=.02)
    K.prim("cylinder", "fc", K.pbr("cfc", (.85, .72, .42), .4, emit=(1, .72, .30), es=.55), E, loc=(0, -.87, 5.2), rot=(PI / 2, 0, 0), radius=.64, depth=.04, vertices=80)
    K.prim("torus", "fc", A.BRASS(), E, loc=(0, -.89, 5.2), rot=(PI / 2, 0, 0), major_radius=.65, minor_radius=.035, major_segments=80)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "fc", A.BLACK(), E, loc=(.53 * math.sin(a), -.90, 5.2 + .53 * math.cos(a)), rot=(0, a, 0), scale=(.018, .008, .07 if i % 3 == 0 else .045), size=2)
    HD = []
    for L_, w in ((.32, .026), (.48, .017)):
        e = K.empty("hd", (0, -.915, 5.2), E)
        K.prim("cube", "hd", A.BLACK(), e, loc=(0, 0, L_ / 2 - .04), scale=(w, .008, L_ / 2 + .04), size=2, bevel=.004)
        HD.append(e)
    V.lathe("tw", [(.98, 6.12), (.70, 6.5), (.62, 6.52), (.62, 6.9), (.72, 6.95), (.10, 8.1), (.03, 8.5), (0, 8.5)], R.mat("twf", (.07, .13, .07), .6, bump=.3, bscale=16), E, n=4).rotation_euler.z = PI / 4
    return E, HD


def street(seed=2):
    """A cobbled street of the bright night."""
    A.air("glow")
    K.prim("cube", "rd", R.mat("cob", (.17, .14, .085), .6, bump=1., bscale=5, coat=.25), None, loc=(0, 20, -.05), scale=(40, 40, .05), size=2)
    terrace(-9.8, 7.0, 6, seed)
    terrace(1.2, 7.6, 6, seed + 1)
    for x, y in ((-3.6, 5.2), (3.9, 5.6), (-1.6, 9.0), (.6, 13)):
        lamp((x, y, 0))
    return tower((.05, 25, 0), 1.5)


def park():
    """The park at midnight: grass, round trees, the town behind."""
    A.air("glow")
    h = A.ground((120, 120), 40, .06, 4)
    q = random.Random(5)
    lf = [R.mat("rtl%d" % i, c, .9, bump=1., bscale=8) for i, c in enumerate(((.085, .145, .030), (.13, .15, .025)))]
    for i in range(16):
        x, y = q.uniform(-15, 15), q.uniform(9, 22)
        if abs(x) < 2:
            continue
        s = q.uniform(.9, 1.5)
        K.tube("rt", [(x, y, 0), (x + .1, y, 1.3 * s)], .14 * s, A.BARK(), None, [1.4, .8])
        for j in range(5):
            M.chunk(None, 1, i * 7 + j, lf[(i + j) % 2], .3, 3).location = (x + q.uniform(-.7, .7) * s, y + q.uniform(-.5, .5), 1.9 * s + q.uniform(-.3, .8) * s)
    terrace(-9, 30, 11, 5)
    tower((3.4, 33, 0), 1.4)
    return h


def s_globe(S, T):
    """And the strangest thing happened very far away. A tin globe as large as a room turns: at one end a tiny wood lies down, a golden wave runs round the curve of the earth, past mountains and seas, to a small clock tower."""
    A.air("night", 1.6)
    G = K.empty("gb", (0, 6, 0))
    R0 = 3.0
    cn = lambda c: K.fbm(c.x * 1.5 + 3.1, c.y * 1.5, c.z * 1.5 + 1.7, 4) + .35 * max(0, c.z) - .06
    o = K.prim("ico_sphere", "gb", R.mat("gsea", (.030, .17, .13), .3, coat=.8, bump=.15, bscale=6), G, radius=R0, subdivisions=5)
    l_ = K.prim("ico_sphere", "gb", R.mat("glnd", (.22, .22, .045), .7, bump=.5, bscale=7), G, radius=R0, subdivisions=7)
    for v in l_.data.vertices:
        c = v.co.normalized()
        v.co = c * (R0 + max(-.10, min(.16, .9 * cn(c))))
    for a in range(0, 180, 30):
        K.prim("torus", "gb", A.BRASS(), G, rot=(PI / 2, 0, math.radians(a)), major_radius=R0 + .02, minor_radius=.006, major_segments=120)
    pt = lambda lon: Vector((math.cos(math.radians(lon)) * math.cos(.75), math.sin(math.radians(lon)) * math.cos(.75), math.sin(.75)))
    pw, pl = pt(-50), pt(-158)
    fr = lambda p: p.to_track_quat("Z", "Y")
    ps = []
    q = random.Random(2)
    TR = []
    a_, b_ = pw.orthogonal().normalized(), pw.cross(pw.orthogonal()).normalized()
    for i in range(90):
        r, an = .50 * math.sqrt(q.random()), q.uniform(0, 6.3)
        d = (a_ * math.cos(an) + b_ * math.sin(an))
        p = (pw + d * r).normalized()
        e = K.empty("te", p * (R0 + .10), G)
        e.rotation_mode = "QUATERNION"
        K.prim("cone", "tt", A.LEAF(), e, loc=(0, 0, .13), radius1=.045, radius2=.0, depth=.26, vertices=8)
        TR.append((e, fr(p), d, r))
    TW, HD = tower((0, 0, 0), .13)
    TW.parent, TW.location, TW.rotation_mode = G, pl * (R0 + .06), "QUATERNION"
    TW.rotation_quaternion = fr(pl)
    WV = W.Dots(700, (1, .60, .12), 1.6, "wv", G)
    an = np.linspace(0, 2 * PI, 700)
    ax, bx = np.array(a_), np.array(b_)
    K.light("AREA", (-3, -3, 7), 900, (1, .74, .36), 3, (0, 5, 1.5)).visible_glossy = False

    def anim(t, lt, u):
        f = seg(u, .10, .28)
        for e, q0, d, r in TR:
            k = min(1, max(0, f * 1.6 - r * 1.1))
            e.rotation_quaternion = Quaternion(pw.cross(d), PI / 2 * k * k) @ q0
        g = 2.6 * seg(u, .14, 1.02)
        P = (math.cos(g) * np.array(pw)[None] + math.sin(g) * (np.cos(an)[:, None] * ax + np.sin(an)[:, None] * bx)) * (R0 + .16 + .05 * np.sin(an * 40 + lt * 9)[:, None])
        WV.set(P, .024 * np.ones(700) * (g > 0) + 1e-5)
        G.rotation_euler = (0, 0, math.radians(lerp(-40, 66, ease(seg(u, .12, .95)))))
        TW.scale = (.13 * (1 + .35 * ease(seg(u, .7, .9))),) * 3
        cam((lerp(.9, -.4, u), lerp(-.6, .5, ease(u)), lerp(4.2, 4.4, u)), (lerp(.1, 0, u), 6, lerp(1.8, 2.2, u)), 24, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_umbrella(S, T):
    """What fell in London? Burghi steps out of a red front door with an umbrella, ducks, holds the hand out: nothing. Only one leaf of the form."""
    street(2)
    b = A.burghi()
    UM = K.empty("um", (0, 0, 0))
    V.lathe("um", [(.62, 0), (.56, .10), (.38, .22), (.16, .29), (.0, .31)], R.mat("umb", (.045, .19, .08), .5, bump=.3, bscale=40), UM, n=80, wave=.03, k=8)
    K.tube("um", [(0, 0, .36), (0, 0, -.50), (0, -.02, -.60), (0, -.09, -.62), (0, -.12, -.55)], .012, A.WOOD(), UM)
    A.key(1.2, (0, 1.6, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, 0, .5))
        s = math.sin(lt * 8)
        up = ease(seg(u, .55, .75))
        bu(T, t, lt, b, lerp(-1.0, .0, k), lerp(3.6, 1.7, k), -.2 + .3 * up, z=.03 * abs(s) - .05 * (1 - up), look=(.5 * math.sin(lt * 2.4), .8), wide=.8, brow=-.5, nod=-.12, tilt=.10 * math.sin(lt * 3), arms=(1.1 + .7 * up, 2.4), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        UM.location, UM.rotation_euler = h + Vector((-.10 + .45 * up, .06, .42)), (.08 * s, -.25 + .8 * up, 0)
        cam((lerp(-.9, .75, ease(u)), lerp(-1.1, -.7, u), lerp(.75, 1.0, u)), (lerp(-.4, .05, k), 2.2, lerp(1.15, 1.22, u)), 21, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_clock(S, T):
    """Nothing fell. But the night did not darken! We go up along the clock tower: both hands jump to twelve; round it the sky burns copper; bats turn back, confused."""
    A.air("glow")
    K.prim("cube", "rd", R.mat("cob", (.17, .14, .085), .6, bump=1., bscale=5, coat=.25), None, loc=(0, 20, -.05), scale=(60, 60, .05), size=2)
    for i in range(4):
        terrace(-16 + 11 * i, 13 + 4 * (i % 2), 6, 3 + i)
    E, HD = tower((0, 6, 0), 1.)
    BT = []
    for i in range(7):
        e = K.empty("bat", (0, 0, 0))
        e.scale = (.8,) * 3
        K.prim("uv_sphere", "bat", A.BLACK(), e, scale=(.035, .07, .035), segments=16, ring_count=10)
        W_ = []
        for s in (-1, 1):
            g = K.empty("bw", (0, 0, 0), e)
            K.mesh("bw", [(0, -.05, 0), (s * .16, -.09, .01), (s * .32, 0, 0), (s * .24, .05, 0), (s * .15, .03, 0), (s * .08, .07, 0), (0, .05, 0)], [tuple(range(7))], A.BLACK(), g)
            W_.append((g, s))
        BT.append((e, W_, i))

    def anim(t, lt, u):
        k = ease(seg(u, .25, .34)) * .5 + ease(seg(u, .40, .48)) * .5
        HD[0].rotation_euler.y = -math.radians(2) * (1 - k)
        HD[1].rotation_euler.y = -math.radians(12) * (1 - k)
        for e, W_, i in BT:
            a = lt * (1.1 + .13 * i) + i * .9
            e.location = (1.9 * math.cos(a) + .2 * i - .6, 5.0 + 1.6 * math.sin(a), 5.0 + .3 * i + .3 * math.sin(a * 2.3))
            e.rotation_euler = (0, .3 * math.sin(a), a + PI)
            for g, s in W_:
                g.rotation_euler.y = s * .8 * math.sin(lt * 19 + i)
        cam((lerp(-2.4, 1.2, ease(u)), lerp(.6, 1.0, u), lerp(2.6, 5.0, ease(u))), (lerp(-.3, .05, u), 6, lerp(4.6, 5.5, ease(u))), 22, roll=lerp(-.13, .07, u))
        return {}
    return anim


def owl(loc, par=None, s=1.):
    """A brown owl with a night cap. act(t, lids, turn)."""
    E = K.empty("ow", loc, par)
    E.scale = (s,) * 3
    f1, f2 = R.mat("owa", (.24, .12, .040), 1., bump=1., bscale=22, col2=(.13, .06, .02), cscale=6), R.mat("owb", (.58, .42, .20), 1., bump=.8, bscale=26)
    K.prim("uv_sphere", "ow", f1, E, loc=(0, 0, .24), scale=(.20, .17, .26), segments=50, ring_count=30)
    K.prim("uv_sphere", "ow", f2, E, loc=(0, -.055, .22), scale=(.15, .13, .20), segments=40, ring_count=24)
    for s_ in (-1, 1):
        K.prim("uv_sphere", "ow", f1, E, loc=(s_ * .19, .02, .23), rot=(0, s_ * .15, 0), scale=(.05, .12, .20), segments=30, ring_count=18)
        for k in (-1, 0, 1):
            K.tube("ow", [(s_ * .08 + k * .025, -.09, .02), (s_ * .08 + k * .030, -.13, -.01), (s_ * .08 + k * .030, -.12, -.05)], .012, A.BRASS(), E)
    H = K.empty("owh", (0, -.01, .52), E)
    K.prim("uv_sphere", "ow", f1, H, scale=(.19, .165, .165), segments=50, ring_count=30)
    L_ = []
    for s_ in (-1, 1):
        K.prim("cylinder", "ow", f2, H, loc=(s_ * .082, -.135, .015), rot=(PI / 2 - .1, 0, s_ * .25), radius=.090, depth=.05, vertices=40, bevel=.02)
        K.prim("uv_sphere", "ow", R.mat("owe", (.80, .42, .02), .05, coat=1.), H, loc=(s_ * .082, -.150, .018), scale=(.062, .040, .062), segments=34, ring_count=20)
        K.prim("uv_sphere", "ow", A.BLACK(), H, loc=(s_ * .080, -.182, .018), scale=(.032, .014, .032), segments=24, ring_count=14)
        l = K.prim("uv_sphere", "ow", f1, H, loc=(s_ * .082, -.150, .09), scale=(.070, .052, .066), segments=34, ring_count=20)
        L_.append(l)
        K.prim("cone", "ow", f1, H, loc=(s_ * .13, -.02, .16), rot=(0, s_ * .45, 0), radius1=.045, radius2=.004, depth=.13, vertices=16)
    K.prim("cone", "ow", A.BRASS(), H, loc=(0, -.185, -.035), rot=(PI / 2 + .9, 0, 0), radius1=.026, radius2=.002, depth=.08, vertices=16)
    K.tube("ow", [(0, .0, .13), (.02, .02, .25), (.10, .03, .30), (.20, .02, .22)], .10, R.mat("ncp", (.50, .17, .02), .95, bump=.6, bscale=50), H, [1.25, .75, .42, .15])
    K.prim("uv_sphere", "ow", A.CREAM(), H, loc=(.21, .02, .20), radius=.036, segments=20, ring_count=12)

    def act(t, lid=(.5, .5), turn=0., tilt=0.):
        for l, k in zip(L_, lid):
            l.location.z = .115 - .080 * k
        H.rotation_euler = (0, tilt, turn)
    return E, act


def s_owl(S, T):
    """And how do the owls sleep? Three owls in night caps on a branch, one after the other opens an eye, very annoyed; Burghi climbs up beside them and pulls a cap over his own eyes."""
    park()
    K.tube("ob", [(-2.4, 1.72, 1.02), (-.8, 1.66, 1.08), (.6, 1.68, 1.05), (2.4, 1.75, 1.18)], .075, A.BARK(), None, [1.2, 1, .9, .7])
    OW = [owl((-.95 + .56 * i, 1.65, 1.17), None, (.95, 1.1, .85)[i]) for i in range(3)]
    b = A.burghi()
    A.key(1.2, (0, 1.6, 1.4))

    def anim(t, lt, u):
        for i, (E, act) in enumerate(OW):
            o = ease(seg(u, .18 + .16 * i, .26 + .16 * i))
            act(lt, (1 - .75 * o, 1 - .25 * o), lerp(0, .7, ease(seg(u, .60 + .04 * i, .70 + .04 * i))), .16 * math.sin(lt * 1.5 + i))
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, .95, 1.70, .25, z=.96 + .02 * s, look=(-.8, -.1), wide=.8, brow=-.2, tilt=.12 * s, arms=(1.3, 1.6 + .2 * s), blink=lt - 1.7)
        cam((lerp(-1.2, .35, ease(u)), lerp(-.75, -.95, u), lerp(1.35, 1.75, u)), (lerp(-.25, .12, u), 1.65, 1.62), 25, roll=lerp(-.08, .07, u))
        return {}
    return anim


def bench(loc=(0, 0, 0), w=1.25):
    E = K.empty("bn", loc)
    g = R.mat("bgr", (.05, .16, .07), .5, coat=.3, bump=.3, bscale=20)
    for i in range(4):
        K.prim("cube", "bn", g, E, loc=(0, -.18 + .11 * i, .45), scale=(w, .046, .018), size=2, bevel=.008)
        K.prim("cube", "bn", g, E, loc=(0, .24 + .02 * i, .58 + .12 * i), scale=(w, .014, .048), size=2, bevel=.008)
    for s in (-1, 1):
        K.tube("bn", [(s * w * .85, -.2, 0), (s * w * .85, -.2, .44), (s * w * .85, .22, .44), (s * w * .85, .31, 1.0)], .024, A.BLACK(), E)
        K.tube("bn", [(s * w * .85, .22, .44), (s * w * .85, .28, 0)], .024, A.BLACK(), E)
    return E


def paper(w=.62, h=.44):
    """An open news paper: columns and a picture, faces its reader's back; flutter via act(t)."""
    E = K.empty("np", (0, 0, 0))
    n = 24
    S = M.sheet("np", n, 6, lambda a, b_: (0, 0, 0), R.mat("npp", (.70, .60, .38), .9), E)
    for s in (-1, 1):
        for c in range(3):
            for r in range(9):
                if s > 0 and c < 2 and r < 4:
                    continue
                K.prim("cube", "nl", A.INK(), E, loc=(s * (.055 + .092 * c + .04), -.022, .15 - .042 * r), scale=(.036, .001, .008), size=2)
        K.prim("cube", "nl", A.INK(), E, loc=(s * .155, -.022, .19), scale=(.12, .001, .014), size=2)
    K.prim("cube", "nl", R.mat("npi", (.30, .20, .09), .9), E, loc=(.14, -.022, .085), scale=(.080, .001, .065), size=2)

    def act(t):
        v = []
        for j in range(6):
            for i in range(n):
                x = w * (i / (n - 1) - .5)
                v.append((x, -.016 + .010 * math.sin(x * 9 + t * 3) * (j / 5), h * (j / 5 - .5)))
        A.put(S, v)
    act(0)
    return E, act


def s_paper(S, T):
    """People read the news papers at midnight. A bench in the park; three bowler hats in a row behind three papers; over us the copper sky; the pages turn all at once."""
    park()
    bench((0, 1.9, 0))
    PP, NP = [], []
    for i in range(3):
        P = A.Man((-.78 + .78 * i, 1.86, -.24), 0, coat=((.05, .10, .06), (.30, .16, .04), (.12, .06, .025))[i], hat="bowler", beard=(None, (.40, .30, .16), (.10, .045, .018))[i], glasses=i == 0)
        P.sit(.46)
        PP.append(P)
        NP.append(paper())
    A.key(1.2, (0, 1.7, 1.2))

    def anim(t, lt, u):
        fl = seg(u, .42, .60)
        for i, (P, (E, act)) in enumerate(zip(PP, NP)):
            x = -.78 + .78 * i
            dn = ease(seg(u, .66 + .07 * i, .76 + .07 * i))
            E.location = (x, 1.30, .98 - .20 * dn)
            E.rotation_euler = (.12, 0, .5 * math.sin(PI * fl) * (.4 + .3 * i))
            act(lt + i)
            for s in (-1, 1):
                P.arm(s, (s * .30, -.52, 1.24 - .20 * dn))
            P.look(.4 * math.sin(lt * 4 + i), -.4 + .4 * dn, 1.1)
            P.H.rotation_euler = (.05, 0, .06 * math.sin(lt * 2 + i))
        cam((lerp(1.6, .1, ease(u)), lerp(-1.3, -1.0, u), lerp(.75, 1.1, u)), (lerp(.2, 0, u), 1.7, 1.12), 23, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_lamp(S, T):
    """Without a lamp! The lamp lighter stands on his ladder with the burning pole, looks at the sky, looks at the lamp, blows out his own flame and goes home."""
    TW = street(6)
    lamp((.25, 1.8, 0), None, 1.)
    P = A.Man((-.52, 1.75, .42), -.75, coat=(.36, .17, .035), hat="cap", beard=(.45, .36, .20))
    for s in (-1, 1):
        K.tube("ld", [(-.52 + s * .17, 1.25, 0), (-.42 + s * .14, 1.95, 1.65)], .022, A.WOOD(), None)
    for i in range(6):
        f = (i + .5) / 6
        K.tube("ld", [(-.70 + .13 * f, 1.25 + .7 * f, 1.65 * f), (-.34 + .05 * f, 1.25 + .7 * f, 1.65 * f)], .016, A.WOOD(), None)
    PL = K.tube("pl", [(0, 0, 0), (0, 0, .45), (0, 0, .9)], .014, A.WOOD(), None)
    FL = W.Dots(60, (1, .50, .08), 2.0, "fl")
    q = np.random.default_rng(3).random((60, 4))
    A.key(1.1, (0, 1.7, 1.8))

    def anim(t, lt, u):
        k = ease(seg(u, .45, .62))
        out = u > .72
        P.E.location.z = .42 + .01 * math.sin(lt * 3)
        a = P.E.matrix_basis @ Vector((-.24, -.36, 1.10))
        tip = Vector((lerp(.02, -.50, k), lerp(1.55, .95, k), lerp(2.30, 2.02, k)))
        P.arm(-1, (-.20, -.34, 1.12))
        P.arm(1, (.12, -.36, 1.30))
        h1, h2 = [P.E.matrix_basis @ Vector(p) for p in ((-.20, -.36, 1.12), (.12, -.38, 1.30))]
        A.pts(PL, [h1, h2, tip])
        f = (lt * 1.6 + q[:, 0]) % 1
        FL.set(np.column_stack([tip.x + .04 * (q[:, 1] - .5) * (1 - f), tip.y + .04 * (q[:, 2] - .5) * (1 - f), tip.z + .13 * f]), .020 * (1 - f) * (not out) + 1e-5)
        P.look(.3, 1 - .8 * k, 1.2, .9 * (.62 < u < .76))
        P.H.rotation_euler = (-.42 * (1 - k), 0, .2 * math.sin(lt * 1.5))
        cam((lerp(-1.7, -.2, ease(u)), lerp(-.9, -.7, u), lerp(1.0, 1.9, u)), (-.15, 1.75, lerp(1.95, 1.92, u)), 23, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_shrug(S, T):
    """And did they know the reason? Burghi goes along a queue of learned gentlemen with his form; one after the other shrugs, down the line like a wave."""
    street(8)
    b = A.burghi()
    PP = [A.Man((-1.35 + .68 * i, 2.7 + .10 * (i % 2), 0), .10 * (2 - i), coat=((.05, .10, .06), (.34, .18, .04), (.10, .05, .02), (.30, .26, .13), (.22, .055, .02))[i], hat="bowler", beard=(None, (.45, .38, .24), (.12, .05, .02), None, (.36, .15, .04))[i], glasses=i in (0, 3), s=.98 + .05 * (i % 3)) for i in range(5)]
    F = A.Form(.26, 30, 5)
    A.key(1.2, (0, 2.3, 1.2))

    def anim(t, lt, u):
        for i, P in enumerate(PP):
            k = math.sin(PI * seg(u, .12 + .13 * i, .34 + .13 * i))
            for s in (-1, 1):
                P.arm(s, (s * (.30 + .14 * k), -.10 - .20 * k, .80 + .42 * k))
            P.E.location.z = .05 * k
            P.look(lerp(.6, -.6, u), .2, 1.1, .3 * k)
            P.H.rotation_euler = (0, .16 * k * (-1) ** i, 0)
        x = lerp(-1.3, 1.0, ease(u))
        s = math.sin(lt * 7)
        bu(T, t, lt, b, x, 1.55, 2.6 + .3 * math.sin(lt * 2), z=.03 * abs(s), look=(0, .2), wide=.7, brow=.3, tilt=.07 * s, arms=(1.4, 1.5), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        F.set(lambda q: (h + Vector((0, -.02 - .05 * math.sin(q * 5), .10 - .85 * q)), Vector((1, .1, 0))), Vector((0, -.004, 0)))
        cam((x * .55 + lerp(-.9, .5, u), lerp(-1.2, -1.0, u), lerp(1.75, 1.45, u)), (x * .5, 2.3, 1.20), 23, roll=lerp(.06, -.07, u))
        return {}
    return anim


def bowl(x, y, z0):
    V.lathe("sbf", [(0, 0), (.36, 0), (.36, .05), (.30, .10), (0, .10)], A.WOOD(), None, n=60).location = (x, y, z0)
    K.prim("uv_sphere", "sbg", K.pbr("sbgl", (.95, 1, .85), .02, coat=.6, alpha=.07), None, loc=(x, y, z0 + .38), radius=.37, segments=60, ring_count=36)


def s_thread(S, T):
    """Nobody linked their bright night with a wood that fell at the end of the world. Two glass balls at the ends of a very long table: London with its copper light, and a wood of tiny lying trees; Ziad pulls a red thread between them."""
    A.air("dusk", .8)
    K.prim("cube", "tb", A.WOOD(), None, loc=(0, 1.7, .70), scale=(1.9, .5, .035), size=2, bevel=.015)
    for x in (-1.7, 1.7):
        for y in (1.3, 2.1):
            V.lathe("tl", [(.05, 0), (.03, .1), (.05, .35), (.035, .5), (.055, .68)], A.WOOD(), None, n=20).location = (x, y, 0)
    A.ground((90, 90), 30, .08, 5)
    A.Wood(120, 5, (-20, 20, 6, 30), h=(3, 5))
    bowl(-1.05, 1.62, .735), bowl(1.05, 1.62, .735)
    TW, HD = tower((-1.0, 1.66, .84), .062)
    for x, y, n in ((-1.27, 1.74, 2), (-.95, 1.60, 2)):
        e = terrace(x, y, n, 4)
        e.scale, e.location.z = (.075,) * 3, .84
    K.light("POINT", (-1.05, 1.55, 1.30), 9, (1, .55, .14), .05)
    WD = A.Wood([(1.05 + .30 * r * math.cos(a * 2.4), 1.62 + .30 * r * math.sin(a * 2.4)) for a in range(46) for r in (math.sqrt(a / 46),)], 4, h=(.17, .26), z=lambda x, y: .84)
    WD.fall(A.ring((1.05, 1.62), 5), 0)
    z = A.ziad((0, 2.35, 0), 0)
    TH = K.tube("th", [(0, 0, 0)] * 7, .009, A.REDB(), None)
    PN = [K.prim("uv_sphere", "pn", A.REDB(), None, radius=.03, segments=20, ring_count=12) for _ in (0, 1)]
    A.key(1.1, (0, 1.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .62))
        a, b_ = Vector((-.80, 1.40, 1.33)), Vector((lerp(-.60, .82, k), 1.40, lerp(1.30, 1.33, k)))
        A.pts(TH, [a.lerp(b_, i / 6) - Vector((0, .0, .16 * (1 - k * .8) * math.sin(PI * i / 6))) for i in range(7)])
        PN[0].location, PN[1].location = a, b_
        kx = lerp(-.35, .35, k)
        z.location.x = kx
        zi(T, t, z, A.grip(z, b_ + Vector((.0, .10, -.02)), -1.4, .9), A.grip(z, (min(kx + .35, 5), 1.72, .80), -.9, .3), 1., brows=.3, yaw=lerp(.4, -.45, k), pitch=.22, lean=.12, blink=lt - 2.2)
        cam((lerp(-1.7, 1.15, ease(u)), lerp(-.35, -.55, u), lerp(1.25, 1.75, u)), (lerp(-.6, .30, ease(u)), 1.75, 1.18), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_file(S, T):
    """A sky that shines, a chair that flies, a wood that sleeps. I hate this file! Burghi stuffs three things into a leather folder: a glowing piece of sky, a small chair, a small tree in bed; the folder burps them out again."""
    park()
    b = A.burghi()
    BG = K.empty("bg", (.0, 1.02, .0))
    K.prim("cube", "bg", A.LEATH(), BG, loc=(0, 0, .30), scale=(.34, .13, .27), size=2, bevel=.05)
    LD = K.empty("ld", (0, .12, .56), BG)
    K.prim("cube", "bg", A.LEATH(), LD, loc=(0, -.13, .02), scale=(.35, .15, .02), size=2, bevel=.012)
    for x in (-.18, .18):
        K.prim("cube", "bg", A.BRASS(), BG, loc=(x, -.135, .42), scale=(.03, .012, .05), size=2, bevel=.006)
    SK = K.empty("sk", (0, 0, 0))
    K.prim("cube", "sk", K.pbr("skp", (.9, .45, .09), .3, emit=(1, .46, .08), es=1.), SK, scale=(.15, .015, .11), size=2, bevel=.008)
    A.frame([(-.15, -.01, -.11), (.15, -.01, -.11), (.15, -.01, .11), (-.15, -.01, .11), (-.15, -.01, -.11)], .014, A.BRASS(), SK)
    CH = K.empty("ch", (0, 0, 0))
    K.prim("cube", "ch", A.WOOD(), CH, scale=(.09, .09, .010), size=2, bevel=.005)
    for a in (-1, 1):
        for c in (-1, 1):
            K.tube("ch", [(a * .08, c * .08, 0), (a * .085, c * .085, -.18)], .011, A.WOOD(), CH)
        K.tube("ch", [(a * .08, .08, 0), (a * .08, .10, .23)], .011, A.WOOD(), CH)
    for z_ in (.10, .20):
        K.tube("ch", [(-.08, .09, z_), (.08, .09, z_)], .012, A.WOOD(), CH)
    BE = K.empty("be", (0, 0, 0))
    K.prim("cube", "be", A.WOOD(), BE, loc=(0, 0, -.03), scale=(.20, .10, .02), size=2, bevel=.008)
    K.prim("cube", "be", A.CREAM(), BE, loc=(0, 0, .01), scale=(.19, .095, .03), size=2, bevel=.02)
    K.prim("cube", "be", A.RUST(), BE, loc=(.05, 0, .045), scale=(.13, .10, .025), size=2, bevel=.02)
    for i in range(3):
        K.prim("cone", "be", A.LEAF(), BE, loc=(-.16 + .04 * i, 0, .07), rot=(0, -PI / 2, 0), radius1=.055 + .012 * i, radius2=.0, depth=.12, vertices=9)
    A.key(1.2, (0, 1.2, 1.1))
    IT = (SK, CH, BE)

    def anim(t, lt, u):
        for i, o in enumerate(IT):
            f = seg(u, .02 + .20 * i, .20 + .20 * i)
            r = seg(u, .74 + .02 * i, .98 + .02 * i)
            x0 = (-.75, .75, -.65)[i]
            if r > 0:
                o.location = (lerp(0, (-.62, .10, .70)[i], r), 1.0 - .25 * r, .6 + 1.7 * r - .7 * r * r)
                o.rotation_euler = (r * 3, r * 4 * (-1) ** i, r)
            else:
                o.location = (lerp(x0, 0, ease(f)), 1.0, lerp(1.15, .30, f) + .7 * math.sin(PI * f))
                o.rotation_euler = (0, .4 * math.sin(lt * 3 + i), 0)
                if f >= 1:
                    o.location = (0, 1.0, .3)
        shut = seg(u, .60, .68) * (u < .74)
        LD.rotation_euler.x = -1.9 * (1 - shut)
        p = .05 * math.sin(lt * 40) * (.66 < u < .75)
        BG.scale = (1 + .12 * (.66 < u < .75) + p, 1 + .2 * (.66 < u < .75), 1 - p)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, 0, 1.55, 0, z=.10, look=(.0, -.8 + 1.5 * (u > .76)), wide=.7 + .4 * (u > .74), brow=.9 - 1.5 * (u > .74), tilt=.07 * s, nod=.12 * (u < .7), arms=(1.5 + .3 * s, 1.5 - .3 * s), blink=9)
        cam((lerp(-.95, .7, ease(u)), lerp(-1.35, -1.6, u), lerp(1.3, 1.05, u)), (0, 1.3, lerp(1.0, 1.10, u)), 23, roll=lerp(.09, -.08, u))
        return {}
    return anim


def machine(loc=(0, 0, 0)):
    """A seismograph of brass: a drum with paper, a heavy ball on a spring, a needle. Returns (drum, ball, pen tube)."""
    E = K.empty("se", loc)
    K.prim("cube", "se", A.WOOD(), E, loc=(0, 0, .05), scale=(.80, .34, .05), size=2, bevel=.02)
    D_ = K.empty("sd", (-.30, 0, .36), E)
    K.prim("cylinder", "se", A.PAPER(), D_, rot=(0, PI / 2, 0), radius=.20, depth=.60, vertices=90)
    for x in (-.32, .32):
        K.prim("cylinder", "se", A.BRASS(), D_, loc=(x, 0, 0), rot=(0, PI / 2, 0), radius=.215, depth=.03, vertices=70, bevel=.006)
        K.prim("cube", "se", A.BRASS(), E, loc=(-.30 + x * 1.2, 0, .22), scale=(.018, .05, .17), size=2, bevel=.006)
    K.tube("se", [(.58, .16, .1), (.58, .16, 1.12), (.50, .10, 1.20), (.42, 0, 1.20)], .030, A.BRASS(), E)
    return E, D_


def s_needle(S, T):
    """And the instruments wrote down the shaking of the earth, even in England. Macro: a needle draws a quiet line on a turning drum; then it goes mad: high peaks of ink."""
    A.air("dusk", .7)
    A.ground((60, 60), 20, .05, 5)
    K.prim("cube", "tb", R.mat("tbg", (.05, .15, .06), .6, bump=.3, bscale=30), None, loc=(0, 1.0, .30), scale=(1.6, .8, .30), size=2, bevel=.03)
    E, D_ = machine((0, 1.0, .60))
    BL = K.prim("uv_sphere", "sb", A.BRASS(), E, radius=.13, segments=60, ring_count=36)
    SP = K.tube("sp", [(0, 0, 0)] * 41, .008, A.STEEL(), E)
    ND = K.tube("nd", [(0, 0, 0)] * 3, .006, A.STEEL(), E, [1.5, 1, .5])
    n = 420
    LN = M.sheet("ln", n, 2, lambda a, b_: (0, 0, 0), A.INK(), E)
    A.key(1.2, (0, .9, 1.1))
    env = lambda s: math.exp(-((s - 4.6) / .8) ** 2) * 1.0 + .35 * math.exp(-((s - 6.3) / 1.0) ** 2) if s > 0 else 0

    def y_(s):
        return .012 * math.sin(s * 9) * .5 + env(s) * .17 * (math.sin(s * 31) + .5 * math.sin(s * 47 + 1))

    def anim(t, lt, u):
        now = u * 7.2
        v = []
        for k in (-1, 1):
            for i in range(n):
                s = now - 4.2 * (1 - i / (n - 1))
                a = .35 + (now - s) * .85
                x = -.30 + y_(s)
                r = .2025
                v.append((x + k * .004, r * math.cos(a + PI / 2 + .9), .36 + r * math.sin(a + PI / 2 + .9)))
        A.put(LN, v)
        D_.rotation_euler.x = -now * .85
        x = -.30 + y_(now)
        a = .35 + PI / 2 + .9
        tip = Vector((x, .205 * math.cos(a), .36 + .205 * math.sin(a)))
        bl = Vector((.42 + .10 * y_(now) * 2, 0, .62 + .3 * y_(now * .7)))
        BL.location = bl
        A.pts(ND, [bl + Vector((-.12, 0, 0)), (bl + tip) / 2 + Vector((0, 0, .05)), tip])
        A.pts(SP, [Vector((.42 + .055 * math.cos(i * 1.2) * (0 < i < 40), .055 * math.sin(i * 1.2) * (0 < i < 40), lerp(1.20, bl.z + .12, i / 40))) for i in range(41)])
        sh = .012 * env(now) * math.sin(lt * 70)
        cam((lerp(-.75, .15, ease(u)) + sh, lerp(-.10, -.45, u), lerp(1.25, 1.55, u) + sh), (lerp(-.32, -.10, u), 1.0, lerp(1.0, 1.12, u)), 26, roll=lerp(-.12, .06, u))
        return {}
    return anim


def s_who(S, T):
    """Something shook the whole earth! So who went to look? Burghi turns to the crowd of learned gentlemen: in one and the same step they all go backwards; one hat stays behind."""
    street(9)
    b = A.burghi()
    PP = [A.Man((-1.7 + .68 * (i % 6), 2.3 + .75 * (i // 6), 0), 0, coat=((.05, .10, .06), (.34, .18, .04), (.10, .05, .02), (.30, .26, .13), (.22, .055, .02))[i % 5], hat="bowler", beard=(None, (.45, .38, .24), (.12, .05, .02), None)[i % 4], glasses=i % 3 == 0, s=.95 + .04 * (i % 4)) for i in range(11)]
    HT = V.lathe("ht", [(.245, .0), (.25, .008), (.225, .0), (.160, -.01), (.160, .055), (.13, .12), (.06, .145), (0, .147)], R.mat("a_bk", (.030, .024, .016), .8), None, n=60)
    A.key(1.2, (0, 1.7, 1.2))

    def anim(t, lt, u):
        for i, P in enumerate(PP):
            k = 0
            for j in range(4):
                k += ease(seg(u, .55 + .10 * j, .61 + .10 * j))
            P.E.location.y = 2.3 + .75 * (i // 6) + .75 * k
            P.walk(PI * k, float(0 < k < 4))
            P.look(0, .1, 1.2, .2)
            for s in (-1, 1):
                P.arm(s, (s * .32, -.12 - .16 * (u > .55), .80 + .28 * (u > .55)))
        f = seg(u, .56, .66)
        HT.location = (-.05, 2.2, lerp(1.6, .02, f * f)) if u > .56 else (0, -50, 0)
        s = math.sin(lt * 5)
        tn = ease(seg(u, .30, .46))
        bu(T, t, lt, b, .05, 1.0, lerp(0, 2.7, tn) - 2.7 * ease(seg(u, .86, .97)), z=.02 * abs(s), look=(.4 * s, .1), wide=.9, brow=.6, tilt=.07 * s, arms=(1.7 + .4 * s, 1.7 - .4 * s), blink=9)
        cam((lerp(.95, -.55, ease(u)), lerp(-1.6, -1.35, u), lerp(1.0, 1.75, u)), (0, 2.0, lerp(1.25, 1.05, u)), 23, roll=lerp(-.08, .05, u))
        return {}
    return anim
