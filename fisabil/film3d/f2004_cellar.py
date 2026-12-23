"""FILM 20, scene 4: the cellar.

Lines: 0 Z come, let us go down to the cellar: where does the lift get its power? | 1 B from the electric socket of course! | 2 Z no, from a hot day: the sun warms the earth, so warm moist air rises | 3 B I also rise when I get angry! | 4 Z and the higher it goes the more it cools, so its vapour turns into drops |
5 B then the lift gets cold and falls asleep! | 6 Z no! When drops are born, they give off heat (pop, pop, pop; the needle climbs) | 7 B so the air gets warm again! | 8 Z so it rises more, and more! This is the secret | 9 B a lift that pushes itself! And who pays the bill? | 10 Z it is all on the sun!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import store as I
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
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "NOAA NSSL"), (4, 4, "NOAA NSSL"), (6, 6, "NOAA PSL")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_down)), dict(t0=w(1) - .3, f=live(s_plug)), dict(t0=w(2) - .3, f=live(s_field)), dict(t0=w(3) - .3, f=live(s_angry)), dict(t0=w(4) - .3, f=live(s_cool)), dict(t0=w(5) - .3, f=live(s_sleep)),
            dict(t0=w(6) - .3, f=live(s_born)), dict(t0=w(7) - .3, f=live(s_again)), dict(t0=w(8) - .3, f=live(s_secret)), dict(t0=w(9) - .3, f=live(s_bill)), dict(t0=w(10) - .3, f=live(s_sun))]


def earth(seed=1, near=0.):
    """The warm wet floor of the cellar: dark soil with shining puddles. Returns h."""
    m = mat("t_ea", (.12, .052, .020), .55, bump=1., bscale=4, col2=(.20, .10, .035), cscale=1.4)
    h = A.ground((60, 44), 14, .10, seed, m, 190)
    for i in range(7):
        a = i * 2.4 + seed
        x, y = 2.1 * math.cos(a) * (1 + .3 * i / 3), 2.6 + 1.7 * math.sin(a) + .5 * i
        if math.hypot(x, y - .8) > 1.3:
            R.puddle((x, y, h(x, y) + .03), .5 + .1 * (i % 3), i, (.55, .24, .035))
    return h


def boiler(loc, s=1., par=None):
    """A brass kettle taller than a man, with a pipe going up."""
    E = K.empty("boi", loc, par)
    E.scale = (s,) * 3
    V.lathe("bo", [(.50, .10), (.62, .18), (.66, .5), (.66, 1.4), (.60, 1.75), (.40, 2.0), (.14, 2.10), (.13, 5.5)], I.GOLD(), E, n=80)
    for z in (.45, 1.0, 1.5):
        K.prim("torus", "bo", A.STEEL(), E, loc=(0, 0, z), major_radius=.665, minor_radius=.022, major_segments=80)
        for i in range(14):
            a = i * PI / 7
            K.prim("uv_sphere", "bo", I.GOLD(), E, loc=(.70 * math.cos(a), .70 * math.sin(a), z), radius=.026, segments=14, ring_count=8)
    F = K.prim("cylinder", "bo", K.pbr("t_fi", (.6, .08, .006), .5, emit=(1, .12, .004), es=.9), E, loc=(0, -.655, .72), rot=(PI / 2, 0, 0), radius=.20, depth=.05, vertices=50)
    K.prim("torus", "bo", A.STEEL(), E, loc=(0, -.675, .72), rot=(PI / 2, 0, 0), major_radius=.21, minor_radius=.034, major_segments=50)
    return E


def s_down(S, T):
    """Let us go down to the cellar. The cage sinks through a hole in a ceiling of cloud into amber steam between giant kettles; Ziad steps to the edge and shines a lamp about; pipes go up everywhere."""
    A.air("cellar", 1.)
    h = earth(2)
    for i, (x, y, s) in enumerate(((-3.1, 3.4, 1.15), (3.0, 3.0, 1.0), (-1.2, 6.8, 1.4), (2.4, 7.2, 1.5), (-5.6, 6.0, 1.3))):
        boiler((x, y, 0), s)
    I.bank([(6 * math.cos(i * 2.4) * (i / 34) ** .5, 4 + 5 * math.sin(i * 2.4) * (i / 34) ** .5, 5.6 + .3 * (i % 3), 1.5) for i in range(5, 34)], "steam", 3)
    L_ = I.Lift(lamp=60)
    z = I.ziad((.20, -.35, 0), -.10)
    b = I.burghi()
    WM = I.warm(900, ((-4, 4), (-.5, 6), (0, 5.5)), 3, r=(.010, .028))
    I.key(1.0, (0, 0, 1.3))

    def anim(t, lt, u):
        q = 1 - ease(seg(u, 0, .34))
        z0 = 3.4 * q + .06 * math.sin(lt * 30) * math.exp(-max(0, u - .34) * 22) * (u > .34)
        L_.E.location.z = z0 + .10
        L_.dial(lerp(.35, .02, 1 - q))
        WM(lt, 1.2, .1)
        z.location.z = z0 + .10
        s = math.sin(lt * 2.3)
        zi(T, t, z, (.44, -.30, 1.20 + .03 * s, -1.3, .3), (-.38, -.22, 1.06 - .02 * s, -1., .3), ease(seg(u, .34, .48)), yaw=.35 * math.sin(lt * 1.1), pitch=.06, brows=.6, blink=lt - 1.5)
        bu(T, t, lt, b, -.55, .10, .15, z=z0 + .10, look=(.6 * s, .4), wide=.8, brow=-.3, tilt=.06 * s, arms=(.8, .8), blink=lt - 2.3)
        cam((lerp(-2.0, .7, ease(u)), lerp(-4.6, -3.0, ease(u)), lerp(.8, 1.45, u)), (.02, .4, lerp(1.9, 1.35, ease(u))), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_plug(S, T):
    """From the electric socket of course! Burghi drags a cable as thick as a tree and a plug as big as himself through the mud, looks for a socket in the ground."""
    A.air("cellar", 1.05)
    h = earth(5)
    boiler((2.3, 4.2, 0), 1.1)
    boiler((-2.8, 4.8, 0), 1.2)
    b = I.burghi()
    P = K.empty("plg", (.40, .35, .85))
    V.lathe("pl", [(0, .34), (.10, .34), (.20, .22), (.27, .02), (.27, -.10), (0, -.10)], I.RED(), P, n=60)
    for s in (-1, 1):
        K.prim("cylinder", "pl", A.STEEL(), P, loc=(s * .11, 0, -.24), radius=.036, depth=.30, vertices=30, bevel=.01)
    CB = K.tube("cb", [(0, 0, 0)] * 6, .075, A.BLACK())
    I.key(1.25, (0, .5, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        x = lerp(.95, 0, ease(seg(u, 0, .45)))
        P.location = (.42 + x, .30, .86 + .04 * abs(s))
        P.rotation_euler = (.3, .30 + .10 * s, .2)
        a, c = Vector((.42 + x, .30, .86)), Vector((3.8, 2.4, .10))
        A.pts(CB, [a + Vector((.08, .1, .30)), a + Vector((.35, .25, .52)), a + Vector((.75, .5, .10)), a.lerp(c, .45) + Vector((0, 0, -.35 + .1 * s)), a.lerp(c, .75) - Vector((0, 0, .1)), c])
        bu(T, t, lt, b, -.32 + x, .52, .40 - .5 * seg(u, .55, .7), z=.04 + .03 * abs(s), look=(-.4 * (u > .5), -.6), wide=.5, brow=.6, nod=.22, tilt=.08 * s, arms=(.9 + 1.0 * seg(u, .55, .7), 1.5), blink=lt - 1.0)
        cam((lerp(-1.1, .5, ease(u)), lerp(-1.95, -1.65, u), lerp(1.45, 1.05, u)), (.10, .5, .88), 25, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_field(S, T):
    """From a hot day. A table model of the world: Ziad turns a brass sun lamp on a brown field; it sweats, and amber beads and little wisps get up from it like sleepers and walk to the sky."""
    A.air("cellar", 1.1)
    h = earth(7)
    z = I.ziad((-.62, 1.0, 0), .28)
    V.lathe("tb", [(0, .70), (.86, .70), (.88, .66), (.80, .62), (.12, .60), (.10, .1), (.40, 0)], A.WOOD(), None, n=80).location = (.42, .85, 0)
    F = K.terrain("fd", mat("t_fd", (.15, .062, .022), .8, bump=.7, bscale=16, col2=(.24, .12, .035), cscale=4), (1.5, 1.5), 90, lambda x, y: .035 * abs(math.sin(x * 30 + .6 * math.sin(y * 5))) if math.hypot(x, y) < .72 else -.03, None)
    F.location = (.42, .85, .705)
    for i in range(9):
        a = i * 2.4
        x, y = .42 + .55 * math.sqrt(i / 9) * math.cos(a), .85 + .55 * math.sqrt(i / 9) * math.sin(a) + .1
        K.prim("ico_sphere", "bs", mat("t_bs", (.10, .24, .045), .9, bump=1., bscale=30), None, loc=(x, y, .78), radius=.05 + .02 * (i % 3), subdivisions=3)
    SN = K.empty("sn", (.25, .95, 2.15))
    K.prim("uv_sphere", "sn", K.pbr("t_sn", (1, .40, .04), .4, emit=(1, .30, .015), es=1.0), SN, radius=.20, segments=50, ring_count=30)
    for i in range(12):
        a = i * PI / 6
        K.prim("cone", "sn", I.GOLD(), SN, loc=(.30 * math.cos(a), 0, .30 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.045, depth=.14, vertices=24)
    sl = K.light("SPOT", (0, 0, 0), 0, (1, .74, .34), .15, None, SN, angle=60, blend=.6)
    sl.rotation_euler = (.0, 0, 0)
    WM = I.warm(900, ((-.15, 1.0), (.35, 1.4), (.74, 2.3)), 5, r=(.006, .018))
    I.key(1.1, (0, .9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .36))
        sl.data.energy = 150 * k
        SN.rotation_euler.y = lt * .5
        WM(lt, .55 + .5 * seg(u, .5, 1), .2, seg(u, .42, .62))
        s = math.sin(lt * 2.4)
        zi(T, t, z, A.grip(z, (.12, .72, lerp(2.0, 1.32, seg(u, .45, .6)) + .02 * s), -1., .4), (-.36, -.22, 1.14 + .02 * s, -1., .3), ease(seg(u, .03, .18)), yaw=.38 - .3 * seg(u, .6, .72), pitch=lerp(-.18, .10, seg(u, .4, .55)), brows=.5, blink=lt - 1.9)
        cam((lerp(1.2, -.05, ease(u)), lerp(-1.75, -1.45, u), lerp(1.75, 1.35, u)), (.10, .9, lerp(1.35, 1.25, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_angry(S, T):
    """I also rise when I get angry! Burghi turns red, steam whistles from his ears, his wheel leaves the ground; Ziad's hand holds him down by the foot."""
    A.air("cellar", 1.1)
    h = earth(9)
    boiler((-2.4, 4.4, 0), 1.2)
    boiler((2.6, 4.9, 0), 1.3)
    b = I.burghi()
    ST = W.Dots(700, (.80, .66, .42), .12, "st")
    q = np.random.default_rng(3).random((700, 4))
    tm = next(m for m in bpy.data.materials if m.name.startswith("b_teal")).node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    c0 = tuple(tm.default_value)
    I.key(1.3, (0, .5, 1.2))

    def anim(t, lt, u):
        k = seg(u, .10, .55)
        j = .012 * math.sin(lt * 53) * k
        zz = .62 * ease(seg(u, .40, .85)) + .04 * math.sin(lt * 5) * (u > .5)
        tm.default_value = tuple(lerp(a, c, .82 * k) for a, c in zip(c0, (.62, .040, .010, 1)))
        s = math.sin(lt * 9)
        bu(T, t, lt, b, j, .55, .12 * math.sin(lt * 3), z=.04 + zz, look=(0, -.3 * (u > .6)), wide=.6 + .5 * (u > .6), brow=1 if u < .6 else -.8, nod=-.05, tilt=j * 4, arms=(.9 + .3 * s * k, .9 - .3 * s * k))
        bpy.data.objects["phat"].location.z = .405 + .07 * k * abs(s)
        g = (q[:, 0] + lt * 1.6) % 1
        sd = np.where(q[:, 1] > .5, 1, -1)
        P = np.column_stack([sd * (.36 + .75 * g), .55 + (q[:, 2] - .5) * .30 * g, 1.10 + zz + .10 * g + .35 * g * g + (q[:, 3] - .5) * .30 * g])
        ST.set(P, (.012 + .055 * g) * (1 - g) * k + 1e-5)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.1, -1.9, u), lerp(.8, .55, u)), (0, .55, lerp(.95, 1.35, u)), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_cool(S, T):
    """The higher it goes the more it cools, its vapour turns to drops. A glass tube from floor to ceiling next to Ziad: amber beads climb inside, grow paler and slower, and at the top each becomes a round shining drop."""
    A.air("cell", 1.1)
    SH = I.Shaft("steam", r=5.6, seed=31, k2="storm", n=100)
    V.lathe("gf", [(0, -.03), (1.45, -.03), (1.5, 0), (1.45, .01), (0, .01)], I.CARP(), None, n=90).location = (0, .7, 0)
    z = I.ziad((-.48, .75, 0), .25)
    K.prim("cylinder", "gt", K.pbr("t_gt2", (.70, .90, .74), .03, coat=1., alpha=.14), None, loc=(.48, .70, 1.5), radius=.27, depth=3.0, vertices=80).visible_shadow = False
    for zz in (.03, 1.0, 2.05, 2.95):
        K.prim("torus", "gt", I.GOLD(), None, loc=(.48, .70, zz), major_radius=.275, minor_radius=.026, major_segments=70)
    n = 260
    q = np.random.default_rng(4).random((n, 4))
    WA = W.Dots(n, (1, .17, .004), .72, "wa")
    DR = W.Dots(90, (.45, .86, .72), .25, "dr")
    DR.o.data.materials[0] = K.pbr("t_dr", (.40, .80, .66), .04, coat=1., emit=(.30, .80, .60), es=.18)
    I.key(1.25, (0, .7, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 1.5)
        g = (q[:, 0] + lt * .22) % 1
        h_ = 2.9 * (1 - (1 - g) ** 1.6)
        a = q[:, 1] * 6.283 + lt * .7
        r = .20 * np.sqrt(q[:, 2])
        WA.set(np.column_stack([.48 + r * np.cos(a), .70 + r * np.sin(a), h_ + .04]), .024 * (.5 + .5 * q[:, 3]) * np.clip((1.75 - h_) / .5, 0, 1) + 1e-5)
        gd = (q[:90, 0] + lt * .10) % 1
        rd = .20 * np.sqrt(q[:90, 2])
        DR.set(np.column_stack([.48 + rd * np.cos(a[:90]), .70 + rd * np.sin(a[:90]), 1.45 + 1.4 * gd]), .036 * (.5 + q[:90, 3] * .8) * np.minimum(1, gd * 5) * seg(u, .30, .60) + 1e-5)
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .10, .70))
        zi(T, t, z, A.grip(z, (.16, .50, lerp(.92, 1.98, k) + .02 * s), -1.2, .4), (-.36, -.22, 1.12 + .02 * s, -1., .3), ease(seg(u, .02, .15)), yaw=.40 - .28 * seg(u, .72, .82), pitch=lerp(.12, -.20, k), brows=.5, blink=lt - 1.2)
        cam((lerp(-.9, .75, ease(u)), lerp(-1.75, -1.45, u), lerp(1.05, 1.60, ease(u))), (.06, .7, lerp(1.02, 1.62, k)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sleep(S, T):
    """Then the lift gets cold and falls asleep! Burghi in a night cap tucks a quilt round the lever, sings, and yawns himself."""
    A.air("cell", .85)
    SH = I.Shaft("storm", seed=33)
    L_ = I.Lift(lamp=34)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    N = K.empty("nc", (0, .02, .37), H)
    K.tube("nc", [(0, 0, -.02), (.02, 0, .14), (.12, -.01, .26), (.28, -.03, .24), (.38, -.05, .06)], .19, I.SAFF(), N, [1.25, .95, .6, .34, .16])
    K.prim("torus", "nc", I.SILK(), N, loc=(0, 0, -.02), major_radius=.225, minor_radius=.045, major_segments=60)
    K.prim("ico_sphere", "nc", I.SILK(), N, loc=(.39, -.05, .0), radius=.065, subdivisions=4)
    Q = M.sheet("qu", 30, 30, lambda a, c: (0, 0, 0), I.RED(), None)
    X, Y = np.meshgrid(np.linspace(0, 1, 30), np.linspace(0, 1, 30))
    I.key(.95, (0, 0, 1.1))

    def anim(t, lt, u):
        SH.set(1.2 * (1 - (1 - min(1, u * 1.2)) ** 2))
        L_.dial(lerp(.35, .30, u))
        L_.power(lerp(1, .55, u))
        s = math.sin(lt * 2.0)
        k = ease(seg(u, .05, .30))
        th = X * 2 * PI
        r = .13 + .17 * Y + .02 * np.sin(th * 6) * Y + .004 * s
        zc = lerp(1.28, 1.02, k) - .52 * Y
        A.put(Q, np.column_stack([(.75 + r * np.cos(th)).ravel(), (.47 + r * np.sin(th)).ravel(), zc.ravel()]))
        yw = ease(seg(u, .62, .74)) * (1 - seg(u, .92, 1))
        bu(T, t, lt, b, .10, .18, .55, look=(.4, -.3), wide=0, brow=-.4, nod=.10 - .28 * yw, tilt=.12 * s, arms=(1.1 + .1 * s - .2 * yw, 1.35 + .1 * s), blink=.075 if yw > .3 else 9)
        if yw > .05:
            bpy.data.objects["b_mouth"].scale = (.07, .006, .016 + .09 * yw)
        cam((lerp(-.9, .30, ease(u)), lerp(-2.05, -1.75, u), lerp(1.45, 1.20, u)), (.25, .2, lerp(1.0, 1.06, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def babies(n, seed=2):
    """Drops with faces. Returns [(E, seedvalues)]."""
    q = random.Random(seed)
    m = K.pbr("t_bd", (.30, .74, .60), .05, coat=1., emit=(.20, .70, .52), es=.12, sss=.2)
    out = []
    for i in range(n):
        E = K.empty("bd", (0, 0, 0))
        V.lathe("bd", [(0, -.10), (.055, -.088), (.095, -.040), (.100, .005), (.080, .060), (.038, .120), (.010, .165), (0, .170)], m, E, n=40)
        for s in (-1, 1):
            K.prim("uv_sphere", "bd", A.CREAM(), E, loc=(s * .038, -.082, .012), scale=(.030, .020, .034), segments=22, ring_count=14)
            K.prim("uv_sphere", "bd", A.BLACK(), E, loc=(s * .036, -.100, .012), scale=(.013, .008, .017), segments=16, ring_count=10)
        K.prim("uv_sphere", "bd", A.INK(), E, loc=(0, -.095, -.036), scale=(.013, .006, .010), segments=16, ring_count=10)
        out.append((E, [q.random() for _ in range(4)]))
    return out


def s_born(S, T):
    """No! When drops are born they give off heat. Pop, pop, pop: drops with faces jump out of the steam one after the other, each with a ring of amber light; the thermometer round Ziad's shoulders lights up."""
    A.air("cellar", .85)
    SH = I.Shaft("steam", r=5.2, seed=35, n=100)
    z = I.ziad((-.10, 1.35, 0), .0)
    V.lathe("gf", [(0, -.03), (1.45, -.03), (1.5, 0), (1.45, .01), (0, .01)], I.CARP(), None, n=90).location = (0, 1.0, 0)
    BB = babies(13)
    q = random.Random(8)
    PS = []
    for i in range(13):
        a = PI * (.06 + .88 * i / 12)
        r = 1.0 + .22 * (i % 3 - 1)
        PS.append(Vector((-.05 + r * math.cos(a) * (1.05 if i % 2 else .88), .78 - .1 * (i % 3), 1.05 + .78 * r * math.sin(a) - .35 * (i % 2) + .52 * (3 < i < 9))))
    RG = []
    for i in range(13):
        m = K.pbr("rgm%d" % i, (1, .50, .08), .5, emit=(1, .42, .05), es=1.8, alpha=1.)
        o = K.prim("torus", "rgg", m, None, rot=(PI / 2, 0, 0), major_radius=.16, minor_radius=.012, major_segments=60)
        o.visible_shadow = False
        RG.append((o, m))
    LT = [K.light("POINT", (x, .55, 1.5), 0, (1, .54, .14), .2) for x in (-.9, .9)]
    I.key(1.1, (0, 1, 1.4))

    def anim(t, lt, u):
        SH.set(lt * (1.5 + 5 * u))
        gl = 0
        for i, ((E, v), p, (o, m)) in enumerate(zip(BB, PS, RG)):
            t0 = .22 + .050 * ((i * 5) % 13)
            a = (u - t0) / .05
            k = 0 if a < 0 else 1 - math.exp(-a * 3) * math.cos(a * 7)
            E.scale = (1.25 * max(1e-4, k),) * 3
            E.location = p + Vector((0, 0, .04 * math.sin(lt * 4 + i)))
            E.rotation_euler = (0, .14 * math.sin(lt * 5 + i * 2), .2 * math.sin(lt * 3 + i))
            q_ = min(1, max(0, a / 2.6))
            o.location, o.scale = E.location, (max(1e-4, .3 + 1.9 * q_) if 0 < q_ < 1 else 1e-4,) * 3
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.8 * (1 - q_)
            gl += math.exp(-max(0, a) / 2) * (a > 0)
        for l in LT:
            l.data.energy = 14 * gl + 26 * seg(u, .3, .9)
        s = math.sin(lt * 2.6)
        zi(T, t, z, (.44, -.22, 1.32 + .05 * s, -1.4, .15), (-.44, -.22, 1.30 - .05 * s, -1.4, .15), ease(seg(u, .10, .28)), yaw=.30 * math.sin(lt * 1.7), pitch=-.06, brows=.9, blink=lt - 1.6)
        cam((lerp(-.8, .55, ease(u)), lerp(-1.9, -1.6, u), lerp(1.55, 1.30, u)), (0, 1, lerp(1.34, 1.42, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_again(S, T):
    """So the air gets warm again! Burghi stokes: he shovels giggling drops into the fire door of the kettle; each one flares up amber; the needle of the lift jumps with every shovel."""
    A.air("cellar", 1.)
    h = earth(12)
    B = boiler((1.05, 1.25, 0), 1.0)
    b = I.burghi()
    BB = babies(9, 5)
    SV = K.empty("sv", (0, 0, 0), bpy.data.objects["b_hand.1"])
    K.tube("sv", [(0, .10, -.25), (0, -.05, .10), (0, -.20, .45)], .020, A.WOOD(), SV)
    K.prim("cube", "sv", A.STEEL(), SV, loc=(0, -.26, .58), rot=(.4, 0, 0), scale=(.11, .012, .14), size=2, bevel=.01)
    F = K.empty("dia", (-1.35, 2.6, 2.05))
    K.mesh("df", [(0, 0, 0)] + [(.55 * math.cos(a), 0, .55 * math.sin(a)) for a in np.linspace(0, PI, 41)], [(0, i + 2, i + 1) for i in range(40)], A.CREAM(), F, smooth=False)
    K.tube("df", [(.55 * math.cos(a), -.01, .55 * math.sin(a)) for a in np.linspace(0, PI, 21)], .035, I.GOLD(), F)
    N = K.empty("ne", (0, -.03, 0), F)
    K.tube("df", [(0, 0, -.04), (0, 0, .22), (0, 0, .44)], .022, I.RED(), N, [1.2, 1, .25])
    l = K.light("POINT", (.95, .35, .75), 20, (1, .42, .08), .15)
    SP = W.Dots(160, (1, .44, .06), 2., "spk")
    q = np.random.default_rng(3).random((160, 3))
    I.key(1.1, (0, .6, 1.))

    def anim(t, lt, u):
        f = 1.55
        c = (lt * f) % 1
        n = int(lt * f)
        sw = math.sin(2 * PI * c)
        fl = math.exp(-((c - .55) / .10) ** 2)
        l.data.energy = 16 + 90 * fl
        N.rotation_euler.y = lerp(-1.0, 1.15, min(1, (n + ease(seg(c, .5, .7))) / 6.)) + .05 * math.sin(lt * 25)
        bu(T, t, lt, b, -.38, .55, .72 + .25 * sw, z=.03, look=(.5, -.2), wide=.8, brow=.8, nod=.10 * sw, tilt=.10 * sw, arms=(1.2 + .4 * sw, 1.25 + .55 * sw), blink=lt - 1.0)
        for i, (E, v) in enumerate(BB):
            if i == n % 9 and .25 < c < .62:
                g = (c - .25) / .37
                p = Vector((-.05, .15, .85)).lerp(Vector((1.02, .55, .72)), g) + Vector((0, 0, .35 * 4 * g * (1 - g)))
                E.scale = (1.1 - .5 * g,) * 3
            else:
                j = (i - n) % 9
                p = Vector((-.95 + .13 * j, .05 + .08 * (j % 2), .12))
                E.scale = (.85 if j else 1e-4,) * 3
            E.location = p
            E.rotation_euler = (0, .15 * math.sin(lt * 7 + i), .3 * math.sin(lt * 4 + i))
        g = np.clip((c - .52) * 2.2, 0, 1)
        SP.set(np.column_stack([1.0 - .75 * g * (q[:, 0]), .55 - .75 * g * q[:, 1], .72 + g * (q[:, 2] * 1.0) - .5 * g * g]), .010 * (0 < g < 1) * (1 - g) + 1e-5)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.2, -1.95, u), lerp(1.35, 1.10, u)), (.08, .7, lerp(1.02, 1.08, u)), 24, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_secret(S, T):
    """So it rises more, and more! This is the secret. The whole ring in one picture: warm air up the left pipe, drops born at the top, their glow blown back under the lift: the cage on its column of light goes up by itself; Ziad on its roof with crossed legs."""
    A.air("cell", 1.)
    SH = I.Shaft("steam", r=7., seed=37, k2="storm", n=120, span=22, size=(1.5, 2.6))
    L_ = I.Lift(lamp=70)
    z = I.ziad((0, 0, 0), .0)
    n = 1700
    q = np.random.default_rng(5).random((n, 4))
    WA = W.Dots(n, (1, .17, .004), .72, "wa")
    DR = W.Dots(150, (.45, .86, .72), .25, "dr")
    DR.o.data.materials[0] = K.pbr("t_dr", (.40, .80, .66), .04, coat=1., emit=(.30, .80, .60), es=.18)
    l = K.light("AREA", (0, 0, -1.6), 500, (1, .52, .12), 2.6, (0, 0, 2))
    l.visible_glossy = False
    I.key(1.15, (0, -.4, 1.6))

    def anim(t, lt, u):
        SH.set(lt * 3 + 30 * u ** 2.4)
        L_.dial(lerp(.35, .98, u) + .02 * math.sin(lt * 27))
        a = q[:, 0] * 6.283
        g = (q[:, 1] + lt * (.35 + .5 * u)) % 1
        # a ring that rises outside, turns over the roof and dives again under the floor
        ph = 2 * PI * g
        R_ = 2.0 - .95 * np.cos(ph)
        H_ = 1.35 - 2.35 * np.sin(ph) * -1
        r = np.where(R_ > 0, R_, 0)
        P = np.column_stack([r * np.cos(a), .2 + r * np.sin(a), H_])
        P[:, 0] += .10 * (q[:, 2] - .5)
        WA.set(P, (.010 + .022 * q[:, 3]) * (P[:, 1] > -1.75) + 1e-5)
        gd = (q[:150, 1] + lt * .5) % 1
        ad = q[:150, 0] * 6.283
        DR.set(np.column_stack([1.9 * np.cos(ad) * (.5 + .5 * gd), .4 + 1.6 * np.sin(ad), 3.3 + .5 * np.sin(gd * PI)]), .045 * np.sin(gd * PI) * (.4 + q[:150, 3]) + 1e-5)
        s = math.sin(lt * 2.5)
        z.location = (-.15, -.42, .0)
        zi(T, t, z, (.44, -.26, lerp(1.12, 1.62, ease(seg(u, .2, .55))) + .03 * s, -1.4, .2), (-.42, -.26, lerp(1.10, 1.58, ease(seg(u, .3, .65))) - .03 * s, -1.4, .2), ease(seg(u, .05, .2)), yaw=.2 * math.sin(lt * 1.3), pitch=-.08, brows=.8, blink=lt - 1.1)
        cam((lerp(.8, -.5, ease(u)), lerp(-2.2, -5.6, ease(u)), lerp(1.55, 1.15, u)), (0, 0, lerp(1.50, 1.55, u)), 24, roll=lerp(-.05, .07, u))
        return {}
    return anim


def s_bill(S, T):
    """A lift that pushes itself! And who pays the bill? Burghi with an adding machine whose paper roll never stops, a pencil behind the ear, buried to the chest in paper."""
    A.air("cell", 1.05)
    SH = I.Shaft("storm", seed=39)
    L_ = I.Lift(lamp=70)
    b = I.burghi()
    MC = K.empty("mc", (.40, -.30, .62))
    K.prim("cube", "mc", I.RED(), MC, scale=(.21, .17, .11), size=2, bevel=.05)
    K.prim("cylinder", "mc", I.GOLD(), None, loc=(.40, -.30, .28), radius=.03, depth=.56, vertices=24)
    KY = []
    for i in range(12):
        KY.append(K.prim("cylinder", "mc", A.CREAM(), MC, loc=(-.12 + .08 * (i % 4), -.10 + .07 * (i // 4), .12), radius=.026, depth=.035, vertices=26, bevel=.006))
    K.prim("cylinder", "mc", A.STEEL(), MC, loc=(0, .16, .15), rot=(0, PI / 2, 0), radius=.045, depth=.36, vertices=30)
    PP = [M.sheet("pp", 6, 70, lambda a, c: (0, 0, 0), A.PAPER(), None) for _ in range(3)]
    X, Y = np.meshgrid(np.linspace(-1, 1, 6), np.linspace(0, 1, 70))
    K.tube("pc", [(.30, -.02, .20), (.36, -.12, .24), (.42, -.22, .28)], .014, I.SAFF(), bpy.data.objects["b_head"])
    I.key(1.1, (0, -.1, 1.))

    def anim(t, lt, u):
        SH.set(lt * 5)
        L_.dial(.95 + .03 * math.sin(lt * 21))
        s = math.sin(lt * 11)
        for i, o in enumerate(KY):
            o.location.z = .12 - .020 * (math.sin(lt * 17 + i * 2.1) > .7)
        L = lerp(1.2, 6.5, u)
        y = Y * L
        A.put(PP[0], np.column_stack([(.40 + .12 * X).ravel(), (-.12 + .10 * np.sin(y * 2.2 - lt * 7) * np.minimum(1, y)).ravel() + (.25 * np.minimum(1, y)).ravel() * 0, np.where(y < .75, .80 + y, 1.55 - .55 * (y - .75) - 0).ravel().clip(.04)]))
        for j in (1, 2):
            th = Y * (5 + 3 * j) + j * 2 - lt * .8
            r = .42 + .10 * np.sin(Y * 23 + j)
            zc = (.06 + .62 * u * (j / 2) + .16 * np.sin(Y * 17 + lt * 2 + j)).clip(.02)
            A.put(PP[j], np.column_stack([(-.24 + r * np.cos(th)).ravel(), (-.02 + r * .8 * np.sin(th)).ravel(), (zc + .11 * X).ravel()]))
        up = ease(seg(u, .55, .66))
        bu(T, t, lt, b, -.26, .0, .30, look=(lerp(.6, 0, up), lerp(-.7, .2, up)), wide=.5 + .7 * up, brow=lerp(.2, -.9, up), nod=lerp(.20, -.04, up), tilt=.05 * s, arms=(lerp(1.0, 2.2, up), 1.2 + .16 * s * (1 - up) + .9 * up), blink=lt - 1.3)
        cam((lerp(1.0, -.3, ease(u)), lerp(-2.15, -1.95, u), lerp(1.55, 1.15, u)), (.05, -.05, lerp(.92, 1.05, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_sun(S, T):
    """It is all on the sun! The bill flies out of the cage, through the cloud, up to a round amber sun with a bow tie who signs it with one ray, yawns, and hands it back."""
    A.air("milk", 1.1)
    I.clouds(-3.2, 1., 6, 40, (150, 110))
    SN = K.empty("sn", (.75, 3.6, 1.7))
    K.prim("uv_sphere", "sn", K.pbr("t_sf", (.80, .26, .010), .7, emit=(1, .24, .006), es=.32), SN, radius=.92, segments=90, ring_count=54)
    RY = []
    for i in range(16):
        a = i * PI / 8
        RY.append(K.prim("cone", "sn", I.SAFF(), SN, loc=(1.18 * math.cos(a), .1, 1.18 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.14, depth=.42, vertices=30))
    EY = []
    for s in (-1, 1):
        e = K.empty("se", (s * .26, -.84, .14), SN)
        K.prim("uv_sphere", "se", A.CREAM(), e, scale=(.17, .09, .20), segments=40, ring_count=24)
        p = K.prim("uv_sphere", "se", A.BLACK(), e, loc=(0, -.075, 0), scale=(.070, .035, .085), segments=30, ring_count=18)
        EY.append((e, p))
        K.tube("se", [(s * .10, -.90, .42), (s * .26, -.88, .50), (s * .44, -.80, .42)], .030, I.RED(), SN)
    MO = K.prim("uv_sphere", "se", A.INK(), SN, loc=(0, -.90, -.30), scale=(.16, .04, .03), segments=30, ring_count=18)
    BT = K.empty("bt", (0, -.72, -.72), SN)
    for s in (-1, 1):
        K.prim("cone", "bt", I.RED(), BT, loc=(s * .15, -.05, 0), rot=(0, -s * PI / 2, 0), radius1=.15, radius2=.03, depth=.28, vertices=30)
    PP = M.sheet("bl", 12, 16, lambda a, c: (0, 0, 0), A.PAPER(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 12), np.linspace(-1, 1, 16))
    z = I.ziad((-1.0, 1.0, .0), .30)
    I.puff((-1.0, 1.0, -.62), (.9, .8, .62), "lemon", None, 2)
    PN = K.empty("pen", (0, 0, 0))
    K.prim("cone", "pen", I.SAFF(), PN, loc=(0, 0, .21), radius1=.035, depth=.42, vertices=24).rotation_euler.x = 0
    SG = K.tube("sg", [(0, 0, 0)] * 9, .012, I.RED())
    I.key(1.25, (-.5, 1, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        SN.location.z = 1.62 + .05 * s
        SN.rotation_euler.y = .05 * math.sin(lt * 1.6)
        for i, o in enumerate(RY):
            o.scale.z = 1 + .16 * math.sin(lt * 5 + i * 1.6)
        q = ease(seg(u, .05, .30))
        c = Vector((-.55, .55, 1.45)).lerp(Vector((.30, 2.2, 1.35)), q) + Vector((0, 0, .35 * math.sin(PI * q)))
        a = 2 * PI * q
        P = []
        cx, sx = math.cos(a), math.sin(a)
        xx, yy = X.ravel() * .17, Y.ravel() * .24
        bend = .05 * np.sin(xx * 14 + lt * 6)
        A.put(PP, np.column_stack([c.x + xx, c.y + bend * cx - yy * sx * .5, c.z + yy * (.6 + .4 * cx)]))
        k = seg(u, .36, .58)
        C_ = [c + Vector((-.12 + .24 * j / 8, -.07, -.06 + .07 * math.sin(j * 2.3))) for j in range(9)]
        m = k * 8
        i0 = min(7, int(m))
        tip = C_[i0].lerp(C_[i0 + 1], m - i0)
        A.pts(SG, [C_[j] if j <= m else tip for j in range(9)])
        PN.location, PN.rotation_euler = tip + Vector((0, 0, .3 * (1 - seg(u, .30, .36)) + 1.0 * seg(u, .6, .7))), (.5, .6, 0)
        yw = math.sin(PI * seg(u, .68, .96))
        for e, p in EY:
            e.scale.z = 1 - .85 * yw
            p.location = (-.05, -.075, -.05)
        MO.scale = (.16 - .02 * yw, .04, .035 + .13 * yw)
        zi(T, t, z, (.44, -.28, 1.38 + .04 * s, -1.4, .2), (-.36, -.22, 1.10, -1., .3), ease(seg(u, .02, .15)), yaw=.45 - .35 * seg(u, .55, .7), pitch=-.08, brows=.7, blink=lt - 1.0)
        cam((lerp(-1.4, -.2, ease(u)), lerp(-1.9, -1.6, u), lerp(1.75, 1.45, u)), (lerp(-.35, .02, u), 1.8, lerp(1.42, 1.48, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim
