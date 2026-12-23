"""FILM 12, scene 8: Venus, where it rains and the rain never arrives.

Lines: 0 Z we go back to our quarter. To our neighbour Venus | 1 B rain! At last, ordinary rain! | 2 Z this is acid. It eats your umbrella | 3 B then I go down under the clouds, and wait | 4 Z you will wait a long time | (he waits) | 5 B Ziad, where did the rain go? |
6 Z it turned to vapour on the way. For the ground here is hotter than an oven | 7 B a rain that never arrives! How sad! | 8 Z and is an umbrella upside down useful here? | 9 B neither upside down nor standing!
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
FULL = ()
SOURCES = [(2, 2, "BIRA-IASB"), (6, 6, "BIRA-IASB")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_home)), dict(t0=w(1) - .3, f=live(s_rain)), dict(t0=w(2) - .3, f=live(s_acid)), dict(t0=w(3) - .3, f=live(s_down)), dict(t0=w(4) - .3, f=live(s_long)), dict(t0=T.we(4) + .2, f=live(s_wait)), dict(t0=w(5) - .3, f=live(s_where)),
            dict(t0=w(6) - .3, f=live(s_onway)), dict(t0=w(6, 3) - .3, f=live(s_oven)), dict(t0=w(7) - .3, f=live(s_sad)), dict(t0=w(8) - .3, f=live(s_useful)), dict(t0=w(9) - .3, f=live(s_neither))]


def amber(k=1., seed=0, clouds=True, key=(-2.6, -3.6, 2.8)):
    """In the clouds of Venus: honey light, cream banks."""
    K.world((.16, .10, .03), 1)
    G.H_.gradient((0, 60, -30), (330, 160), [(0, (.90, .56, .18)), (.24, (.98, .70, .26)), (.36, (.94, .62, .20)), (.6, (.74, .38, .07)), (1, (.40, .17, .03))], 1.)
    K.light("SUN", (0, 0, 9), 2.8 * k, (1, .86, .52), .06, None).rotation_euler = (-.6, .75, 0)
    K.light("AREA", key, 120 * k, (1, .92, .74), 1.8, (0, 0, 1.2)).visible_glossy = False
    return R.clouds(((.62, .28, .05), (1., .86, .50)), glow=.22, seed=seed, y=(7, 12, 19, 30), z=(-1.8, -1.6, -1.2, -.6), a=(.6, .9, 1.4, 2.2)) if clouds else []


def ceiling(z=7.5, k=1.):
    """Under the clouds: a flat lid of cloud high above, an empty orange-brown air, a plain of cracked plates of basalt that glows dimly on the horizon."""
    K.world((.15, .075, .02), 1)
    G.H_.gradient((0, 62, -24), (330, 120), [(0, (.60, .20, .03)), (.20, (.98, .52, .12)), (.27, (.86, .40, .08)), (.40, (.62, .28, .06)), (1, (.36, .15, .03))], 1.)
    m = TB.painted("lid", .95, .0, 9., .30)
    o = K.terrain("lid", m, (150, 90), 170, lambda x, y: -1.5 * abs(K.fbm(x * .10, y * .10, 4, 5)))
    o.location = (0, 36, z)
    TB.paint(o, lambda c, n: (*TB.mix((.98, .74, .34), (.52, .25, .05), seg(-c.z, 0, 1.1)), .6))
    g = K.pbr("bsl", (.24, .10, .035), .8, bump=1., bscale=1.2, kind="voronoi", col2=(.36, .16, .05), cscale=.4)

    def h(x, y):
        c = K.fbm(x * .5, y * .5, 9, 2)
        return .10 * round(c * 5) / 5 + .7 * ease(seg(math.hypot(x, y + 24), 4, 18)) * K.fbm(x * .08, y * .08, 2, 4)
    K.terrain("bsl", g, (130, 72), 230, h).location = (0, 28, -.06)
    K.light("SUN", (0, 0, 9), 1.6 * k, (1, .74, .38), .25, None).rotation_euler = (-.5, .6, 0)
    K.light("AREA", (-2.6, -3.8, 3.0), 135 * k, (1, .86, .62), 2., (0, 0, 1.1)).visible_glossy = False
    K.light("AREA", (2.8, 2.6, 2.0), 60 * k, (.50, .90, .66), 1.5, (0, 0, 1.2)).visible_glossy = False


ACID = dict(col=(.82, .80, .16), es=.35, r=(.010, .017), stretch=6.)


def s_home(S, T):
    """We go back to our quarter. To our neighbour Venus. The umbrella runs home on its thread of light like a cable car; a round pearl of honey and cream swells before it, streaked like coffee."""
    R.space(1., sun=(.5, .9))

    def honey(c):
        a = math.sin(c.z * 7 + 1.4 * abs(c.x) + 1.8 * K.fbm(c.x * 1.6, c.y * 1.6, c.z * 4, 4))
        return (*TB.mix((.78, .44, .12), (1., .84, .50), seg(a, -1, 1)), .06 + .5 * seg(-c.x * .6 - c.y * .5 + c.z * .3, -.3, .6))
    V_ = R.ball((3.2, 26, 1.8), 7.0, honey, name="ven", seg_=300, glow=.8, air=(.98, .62, .20))
    H = R.Ship((0, 0, 0), .55)
    z = R.ziad((0, 0, 0), .2)
    z.scale = (.55,) * 3
    b = R.burghi()
    b.scale = (.55,) * 3

    def anim(t, lt, u):
        k = ease(u)
        c = Vector((lerp(-2.6, .9, k), lerp(0, 6, k), lerp(1.7, .9, k)))
        V_.rotation_euler.z = lt * .05
        H.E.location, H.E.rotation_euler = c, (0, .10 * math.sin(lt * 1.3), 0)
        H.set(t)
        z.location = c + Vector((-.15, -.25, 0))
        place(b, c.x + .35, c.y - .25, c.z, .5)
        C.act(t, 0, look=(.5, .2), arms=(1.2, 2.2), blink=lt - 1.0)
        hands(z, HANG, ((.52, -.34, 1.30, .2, .2), (-.36, -.10, 1.0, .2, .5)), 1)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.3)
        S3.wear(z)
        cam((lerp(-2.6, -.6, k), lerp(-4.4, -2.0, k), lerp(1.9, 2.4, k)), (lerp(-1.4, 1.8, k), 8, lerp(2.5, 2.1, k)), 21, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_rain(S, T):
    """Rain! At last, ordinary rain! Fine drops fall between the amber banks; he dances round his umbrella on one wheel, the crook over his arm, a claw out in the drops."""
    CL = amber()
    b = R.burghi()
    U = R.Um(3)
    D = R.Drops(420, ((-4, 4), (-1.4, 6), (-1, 5)), seed=2, name="acd", **ACID)
    CU = K.empty("cz", (0, 0, 0))
    m = K.pbr("cuv", (.98, .78, .42), .95, bump=.6, bscale=3, sss=.3)
    q = random.Random(2)
    for i in range(11):
        a, r = i * 2.4, .75 * (i / 11) ** .5
        s = q.uniform(.30, .46)
        K.prim("ico_sphere", "cz", m, CU, loc=(1.3 * r * math.cos(a), .8 * r * math.sin(a), -.36 - .12 * r), scale=(s * 1.3, s, s * .8), subdivisions=4)

    def anim(t, lt, u):
        R.drift(CL, t, .3)
        s = T.amp(t, "B")
        place(b, .22 * math.sin(lt * 4), .10 * math.cos(lt * 4), .06 * abs(math.sin(lt * 8)), .5 * math.sin(lt * 4))
        C.act(t, s, look=(.2, .5), wide=.6, brow=1., tilt=.16 * math.sin(lt * 4), arms=(2.0 + .4 * math.sin(lt * 8), 1.9), blink=lt - .8)
        R.hold(b, U.E, 1, rot=(.1, .3 * math.sin(lt * 4), lt * 4))
        D.set(t, 5.5)
        cam((lerp(1.3, -.7, ease(u)), lerp(-3.8, -3.3, u), lerp(1.0, 1.4, u)), (.05, 0, 1.30), 21, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_acid(S, T):
    """This is acid. It eats your umbrella. A drop lies on the cloth, close; it hisses; a hole with a brown rim opens round it, another, another, and through them we see Burghi's eyes."""
    CL = amber(1., 3)
    b = R.burghi()
    n, m = 337, 225
    a_, b_ = R.PAIRS[3]
    X, Z = np.meshgrid(np.linspace(-1.5, 1.5, n), np.linspace(-1., 1., m))
    v = np.stack([X, -.16 * np.cos(X * 1.1) - .04 * np.sin(X * 9), Z], 2).reshape(-1, 3)
    q = random.Random(6)
    HO = [(q.uniform(-1.0, 1.0), q.uniform(-.55, .55), q.uniform(.12, .30), q.uniform(0, .75)) for _ in range(13)] + [(-.13, .13, .22, .12), (.18, .14, .23, .22)]
    K_ = 7                                                   # seven stages of the cloth, more and more eaten
    ST = []
    for s in range(K_ + 1):
        x, z = (X[1:, 1:] + X[:-1, :-1]) / 2, (Z[1:, 1:] + Z[:-1, :-1]) / 2
        e = np.full(x.shape, 99.)
        for k, (hx, hz, r, t0) in enumerate(HO):
            a = np.arctan2(z - hz, x - hx)
            ed = 1 + .10 * np.sin(3 * a + k) + .06 * np.sin(7 * a + 2 * k) + .035 * np.sin(15 * a + 3 * k)
            e = np.minimum(e, np.hypot(x - hx, z - hz) / max(.001, r * ease(seg(s / K_, t0, t0 + .25))) * ed)
        J, I = np.nonzero(e > 1)
        f = np.stack([J * n + I, J * n + I + 1, (J + 1) * n + I + 1, (J + 1) * n + I], 1).tolist()
        g = np.where(e[J, I] < 1.16, 2, ((x[J, I] + 3) / .5).astype(int) % 2).tolist()
        o = K.mesh("clo", v, f, R.cloth(a_), None, smooth=True, loc=(0, -1.35, 1.32))
        o.data.materials.append(R.cloth(b_))
        o.data.materials.append(K.pbr("brn", (.10, .035, .01), .9, emit=(1, .30, .02), es=.3))
        o.data.polygons.foreach_set("material_index", g)
        ST.append(o)
    DR = W.Dots(len(HO), (.82, .80, .16), .5, "ac")
    SM = W.Dots(160, (.98, .90, .60), .3, "sm")
    r_ = np.random.default_rng(3)
    ph, w_, k_ = r_.uniform(0, 1, 160), r_.integers(0, len(HO), 160), r_.normal(0, 1, 160)
    H_ = np.array(HO)

    def anim(t, lt, u):
        R.drift(CL, t, .3)
        s = min(K_, int(seg(u, .12, .92) * K_ + .5))
        for i, o in enumerate(ST):
            o.hide_render = i != s
        place(b, 0, 0, .10, 0)
        C.act(t, 0, look=(.5 * math.sin(lt * 4), .3 * math.cos(lt * 5)), wide=1., brow=-.7, arms=(1., 1.), blink=lt - 1.6)
        y0 = -1.55
        gr = np.clip((u - H_[:, 3] * .8) * 20 + 1, 0, 1)
        fade = np.clip(1 - (u - H_[:, 3] * .8 - .12) * 9, 0, 1)
        DR.set(np.stack([H_[:, 0], 0 * H_[:, 0] + y0, 1.32 + H_[:, 1]], 1), .045 * gr * fade)
        x = (ph + lt * .8) % 1
        act = (u > H_[w_, 3] * .8 + .02) & (u < H_[w_, 3] * .8 + .45)
        SM.set(np.stack([H_[w_, 0] + .10 * k_ * (x + .2), 0 * x + y0 - .1, 1.32 + H_[w_, 1] + .55 * x], 1), .013 * (1 - x) * act)
        cam((lerp(-.5, .3, ease(u)), lerp(-3.3, -2.9, u), lerp(1.45, 1.35, u)), (0, -1.3, 1.36), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_down(S, T):
    """Then I go down under the clouds, and wait. He sits on an umbrella turned over like a gondola and sinks out of the bright clouds into the brown light below, waving a handkerchief."""
    ceiling(6.0)
    b = R.burghi()
    U = R.Um(1, .74, .86, name="gon")
    TP = R.Um(3, .70, .95, name="top")

    def anim(t, lt, u):
        s = T.amp(t, "B")
        z0 = lerp(3.8, .55, ease(u))
        sw = .12 * math.sin(lt * 2.2)
        place(b, sw * 2, 0, z0 + .10, .15)
        C.act(t, s, look=(.2, -.3), wide=.4, brow=.8, tilt=sw, arms=(2.4 + .3 * math.sin(lt * 9), 2.1), blink=lt - 1.1)
        U.E.location, U.E.rotation_euler = (sw * 2, 0, z0 + .92), (PI, sw, lt * .5)
        for o in U.E.children:
            if o.type == "CURVE":
                o.hide_render = True
        R.hold(b, TP.E, 1, rot=(.0, -.06 + sw, lt * .6))
        cam((lerp(1.6, -.4, ease(u)), lerp(-4.8, -4.0, u), lerp(2.4, 1.3, ease(u))), (0, 0, z0 + 1.15), 20, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_long(S, T):
    """You will wait a long time. Ziad high above, over the rail, with a cup and a newspaper folded under his arm, knows it already."""
    CL = amber(1., 5)
    H = R.Ship((0, 0, 0))
    z = R.ziad((.05, -.55, 0), .05)
    CU = K.empty("cu", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.040, 0), (.055, .05), (.060, .10), (.054, .10), (.048, .02), (0, .015)], K.pbr("cre", R.CREAM, .3, coat=.6), CU, n=40)
    K.tube("cu", [(.055, 0, .08), (.095, 0, .07), (.090, 0, .03), (.050, 0, .025)], .009, K.pbr("cre", R.CREAM, .3, coat=.6), CU)

    def anim(t, lt, u):
        R.drift(CL, t, .3)
        H.set(t)
        k = ease(seg(lt, .1, .6))
        hands(z, HANG, ((.24, -.40, 1.24, .6, 1.), (-.34, -.42, 1.02, .4, .8)), k)
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=-.15, pitch=.24 * (1 - seg(lt, 1.0, 1.4)), blink=lt - .8)
        S3.wear(z)
        bpy.context.view_layer.update()
        CU.location = z.matrix_world @ Vector((.22, -.47, 1.26))
        cam((lerp(-.8, .5, ease(u)), lerp(-2.7, -2.4, u), lerp(1.15, 1.45, u)), (.06, -.2, 1.40), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_wait(S, T):
    """He waits. Not a drop. The sun lamp of the clouds runs from left to right, his shadow turns like the hand of a clock, a spider web grows from hat to umbrella, his head sinks."""
    ceiling(7.5)
    b = R.burghi()
    U = R.Um(3, .70, .95)
    w = R.WOOD()
    K.prim("cylinder", "sto", w, None, loc=(0, .10, .22), radius=.24, depth=.05, vertices=50, bevel=.01)
    for i in range(3):
        a = 2 * PI * i / 3
        K.tube("sto", [(.16 * math.cos(a), .10 + .16 * math.sin(a), .20), (.26 * math.cos(a), .10 + .26 * math.sin(a), -.02)], .020, w)
    L = K.light("SPOT", (0, 0, 6), 900, (1, .80, .46), .05, None, angle=40)
    WB = K.empty("web", (.34, -.10, 1.66))
    th = K.pbr("thr", (.95, .92, .80), .6, emit=(.9, .85, .7), es=.25)
    TH = []
    for i in range(7):
        a = lerp(-.3, 1.7, i / 6)
        TH.append(K.tube("web", [(0, 0, 0), (.30 * math.cos(a), 0, .30 * math.sin(a))], .0025, th, WB))
    for r in (.08, .14, .20, .26):
        TH.append(K.tube("web", [(r * math.cos(a), 0, r * math.sin(a)) for a in np.linspace(-.3, 1.7, 13)], .0022, th, WB))

    def anim(t, lt, u):
        a = lerp(-1.25, 1.25, (u * 2.6) % 1)
        L.location = (6 * math.sin(a), 1.2, 6 * math.cos(a) + .4)
        L.rotation_euler = (Vector((0, 0, .6)) - L.location).to_track_quat("-Z", "Y").to_euler()
        k = ease(seg(u, .45, .8))
        place(b, 0, 0, .25, .10)
        C.act(t, 0, look=(lerp(.7 * math.sin(lt * 3), 0, k), lerp(.8, -.7, k)), wide=lerp(.4, -.3, k), brow=lerp(.4, -.4, k), nod=lerp(-.14, .20, k), tilt=lerp(0, .14, k), arms=(1.8 - .8 * k, 1.9), blink=(lt * 1.0) % 1.3 - .5)
        R.hold(b, U.E, 1, rot=(.0, lerp(-.05, .20, k), .4))
        for i, o in enumerate(TH):
            o.data.bevel_factor_end = seg(u, .40 + .04 * i, .52 + .04 * i)
        cam((lerp(-1.2, .8, ease(u)), lerp(-3.6, -3.1, u), lerp(1.0, 1.3, u)), (.08, 0, lerp(1.25, 1.36, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_where(S, T):
    """Ziad, where did the rain go? He wakes, turns the umbrella over, knocks on it, looks into it: bone dry; looks up with one eye through his claw like a spy glass."""
    ceiling(7.5)
    b = R.burghi()
    U = R.Um(3, .70, .95)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .2, .8))
        g = ease(seg(lt, 1.15, 1.5))
        place(b, -.15, 0, 0, lerp(.35, .05, g))
        C.act(t, s, look=(lerp(.6, 0, g), lerp(-.5, .95, g)), wide=.7, brow=-.6, nod=lerp(.10, -.22, g), tilt=.06 * math.sin(lt * 4), arms=(lerp(1.2, 2.3, g), 1.6), blink=lt - .7)
        R.hold(b, U.E, 1, (.04, -.08, lerp(-.06, .30, k)), rot=(lerp(0, PI - .35, k), .1, lt * .5))
        cam((lerp(1.1, -.3, ease(u)), lerp(-3.0, -2.7, u), lerp(1.7, 1.1, u)), (.10, 0, 1.18), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_onway(S, T):
    """It turned to vapour on the way. We fall with the drops out of the ceiling of cloud; one after another each gets smaller, a puff, gone; the air under us is empty."""
    ceiling(9.0)
    for o in bpy.data.objects:
        if o.name.startswith("lid"):
            o.location.y = 30
    q = np.random.default_rng(4)
    n = 220
    x, y = q.uniform(-7, 7, n), q.uniform(1.5, 12, n)
    ph, dz = q.uniform(0, 1, n), q.uniform(0, 1.2, n)
    D = R.Drops(n, ((0, 1), (0, 1), (0, 1)), (.88, .84, .20), .5, (.030, .050), 3.0, 3, "acd")
    PF = W.Dots(n * 6, (1, .88, .56), .35, "pf")
    j = q.normal(0, 1, (n * 6, 3))

    def anim(t, lt, u):
        s = (ph + lt * .55) % 1
        z = 8.4 - 6.4 * s
        end = 4.0 + dz
        k = np.clip((z - end) / 2.4, 0, 1)
        D.set(t, P=np.stack([x, y, z], 1), k=k)
        g = np.clip((end + .5 - z) / 2.2, 0, 1)
        P = np.repeat(np.stack([x, y, np.maximum(z, end - .25)], 1), 6, 0) + j * (.05 + .30 * np.repeat(g, 6))[:, None]
        PF.set(P, .020 * np.repeat(np.sqrt(np.clip(g * 4, 0, 1)) * (1 - g), 6))
        c = lerp(6.6, 3.2, ease(u))
        cam((lerp(-1.4, .6, ease(u)), -3.4, c), (0, 6, c + lerp(1.0, .3, u)), 20, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_oven(S, T):
    """For the ground here is hotter than an oven. Ziad sets an oven down in the hot plain; the little oven, with a door like a mouth, sweats, and shuts itself up out of envy."""
    ceiling(7.5)
    OV = K.empty("ov", (.55, .30, 0))
    en = K.pbr("ove", (.88, .74, .48), .3, coat=.8)
    K.prim("cube", "ov", en, OV, loc=(0, 0, .48), scale=(.42, .34, .44), size=2, bevel=.05)
    K.prim("cube", "ov", R.BLACK(), OV, loc=(0, -.32, .40), scale=(.32, .03, .24), size=2, bevel=.02)
    gl = K.pbr("ovg", (.9, .20, .02), .3, emit=(1, .26, .02), es=1.6)
    K.prim("cube", "ov", gl, OV, loc=(0, -.348, .40), scale=(.27, .008, .19), size=2, bevel=.02)
    K.tube("ov", [(-.26, -.37, .66), (-.24, -.41, .67), (.24, -.41, .67), (.26, -.37, .66)], .016, R.GOLD(), OV)
    ey = Z5.eyes(OV, .085, .13, -.33, .80)
    q = np.random.default_rng(3)
    SW = W.Dots(14, (.70, .92, .90), .4, "sw")
    sx, sp = q.uniform(-.36, .36, 14), q.uniform(0, 1, 14)
    z = R.ziad((-.42, .15, 0), .35)
    H = K.prim("uv_sphere", "bub", K.pbr("bub", (.70, .95, .88), .03, coat=1., alpha=.06), None, loc=(-.42, .15, .95), scale=(.85, .85, 1.15), segments=70, ring_count=46)
    H.visible_shadow = False

    def anim(t, lt, u):
        hands(z, HANG, ((.52, -.26, 1.12, -.4, .2), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, .05, .4)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=lerp(.45, .1, ease(seg(lt, .9, 1.3))), pitch=.05, blink=lt - 1.0)
        S3.wear(z)
        w = .02 * math.sin(lt * 19)
        OV.scale = (1 + w, 1 + w, 1 - w)
        OV.rotation_euler.y = .03 * math.sin(lt * 7)
        Z5.look(ey, -.7 * math.cos(lt * 2), -.2, .085, lt - 1.4, .5)
        s = (sp + lt * .6) % 1
        SW.set(np.stack([.55 + sx, 0 * s - .06, .88 - .70 * s], 1), .017 * np.sin(PI * s))
        cam((lerp(-1.0, .6, ease(u)), lerp(-3.3, -2.9, u), lerp(1.0, 1.3, u)), (.10, 0, lerp(1.10, 1.06, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_sad(S, T):
    """A rain that never arrives! How sad! He lies on his back on the hot plates, catches at the sky with both claws; far above, tiny, the drops go out one by one like sparks."""
    ceiling(8.0)
    b = R.burghi()
    n = 90
    q = np.random.default_rng(8)
    D = W.Dots(n, (.95, .90, .30), 1., "hi")
    x, y, ph = q.uniform(-2.2, 2.6, n), q.uniform(.4, 4, n), q.uniform(0, 1, n)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        b.location, b.rotation_euler = (-.55, .35, .35), (-.95, 0, .35)
        C.act(t, s, look=(.2, .7), wide=.5, brow=-1., tilt=.10 * math.sin(lt * 2), arms=(2.3 + .3 * math.sin(lt * 5), 2.3 - .3 * math.sin(lt * 5)), blink=lt - 1.2)
        k = (ph + lt * .45) % 1
        D.set(np.stack([x, y, 4.2 - 1.9 * k], 1), .020 * (1 - k) * np.clip(k * 8, 0, 1))
        cam((lerp(1.3, .4, ease(u)), lerp(-3.3, -2.8, u), lerp(.7, 1.0, u)), (-.35, .3, lerp(.95, 1.2, u)), 26, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_useful(S, T):
    """And is an umbrella upside down useful here? Ziad holds one over the rail of the ship upside down, tips it: out comes nothing, only a little steam."""
    CL = amber(1., 9)
    H = R.Ship((0, 0, 0))
    z = R.ziad((-.10, -.60, 0), .20)
    U = R.Um(4)
    q = np.random.default_rng(3)
    SM = W.Dots(120, (1, .92, .66), .3, "sm")
    ph, N = q.uniform(0, 1, 120), q.normal(0, 1, (120, 3))

    def anim(t, lt, u):
        R.drift(CL, t, .3)
        H.set(t)
        hands(z, HANG, ((.44, -.40, 1.36, .9, .6), (-.36, -.10, 1.0, .2, .5)), ease(seg(lt, 0, .35)))
        K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=lerp(.35, -.05, ease(seg(lt, .9, 1.3))), blink=lt - .8)
        S3.wear(z)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((.44, -.46, 1.42))
        tip = .5 * ease(seg(lt, .8, 1.3))
        U.E.location, U.E.rotation_euler = p, (PI, tip, 0)
        s = (ph + lt * .6) % 1
        SM.set(np.array(p) + (-.2, 0, -.75) + N * (.06 + .10 * s)[:, None] + np.stack([.2 * s, 0 * s, .7 * s], 1), .015 * (1 - s) * seg(lt, 1.0, 1.3))
        cam((lerp(.9, -.4, ease(u)), lerp(-3.3, -3.0, u), lerp(1.3, 1.5, u)), (.10, -.2, 1.12), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_neither(S, T):
    """Neither upside down nor standing! He turns umbrella after umbrella this way and that, faster and faster, throws them all away behind him, a mill of umbrellas in the brown light."""
    ceiling(7.5)
    b = R.burghi()
    US = [R.Um(i, name="tw%d" % i) for i in range(6)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, 0, .04 * abs(math.sin(lt * 9)), .15 * math.sin(lt * 5))
        C.act(t, s, look=(.7 * math.sin(lt * 6), .3), wide=.7, brow=-.8, tilt=.10 * math.sin(lt * 7), arms=(1.6 + .9 * math.sin(lt * 7), 1.6 - .9 * math.sin(lt * 7)), blink=lt - 1.0)
        for i, U in enumerate(US):
            g = lt - .28 * i
            sd = 1 if i % 2 else -1
            if g < 0:
                U.E.location = (0, 0, -30)
            else:
                U.E.location = (sd * (.45 + 1.7 * g), -.35 + 1.6 * g, 1.1 + 2.6 * g - 2.9 * g * g)
                U.E.rotation_euler = (g * 6, sd * g * 4, g * 3)
        cam((lerp(-.9, .6, ease(u)), lerp(-3.6, -3.9, u), lerp(1.0, 1.3, u)), (0, 0, 1.30), 20, roll=lerp(-.07, .07, u))
        return {}
    return anim
