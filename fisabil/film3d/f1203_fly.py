"""FILM 12, scene 3: the flying umbrella takes off and opens above the clouds.

Lines: 0 B welcome to the flying umbrella! | 1 Z did you try it before today? | 2 B yes! in the bath tub | (launch: the umbrella opens over the clouds) | 3 B we are flying! we are flying! | 4 Z our planet is sixty-four light years away | 5 B is that far? |
6 Z you see it now as it was sixty-four years ago | 7 B then I am looking at the past! | 8 Z whoever looks at the stars, looks at the past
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
FULL = ("s_launch",)
SOURCES = [(4, 4, "Johns Hopkins University"), (6, 6, "Johns Hopkins University")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_welcome)), dict(t0=w(1) - .3, f=live(s_tried)), dict(t0=w(2) - .3, f=live(s_bath)), dict(t0=T.we(2) + .2, f=live(s_launch)), dict(t0=w(3) - .3, f=live(s_fly)), dict(t0=w(4) - .3, f=live(s_years)),
            dict(t0=w(5) - .3, f=live(s_far)), dict(t0=w(6) - .3, f=live(s_was)), dict(t0=w(7) - .3, f=live(s_past)), dict(t0=w(8) - .3, f=live(s_stars))]


def tower(loc=(0, 6, 0), o=0.):
    """The ship on the sand: an umbrella folded, as high as a house, standing on three legs."""
    H = R.Ship((loc[0], loc[1], loc[2] + 2.75), 1.)
    H.set(0, o)
    for i in range(3):
        a = 2 * PI * i / 3 - PI / 2
        K.tube("lg", [(loc[0] + .9 * math.cos(a), loc[1] + .9 * math.sin(a), loc[2] + 2.3), (loc[0] + 2.0 * math.cos(a), loc[1] + 2.0 * math.sin(a), loc[2] + 1.2), (loc[0] + 2.2 * math.cos(a), loc[1] + 2.2 * math.sin(a), loc[2])], .07, R.WOOD())
        K.prim("uv_sphere", "lg", R.GOLD(), None, loc=(loc[0] + 2.2 * math.cos(a), loc[1] + 2.2 * math.sin(a), loc[2] + .05), scale=(.28, .28, .10), segments=36, ring_count=20)
    return H


def s_welcome(S, T):
    """Welcome to the flying umbrella! He throws both arms up; behind him, in the evening sun, a folded umbrella stands taller than any tower; the camera has to climb and climb to see its tip."""
    R.light("evening", -1, 70)
    R.sand("evening", 3, (120, 90), 34)
    tower((0, 7, 0))
    b = R.burghi()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, -.35, -.35, .05 * abs(math.sin(lt * 7)), .25)
        k = ease(seg(lt, .15, .5))
        C.act(t, s, look=(.2, .7), wide=.5, brow=1., nod=-.10, tilt=.08 * math.sin(lt * 5), arms=(1.2 + 1.7 * k, 1.2 + 1.7 * k + .15 * math.sin(lt * 9)), blink=lt - 1.0)
        cam((lerp(.9, -.6, ease(u)), lerp(-3.0, -3.5, u), lerp(.75, .40, u)), (lerp(-.1, 0, u), 4, lerp(1.8, 4.1, ease(u))), lerp(20, 16, u), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_tried(S, T):
    """Did you try it before today? Ziad with one foot on the rope ladder knocks on the wood with a knuckle; a screw falls off and hops away."""
    R.light("evening", 1, 60)
    R.sand("evening", 3)
    H = R.Ship((0, 1.8, 2.05), 1., canopy_=False, bubble=False)
    z = R.ziad((-.10, .10, 0), .35)
    for x in (.42, .78):
        K.tube("rp", [(x, .28, -.05), (x, .30, 2.15)], .016, K.pbr("rop", (.72, .50, .24), .95, bump=1., bscale=90))
    for i in range(6):
        K.prim("cylinder", "rp", R.WOOD(), None, loc=(.60, .28, .25 + .35 * i), rot=(0, PI / 2, 0), radius=.024, depth=.46, vertices=16)
    SC = K.empty("scr", (0, 0, 0))
    K.prim("cylinder", "sc", R.GOLD(), SC, radius=.035, depth=.02, vertices=24)
    K.prim("cylinder", "sc", R.GOLD(), SC, loc=(0, 0, -.04), radius=.014, depth=.08, vertices=16)

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .4))
        c = math.sin(lt * 18) * (seg(lt, .4, .45) - seg(lt, .95, 1.0))
        hands(z, HANG, ((.42, -.02, 1.44 + .03 * c, .3, .2), (-.36, -.14, 1.02, .2, .5)), k)
        K.face(z, brows=lerp(.2, .9, seg(lt, 1.0, 1.2)), jaw=T.amp(t, "Z"), yaw=lerp(.5, -.25, ease(seg(lt, .8, 1.2))), pitch=-.08, blink=lt - 1.3)
        S3.wear(z)
        g = max(0, lt - .85)
        zz = max(.03, 1.75 - 3.5 * g * g) if g < .70 else .03 + .30 * abs(math.sin((g - .70) * 8)) * math.exp(-2.2 * (g - .70))
        SC.location, SC.rotation_euler = (.15 + .22 * g, -.35 - .25 * g, zz), (g * 9, g * 7, 0)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.9, -2.6, u), lerp(.95, 1.35, u)), (.15, .2, lerp(1.35, 1.28, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_bath(S, T):
    """Yes! In the bath tub. The proof: he in a tin tub full of foam, the ship as a toy between his claws, and a small wave that swallows it."""
    K.world((.05, .10, .10), 1)
    G.H_.gradient((0, 9, -3), (40, 24), [(0, (.01, .13, .13)), (.35, (.02, .26, .25)), (.6, (.01, .15, .16)), (1, (.004, .05, .06))], .8)
    K.prim("cube", "fl", K.pbr("til", (.74, .60, .36), .25, coat=.6), None, loc=(0, 3, -.05), scale=(12, 8, .05), size=2)
    K.light("AREA", (-2.4, -3.4, 3.4), 190, (1, .84, .58), 2., (0, 0, .9)).visible_glossy = False
    K.light("AREA", (2.6, 2.4, 2.6), 90, (.5, .95, .85), 1.6, (0, 0, 1.0)).visible_glossy = False
    TU = K.empty("tub", (0, 0, 0))
    o = V.lathe("tb", [(0, .10), (.62, .10), (.80, .22), (.90, .74), (.96, .80), (.90, .82), (.84, .72), (.76, .30), (0, .26)], K.pbr("ena", (.93, .82, .58), .15, coat=1.), TU, n=90)
    o.scale = (1.25, .85, 1)
    for x in (-.7, .7):
        for y in (-.45, .45):
            K.prim("uv_sphere", "tb", R.GOLD(), TU, loc=(x, y, .08), scale=(.09, .09, .11), segments=24, ring_count=16)
    K.prim("cylinder", "wt", K.pbr("wtr", (.02, .30, .28), .03, coat=1., bump=.12, bscale=6), TU, loc=(0, 0, .66), radius=.86, depth=.01, vertices=80).scale = (1.24, .84, 1)
    q = np.random.default_rng(2)
    fo = K.pbr("foa", (.95, .92, .80), .5, sss=.4, coat=.4)
    FO = W.Dots(420, (.95, .92, .80), .06, "fo")
    a, r = q.uniform(0, 6.28, 420), np.sqrt(q.uniform(.16, 1, 420)) * .82
    FP = np.stack([1.22 * r * np.cos(a), .80 * r * np.sin(a), .68 + .10 * q.random(420) * (1.3 - r)], 1)
    FP = FP[:]
    FR = q.uniform(.02, .065, 420) * np.where((np.abs(FP[:, 0]) < .34) & (FP[:, 1] < .1), .0, 1)
    b = R.burghi()
    H = R.Ship((0, 0, 0), .10, bubble=False, lamp=0)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, .22, .30, 0)
        g = seg(lt, 1.0, 1.7)
        C.act(t, s, look=(0, -.6), wide=.3 + .5 * g, brow=lerp(1., -.8, g), nod=.10, arms=(1.8, 1.8), tilt=.06 * math.sin(lt * 5), blink=lt - 1.0)
        H.E.location = (.10 * math.sin(lt * 3), -.38, .86 + .03 * math.sin(lt * 6) - .30 * ease(g))
        H.E.rotation_euler = (.10 * math.sin(lt * 4), .15 * math.sin(lt * 5) + .7 * ease(g), 0)
        FO.set(FP + np.stack([0 * a, 0 * a, .015 * np.sin(lt * 4 + a * 3)], 1), FR)
        cam((lerp(1.2, -.3, ease(u)), lerp(-3.2, -2.7, u), lerp(1.7, 1.45, u)), (0, 0, lerp(1.10, 1.0, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_launch(S, T):
    """Launch: the folded umbrella shoots out of a sea of golden cloud; for one breath it is silent, then the canopy opens with one blow and swings in the sun, the round deck hanging below."""
    K.world((.05, .10, .11), 1)
    G.H_.gradient((0, 60, -30), (330, 200), [(0, (.98, .60, .20)), (.22, (.98, .66, .26)), (.32, (.30, .62, .52)), (.48, (.03, .26, .32)), (1, (.004, .03, .05))], 1.)
    K.light("SUN", (0, 0, 9), 4., (1, .70, .36), .03, None).rotation_euler = (-.95, -1.05, 0)
    K.light("AREA", (-3, -9, 5), 700, (1, .86, .62), 5., (0, 4, 3)).visible_glossy = False
    CL = R.clouds(((.86, .42, .15), (1., .86, .60)), y=(5, 10, 17, 27, 40), z=(-2.6, -2.2, -1.6, -1.0, -.4), a=(.9, 1.2, 1.7, 2.2, 2.8), glow=.35)
    H = R.Ship((0, 8, 0), 1.)
    b, z = R.burghi(), R.ziad((0, 0, 0), .2)
    PF = R.TB and W.Dots(700, (1., .84, .56), .35, "pf")
    q = np.random.default_rng(4)
    N = q.normal(0, 1, (700, 3)) * (1, 1, .35)
    R0 = q.uniform(.03, .13, 700)
    o0 = 1.35

    def anim(t, lt, u):
        R.drift(CL, lt, .35)
        k = seg(lt, .15, 1.15)
        z0 = lerp(-13, 1.6, 1 - (1 - k) ** 2) + .25 * seg(lt, 1.15, 3) - .5 * math.exp(-3 * max(0, lt - o0)) * math.sin(max(0, lt - o0) * 7) * (lt > o0)
        o = ease(seg(lt, o0, o0 + .20))
        bo = .10 * math.exp(-3 * max(0, lt - o0 - .2)) * math.sin(max(0, lt - o0 - .2) * 22) * (lt > o0 + .2)
        H.E.location = (0, 8, z0)
        H.E.rotation_euler = (0, .10 * math.sin(max(0, lt - o0) * 2.4) * math.exp(-.4 * max(0, lt - o0)), 0)
        H.set(t, max(0, o + bo * .5))
        place(b, -.55, 7.6, z0, .2)
        C.act(t, 0, look=(0, .4), wide=1., brow=.5, arms=(2.8 * o, 2.8 * o), blink=lt - 2.)
        z.location = (.55, 7.7, z0)
        hands(z, HANG, UP, o)
        K.face(z, brows=.8, jaw=.5 * o, blink=lt - 1.9)
        S3.wear(z)
        g = max(0, lt - .35)
        PF.set(np.array((0, 8, -1.2)) + N * (.6 + 3.2 * (1 - math.exp(-1.6 * g))) + (0, 0, 1.2 * (1 - math.exp(-2 * g))), R0 * seg(g, 0, .2) * math.exp(-.9 * g))
        cam((lerp(3.5, -2.0, ease(u)), lerp(-9.5, -7.5, u), lerp(.6, 2.6, u)), (0, 8, lerp(2.0, 4.3, ease(seg(lt, .2, 1.4)))), 21, roll=lerp(-.12, .06, ease(u)))
        return {}
    return anim


def s_fly(S, T):
    """We are flying! He runs round and round the rail with his arms out, past Ziad at the wheel; the horizon tips with him, the world a gold rim far below."""
    R.space(1.1)
    G.H_.gradient((0, 65, -52), (300, 60), [(0, (.98, .55, .16)), (.6, (.92, .56, .22)), (.80, (.08, .30, .30)), (1, (.012, .06, .068))], 1.)
    H = R.Ship((0, 0, 0))
    b, z = R.burghi(), R.ziad((.02, .50, 0), .0)

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        a = -PI / 2 + 1.1 - lt * 2.5
        r = .98
        place(b, r * math.cos(a), r * math.sin(a), .04 * abs(math.sin(lt * 9)), a + PI / 2 - PI + PI / 2 * .4)
        b.rotation_euler = (0, .15, math.atan2(math.sin(a) + 2.6, math.cos(a)) + PI / 2 + PI)
        b.rotation_euler.z = .5 * math.cos(a)
        C.act(t, s, look=(0, .2), wide=.8, brow=.9, tilt=.12 * math.sin(lt * 6), arms=(2.9, 2.9), blink=lt - .8)
        hands(z, ((.22, -.34, 1.10, .3, 1.2), (-.22, -.34, 1.10, .3, 1.2)))
        K.face(z, brows=.6, jaw=.1, yaw=.3 * math.cos(a), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.4, 1.5, ease(u)), lerp(-3.5, -3.2, u), lerp(1.0, 1.9, u)), (0, 0, 1.15), 20, roll=lerp(-.20, .16, ease(u)))
        return {}
    return anim


def s_years(S, T):
    """Our planet is sixty-four light years away. Far out: a small umbrella with one warm lamp rides on a thread of light that runs without end to one blue spark."""
    R.space(1.)
    H = R.Ship((0, 0, 0), .42)
    P = [(-9, -7, -2.6), (.15, 0, -1.0), (7, 16, 2.4), (13, 44, 7.5)]
    TH = K.tube("lt", P, .016, K.pbr("ltm", (1, .86, .52), .4, emit=(1, .76, .36), es=3.))
    PU = W.Dots(26, (1, .94, .74), 6., "pu")
    B = R.ball((13, 45, 7.6), 1.4, R.cobalt, name="hb", glow=1.3, air=(.08, .42, .58))

    def anim(t, lt, u):
        H.set(t)
        H.E.location.z = .05 * math.sin(lt * 1.6)
        PU.set(W.line(P, (np.arange(26) / 26 - lt * .12) % 1), .035)
        k = ease(u)
        cam((lerp(-1.6, -3.4, k), lerp(-3.4, -7.0, k), lerp(.7, 2.2, k)), (lerp(.4, 5.0, k), lerp(0, 14, k), lerp(1.0, 2.6, k)), lerp(24, 27, k), roll=lerp(-.05, .08, u))
        return {}
    return anim


def s_far(S, T):
    """Is that far? He leans over the rail with a ruler, one eye shut, and measures the blue spark: two finger breadths."""
    R.space(1.)
    H = R.Ship((0, 0, 0))
    b = R.burghi()
    RU = K.empty("ru", (0, 0, 0))
    K.prim("cube", "ru", K.pbr("rul", (.90, .58, .12), .5, coat=.3), RU, scale=(.34, .008, .035), size=2, bevel=.004)
    for i in range(17):
        K.prim("cube", "ru", R.INK(), RU, loc=(-.32 + .04 * i, -.010, .018), scale=(.0025, .002, .016 if i % 4 else .026), size=2)
    B = R.ball((13, 24, 5.0), .75, R.cobalt, name="hb", glow=1.3)

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        place(b, -.05, -.62, 0, .35)
        C.act(t, s, look=(.6, .3), wide=.3, brow=.4, yaw=.25, tilt=.12, arms=(1.2, 2.0), blink=lt - .9)
        bpy.data.objects["b_eye.-1"].scale.z *= lerp(1, .12, ease(seg(lt, .2, .4)))
        R.hold(b, RU, 1, (.10, -.10, .10), (0, .05 * math.sin(lt * 4), -.35))
        cam((lerp(-1.2, -.5, ease(u)), lerp(-3.2, -2.6, u), lerp(1.2, 1.35, u)), (.22, 0, 1.30), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_was(S, T):
    """You see it now as it was sixty-four years ago. Ziad catches a grain of light that comes flying, on his palm; in it, tiny, the blue world turns: an old picture that has only just arrived."""
    R.space(1.)
    H = R.Ship((0, 0, 0))
    z = R.ziad((.0, -.25, 0), .1)
    g_ = W.Dots(24, (1, .92, .66), 7., "gr")
    B = R.ball((0, 0, 0), .115, R.cobalt, name="hb", glow=1.4, seg_=90, air=(.08, .42, .58))
    HA = W.Dots(60, (1, .84, .46), 2.5, "ha")
    q = np.random.default_rng(3)
    a, b_ = q.uniform(0, 6.28, 60), q.uniform(-.5, .5, 60)
    L = K.light("POINT", (0, 0, 0), 0, (1, .84, .54), .08)
    d = T.we(6) - T.w(6) + .4

    def anim(t, lt, u):
        H.set(t)
        hands(z, HANG, ((.36, -.42, 1.14, 1., .9), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, 0, .4)))
        K.face(z, brows=.7, jaw=T.amp(t, "Z"), yaw=.22, pitch=.06, blink=lt - 1.2)
        S3.wear(z)
        bpy.context.view_layer.update()
        c = np.array(z.matrix_world @ Vector((.36, -.48, 1.38)))
        k = seg(lt, .1, d * .30)
        far = np.array((2.6, 9, 4.2))
        s = np.clip(k - np.arange(24) * .012, 0, 1)
        g_.set(far + (c - far) * s[:, None] ** 1.4, np.where((s > 0) & (s < 1), .022 * (1 - np.arange(24) / 26), 0))
        o = ease(seg(lt, d * .30, d * .42))
        B.scale = (max(.001, .115 * o),) * 3
        B.location, B.rotation_euler.z = c, lt * .9
        L.location, L.data.energy = c + (0, -.2, .1), 5 * o
        w = a + lt * 1.4
        HA.set(c + np.stack([np.cos(w), np.sin(w), b_ * .5], 1) * (.17 + .02 * np.sin(lt * 3 + a))[:, None], .0045 * o)
        cam((lerp(1.0, -.35, ease(u)), lerp(-2.7, -2.3, u), lerp(1.3, 1.5, u)), (.12, -.1, 1.38), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_past(S, T):
    """Then I am looking at the past! He holds an umbrella to his eye like a spy glass; round its rim swim an old gramophone horn, a kite, a tin car; he waves to them."""
    R.space(1.)
    H = R.Ship((0, 0, 0), canopy_=False)
    b = R.burghi()
    U = R.Um(0, o=.10)
    old = []
    E1 = K.empty("o1", (0, 0, 0))
    V.lathe("o1", [(.02, -.25), (.03, -.10), (.08, .05), (.24, .20), (.23, .21)], R.GOLD(), E1, n=50)
    K.prim("cube", "o1", R.WOOD(), E1, loc=(0, 0, -.32), scale=(.17, .17, .07), size=2, bevel=.015)
    E2 = K.empty("o2", (0, 0, 0))
    K.mesh("o2", [(0, 0, .32), (.22, 0, .05), (0, 0, -.32), (-.22, 0, .05)], [(0, 1, 2, 3)], R.cloth(R.VERM), E2, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .01
    K.tube("o2", [(0, 0, -.32), (.10, 0, -.50), (-.05, 0, -.68), (.08, 0, -.86)], .008, R.GOLD(), E2)
    E3 = K.empty("o3", (0, 0, 0))
    CR = G.car((0, 0, 0), .30, (.80, .40, .03))
    (CR[0] if isinstance(CR, tuple) else CR).parent = E3
    old = [E1, E2, E3]

    def anim(t, lt, u):
        H.set(t)
        s = T.amp(t, "B")
        place(b, -.25, -.60, 0, .30)
        C.act(t, s, look=(.4, .2), wide=.7, brow=.9, yaw=.10, tilt=.05 * math.sin(lt * 5), arms=(2.6 + .3 * math.sin(lt * 9), 2.1), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_eye.1"].matrix_world.translation
        U.E.location, U.E.rotation_euler = (p.x + .05, p.y - .16, p.z), (PI / 2, .55, 0)
        for i, o in enumerate(old):
            a = .3 + 1.05 * i + lt * .35
            o.location = (.55 + 1.35 * math.cos(a), 1.7, 1.55 + .85 * math.sin(a))
            o.rotation_euler = (0, .3 * math.sin(lt * 2 + i), .4 * math.sin(lt * 1.3 + i))
        cam((lerp(1.5, .2, ease(u)), lerp(-3.4, -3.2, u), lerp(1.0, 1.4, u)), (.30, 0, 1.40), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_stars(S, T):
    """Whoever looks at the stars, looks at the past. The umbrella from behind and above, two small backs at the rail, and before them the whole river of stars, every one of a different age."""
    R.space(1.)
    q = np.random.default_rng(8)
    n = 2600
    x = q.uniform(-34, 34, n)
    y = q.normal(0, 1, n) * 2.6
    RI = W.Dots(n, (1, .86, .58), 3.2, "ri")
    P = np.stack([x, 40 + 0 * x, 9 + .34 * x + y + 1.4 * np.sin(x * .3)], 1)
    RI.set(P, q.uniform(.02, .075, n) * np.exp(-np.abs(y) * .16))
    V.glow("vg", (.90, .52, .18), .30, (0, 46, 9), (44, 1, 9)) if hasattr(V, "glow") else None
    H = R.Ship((0, 0, 0), canopy_=True)
    b, z = R.burghi(), R.ziad((.45, .85, 0), PI - .2)

    def anim(t, lt, u):
        H.set(t)
        place(b, -.45, .80, 0, PI + .15)
        C.act(t, 0, look=(0, .5), nod=-.15, arms=(1.2, 1.5), blink=lt - 1.1)
        hands(z, HANG, ((.40, -.30, 1.05, .5, .6), (-.40, -.28, 1.06, .4, .6)), .8)
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=.2, pitch=-.12)
        S3.wear(z)
        k = ease(u)
        cam((lerp(-1.4, 1.2, k), lerp(-2.8, -8.0, k), lerp(1.5, 3.0, k)), (0, 10, lerp(2.6, 4.8, k)), lerp(20, 18, k), roll=lerp(.10, -.04, u))
        return {}
    return anim
