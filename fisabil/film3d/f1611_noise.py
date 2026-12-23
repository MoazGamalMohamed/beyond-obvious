"""FILM 16, scene 11: a noisy night.

Lines: 0 B come, let us look for him with the boat! let down the headphone! | 1 Z do you hear anything? | 2 B I hear an engine! and an engine! and a thousand engines! | 3 Z these are our own ships; the sea has become like a crowded street | 4 B and how does a whale hear another whale here? |
5 Z with great difficulty | 6 Z and on days when the ships were few, the sea grew quiet... | 7 B and what happened? | 8 Z the whales grew quiet too! their stress went down | 9 B we are the annoying neighbours! | 10 Z switch the engine off, Burghi; let us listen
"""
import math
import random

try:
    import bpy
    import cast as C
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 5, "NOAA"), (6, 8, "Rolland 2012")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_lower)), dict(t0=w(1) - .3, f=live(s_share)), dict(t0=w(2) - .3, f=live(s_roar)), dict(t0=w(3) - .3, f=live(s_street)), dict(t0=w(4) - .3, f=live(s_under)), dict(t0=w(5) - .3, f=live(s_cans)), dict(t0=w(6) - .3, f=live(s_quiet)),
            dict(t0=w(7) - .3, f=live(s_peek)), dict(t0=w(8) - .3, f=live(s_spa)), dict(t0=w(9) - .3, f=live(s_floors)), dict(t0=w(10) - .3, f=live(s_off))]


def motor(par, loc=(-1.42, 0, .30)):
    """An outboard motor: green hood, brass band, a pull cord. Returns the hood (shakes)."""
    e = K.empty("mot", loc, par)
    K.prim("cube", "mo", R.mat("moh", (.06, .30, .15), .3, .2, coat=1.), e, loc=(0, 0, .26), scale=(.15, .12, .17), size=2, bevel=.05)
    K.prim("cube", "mo", D.BRASS(), e, loc=(0, 0, .17), scale=(.155, .125, .018), size=2, bevel=.006)
    K.prim("cylinder", "mo", D.STEEL(), e, loc=(0, 0, -.18), radius=.045, depth=.55, vertices=24)
    K.tube("mo", [(.10, 0, .16), (.34, .05, .24), (.52, .08, .25)], .022, D.LEATH(), e)
    K.prim("uv_sphere", "mo", D.REDB(), e, loc=(-.02, -.13, .27), scale=(.03, .02, .03), segments=18, ring_count=12)
    return e


CT = [(.44, .13, .030), (.06, .28, .13), (.66, .40, .055), (.60, .52, .32), (.16, .20, .11)]


def freighter(s=1., col=(.045, .11, .070), seed=1, low=False):
    """A container ship, 12 long, bow at -x, waterline z = 0, deck at 1.0; boxes in five colours; a bridge aft; a screw under water. Returns (E, screw)."""
    E = K.empty("shp", (0, 0, 0))
    E.scale = (s,) * 3
    q = random.Random(seed)
    hm, rd = R.mat("hul%.3f" % col[1], col, .55, .2, bump=.25, bscale=1.5, col2=tuple(c * 1.5 for c in col), cscale=.7), R.mat("hulr", (.30, .055, .018), .7, bump=.3, bscale=2)
    n, sec = 40, 9
    for part, (z0, z1, m) in enumerate(((-.75, .02, rd), (.02, 1.05, hm))):
        v = []
        for j in range(n):
            f = j / (n - 1)
            for i in range(sec):
                a = lerp(-1, 1, i / (sec - 1))
                for z in ((z0, z1) if True else ()):
                    pass
                w = .95 * min(1, (f / .22) ** .55 if f < .22 else 1) * (1 if f < .90 else 1 - .25 * (f - .90) / .10)
                x = -6 + 12 * f - (.55 * (z1 + .3) if f < .22 else 0) * (1 - f / .22 if f < .22 else 0)
                v.append((x, 0, 0))
        V_ = []
        for j in range(n):
            f = j / (n - 1)
            w = .95 * (min(1, max(.001, f) / .22) ** .55 if f < .22 else 1) * (1 if f < .90 else 1 - .25 * (f - .90) / .10)
            for y, z in ((-1, z1), (-1, z0 if part else (z0 + z1) / 2), (-.72 if not part else -1, z0), (.72 if not part else 1, z0), (1, z0 if part else (z0 + z1) / 2), (1, z1)):
                rk = -.50 * (z + .75) * max(0, 1 - f / .16) + .3 * max(0, 1 - f / .16) * (z < -.3)
                V_.append((-6 + 12 * f + rk, w * y, z + (.30 * max(0, 1 - f / .2) ** 2 if z == 1.05 else 0)))
        K.mesh("hu", V_, [(6 * j + i, 6 * j + i + 1, 6 * j + 7 + i, 6 * j + 6 + i) for j in range(n - 1) for i in range(5)] + [(6 * j + 5, 6 * j, 6 * j + 6, 6 * j + 11) for j in range(n - 1)] + [tuple(6 * (n - 1) + i for i in range(6))], m, E, smooth=False)
    cm = [R.mat("ctn%d" % i, c, .6, .1, bump=.0) for i, c in enumerate(CT)]
    if not low:
        for i in range(12):
            for j in range(4):
                for k in range(q.randrange(2, 5)):
                    K.prim("cube", "ct", cm[q.randrange(5)], E, loc=(-4.4 + .66 * i, -.66 + .44 * j, 1.05 + .19 + .37 * k), scale=(.315, .205, .175), size=2)
    K.prim("cube", "ct", D.CREAM(), E, loc=(4.75, 0, 2.0), scale=(.40, .80, 1.0), size=2, bevel=.05)
    K.prim("cube", "ct", D.CREAM(), E, loc=(4.70, 0, 3.05), scale=(.34, 1.05, .16), size=2, bevel=.04)
    wn = K.pbr("shw", (.9, .6, .2), .3, emit=(1, .54, .10), es=1.2)
    for k in range(4):
        for j in range(6):
            K.prim("cube", "ct", wn, E, loc=(4.345, -.60 + .24 * j, 1.3 + .42 * k), scale=(.006, .06, .07), size=2)
            for s_ in (-1, 1):
                if j < 3:
                    K.prim("cube", "ct", wn, E, loc=(4.52 + .22 * j, s_ * .805, 1.3 + .42 * k), scale=(.06, .006, .07), size=2)
    K.prim("cylinder", "ct", R.mat("fun", (.50, .13, .03), .5), E, loc=(5.4, 0, 2.4), radius=.24, depth=1.5, vertices=40, bevel=.03)
    P = K.empty("scr", (5.98, 0, -.42), E)
    K.prim("uv_sphere", "sc", D.BRASS(), P, scale=(.12, .07, .07), segments=20, ring_count=12)
    for i in range(4):
        K.prim("uv_sphere", "sc", D.BRASS(), P, loc=(0, .19 * math.cos(i * PI / 2), .19 * math.sin(i * PI / 2)), rot=(i * PI / 2, .6, 0), scale=(.022, .19, .10), segments=24, ring_count=12)
    return E, P


def crew2(SE, x=0, y=.4, rot=0., **k):
    """The rowing boat with a motor and the two. move(t, T) -> matrix."""
    import f1601_phone as F1
    E, b, z, mv = F1.crew(SE, x, y, rot)
    m = motor(E, **k)
    return E, b, z, mv, m, F1.sit


def cans_(loc, par=None):
    e = K.empty("hyd", loc, par)
    K.prim("cylinder", "hy", D.STEEL(), e, radius=.065, depth=.20, vertices=40, bevel=.02)
    K.prim("cylinder", "hy", D.BLACK(), e, loc=(0, 0, -.06), radius=.068, depth=.05, vertices=40)
    K.prim("uv_sphere", "hy", D.AMBER(2.), e, loc=(0, -.055, .04), radius=.018, segments=14, ring_count=10)
    return e


def s_lower(S, T):
    """Let us look for him with the boat! Let down the headphone! Night, the little green boat with a motor; Ziad steers, Burghi in the bow lets a steel microphone on a long cable go into the black water, hand over hand."""
    import f1601_phone as F1
    SE = F1.night(.7, (6, 12))
    E, b, z, mv, m, sit = crew2(SE)
    H = cans_((0, 0, 0))
    CB = K.tube("cab", [(0, 0, 0)] * 6, .012, D.BLACK())
    D.key(1.4, (0, .3, .9))

    def anim(t, lt, u):
        SE.tick(t)
        M = mv(t)
        p = sit(M, z, (-.95, .08, .10), .35)
        zi(T, t, z, (.30, -.30, .92, -1.2, .4), None, 1., brows=.3, yaw=-.3, blink=lt - 1.5)
        s = math.sin(lt * 6)
        bu(T, t, lt, b, 0, 0, -.35, z=0, look=(-.1, -.7), wide=.7, brow=.4, nod=.20, tilt=.05 * s, arms=(1.35 + .3 * s, 1.35 - .3 * s), blink=lt - 1.1)
        sit(M, b, (.42, -.10, .10), -.35)
        m.rotation_euler.y = .02 * math.sin(lt * 70)
        q = M @ Vector((.62, -.66, .62))
        h = SE.h(q.x, q.y, t)
        z_ = lerp(q.z - .15, h - .55, ease(seg(u, .10, .80)))
        H.location = (q.x + .03 * s, q.y - .10, z_)
        for i, bp in enumerate(CB.data.splines[0].bezier_points):
            a = i / 5
            bp.co = Vector((q.x - .10, q.y + .16, q.z + .10)).lerp(Vector(H.location) + Vector((0, 0, .10)), a) + Vector((0, 0, .06 * math.sin(PI * a)))
        cam((lerp(-1.3, 1.1, ease(u)), lerp(-3.8, -3.2, u), lerp(1.4, .85, u)), (.05, .2, lerp(.95, .85, u)), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_share(S, T):
    """Do you hear anything? Close: Ziad with one ear pressed from outside against Burghi's headphone, eyes narrow; Burghi a claw up: quiet."""
    import f1601_phone as F1
    SE = F1.night(.5, (-4, 13))
    E, b, z, mv, m, sit = crew2(SE)
    D.key(1.9, (0, .3, 1.2))

    def anim(t, lt, u):
        SE.tick(t)
        M = mv(t)
        zi(T, t, z, None, None, 1., brows=-.2, lean=.05, yaw=.55, tilt=.0, blink=lt - .9)
        sit(M, z, (-.30, .16, .02), .20)
        bu(T, t, lt, b, 0, 0, -.10, z=0, look=(-.4 + .8 * seg(u, .3, .5), .4), wide=.2, brow=-.3, tilt=-.05, arms=(1.0, 2.2), blink=lt - .5)
        sit(M, b, (.36, .02, .14), -.10)
        cam((lerp(.8, -.55, ease(u)), lerp(-2.0, -1.7, u), lerp(1.45, 1.6, u)), (.05, .3, 1.36), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_roar(S, T):
    """I hear an engine! And an engine! And a thousand engines! Burghi's headphones swell like balloons and beat; cog wheels, bolts and small ships shoot out of them; his whole head shakes until his eyes run round."""
    import f1601_phone as F1
    SE = F1.night(.7, (5, 13))
    E, b, z, mv, m, sit = crew2(SE)
    D.key(1.9, (0, .3, 1.2))
    HB = [o for o in bpy.data.objects["rhp"].children_recursive if o.type == "MESH"]
    HP = bpy.data.objects["rhp"]
    q = random.Random(3)
    BT = []
    for i in range(34):
        e = K.empty("bt", (0, 0, 0))
        k = i % 3
        mt = (D.BRASS(), D.STEEL(), D.REDB())[(i // 3) % 3]
        if k == 0:
            K.prim("cylinder", "cg", mt, e, radius=.085, depth=.03, vertices=30)
            for j in range(8):
                a = j * PI / 4
                K.prim("cube", "cg", mt, e, loc=(.095 * math.cos(a), .095 * math.sin(a), 0), rot=(0, 0, a), scale=(.022, .018, .015), size=2)
        elif k == 1:
            K.prim("cylinder", "bo", mt, e, radius=.018, depth=.12, vertices=12)
            K.prim("cylinder", "bo", mt, e, loc=(0, 0, .06), radius=.036, depth=.03, vertices=6)
        else:
            K.mesh("sm", [(-.13, 0, .03), (-.08, -.03, -.03), (.10, -.035, -.03), (.12, -.035, .03), (-.08, .03, -.03), (.10, .035, -.03), (.12, .035, .03), (-.06, -.04, .03), (-.06, .04, .03)], [(0, 1, 2, 3, 7), (0, 8, 6, 5, 4), (0, 7, 3, 6, 8), (1, 4, 5, 2), (0, 4, 1), (2, 5, 6, 3)], mt, e, smooth=False)
            K.prim("cube", "sm", D.CREAM(), e, loc=(.06, 0, .06), scale=(.02, .02, .03), size=2)
        BT.append((e, -1 if i % 2 else 1, q.uniform(0, 1), q.uniform(-1, 1), q.uniform(.3, 1.6), q.uniform(-1, 1), q.uniform(1, 9)))

    def anim(t, lt, u):
        SE.tick(t)
        M = mv(t)
        k = ease(seg(u, .08, .85))
        s = math.sin(lt * 71)
        zi(T, t, z, None, None, 1., brows=.8, yaw=-.4, lean=-.05 * k, blink=9)
        sit(M, z, (-.90, .30, .05), .30)
        bu(T, t, lt, b, 0, 0, .05, z=0, look=(.9 * math.cos(lt * 13), .9 * math.sin(lt * 13)), wide=.8 + .5 * k, brow=.6, tilt=.10 * s * k, arms=(1.8 + .3 * s * k, 1.8 - .3 * s * k), blink=9)
        sit(M, b, (.32 + .02 * s * k, .0, .12), .05)
        HP.scale = (1 + (.22 + .10 * math.sin(lt * 26)) * k, 1 + .35 * k * abs(math.sin(lt * 13)), 1 + .10 * k)
        bpy.context.view_layer.update()
        MH = bpy.data.objects["b_head"].matrix_world
        for e, sd, p0, a, b_, c, r in BT:
            f = (lt * 1.15 + p0) % 1
            o = MH @ Vector((sd * .48, -.02, .22))
            g = f * .9
            e.location = (o.x + sd * (.10 + 2.4 * g * (.5 + .5 * b_)), o.y + a * g * 1.2, o.z + 1.9 * b_ * g - 2.6 * g * g + .2 * c * g)
            e.rotation_euler = (r * lt * 2, r * lt, r)
            on = k > p0 * .8 and f > .03
            e.scale = ((1.15 * min(1, f * 6)) if on else 1e-4,) * 3
        cam((lerp(-.8, .7, ease(u)), lerp(-2.9, -2.4, u), lerp(1.25, 1.55, u)), (.15, .3, 1.32), 28, roll=lerp(-.05, .07, u) + .006 * s * k)
        return {}
    return anim


def s_street(S, T):
    """These are our own ships; the sea has become like a crowded street. The small boat between iron walls: left and right freighters as high as houses slide past in both directions, boxes piled to the sky, lit windows; in the middle of the water a traffic light stands on a buoy: red."""
    import f1601_phone as F1
    SE = F1.night(.8, (0, 26), 1.3)
    E, b, z, mv, m, sit = crew2(SE, 0, 1.2, -PI / 2 + .2)
    SH = []
    for i, (y0, x, d, s, c) in enumerate(((6, -5.4, 1, 1.35, (.045, .13, .085)), (30, -5.6, 1, 1.35, (.20, .060, .025)), (14, 5.6, -1, 1.35, (.14, .12, .045)), (40, 5.8, -1, 1.35, (.045, .11, .070)), (33, -.6, 1, 1.1, (.10, .12, .06)))):
        SH.append((freighter(s, c, i + 2)[0], y0, x, d))
    TL = K.empty("trl", (1.55, 2.6, 0))
    K.prim("cylinder", "tl", D.MUST(), TL, loc=(0, 0, .05), radius=.42, depth=.24, vertices=60, bevel=.05)
    K.tube("tl", [(0, 0, .1), (0, 0, 1.35)], .035, D.STEEL(), TL)
    K.prim("cube", "tl", D.BLACK(), TL, loc=(0, 0, 1.70), scale=(.15, .11, .36), size=2, bevel=.04)
    lm = []
    for k, c in enumerate(((.10, .9, .25), (1, .50, .05), (.9, .06, .01))):
        q = K.pbr("tll%d" % k, tuple(x * .5 for x in c), .3, emit=c, es=.05)
        K.prim("uv_sphere", "tl", q, TL, loc=(0, -.10, 1.48 + .22 * k), scale=(.085, .04, .085), segments=30, ring_count=18)
        lm.append(q.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
    K.light("AREA", (0, -5, 7), 900, (1, .80, .46), 4, (0, 6, 2)).visible_glossy = False
    K.light("AREA", (0, 8, 14), 1500, (.45, 1, .72), 6, (0, 12, 1)).visible_glossy = False
    WK = W.Dots(200, (.9, 1, .80), .5, "wk")
    A = np.random.default_rng(3).random((200, 4))

    def anim(t, lt, u):
        SE.tick(t)
        ps = []
        for i, (e, y0, x, d) in enumerate(SH):
            y = y0 - 3.4 * lt * d
            e.location = (x, y, SE.h(x, y, t) * .3)
            e.rotation_euler = (0, .008 * math.sin(lt + i), PI / 2 if d > 0 else -PI / 2)
            ps.append((x, y - d * 6.2 * 1.3, d))
        f = (lt * 1.1 + A[:, 0]) % 1
        i = np.arange(200) % 5
        P = np.array(ps)[i]
        sd = np.where(A[:, 1] > .5, 1, -1)
        WK.set(np.column_stack([P[:, 0] + sd * (.15 + 1.9 * f), P[:, 1] + P[:, 2] * 5 * f, .1 + .9 * A[:, 2] * 4 * f * (1 - f)]), (.03 + .06 * A[:, 3]) * (1 - f))
        M = mv(t)
        zi(T, t, z, None, (.35, -.35, 1.35, -1.4, .4), 1., brows=.3, yaw=.2, blink=lt - 1.4)
        sit(M, z, (-.55, 0, .05), -.15)
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(math.sin(lt * 2.2), .6), wide=1., brow=.7, tilt=.10 * math.sin(lt * 2.2), arms=(1.8, 1.8), blink=9)
        sit(M, b, (.45, 0, .12), .15)
        TL.location.z = SE.h(1.55, 2.6, t)
        for k, e in enumerate(lm):
            e.default_value = 1.8 if k == 2 else .05
        cam((lerp(-1.2, 1.4, ease(u)), lerp(-4.2, -4.8, u), lerp(1.0, 2.9, u)), (.15, 4, lerp(1.8, 1.9, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_under(S, T):
    """And how does a whale hear another whale here? From below: three black hulls pass over us like a lid, their brass screws throw grey rough rings; on the left a whale sends its thin gold voice, half way it is swallowed by the grey; on the right the other one, a fin behind its eye: what?"""
    tk = D.deep(1.05, "jade", 220, ((-9, 9), (-4, 12), (-4, 4)))
    H1, H2 = D.Whale(.42, D.BLUE, 1, (-3.6, 4.4, -1.1), PI - .35), D.Whale(.42, D.BLUE, 2, (3.6, 4.4, -1.1), .35)
    SH = [freighter(.75, c, i, True) for i, c in enumerate(((.045, .13, .085), (.20, .060, .025), (.14, .12, .045)))]
    D.key(3.4, (0, 3, -.6))
    gm = K.pbr("grr", (.30, .32, .24), .8, emit=(.40, .46, .30), es=.32)
    RG = [K.prim("torus", "gr", gm, None, major_radius=1, minor_radius=.035, major_segments=60) for _ in range(18)]
    VO = D.Voice(260)
    a = np.linspace(0, 1, 200)

    def anim(t, lt, u):
        tk(t)
        for i, (e, p) in enumerate(SH):
            e.location = (lerp(5.0, -6.0, u) + 4.6 * (i - 1), 5.0 + 1.6 * (i - 1), 2.35 + .05 * math.sin(lt + i))
            e.rotation_euler.z = .06 * (i - 1)
            p.rotation_euler.x = lt * 22
        bpy.context.view_layer.update()
        for i, r in enumerate(RG):
            c = SH[i % 3][1].matrix_world.translation
            f = (lt * .8 + (i // 3) / 6) % 1
            r.location = (c.x + .3, c.y, c.z - .1 - 2.4 * f)
            j = .06 * math.sin(lt * 50 + i)
            r.scale = (.2 + 1.5 * f + j, .2 + 1.2 * f - j, 1)
            r.rotation_euler = (.12 * math.sin(lt * 31 + i), .12 * math.cos(lt * 27 + i), 0)
        for i, H in enumerate((H1, H2)):
            H.bend(lt * 1.7 + i, .25)
            H.look(.2, .4, .1, .4 if i else 0)
        H2.E.rotation_euler = (0, .10 * math.sin(lt * 2.5), .35 + .15 * math.sin(lt * 1.6))
        VO.set(np.column_stack([lerp(-1.5, 1.5, a), 3.6 + 0 * a, -1.1 + 0 * a]), t, .16, .035, lambda q: math.exp(-(q / .34) ** 2) * (1 if q < seg(u, .1, .4) * 1.2 else 0), 16, 9)
        cam((lerp(-1.3, 1.2, ease(u)), lerp(-3.4, -4.0, u), lerp(-1.9, -1.1, u)), (0, 4, lerp(.35, .15, u)), 24, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_cans(S, T):
    """With great difficulty. Two whales with a telephone of two tins of beans and a string; the one speaks into the tin, the other holds the tin at its eye; a ship's anchor comes down between them and cuts the string: ping."""
    tk = D.deep(1.15, "jade", 180, ((-7, 7), (-3, 10), (-4, 4)))
    H1, H2 = D.Whale(.36, D.BLUE, 1, (-3.3, 2.6, 0), PI - .30), D.Whale(.36, D.FIN, 2, (3.3, 2.6, 0), .30)
    D.key(3.4, (0, 2, .1))
    B1, B2 = D.beans((0, 0, 0), 3.0, None, 1), D.beans((0, 0, 0), 3.0, None, 2)
    ST = [K.tube("str", [(0, 0, 0)] * 8, .012, D.CREAM()) for _ in range(2)]
    AN = K.empty("anc", (0, 1.7, 0))
    st = D.STEEL()
    K.tube("an", [(0, 0, 1.0), (0, 0, 0)], .075, st, AN)
    K.tube("an", [(-.55, 0, .35), (-.42, 0, .08), (0, 0, -.08), (.42, 0, .08), (.55, 0, .35)], .075, st, AN, [.4, 1, 1.3, 1, .4])
    K.tube("an", [(-.32, 0, .82), (.32, 0, .82)], .050, D.WOOD(), AN)
    for i in range(26):
        K.prim("torus", "an", st, AN, loc=(0, 0, 1.12 + .17 * i), rot=(PI / 2, 0, (i % 2) * PI / 2), major_radius=.075, minor_radius=.022, major_segments=20, minor_segments=8).scale.y = 1.4

    def anim(t, lt, u):
        tk(t)
        f = seg(u, .42, .56)
        c = f >= 1
        for i, H in enumerate((H1, H2)):
            H.bend(lt * 1.8 + i, .2)
            H.look(.4, 0, .0, .6 if c else 0)
            H.E.location.z = .06 * math.sin(lt * 1.5 + i * 2)
        AN.location.z = lerp(4.2, .0, f * f) - 2.6 * seg(u, .56, 1) ** 1.4
        AN.rotation_euler.y = .10 * math.sin(lt * 3)
        b1, b2 = Vector((-1.38, 2.05, -.10 + .05 * math.sin(lt * 1.5))), Vector((1.38, 2.05, .10 + .05 * math.sin(lt * 1.5 + 2)))
        B1.location, B1.rotation_euler = b1, (0, -PI / 2, .25)
        B2.location, B2.rotation_euler = b2, (0, PI / 2, -.25)
        g = seg(u, .56, .75)
        for k, (o, a, sg) in enumerate(((ST[0], b1, 1), (ST[1], b2, -1))):
            for i, bp in enumerate(o.data.splines[0].bezier_points):
                q = i / 7
                m = Vector((0, 2.0, -.02 + .05 * math.sin(lt * 23) * (1 - f)))
                s = a.lerp(m, q)
                if c:
                    s = a + Vector((sg * (q * .75 * (1 - g) + .18 * math.sin(q * 6) * g), 0, -(q * 1.15) * g + .12 * math.sin(q * 9 - lt * 8) * (1 - g)))
                bp.co = s + Vector((sg * .10 * (1 - q), 0, 0))
        cam((lerp(-1.0, 1.0, ease(u)), lerp(-3.8, -3.4, u), lerp(.7, .1, u)), (0, 2, lerp(.25, -.05, u)), 25, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_quiet(S, T):
    """And on days when the ships were few, the sea grew quiet... Early light: the freighters lie at anchor asleep, one behind the other, windows dark; the water between them smooth as glass; a gull walks over a still screw's shaft; the camera glides."""
    K.world((.10, .085, .040), 1)
    H_.gradient((0, 110, -45), (380, 160), [(0, (.03, .05, .03)), (.28, (.26, .17, .040)), (.33, (.98, .56, .13)), (.42, (.72, .50, .18)), (.60, (.20, .34, .20)), (1, (.03, .17, .14))], 1.)
    K.light("SUN", (-14, 30, 9), 2.4, (1, .66, .26), .05, (0, 0, 0))
    K.light("AREA", (4, -6, 9), 900, (.46, 1, .74), 5, (0, 6, 1)).visible_glossy = False
    SE = D.Sea(.05, (.020, .10, .075), x=90, y1=100)
    SH = [freighter(1.2, c, i + 3)[0] for i, c in enumerate(((.045, .13, .085), (.20, .060, .025), (.14, .12, .045), (.045, .11, .070)))]
    for e, (x, y, r) in zip(SH, ((-4.5, 13, .30), (6.5, 22, .22), (-9, 34, .3), (8, 47, .26))):
        e.location, e.rotation_euler.z = (x, y, 0), r
    bpy.data.materials["shw"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .04
    BY = D.buoy()
    GU = H_.gull((0, 0, 0), 1.6, .4)

    def anim(t, lt, u):
        SE.tick(t * .4)
        BY[0].location = (1.7, 3.2, .0 + .02 * math.sin(lt))
        BY[0].scale = (.7,) * 3
        GU[0].location = (1.7, 3.0, 1.62)
        for i, e in enumerate(SH):
            e.location.z = .02 * math.sin(lt * .8 + i)
        cam((lerp(-3.2, 1.0, ease(u)), lerp(-5.5, -3.4, u), lerp(1.2, 2.3, u)), (lerp(-.6, 1.0, u), 9, lerp(1.6, 1.5, u)), 24, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_peek(S, T):
    """And what happened? Burghi's head hangs upside down through the skin of the water, with a big round diving mask, a straw as a snorkel, and asks us."""
    tk = D.deep(1.15, "gold", 200, ((-5, 5), (-2, 10), (-3, 3)))
    n = 80
    X, Y = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-2, 26, n))
    CE = K.mesh("cei", np.column_stack([X.ravel(), Y.ravel(), 0 * X.ravel()]).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("ceil", (.10, .16, .06), .08, emit=(1, .66, .20), es=.16, coat=1., alpha=.85, bump=.5, bscale=1.8), None)
    b = D.burghi()
    H = bpy.data.objects["b_head"]
    K.prim("torus", "mas", D.REDB(), H, loc=(0, -.36, .25), rot=(PI / 2, 0, 0), major_radius=.33, minor_radius=.036, major_segments=70)
    K.prim("uv_sphere", "mas", K.pbr("msg", (.7, 1, .85), .02, coat=1., alpha=.08), H, loc=(0, -.37, .25), scale=(.32, .05, .32), segments=50, ring_count=24)
    D.key(2.4, (0, .5, .6))
    BB = W.Dots(30, (1, .9, .62), .6, "bub")

    def anim(t, lt, u):
        tk(t)
        w = 1.75 + .06 * np.sin(1.3 * X + 1.1 * t) + .05 * np.sin(1.9 * Y - .8 * X + 1.6 * t)
        CE.data.vertices.foreach_set("co", np.column_stack([X.ravel(), Y.ravel(), w.ravel()]).astype(np.float32).ravel())
        CE.data.update()
        k = ease(seg(u, 0, .25))
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 2.2), .3), wide=1., brow=.6, yaw=.3 * math.sin(lt * 1.6), arms=(2.0, 2.0), blink=9)
        b.rotation_euler, b.location = (PI, 0, PI + .15 * math.sin(lt * 1.2)), (0, .7, lerp(3.4, 1.98, k))
        BB.set([(.3 * math.sin(i * 2.3), .5 + .2 * math.cos(i * 1.9), .9 + .85 * ((lt * .7 + i / 30) % 1)) for i in range(30)], .013 * k)
        cam((lerp(-.9, .5, ease(u)), lerp(-2.4, -2.0, u), lerp(.2, .6, u)), (0, .6, lerp(.98, .90, u)), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_spa(S, T):
    """The whales grew quiet too! Their stress went down. A whale on its back in green gold light with two slices of cucumber on its eyes and a towel round its head; small fish polish its belly; a calf falls asleep on its fin; a long sigh of bubbles."""
    tk = D.deep(1.35, "gold", 200, ((-7, 7), (-3, 10), (-3, 5)))
    H = D.Whale(.80, D.BLUE, 1, (.9, 3.4, -.3), .12)
    C_ = D.Whale(.20, D.FIN, 2, (1.7, 1.35, .28), .35)
    D.key(4.0, (0, 2, .3))
    cu, cr = R.mat("cuc", (.42, .62, .20), .4, coat=.8), R.mat("cur", (.04, .22, .03), .5)
    e1 = H.eye(-1)
    for k, (x, y, z) in enumerate(((e1[0], e1[1] - .22, e1[2]),)):
        g = K.empty("cc", (x, y, z), H.E)
        K.prim("cylinder", "cu", cu, g, rot=(PI / 2, 0, 0), radius=.30, depth=.07, vertices=50)
        K.prim("torus", "cu", cr, g, rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.035, major_segments=50)
        for i in range(7):
            a = i * 2 * PI / 7
            K.prim("uv_sphere", "cu", D.CREAM(), g, loc=(.16 * math.cos(a), -.04, .16 * math.sin(a)), scale=(.022, .012, .05), rot=(0, -a + PI / 2, 0), segments=12, ring_count=8)
    tw = R.mat("twm", (.80, .72, .48), 1., bump=.7, bscale=30, col2=(.10, .34, .16), cscale=1.6)
    TW = K.empty("tw", (-4.1, 0, .55), H.E)
    for i in range(4):
        o = K.prim("torus", "tw", tw, TW, loc=(.05 * i, 0, .10 * i), rot=(0, .25, 0), major_radius=.62 - .13 * i, minor_radius=.17, major_segments=60, minor_segments=20)
    q = random.Random(5)
    FI = []
    for i in range(12):
        e = K.empty("fis", (0, 0, 0))
        m = R.mat("ff%d" % (i % 2), ((.70, .24, .02), (.72, .50, .06))[i % 2], .4, coat=.8)
        K.prim("uv_sphere", "fi", m, e, scale=(.13, .04, .075), segments=26, ring_count=16)
        K.mesh("fi", [(.10, 0, 0), (.20, 0, .07), (.17, 0, 0), (.20, 0, -.07)], [(0, 1, 2), (0, 2, 3)], m, e).modifiers.new("t", "SOLIDIFY").thickness = .01
        K.prim("uv_sphere", "fi", D.BLACK(), e, loc=(-.085, -.034, .02), radius=.014, segments=12, ring_count=8)
        FI.append((e, q.uniform(-1.6, 2.6), q.uniform(0, 6)))
    BB = W.Dots(50, (1, .9, .62), .6, "bub")

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 1.1)
        H.bend(lt * .8, .12)
        H.E.location.z = -.3 + .08 * s
        H.E.scale = (.80, .80 * (1 + .02 * s), .80 * (1 + .03 * s))
        C_.bend(lt * 1.0, .10)
        C_.look(0, 0, lerp(.4, 1, seg(u, .2, .5)))
        C_.E.location.z = .10 + .10 * s
        for e, x, p in FI:
            e.location = (x + .15 * math.sin(lt * 2 + p), 2.55 + .10 * math.sin(p), -.62 + .10 * math.sin(p * 2) + .05 * math.sin(lt * 9 + p))
            e.rotation_euler = (0, -.2, .5 * math.sin(lt * 8 + p) * .4)
        f = [(lt * .35 + i / 50) % 1 for i in range(50)]
        k = seg(u, .45, .55)
        BB.set([(-1.9 + .5 * f[i] * math.sin(i * 2.4), 2.6 + .3 * math.cos(i), .5 + 2.2 * f[i]) for i in range(50)], [k * (.02 + .03 * f[i]) for i in range(50)])
        cam((lerp(-2.8, .2, ease(u)), lerp(-3.4, -3.9, u), lerp(.9, .5, u)), (lerp(-1.3, -.3, u), 2.6, .10), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_floors(S, T):
    """We are the annoying neighbours! A doll's house of two floors: above, dry, lit, full of noise: a ship's engine, a drum, Burghi with two lids as cymbals dancing; below, the sea like a flat: a whale in a night cap with a broom that knocks on the ceiling."""
    K.world((.034, .040, .020), 1)
    H_.gradient((0, 14, -10), (60, 30), [(0, (.012, .040, .032)), (.5, (.05, .15, .10)), (1, (.02, .09, .075))], .9)
    HO = K.empty("ho", (0, 1.4, 0))
    wd, w1 = D.WOOD(), R.mat("dow", (.55, .33, .10), .8, bump=.3, bscale=14)
    w2 = R.mat("dow2", (.040, .22, .15), .8, bump=.2, bscale=6)
    for z, m in ((1.25, w1), (-1.05, w2)):
        K.prim("cube", "ho", m, HO, loc=(0, 1.15, z), scale=(2.35, .05, 1.08), size=2)
        for s in (-1, 1):
            K.prim("cube", "ho", m, HO, loc=(s * 2.38, 0, z), scale=(.05, 1.12, 1.08), size=2)
    for z in (2.38, .10, -2.18):
        K.prim("cube", "ho", wd, HO, loc=(0, 0, z), scale=(2.48, 1.20, .075), size=2, bevel=.02)
    b = D.burghi()
    CY = []
    for s in (-1, 1):
        e = K.empty("cy", (0, 0, 0))
        V.lathe("cy", [(.03, .05), (.06, .02), (.24, 0), (.245, -.008), (.06, .008), (0, .02)], D.BRASS(), e, n=60)
        CY.append((e, s))
    EN = K.empty("en", (-1.35, .35, .18), HO)
    ru = R.mat("rus", (.24, .095, .030), .85, .3, bump=.7, bscale=14, col2=(.10, .11, .070), cscale=4)
    K.prim("cube", "en", ru, EN, loc=(0, 0, .40), scale=(.42, .32, .40), size=2, bevel=.04)
    PI_ = [K.prim("cylinder", "en", D.STEEL(), EN, loc=(-.25 + .25 * i, 0, .9), radius=.09, depth=.34, vertices=30, bevel=.01) for i in range(3)]
    DR = K.empty("dr", (1.45, .3, .18), HO)
    K.prim("cylinder", "dr", D.REDB(), DR, loc=(0, 0, .28), radius=.36, depth=.52, vertices=60, bevel=.01)
    K.prim("cylinder", "dr", D.CREAM(), DR, loc=(0, 0, .55), radius=.35, depth=.03, vertices=60)
    SK = [K.tube("dr", [(0, 0, 0), (.02, 0, .55)], .020, wd, DR) for _ in range(2)]
    l = K.light("POINT", (0, .5, 2.05), 75, (1, .66, .26), .12)
    l.visible_glossy = False
    K.light("AREA", (0, -.4, -.3), 34, (.45, 1, .66), 1.0, (0, 1.6, -1.6)).visible_glossy = False
    K.light("AREA", (-2.6, -3.6, 1.8), 170, (1, .78, .46), 1.6, (0, 1, 0)).visible_glossy = False
    K.light("AREA", (2.8, -3.4, -.6), 120, (.45, 1, .68), 1.5, (0, 1, -.8)).visible_glossy = False
    H = D.Whale(.36, D.BLUE, 1, (.75, 1.45, -1.18), .12)
    NC = K.empty("nc", (-4.5, 0, .62), H.E)
    V.lathe("nc", [(.80, .0), (.84, .08), (.70, .40), (.34, .85), (.10, 1.25), (0, 1.3)], R.mat("ncp", (.62, .36, .05), .9, bump=.7, bscale=20), NC, n=50, sy=.9)
    K.prim("uv_sphere", "nc", D.CREAM(), NC, loc=(0, 0, 1.35), radius=.17, segments=24, ring_count=14)
    BR = K.empty("br", (-1.55, .95, -1.1))
    K.tube("br", [(0, 0, -.75), (0, 0, .72)], .028, wd, BR)
    K.prim("cube", "br", wd, BR, loc=(0, 0, .76), scale=(.17, .05, .05), size=2, bevel=.015)
    for i in range(12):
        K.tube("br", [(-.15 + .027 * i, 0, .78), (-.17 + .031 * i, 0, .98)], .012, D.MUST(), BR)
    DU = W.Dots(60, (1, .82, .50), .4, "dus")
    A = np.random.default_rng(3).random((60, 3))

    def anim(t, lt, u):
        r = 2.4
        s = math.sin(lt * r * 2 * PI)
        j = abs(math.sin(lt * r * PI))
        for i, p in enumerate(PI_):
            p.location.z = .9 + .11 * math.sin(lt * 18 + i * 2.1)
        EN.rotation_euler.y = .02 * math.sin(lt * 60)
        for i, o in enumerate(SK):
            o.location = (-.12 + .24 * i, -.10, .60 + .12 * max(0, math.sin(lt * 13 + i * PI)))
            o.rotation_euler = (.5, (-.6 if i else .6), 0)
        bu(T, t, lt, b, .05 + .12 * math.sin(lt * r * PI), 1.55, .3 * math.sin(lt * r * PI), z=.19 + .12 * j, look=(.2, .2), wide=.4, brow=.9, tilt=.14 * math.sin(lt * r * PI), arms=(1.65, 1.65), blink=lt - 1.4)
        bpy.context.view_layer.update()
        o_ = b.matrix_world @ Vector((0, -.55, .95))
        w = .08 + .34 * abs(math.cos(lt * r * PI))
        for e, sd in CY:
            e.location = o_ + Vector((sd * w, 0, .10 * math.cos(lt * r * PI)))
            e.rotation_euler = (0, sd * PI / 2, 0)
        k = max(0, math.sin(lt * 9)) ** 2
        BR.location.z = -1.02 + .16 * k
        H.bend(lt * 2, .06)
        H.look(-.2, .9, .25)
        H.E.location.z = -1.18 + .03 * k
        f = (lt * 1.2 + A[:, 2]) % 1
        DU.set(np.column_stack([-1.75 + .5 * A[:, 0], .7 + .5 * A[:, 1], -.02 - .9 * f]), .010 * (1 - f))
        cam((lerp(-1.4, 1.1, ease(u)), lerp(-5.8, -5.2, u), lerp(.7, .1, u)), (0, 1.3, lerp(.35, -.05, u)), 27, roll=lerp(-.05, .05, u) + .004 * s)
        return {}
    return anim


def s_off(S, T):
    """Switch the engine off, Burghi; let us listen. Burghi turns a red key; the motor coughs, spits a last ring of smoke, is still; the circles in the water run out, the sea becomes a mirror, the stars lie in it; the camera goes up and back until the boat hangs among stars."""
    import f1601_phone as F1
    SE = F1.night(.10, (-7, 15))
    E, b, z, mv, m, sit = crew2(SE)
    D.key(1.2, (0, .3, .9))
    RG = K.prim("torus", "smk", K.pbr("smk", (.62, .55, .38), 1., alpha=.45, sss=.3), None, major_radius=1, minor_radius=.24, major_segments=50, minor_segments=18)
    WR = [K.prim("torus", "wr", K.pbr("wrm", (.4, .6, .4), .2, emit=(.6, 1, .65), es=.16), None, major_radius=1, minor_radius=.010, major_segments=100) for _ in range(5)]

    def anim(t, lt, u):
        o = seg(u, .22, .40)
        SE.tick(t * .5)
        M = mv(t * .5)
        m.rotation_euler.y = .03 * math.sin(lt * 70) * (1 - o)
        zi(T, t, z, None, (-.28, -.40, 1.42, -1.4, .3), 1., brows=.1, yaw=-.35, blink=lt - 1.2)
        sit(M, z, (.50, .10, .05), .10)
        k = ease(seg(u, .06, .2)) * (1 - ease(seg(u, .3, .45)))
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(-.7 * k, -.4 * k), wide=.3 + .3 * o, brow=.2, tilt=-.06 * k, arms=(1.0 + .8 * k, 1.0), blink=lt - 1.9)
        sit(M, b, (-.62, -.02, .12), lerp(-.7, .1, o))
        p = E.matrix_world @ Vector((-1.5, 0, .75))
        f = seg(u, .24, .8)
        s = (.05 + .26 * f) * (0 < f < 1) + 1e-4
        RG.location, RG.scale = p + Vector((-.2 * f, 0, 1.3 * f)), (s, s, s * .8)
        for i, r in enumerate(WR):
            g = (lt * .35 + i / 5) % 1
            r.location = (-1.42, .4, SE.h(-1.42, .4, t * .5) + .02)
            s = (.2 + 3.4 * g) * (1 if u < .22 + .75 * g else 0) + 1e-4
            r.scale = (s, s, 1 - g)
        k = ease(seg(u, .25, 1))
        cam((lerp(-1.7, .5, k), lerp(-3.0, -7.5, k), lerp(1.2, 4.6, k)), (lerp(-.5, 0, k), lerp(.3, 1.4, k), lerp(.85, .6, k)), 27, roll=lerp(-.05, .03, u))
        return {}
    return anim
