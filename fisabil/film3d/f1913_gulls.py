"""FILM 19, scene 13: smugglers with wings.

Lines: 0 B we closed the case! No belly gets in after today! | 1 Z too late, Burghi; look above you | (hundreds of gulls) 2 B birds! Hundreds of flying bellies! | 3 Z the scientists thought that most plants arrive with the wind or the sea | 4 B and that is right! Rashad arrived swimming! | 5 Z but in 2025 a study said: the birds carried most of them! |
6 B carried them in suitcases? | 7 Z in their bellies! With the trick of the tomatoes! | (plop on the cap) 8 B Ziad... what is this on my cap? | 9 Z this is fertilizer! With it the black rock became a green meadow | 10 B the most beautiful dirt I have seen in my life! | 11 Z and until now seventy-eight kinds have arrived; and all without a passport!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
SOURCES = [(3, 3, "Ecology Letters 2025"), (5, 5, "Ecology Letters 2025"), (7, 7, "Ecology Letters 2025"), (9, 9, "All About Birds"), (11, 11, "Ecology Letters 2025")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_closed)), dict(t0=w(1) - .3, f=live(s_above)), dict(t0=e(1) + .25, f=live(s_sky)), dict(t0=w(2) - .3, f=live(s_xray)), dict(t0=w(3) - .3, f=live(s_race)), dict(t0=w(4) - .3, f=live(s_swim)), dict(t0=w(5) - .3, f=live(s_balance)),
            dict(t0=w(6) - .3, f=live(s_cases)), dict(t0=w(7) - .3, f=live(s_belly)), dict(t0=e(7) + .2, f=live(s_plop)), dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_meadow)), dict(t0=w(10) - .3, f=live(s_kiss)), dict(t0=w(11) - .3, f=live(s_garden))]


def gull(loc=(0, 0, 0), s=1., belly=False):
    """One big gull from near, faces -y, wings spread (2.2 wide). belly=True: a round window in the breast with seeds. Returns (E, wings, head, seeds)."""
    E = K.empty("gb", loc)
    E.scale = (s,) * 3
    w, g, bk, o = K.pbr("gbw", (.88, .85, .70), .75, bump=.25, bscale=26, sss=.05), K.pbr("gbg", (.20, .21, .17), .7, bump=.35, bscale=20), A.BLACK(), R.mat("gbo", (.90, .40, .025), .35, coat=.4)
    K.prim("uv_sphere", "gb", w, E, loc=(0, .08, 0), rot=(.12, 0, 0), scale=(.27, .50, .27), segments=60, ring_count=36)
    K.mesh("gb", [(0, .45, .04), (.16, .82, .02), (0, .90, .02), (-.16, .82, .02)], [(0, 1, 2, 3)], w, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .03
    WG = []
    for q in (-1, 1):
        e = K.empty("gw", (q * .20, -.02, .12), E)
        for m, a, d in ((g, 1., 0), (bk, .28, .72)):
            V_, F_ = [], []
            n = 14
            for i in range(n + 1):
                f = d + a * i / n
                c = .30 * (1 - f ** 2.2) + .035
                xx = f * 1.15
                yy = -.12 * math.sin(f * PI) + .22 * f * f
                zz = .10 * math.sin(f * PI * .8)
                V_ += [(q * xx, yy - c * .45, zz), (q * xx, yy, zz + .025 * (1 - f)), (q * xx, yy + c, zz - .01)]
            for i in range(n):
                for j in range(2):
                    F_.append((3 * i + j, 3 * i + j + 1, 3 * i + 4 + j, 3 * i + 3 + j))
            K.mesh("gw", V_, F_, m, e).modifiers.new("t", "SOLIDIFY").thickness = .03 if m is g else .034
        WG.append((e, q))
    H = K.empty("gh", (0, -.46, .16), E)
    K.prim("uv_sphere", "gb", w, H, loc=(0, .10, -.06), rot=(-.6, 0, 0), scale=(.15, .20, .15), segments=40, ring_count=24)
    K.prim("uv_sphere", "gb", w, H, scale=(.155, .165, .15), segments=44, ring_count=26)
    U = K.empty("gu", (0, -.13, -.01), H)
    D_ = K.empty("gd", (0, -.13, -.03), H)
    K.prim("cone", "gb", o, U, loc=(0, -.11, .015), rot=(PI / 2, 0, 0), scale=(.75, 1, 1), radius1=.055, radius2=.012, depth=.24, vertices=24)
    K.prim("uv_sphere", "gb", o, U, loc=(0, -.225, .0), scale=(.018, .026, .030), segments=18, ring_count=12)
    K.prim("cone", "gb", o, D_, loc=(0, -.09, -.005), rot=(PI / 2, 0, 0), scale=(.7, 1, 1), radius1=.040, radius2=.008, depth=.19, vertices=24)
    K.prim("uv_sphere", "gb", I.VERM(), D_, loc=(0, -.12, -.022), scale=(.014, .022, .012), segments=16, ring_count=10)
    PP = []
    for q in (-1, 1):
        K.prim("uv_sphere", "gb", A.CREAM(), H, loc=(q * .085, -.105, .065), scale=(.052, .040, .056), segments=26, ring_count=16)
        PP.append(K.prim("uv_sphere", "gb", bk, H, loc=(q * .088, -.140, .065), scale=(.022, .014, .026), segments=20, ring_count=12))
        K.tube("gb", [(q * .07, .12, -.20), (q * .075, .30, -.24), (q * .08, .42, -.22)], .020, o, E)
    SE = []
    if belly:
        K.prim("cylinder", "gb", K.pbr("glb", (.95, .58, .20), .5, emit=(1, .50, .12), es=.55), E, loc=(0, -.02, -.262), rot=(.22, 0, 0), radius=.185, depth=.03, vertices=60)
        K.prim("torus", "gb", I.GOLD(), E, loc=(0, -.025, -.278), rot=(.22, 0, 0), major_radius=.19, minor_radius=.018, major_segments=60)
        q = random.Random(4)
        for i in range(9):
            a, r = i * 2.4, .13 * math.sqrt((i + .5) / 9)
            SE.append((K.prim("uv_sphere", "gs", (I.GREEN, I.VERM, A.LEATH)[i % 3](), E, scale=(.026, .020, .036), segments=18, ring_count=12), a, r))
    return E, WG, H, SE, (U, D_, PP)


def fold(WG, k=1.):
    """Wings laid along the back (k = 1) or open (0)."""
    for e, q in WG:
        e.rotation_euler = (1.0 * k, -q * .12 * k, q * 1.46 * k)
        e.scale = (1 - .30 * k, 1 - .15 * k, 1)


def flap(WG, t, k=1., f=7.):
    for e, q in WG:
        e.rotation_euler.y = -q * (.10 + .55 * k * math.sin(t * f))


def s_closed(S, T):
    """We closed the case! No belly gets in after today! Burghi in front of the barrier, which is now only a metre long; a new sign on it: a belly, crossed out; he shuts a thick file with a bang, dust; two shadows glide over the ground."""
    h = I.lava(look="sea", k=1.6, seed=101, amp=.05, clear=2.2)
    B = I.Barrier((.45, 1.75, h(.45, 1.75)), 1.0, rot=0., h=1.0, broken=True)
    SG = K.empty("sg", (1.0, 1.66, h(.9, 1.7) + .92))
    K.prim("cylinder", "sg", A.CREAM(), SG, rot=(PI / 2, 0, 0), radius=.27, depth=.025, vertices=70, bevel=.006)
    K.prim("torus", "sg", I.VERM(), SG, loc=(0, -.015, 0), rot=(PI / 2, 0, 0), major_radius=.245, minor_radius=.026, major_segments=70)
    K.prim("uv_sphere", "sg", R.mat("bly", (.55, .28, .12), .7), SG, loc=(0, -.02, -.01), scale=(.14, .02, .15), segments=40, ring_count=24)
    K.prim("uv_sphere", "sg", A.BLACK(), SG, loc=(0, -.042, -.03), scale=(.016, .006, .020), segments=16, ring_count=10)
    K.tube("sg", [(-.17, -.05, .17), (.17, -.05, -.17)], .022, I.VERM(), SG)
    b = I.burghi()
    FI = [K.prim("cube", "fi", I.OFFI(), None, scale=(.15, .012, .19), size=2, bevel=.006) for _ in range(2)]
    PG = K.prim("cube", "fp", A.PAPER(), None, scale=(.14, .03, .18), size=2)
    DU = W.Dots(500, (.70, .64, .44), .15, "du")
    d = np.random.default_rng(3).random((500, 5))
    G = I.Gulls(3, lambda i, t: (-3 + 1.9 * ((t * .9 + i * 1.3) % 4), 1.0 + .5 * i, 5.4, PI / 2), 2.2)
    I.key(1.45, (0, 1.6, 1.2))

    def anim(t, lt, u):
        G.act(lt)
        k = seg(u, .24, .30)
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, -.32, 1.35, .15, z=h(-.3, 1.35) + .03, look=(-.1, .1), wide=.3, brow=-.6, tilt=.06 * s, nod=.03, arms=(1.55, 1.55), blink=lt - 1.5)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        m_ = (a + c) / 2 + Vector((0, -.08, .10))
        for q, o in zip((-1, 1), FI):
            o.location, o.rotation_euler = m_ + Vector((q * .15 * (1 - k), -.03 * q * k, 0)), (-.2, 0, q * .45 * (1 - k) + .15)
        PG.location, PG.rotation_euler = m_, (-.2, 0, .15)
        g = np.clip((u - .28) * 3 - .2 * d[:, 0], 0, 1)
        an = 6.283 * d[:, 1]
        DU.set(np.column_stack([m_.x + (.12 + .55 * g * d[:, 2]) * np.cos(an), m_.y - .1 - .2 * g, m_.z + (.15 + .5 * g * d[:, 3]) * np.sin(an)]), (.003 + .009 * d[:, 4]) * (g > 0) * (1 - g) + 1e-5)
        cam((lerp(.85, -.45, ease(u)), lerp(-1.15, -.90, u), lerp(1.10, 1.25, u)), (.10, 1.5, lerp(1.02, 1.05, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_above(S, T):
    """Too late, Burghi; look above you. From high up: Ziad points straight up at us, Burghi tips his head back slowly; the shadows of wings slide over both, more and more."""
    h = I.lava(look="sea", k=1.6, seed=102, amp=.06, clear=2, up=None)
    z = I.ziad((-.45, 1.6, h(-.45, 1.6) + .01), .15)
    b = I.burghi()
    G = I.Gulls(9, lambda i, t: (-3.2 + ((t * 1.1 + i * .77) % 6.4), .4 + .32 * i, 3.6 + .3 * math.sin(i * 2), PI / 2), 1.1)
    I.key(1.5, (0, 1.6, 1.4))

    def anim(t, lt, u):
        G.act(lt)
        s = math.sin(lt * 2)
        k = ease(seg(u, .35, .75))
        zi(T, t, z, (.24, -.20, 1.86 + .02 * s, -2.0, .2), (-.40, -.28, 1.16 + .03 * s, -1.1, .4), ease(seg(u, .05, .22)), yaw=.10, pitch=-.42 * ease(seg(u, .1, .3)), brows=.5, blink=lt - 1.1)
        bu(T, t, lt, b, .52, 1.65, -.2, z=h(.5, 1.6) + .03, look=(-.2, .9 * k), wide=.4 + .8 * k, brow=.8 * k, nod=-.48 * k, tilt=.05 * s, arms=(1.1, 1.1), blink=lt - 1.7)
        cam((lerp(-.55, .45, ease(u)), lerp(-.55, -.25, u), lerp(2.35, 3.0, u)), (.03, 1.6, lerp(1.10, 1.0, u)), 23, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_sky(S, T):
    """Hundreds of gulls turn in a great white wheel over the island; the camera lies on the ground and turns with them."""
    h = I.lava(look="sea", k=1.7, seed=103, amp=.10, clear=0)
    G = I.Gulls(130, I.circle(130, (0, 9, 7.5), (1.5, 8), 3.2, .55, 4), 1.25)
    I.key(1.4, (0, 3, 1))

    def anim(t, lt, u):
        G.act(lt)
        cam((lerp(-.5, .5, u), -.6, .45), (lerp(-.9, .9, ease(u)), 5, lerp(2.4, 3.6, u)), 16, roll=lerp(-.20, .20, u))
        return {}
    return anim


def s_xray(S, T):
    """Birds! Hundreds of flying bellies! In Burghi's idea every gull has a round lit window in the belly like a plane, seeds with safety belts inside; they cross right over us; he ducks under his cap."""
    I.air("lemon", 1.35)
    I.lava(seed=104, amp=.08, clear=2)
    GB = [gull((0, 0, 0), s, True) for s in (1.15, .9, .8)]
    b = I.burghi()
    I.key(1.5, (0, 2, 1.4))
    K.light("AREA", (0, 1.5, .3), 40, (1, .84, .5), 2, (0, 2, 3)).visible_glossy = False

    def anim(t, lt, u):
        for i, (E, WG, H, SE, _) in enumerate(GB):
            x0, y, z_ = ((-.55, 1.8, 2.15), (1.25, 2.9, 2.65), (-1.9, 3.6, 2.8))[i]
            E.location = (x0 + (-.5 + 1.0 * u) * (.7 + .2 * i), y + .8 - 1.5 * u, z_ + .06 * math.sin(lt * 5 + i))
            E.rotation_euler = (-.30 + .05 * math.sin(lt * 5 + i), .10 * math.sin(lt * 1.5 + i), .25 - .2 * i)
            flap(WG, lt + i * .3, .8, 6.2)
            for o, a, r in SE:
                q = a + .3 * math.sin(lt * 3 + a)
                o.location = (r * math.cos(q), -.03 + r * math.sin(q), -.292 - .05 * r * math.sin(q) - .012 * abs(math.sin(lt * 9 + a)))
                o.rotation_euler = (1.2, a, 0)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, .15, 1.25, -.1, z=.03, look=(-.3, .9), wide=1.2, brow=.9, nod=-.30, tilt=.05 * s, arms=(2.5 + .1 * s, 2.5 - .1 * s), blink=lt - 1.3)
        cam((lerp(.65, -.45, ease(u)), lerp(-.75, -.60, u), lerp(.70, .62, u)), (.0, 1.6, lerp(1.62, 1.70, u)), 19, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_race(S, T):
    """The scientists thought that most plants arrive with the wind or the sea. Two ways to the island as a harbour race: on the left a seed under a dandelion parachute in the wind, on the right a seed on a little log boat with a leaf sail; Ziad fires no pistol: he waves a green flag."""
    tick, sh = I.sea(.13, look="lemon", k=1.45, w=16)
    IS = K.terrain("is", I.LAVA(), (30, 12), 170, lambda x, y: 2.9 * math.exp(-((x + 3) ** 2 + y * y) / 8) + 2.3 * math.exp(-((x - 3.6) ** 2 + y * y) / 9) + .3 * K.fbm(x, y, 3, 4) * math.exp(-(x * x + y * y) / 60) - .5, None)
    IS.location = (0, 22, 0)
    M.chunk(None, 1.1, 3, I.LAVA(), .24, 5).location = (-.95, 2.3, -.20)
    z = I.ziad((-.95, 2.25, .07), .35)
    FL = M.sheet("fl", 14, 8, lambda a, b: (0, 0, 0), I.OFFI(), None)
    PO = K.tube("fp", [(0, 0, -.4), (0, 0, .62)], .014, A.WOOD(), None)

    def sd(sc):
        e = K.empty("sd", (0, 0, 0))
        m = R.mat("sdm", (.62, .36, .09), .7, bump=.7, bscale=60)
        K.prim("uv_sphere", "sd", m, e, scale=(.12 * sc, .10 * sc, .17 * sc), segments=34, ring_count=20)
        for q in (-1, 1):
            K.prim("uv_sphere", "sd", A.CREAM(), e, loc=(q * .045 * sc, -.088 * sc, .04 * sc), scale=(.038 * sc, .022 * sc, .044 * sc), segments=18, ring_count=12)
            K.prim("uv_sphere", "sd", A.BLACK(), e, loc=(q * .045 * sc, -.106 * sc, .04 * sc), scale=(.016 * sc, .010 * sc, .020 * sc), segments=14, ring_count=8)
        return e
    S1, S2 = sd(1.5), sd(1.5)
    for i in range(34):
        a, q = i * 2.4, .25 + 1.0 * (i % 6) / 6
        p = (.62 * math.sin(q) * math.cos(a), .62 * math.sin(q) * math.sin(a), .55 + .62 * math.cos(q))
        K.tube("dd", [(0, 0, .55), p], .006, A.CREAM(), S1)
        for k in range(5):
            b_ = k * 1.257
            K.tube("dd", [p, (p[0] * 1.12 + .06 * math.cos(b_), p[1] * 1.12 + .06 * math.sin(b_), p[2] + .07)], .0045, A.CREAM(), S1)
    K.tube("dd", [(0, 0, .2), (0, 0, .56)], .010, A.WOOD(), S1)
    BT = K.empty("bt", (0, 0, 0))
    K.prim("cylinder", "bt", A.WOOD(), BT, rot=(0, PI / 2, 0), radius=.17, depth=1.15, vertices=40, bevel=.02)
    K.tube("bt", [(.10, 0, .1), (.10, 0, 1.15)], .018, A.WOOD(), BT)
    LS = M.sheet("ls", 12, 12, lambda a, b: (0, 0, 0), I.GREEN(), BT)
    a_, b_ = np.meshgrid(np.linspace(0, 1, 12), np.linspace(-1, 1, 12))
    I.key(1.5, (0, 3, 1.4))
    A_, B_ = np.meshgrid(np.linspace(0, .52, 14), np.linspace(0, .36, 8))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 3.2)
        zi(T, t, z, (.46, -.20, 1.52 + .10 * s, -1.6, .4), (-.40, -.26, 1.12, -1.1, .4), 1., yaw=.45 - .5 * seg(u, .45, .6), brows=.4, blink=lt - 1.4)
        p = z.matrix_basis @ Vector((.47, -.25, 1.52 + .10 * s))
        PO.location, PO.rotation_euler = p, (0, .35 + .35 * s, 0)
        c, q = math.cos(.35 + .35 * s), math.sin(.35 + .35 * s)
        tp = p + Vector((.62 * q, 0, .62 * c))
        A.put(FL, np.column_stack([(tp.x + A_ * c - B_ * q).ravel(), (tp.y + .06 * np.sin(A_ * 9 - lt * 10) * (A_ / .3)).ravel(), (tp.z - A_ * q - B_ * c).ravel()]))
        S1.location = (lerp(-.45, .55, u) + .12 * math.sin(lt * 1.6), lerp(4.2, 5.6, u), 1.75 + .14 * math.sin(lt * 2.1))
        S1.rotation_euler = (.10 * math.sin(lt * 2), .16 * math.sin(lt * 1.6), 0)
        S1.scale = (.95,) * 3
        x, y = lerp(1.05, 1.9, u), lerp(3.5, 5.0, u)
        BT.location = (x, y, sh(x, y, t) + .07)
        BT.rotation_euler = (.12 * math.sin(lt * 2.2), .10 * math.sin(lt * 1.9), .5)
        S2.location = BT.location + Vector((-.22, -.08, .33))
        S2.rotation_euler = (0, .10 * math.sin(lt * 1.9), 0)
        w_ = .36 * np.sin(PI * np.clip(a_, 0, 1)) ** .8
        A.put(LS, np.column_stack([(.10 + b_ * w_).ravel(), (-.12 * np.sin(PI * a_) * (1 - b_ ** 2) - .03).ravel(), (.32 + .82 * a_).ravel()]))
        cam((lerp(-1.3, 1.0, ease(u)), lerp(-1.4, -1.0, u), lerp(1.25, 1.45, u)), (lerp(-.05, .35, u), 3.4, lerp(1.20, 1.25, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_swim(S, T):
    """And that is right! Rashad arrived swimming! The sea-rocket plant in a striped swimming ring on the beach, small cap on; Burghi dries it with a towel, proud as a father at the pool."""
    h = I.lava(look="lemon", k=1.4, seed=105, amp=.05, clear=2)
    E, lv = I.sprout((-.38, 1.0, h(-.38, 1.0) + .20), 1.7, None, True)
    for i in range(10):
        a0 = i * PI / 5
        K.tube("rg", [(-.38 + .30 * math.cos(a0 + j * PI / 25), 1.0 + .30 * math.sin(a0 + j * PI / 25), h(-.38, 1.0) + .16) for j in range(6)], .085, (I.VERM, I.YEL)[i % 2](), None)
    CP = I.officer(None, .42)
    CP.location = (-.37, .98, h(-.38, 1.) + .575)
    b = I.burghi()
    TW = M.sheet("tw", 26, 12, lambda a, c: (0, 0, 0), R.mat("twl", (.80, .74, .52), .98, bump=1., bscale=90), None)
    a_, c_ = np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 1, 12))
    DR = W.Dots(160, (.60, .85, .62), .2, "dr")
    d = np.random.default_rng(3).random((160, 5))
    I.key(1.4, (0, 1, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 8)
        bu(T, t, lt, b, .28, 1.45, -.55, z=h(.3, 1.4) + .03, look=(-.7, -.4) if u < .6 else (-.1, .1), wide=.4, brow=.3, nod=.14 * (u < .6), tilt=.08 * math.sin(lt * 2.6), arms=(1.5 + .22 * s, 1.5 - .22 * s), blink=lt - 1.3)
        bpy.context.view_layer.update()
        p, q = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        X = p.x + (q.x - p.x) * a_
        Y = p.y + (q.y - p.y) * a_ - .10 - .14 * np.sin(PI * a_)
        Z = p.z + (q.z - p.z) * a_ - .10 * np.sin(PI * a_) - .42 * c_ + .02 * np.sin(a_ * 14 + lt * 9)
        A.put(TW, np.column_stack([X.ravel(), (Y + .05 * c_ * np.sin(a_ * 9 + lt * 8)).ravel(), Z.ravel()]))
        E.rotation_euler = (0, .07 * s, .3)
        CP.rotation_euler = (-.1, .12 + .07 * s, 0)
        g = (d[:, 0] + lt * 1.4) % 1
        a = 6.283 * d[:, 1]
        DR.set(np.column_stack([-.38 + (.2 + .5 * g) * np.cos(a), 1.0 + (.2 + .4 * g) * np.sin(a), .55 + .5 * g - 1.0 * g * g]), (.004 + .006 * d[:, 2]) * (g < .95) + 1e-5)
        cam((lerp(-1.0, .35, ease(u)), lerp(-.95, -.72, u), lerp(1.05, 1.20, u)), (-.03, 1.15, lerp(.86, .92, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_balance(S, T):
    """But in 2025 a study said: the birds carried most of them! A big wooden scale on the lava: in one pan the paper parachute and the little log boat; in the other a gull lands, thump: it goes down, the others fly off; Ziad ducks with a paper in his hand."""
    h = I.lava(look="sea", k=1.6, seed=106, amp=.05, clear=2.4)
    BS = K.empty("bs", (.55, 2.7, h(.5, 2.7)))
    K.prim("cylinder", "bs", A.WOOD(), BS, loc=(0, 0, .06), radius=.42, depth=.12, vertices=60, bevel=.02)
    K.tube("bs", [(0, 0, .1), (0, 0, 1.95)], .055, I.GOLD(), BS)
    K.prim("uv_sphere", "bs", I.GOLD(), BS, loc=(0, 0, 2.0), radius=.09, segments=30, ring_count=18)
    BM = K.empty("bm", (0, -.02, 1.88), BS)
    K.tube("bm", [(-1.25, 0, .03), (-.6, 0, .07), (0, 0, 0), (.6, 0, .07), (1.25, 0, .03)], .035, I.GOLD(), BM, [.8, 1, 1.4, 1, .8])
    PN = []
    for q in (-1, 1):
        e = K.empty("pn", (0, 0, 0))
        V.lathe("pn", [(0, 0), (.30, .02), (.44, .10), (.45, .11), (.43, .11), (.29, .035), (0, .015)], I.GOLD(), e, n=60)
        for j in range(3):
            a = j * 2.094 + .5
            K.tube("pn", [(.44 * math.cos(a), .44 * math.sin(a), .10), (0, 0, .85)], .008, A.BRASS(), e)
        PN.append((e, q))
    LB = K.empty("lb", (0, 0, 0))
    K.prim("cylinder", "lb", A.WOOD(), LB, loc=(-.10, -.05, .13), rot=(0, PI / 2, .3), radius=.10, depth=.45, vertices=30, bevel=.012)
    K.tube("lb", [(.15, .05, .05), (.17, .05, .45)], .009, A.CREAM(), LB)
    for i in range(18):
        a = i * 2.4
        K.tube("lb", [(.17, .05, .45), (.17 + .16 * math.cos(a), .05 + .16 * math.sin(a), .45 + .12 * (i % 3) / 2)], .005, A.CREAM(), LB)
    GE, WG, GH, _, (GU, GD, _) = gull((0, 0, 0), .85)
    z = I.ziad((-1.05, 1.95, h(-1.05, 1.95) + .01), .45)
    PP = K.prim("cube", "pp", A.PAPER(), None, scale=(.12, .004, .16), size=2)
    I.key(1.5, (0, 2.4, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        ld = seg(u, .28, .44)
        k = seg(u, .44, .52)
        a = lerp(-.13, .30, ease(k)) + .10 * math.exp(-max(0, u - .5) * 12) * math.sin(lt * 9) * (u > .5) + .015 * math.sin(lt * 2)
        BM.rotation_euler.y = a
        bpy.context.view_layer.update()
        for e, q in PN:
            p = BM.matrix_world @ Vector((q * 1.22, 0, .03))
            e.location = p + Vector((0, 0, -.88))
        g = max(0, u - .47) * 3
        LB.location = PN[0][0].location + Vector((-.6 * g, -.7 * g, 2.6 * g - 2.4 * g * g))
        LB.rotation_euler = (4 * g, 3 * g, 0)
        tp = PN[1][0].location + Vector((0, 0, .30))
        GE.location = Vector((3.2, 1.6, 3.4)).lerp(tp, ease(ld)) + Vector((0, 0, .25 * math.sin(PI * ld)))
        GE.rotation_euler = (-.25 * (1 - ease(ld)), 0, lerp(-1.1, -.15, ease(ld)))
        if ld < 1:
            flap(WG, lt, 1, 9)
        else:
            fold(WG, ease(seg(u, .44, .56)))
        m_ = abs(math.sin(lt * 8)) * (u > .62)
        GU.rotation_euler.x, GD.rotation_euler.x = -.15 * m_, .35 * m_
        up = seg(u, .50, .58)
        zi(T, t, z, (.44, -.30, 1.24 + .34 * up + .05 * s, -1.4, .7), (-.24, -.38, 1.20, .3, .1), 1., yaw=.35 - .5 * seg(u, .1, .2) + .5 * seg(u, .4, .5), brows=.3 + .6 * up, blink=lt - 1.2)
        PP.location, PP.rotation_euler = z.matrix_basis @ Vector((-.18, -.44, 1.28)), (-.5, 0, z.rotation_euler.z)
        cam((lerp(-1.25, .75, ease(u)), lerp(-1.25, -.95, u), lerp(1.35, 1.55, u)), (lerp(.05, .20, u), 2.4, lerp(1.25, 1.22, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_cases(S, T):
    """Carried them in suitcases? In Burghi's idea gulls arrive as travellers: a line of them walk out of the sky on a gangway with tiny suitcases, hats and one umbrella; he opens a case: grass springs out."""
    h = I.lava(look="lemon", k=1.4, seed=107, amp=.05, clear=2.2)
    b = I.burghi()
    GS = []
    for i in range(4):
        E, WG, H, _, (U, D_, PP) = gull((0, 0, 0), .62)
        fold(WG)
        for q in (-1, 1):
            K.tube("gl", [(q * .10, .05, -.24), (q * .10, .02, -.46)], .018, bpy.data.materials["gbo"], E)
        c = K.empty("cs", (.40, -.16, -.30), E)
        K.prim("cube", "cs", (I.VERM, A.LEATH, I.OFFI, I.YEL)[i](), c, scale=(.10, .20, .14), size=2, bevel=.03)
        K.tube("cs", [(0, -.07, .14), (0, 0, .23), (0, .07, .14)], .016, I.GOLD(), c)
        if i in (0, 2):
            V.lathe("ht", [(.17, .10), (.18, .115), (.11, .12), (.105, .22), (.08, .25), (0, .25)], (A.BLACK, I.VERM)[i // 2](), H, n=40)
        if i == 1:
            u_ = K.empty("um", (-.45, -.2, .1), E)
            K.tube("um", [(0, 0, -.4), (0, 0, .75)], .014, A.WOOD(), u_)
            K.prim("cone", "um", I.VERM(), u_, loc=(0, 0, .72), radius1=.42, radius2=.02, depth=.22, vertices=10)
        GS.append(E)
    MD = [I.sprout((0, 0, 0), .9) for _ in range(3)]
    CS = K.empty("oc", (-.10, .80, h(-.1, .8)))
    K.prim("cube", "oc", A.LEATH(), CS, loc=(0, 0, .09), scale=(.27, .17, .09), size=2, bevel=.02)
    LD = K.empty("ol", (0, .17, .18), CS)
    K.prim("cube", "oc", A.LEATH(), LD, loc=(0, -.17, .025), scale=(.27, .17, .025), size=2, bevel=.015)
    I.key(1.45, (0, 1.6, 1.1))

    def anim(t, lt, u):
        for i, E in enumerate(GS):
            f = i * .72 + lt * .10
            x, y = 1.75 - .52 * f * .9, 1.35 + .55 * i - .1 * lt * .2
            st = lt * 8 + i * 1.7
            E.location = (.55 + .62 * i - .12 * lt, 1.55 + .42 * i, h(.5 + .6 * i, 1.6 + .4 * i) + .30 + .03 * abs(math.sin(st)))
            E.rotation_euler = (0, .10 * math.sin(st), -.9)
        k = ease(seg(u, .30, .42))
        LD.rotation_euler.x = 1.9 * k
        for i, (E, lv) in enumerate(MD):
            g = ease(seg(u, .34 + .05 * i, .52 + .05 * i))
            E.location = CS.location + Vector((-.15 + .15 * i, 0, .10))
            E.scale = ((1.1 + .3 * (i == 1)) * max(.01, g),) * 3
            E.rotation_euler = (0, .10 * math.sin(lt * 4 + i), i)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.38, 1.40, .40, z=h(-.4, 1.4) + .03, look=(.4, -.7 if u < .6 else .2), wide=.5 + .7 * k, brow=.7, nod=.20 * (u < .6), tilt=.10 * s, arms=(1.4, 1.4 + .6 * k), blink=lt - 1.4)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.10, -.80, u), lerp(1.05, 1.25, u)), (.12, 1.3, lerp(.86, .92, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_belly(S, T):
    """In their bellies! With the trick of the tomatoes! We fly beside one gull over the sea: she winks; in the window of her breast the seeds dance round a tiny tomato; behind her the coast."""
    tick, sh = I.sea(.25, look="lemon", k=1.55, w=26)
    E, WG, H, SE, (U, D_, PP) = gull((0, 3.0, 2.6), 1.45, True)
    TM = I.Tomato((0, 0, 0), .42, False)
    IS = K.terrain("is", I.LAVA(), (26, 12), 170, lambda x, y: 2.9 * math.exp(-((x + 3) ** 2 + y * y) / 8) + 2.3 * math.exp(-((x - 3.6) ** 2 + y * y) / 9) + .3 * K.fbm(x, y, 3, 4) * math.exp(-(x * x + y * y) / 60) - .5, None)
    G = I.Gulls(12, lambda i, t: (-6 + 1.15 * i + .3 * math.sin(t + i), 9 + 2.5 * math.sin(i * 1.7), 3.4 + 1.4 * math.sin(i * 2.3) + .2 * math.sin(t * 1.3 + i), .3), 1.)
    I.key(1.55, (0, 2.6, 2.4))
    K.light("AREA", (.2, .8, .7), 60, (1, .86, .52), 1.6, (0, 3, 2.4)).visible_glossy = False

    def anim(t, lt, u):
        tick(t * 2.2)
        IS.location = (lerp(7, 3, u), 24, 0)
        G.act(lt)
        s = math.sin(lt * 5.2)
        E.location = (.10 * math.sin(lt), 3.0, 2.55 + .10 * s)
        E.rotation_euler = (-.62 + .06 * s, .12 * math.sin(lt * 1.3), .55 - .25 * u)
        flap(WG, lt, .75, 5.2)
        for i, (o, a, r) in enumerate(SE):
            q = a + lt * 1.6
            r2 = .055 + .085 * (i % 2 + .6) / 1.6
            o.location = (r2 * math.cos(q), -.03 + r2 * math.sin(q), -.295 - .012 * abs(math.sin(lt * 9 + a)))
            o.rotation_euler = (1.2, a, 0)
        bpy.context.view_layer.update()
        TM.E.matrix_world = E.matrix_world @ Matrix.Translation((0, -.03, -.30)) @ Matrix.Rotation(PI / 2 + .2, 4, "X") @ Matrix.Rotation(.3 * math.sin(lt * 4), 4, "Y") @ Matrix.Scale(.27, 4)
        for q, p in zip((-1, 1), PP):
            p.scale.z = .026 * (.12 if q > 0 and .45 < u < .58 else 1)
        m_ = abs(math.sin(lt * 9)) * (u > .6)
        U.rotation_euler.x, D_.rotation_euler.x = -.12 * m_, .32 * m_
        cam((lerp(1.0, -.65, ease(u)), lerp(-.55, -.25, u), lerp(1.55, 1.35, u)), (lerp(.05, .0, u), 3.0, lerp(2.50, 2.42, u)), 22, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_plop(S, T):
    """Plop! From above, along with it: the white-green drop falls, the officer's cap grows bigger and bigger, its middle; splat; both eyes roll upward."""
    h = I.lava(look="sea", k=1.6, seed=108, amp=.06, clear=1.5, up=None)
    b = I.burghi()
    DP = K.prim("uv_sphere", "dp", K.pbr("dpm", (.80, .78, .56), .25, coat=.8, sss=.2), None, scale=(.07, .07, .10), segments=36, ring_count=22)
    SPL = splat()
    I.key(1.5, (0, 1.2, 1.4))
    HB = bpy.data.objects["b_head"]
    SPL.parent = HB

    def anim(t, lt, u):
        g = seg(u, 0, .55)
        bu(T, t, lt, b, .0, 1.2, .0, z=h(0, 1.2) + .03, look=(0, .9 if u > .5 else .2), wide=.5 + .8 * (u > .55), brow=.8, nod=-.10 * (u > .55) * math.exp(-(u - .55) * 9), tilt=0, arms=(1.1, 1.1), blink=9)
        DP.location = (.02 * math.sin(lt * 9), 1.17, lerp(4.6, 1.78, g ** 1.6))
        DP.scale = (.07, .07, .10 + .03 * math.sin(lt * 17)) if g < 1 else (1e-4,) * 3
        k = seg(u, .55, .62)
        SPL.scale = (max(1e-3, k * (1.15 - .15 * seg(u, .62, .7))),) * 2 + (max(1e-3, k),)
        d = lerp(1.5, .95, g)
        zc = DP.location.z if g < 1 else 1.78
        cam((lerp(.35, -.10, u), 1.2 - lerp(.75, 1.05, seg(u, .5, .8)), max(1.9, zc + lerp(.95, .25, seg(u, .45, .75)))), (.0, 1.2, lerp(max(1.2, zc - 1.0), 1.50, seg(u, .4, .7))), 22, roll=lerp(-.25, .05, u))
        return {}
    return anim


def splat(par=None):
    """The gift of the gull on the officer's cap (head space of Burghi)."""
    E = K.empty("spl", (0, 0, .632), par)
    m = K.pbr("dpm", (.80, .78, .56), .25, coat=.8, sss=.2)
    v, f, n = [(0, 0, .045)], [], 64
    for j in range(1, 9):
        for i in range(n):
            a = 2 * PI * i / n
            r = (.13 + .055 * math.sin(5 * a + 1) + .035 * math.sin(9 * a)) * j / 8
            v.append((r * math.cos(a), r * math.sin(a), .045 * math.sqrt(max(0, 1 - (j / 8) ** 2)) - .02 * (j == 8)))
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + (j - 1) * n + i, 1 + j * n + i, 1 + j * n + (i + 1) % n, 1 + (j - 1) * n + (i + 1) % n) for j in range(1, 8) for i in range(n)]
    K.mesh("sp", v, f, m, E)
    K.tube("sp", [(.02, -.12, .0), (.04, -.24, -.03), (.05, -.33, -.07), (.05, -.345, -.13)], .026, m, E, [1.3, 1, .9, 1.2])
    K.prim("uv_sphere", "sp", A.INK(), E, loc=(.03, .02, .048), scale=(.028, .022, .010), segments=20, ring_count=12)
    for x, y, r in ((.19, .08, .020), (-.17, .12, .026), (-.20, -.08, .015)):
        K.prim("uv_sphere", "sp", m, E, loc=(x, y, -.012), scale=(r, r, .010), segments=18, ring_count=10)
    return E


def s_what(S, T):
    """Ziad... what is this on my cap? Burghi stands stiff, the drop runs slowly over the peak; he tries to look up at it with both eyes, which cross; one gull laughs on the barrier."""
    h = I.lava(look="sea", k=1.55, seed=109, amp=.05, clear=2)
    b = I.burghi()
    SPL = splat(bpy.data.objects["b_head"])
    B = I.Barrier((.55, 2.25, h(.55, 2.25)), 1.0, h=1.0, broken=True)
    E, WG, H, _, (U, D_, PP) = gull((1.05, 2.2, h(1., 2.2) + 1.22), .55)
    fold(WG)
    I.key(1.45, (0, 1.4, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 1.9)
        bu(T, t, lt, b, -.12, 1.10, .06 * s, z=h(-.1, 1.1) + .03, look=(0, .95), wide=1.1, brow=.8, nod=-.06, tilt=.05 * s, arms=(1.0, 1.0), blink=lt - 1.9)
        for q in (-1, 1):
            bpy.data.objects["b_pup.%d" % q].location.x = -q * .030 * seg(u, .2, .4)
        SPL.children[1].scale = (1, 1, lerp(.7, 1.5, u))
        m_ = abs(math.sin(lt * 11)) * (u > .35)
        U.rotation_euler.x, D_.rotation_euler.x = -.25 * m_, .45 * m_
        E.rotation_euler = (-.10 * m_, .06 * math.sin(lt * 11), .55)
        cam((lerp(-.70, .45, ease(u)), lerp(-.85, -.62, u), lerp(1.40, 1.52, u)), (.05, 1.2, lerp(1.22, 1.30, u)), 26, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_meadow(S, T):
    """This is fertilizer! With it the black rock became a green meadow. From under the circling gulls an emerald ring spreads over the black plain, faster and faster, flowers behind it; Ziad stands in the middle and opens his arms as it runs out from his shoes."""
    h = I.lava(look="sea", k=1.65, seed=110, amp=.08, clear=1.5, stones=30)
    ME = I.Meadow(26000, (0, 7), 13, h, 5, (.10, .34))
    z = I.ziad((0, 3.0, h(0, 3.) + .01), .05)
    q = random.Random(4)
    FL = []
    for i in range(60):
        a, r = q.uniform(0, 6.28), 6.5 * math.sqrt(q.random())
        x, y = r * math.cos(a), 5.5 + r * math.sin(a) * .9
        if abs(x) < .5 and y < 3.6 or y < .9:
            continue
        E, lv = I.sprout((x, y, h(x, y)), q.uniform(.9, 1.6), None, True)
        FL.append((E, math.hypot(x, y - 7), E.scale.x))
    G = I.Gulls(34, I.circle(34, (0, 8, 5.6), (2, 7), 1.6, .5, 6), 1.2)
    I.key(1.5, (0, 3, 1.4))

    def anim(t, lt, u):
        G.act(lt)
        r = lerp(0, 14.5, ease(seg(u, .06, .85)) ** 1.1)
        ME.set(r, t)
        for E, d, s in FL:
            E.scale = (s * max(.01, ease(min(1, max(0, (r - d - .6) / 1.5)))),) * 3
        s = math.sin(lt * 2)
        k = ease(seg(u, .10, .40))
        zi(T, t, z, (.50 + .1 * k, -.18, 1.20 + .24 * k + .05 * s, -1.5, .8), (-.50 - .1 * k, -.18, 1.20 + .24 * k - .05 * s, -1.5, .8), ease(seg(u, .0, .15)), yaw=.25 * math.sin(lt * .9), pitch=-.06, brows=.6, blink=lt - 1.5)
        cam((lerp(-1.4, 1.2, ease(u)), lerp(-.8, -2.2, ease(u)), lerp(1.2, 3.3, ease(u))), (lerp(-.05, .05, u), 4, lerp(1.10, .85, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_kiss(S, T):
    """The most beautiful dirt I have seen in my life! Burghi has put the cap on the ground: out of the white spot a small flower has grown; he kneels? bends over it, both claws at his cheeks, a tear of joy."""
    h = I.lava(look="lemon", k=1.45, seed=111, amp=.05, clear=2)
    ME = I.Meadow(9000, (0, 5), 7, h, 5, (.10, .28))
    CP = I.officer(None, 1.0)
    CP.location = (-.05, .80, h(-.05, .8) + .06)
    m = K.pbr("dpm", (.80, .78, .56), .25, coat=.8, sss=.2)
    K.prim("uv_sphere", "ds", m, CP, loc=(0, 0, .215), scale=(.15, .12, .03), segments=40, ring_count=16)
    E, lv = I.sprout((-.05, .80, h(-.05, .8) + .28), 1.25, None, True)
    b = I.burghi(False)
    TR = K.prim("uv_sphere", "tr", K.pbr("dww", (.70, .92, .72), .02, alpha=.45, coat=1.), None, scale=(.02, .02, .028), segments=20, ring_count=14)
    I.key(1.4, (0, 1, 1.0))

    def anim(t, lt, u):
        ME.set(12, t)
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .05, .5))
        E.scale = (1.25 * max(.02, k),) * 3
        E.rotation_euler = (0, .08 * s, .5 * k)
        bu(T, t, lt, b, .05, 1.42, .0, z=h(0, 1.4) + .03, look=(-.1, -.8), wide=.9, brow=.7, nod=.36, tilt=.12 * s, arms=(2.35 + .06 * s, 2.35 - .06 * s), blink=lt - 1.7)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_head"].matrix_world @ Vector((.17, -.31, .10))
        g = seg(u, .40, .85)
        TR.location = p + Vector((.02 * g, -.03, -.30 * g * g - .02))
        cam((lerp(-.75, .45, ease(u)), lerp(-.75, -.55, u), lerp(.95, 1.12, u)), (-.01, 1.1, lerp(.72, .80, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_garden(S, T):
    """Until now seventy-eight kinds have arrived; and all without a passport! A parade: over the meadow hop plants of all kinds in little shoes past the empty desk; Ziad leans on it and waves them through; the passports blow away."""
    h = I.lava(look="lemon", k=1.5, seed=112, amp=.05, clear=3, stones=20)
    ME = I.Meadow(15000, (0, 8), 10, h, 5, (.08, .22))
    I.post((-1.25, 2.6, h(-1.25, 2.6)), .35)
    z = I.ziad((-1.0, 1.95, h(-1, 1.95) + .01), .75)
    q = random.Random(4)
    PL = []
    for i in range(16):
        E = K.empty("pl", (0, 0, 0))
        k = i % 5
        g = I.GREEN()
        if k == 0:
            I.sprout((0, 0, .16), 1.8, E, True)
        elif k == 1:                                                       # tall grass with an ear
            for j in range(7):
                a = j * .9
                K.tube("pg", [(0, 0, .16), (.10 * math.cos(a), .10 * math.sin(a), .55), (.24 * math.cos(a), .24 * math.sin(a), .85 + .1 * (j % 3))], .016, g, E, [1, .9, .2])
            K.prim("uv_sphere", "pg", I.YEL(), E, loc=(0, 0, 1.05), scale=(.04, .04, .14), segments=18, ring_count=12)
            K.tube("pg", [(0, 0, .2), (0, 0, 1.0)], .014, g, E)
        elif k == 2:                                                       # a round yellow head
            K.tube("pg", [(0, 0, .16), (.03, 0, .5), (0, 0, .78)], .022, g, E)
            for j in range(14):
                a = j * 2 * PI / 14
                K.prim("uv_sphere", "pf", I.YEL(), E, loc=(.13 * math.cos(a), -.04, .84 + .13 * math.sin(a)), rot=(0, -a, 0), scale=(.075, .014, .028), segments=16, ring_count=8)
            K.prim("uv_sphere", "pf", I.VERM(), E, loc=(0, -.05, .84), scale=(.08, .04, .08), segments=26, ring_count=16)
            for s in (-1, 1):
                K.prim("uv_sphere", "pg", g, E, loc=(s * .12, 0, .42), rot=(0, -s * .6, 0), scale=(.12, .03, .035), segments=18, ring_count=10)
        elif k == 3:                                                       # a moss ball
            o = M.chunk(E, .28, i, g, .95, 5)
            o.location = (0, 0, .42)
        else:                                                              # bells
            K.tube("pg", [(0, 0, .16), (0, 0, .7), (.10, 0, .92), (.20, 0, .86)], .018, g, E)
            for j in range(3):
                K.prim("cone", "pf", (A.CREAM, I.YEL, A.CREAM)[j](), E, loc=(.08 + .075 * j, -.03, .80 - .08 * j), radius1=.065, radius2=.02, depth=.11, vertices=16)
        for s in (-1, 1):
            K.prim("uv_sphere", "ey", A.CREAM(), E, loc=(s * .055, -.12 if k != 3 else -.27, .30 if k != 3 else .50), scale=(.045, .03, .052), segments=20, ring_count=12)
            K.prim("uv_sphere", "ey", A.BLACK(), E, loc=(s * .055, -.145 if k != 3 else -.297, .30 if k != 3 else .50), scale=(.020, .012, .024), segments=16, ring_count=10)
        if k != 3:
            K.prim("uv_sphere", "bd", g, E, loc=(0, -.02, .26), scale=(.10, .11, .13), segments=26, ring_count=16)
        for s in (-1, 1):
            K.prim("uv_sphere", "sh", (I.VERM, I.OFFI, I.YEL)[i % 3](), E, loc=(s * .075, -.03, .05), scale=(.055, .10, .05), segments=20, ring_count=12)
        PL.append((E, q.uniform(0, 6)))
    PA = [K.prim("cube", "pa", (I.VERM, I.OFFI)[i % 2](), None, scale=(.075, .008, .10), size=2, bevel=.004) for i in range(9)]
    I.key(1.5, (0, 2.6, 1.3))

    def anim(t, lt, u):
        ME.set(20, t)
        for i, (E, p) in enumerate(PL):
            f = (i / 16 + lt * .055) % 1
            x = lerp(3.6, -3.8, f)
            y = 3.9 + .75 * (i % 2) + .5 * math.sin(f * 5)
            j = abs(math.sin(lt * 6.5 + p))
            E.location = (x, y, h(x, y) + .16 * j + .04)
            E.rotation_euler = (0, .12 * math.sin(lt * 6.5 + p), -.75)
            E.scale = (1.15, 1.15, 1.15 * (.94 + .10 * j))
        s = math.sin(lt * 3.4)
        zi(T, t, z, (.46, -.26, 1.34 + .10 * s, -1.5, .7), (-.30, -.19, .98, 1.05, .35), 1., yaw=.40 - .55 * seg(u, .45, .6), brows=.5, blink=lt - 1.3)
        for i, o in enumerate(PA):
            g = (lt * .42 + i / 9) % 1
            o.location = (-1.6 + 2.6 * g + .2 * math.sin(i), 2.5 + .5 * math.sin(i * 2), .85 + 2.2 * g + .15 * math.sin(lt * 5 + i))
            o.rotation_euler = (lt * 4 + i, 3 * g, lt * 2)
        cam((lerp(-1.1, 1.0, ease(u)), lerp(-1.5, -1.0, u), lerp(1.45, 1.70, u)), (lerp(-.15, .25, u), 3.4, lerp(1.0, .98, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim
