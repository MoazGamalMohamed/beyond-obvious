"""FILM 20, scene 1: a man jumps out of the sky.

Lines: (wind; a jet; one hard clunk; silence) 0 Z this man will jump out of his plane in one minute | 1 B why? is their food cold? | 2 Z his engine has stopped, at a height of fourteen kilometres! | 3 B that is higher than Mount Everest! | 4 Z and the air there: fifty below zero |
5 B he surely has a thick coat! | 6 Z no, his clothes are light, no pressure suit | 7 B and what is under him? | 8 Z black clouds, and in them something waits for him... (two handles; a bang; the canopy flies off) | 9 B he has really jumped!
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
SOURCES = [(2, 2, "Time 1959"), (4, 4, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_jet)), dict(t0=w(0) - .3, f=live(s_pilot)), dict(t0=w(1) - .3, f=live(s_waiter)), dict(t0=w(2) - .3, f=live(s_engine)), dict(t0=w(3) - .3, f=live(s_everest)), dict(t0=w(4) - .3, f=live(s_frost)), dict(t0=w(5) - .3, f=live(s_coat)),
            dict(t0=w(6) - .3, f=live(s_light)), dict(t0=w(7) - .3, f=live(s_under)), dict(t0=w(8) - .3, f=live(s_waits)), dict(t0=e(8) + .15, f=live(s_bang)), dict(t0=w(9) - .3, f=live(s_fall))]


def smoke(n=700, seed=2, col=(.10, .095, .07), es=.10, r=(.03, .10)):
    """A trail behind a point: set(P0, dir, t, k)."""
    q = np.random.default_rng(seed)
    D_ = W.Dots(n, col, es, "smk")
    a, b, c, s = q.random(n), q.normal(size=n), q.normal(size=n), q.uniform(*r, n)

    def f(p, d, t, k=1., L=5., wide=.35):
        g = (a + t * .9) % 1
        P = np.array(p)[None] + np.array(d)[None] * (g * L)[:, None]
        P[:, 0] += b * wide * g
        P[:, 2] += c * wide * g + .3 * g * g
        D_.set(P, s * (.3 + 1.6 * g) * np.minimum(1, (1 - g) * 4) * k + 1e-5)
    return f


def s_jet(S, T):
    """The edge of space at dusk. A thunder cloud taller than everything stands on the horizon; a tiny silver jet draws across, comes right at us, coughs one ball of smoke, and its fire goes out."""
    A.air("edge", 1.)
    I.tower((13, 46, -16), 1.25, seed=3)
    I.clouds(-7.5, 1., 4, 50, (170, 130))
    J = I.Jet((0, 0, 0), .8)
    SM = smoke()

    def anim(t, lt, u):
        q = ease(seg(u, 0, .86))
        x, y, z = lerp(-15, -1.3, q), lerp(28, 4.2, q), lerp(4.8, 1.9, q)
        J.E.location = (x, y, z + .06 * math.sin(lt * 3))
        J.E.rotation_euler = (.02, .22 * math.sin(lt * 1.1) - .15, .62)
        dead = seg(u, .70, .78)
        J.hot.scale = (.25 * (1 - .9 * dead), .10, .28 * (1 - .9 * dead))
        SM((x + 1.45, y + 2.0, z), (.55, .83, .05), lt, dead, 6.)
        cam((lerp(2.6, .2, ease(u)), lerp(-6.5, -4.6, u), lerp(1.0, 1.7, u)), (lerp(-1.5, -.4, u), 8, lerp(3.2, 1.9, u)), lerp(30, 25, u), roll=lerp(-.12, .06, u))
        return {}
    return anim


def cockpit(p=None, s=1.):
    """The open tub of the jet round a seated pilot at the origin (seat .45 below the hips)."""
    E = K.empty("tub", (0, 0, 0))
    sk = A.STEEL()
    V.lathe("tb", [(.40, .30), (.58, .42), (.62, .80), (.60, .98), (.55, 1.00), (.53, .80), (.40, .40)], sk, E, n=70, sy=1.75)
    K.prim("cube", "tb", A.LEATH(), E, loc=(0, .36, 1.05), rot=(-.08, 0, 0), scale=(.27, .07, .46), size=2, bevel=.05)
    K.prim("cube", "tb", A.LEATH(), E, loc=(0, .34, 1.58), scale=(.17, .07, .12), size=2, bevel=.04)
    for q in (-1, 1):
        K.prim("torus", "tb", I.SAFF(), E, loc=(q * .13, .27, 1.74), rot=(PI / 2 - .3, 0, 0), major_radius=.085, minor_radius=.018, major_segments=40)
    K.prim("cube", "tb", K.pbr("t_pn", (.045, .055, .035), .6), E, loc=(0, -.74, .98), rot=(.35, 0, 0), scale=(.42, .06, .20), size=2, bevel=.04)
    g = []
    for i in range(6):
        x, z = -.26 + .26 * (i % 3), 1.07 - .17 * (i // 3)
        K.prim("cylinder", "tb", A.CREAM(), E, loc=(x, -.68 + .06 * (i // 3) , z), rot=(PI / 2 + .35, 0, 0), radius=.070, depth=.02, vertices=40)
        g.append(K.tube("tb", [(x, -.66 + .06 * (i // 3), z), (x + .04, -.655 + .06 * (i // 3), z + .035)], .007, I.RED(), E))
    return E


def s_pilot(S, T):
    """This man will jump out of his plane in one minute. Over his shoulder and round to his face: the visor, his breath, one red lamp after the other; he looks at a wrist watch."""
    A.air("edge", 1.)
    I.clouds(-9, 1., 4, 40, (150, 110))
    cockpit()
    p = I.Pilot((0, .02, 0), mask=False)
    p.sit(.45)
    GL = K.prim("uv_sphere", "gl", K.pbr("t_g2", (.30, .50, .34), .03, coat=1., alpha=.10), None, loc=(0, .1, 1.05), scale=(.66, 1.15, .98), segments=70, ring_count=40)
    GL.visible_shadow = False
    K.tube("fr", [(-.64, -.25, 1.05), (-.45, -.25, 1.72), (0, -.25, 1.98), (.45, -.25, 1.72), (.64, -.25, 1.05)], .026, A.STEEL())
    K.prim("torus", "wt", I.GOLD(), p.E, loc=(.02, -.42, 1.16), rot=(.9, 0, 0), major_radius=.035, minor_radius=.010, major_segments=30)
    l = K.light("POINT", (.1, -.62, 1.30), 0, (1, .12, .03), .08)
    I.key(.95, (0, 0, 1.4))

    def anim(t, lt, u):
        l.data.energy = 9 * (math.sin(lt * 9) > 0)
        k = seg(u, .45, .60)
        p.arm(-1, (lerp(-.22, -.03, k), -.42, lerp(1.02, 1.18, k)))
        p.arm(1, (.20, -.52, .95 + .02 * math.sin(lt * 14)))
        p.H.rotation_euler = (.16 + .16 * k, .03 * math.sin(lt * 5), .22 * math.sin(lt * 1.2) * (1 - k))
        p.look(-.3 * k, -.8 * k, .1 if .30 < u < .33 else 1, .25)
        a = lerp(-1.25, .30, ease(u))
        cam((1.62 * math.sin(a), -1.62 * math.cos(a), lerp(1.95, 1.66, u)), (0, .05, 1.42), 25, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_waiter(S, T):
    """Why? Is their food cold? Burghi on a little trolley wheels past on a wing of cloud with a steel cover; he lifts it: a chicken of ice."""
    A.air("edge", 1.15)
    I.floor("lemon", 5, flat=1.6)
    b = I.burghi()
    TR = K.empty("tro", (.42, .58, .0))
    for z in (.30, .66):
        K.prim("cube", "tr", I.GOLD(), TR, loc=(0, 0, z), scale=(.36, .24, .012), size=2, bevel=.008)
    for x in (-.33, .33):
        for y in (-.21, .21):
            K.prim("cylinder", "tr", I.GOLD(), TR, loc=(x, y, .38), radius=.014, depth=.66, vertices=16)
            K.prim("torus", "tr", A.BLACK(), TR, loc=(x, y, .05), rot=(0, PI / 2, 0), major_radius=.038, minor_radius=.014, major_segments=24)
    K.prim("cylinder", "tr", A.STEEL(), TR, loc=(0, 0, .685), radius=.22, depth=.018, vertices=60, bevel=.006)
    CK = K.empty("chk", (0, 0, .70), TR)
    K.prim("uv_sphere", "ck", I.ICE(), CK, loc=(0, .02, .085), scale=(.115, .150, .090), segments=40, ring_count=24)
    for s in (-1, 1):
        K.prim("uv_sphere", "ck", I.ICE(), CK, loc=(s * .075, -.10, .115), rot=(.7, 0, s * .3), scale=(.038, .080, .042), segments=26, ring_count=16)
        K.prim("uv_sphere", "ck", I.FROST(), CK, loc=(s * .095, -.175, .165), radius=.026, segments=18, ring_count=12)
    CV = K.empty("cov", (0, 0, .695), TR)
    V.lathe("cv", [(.200, 0), (.198, .06), (.165, .14), (.08, .19), (0, .20)], A.STEEL(), CV, n=70)
    K.prim("uv_sphere", "cv", I.GOLD(), CV, loc=(0, 0, .215), radius=.022, segments=20, ring_count=12)
    SN = I.snowdots(160, ((.2, .65), (.35, .80), (.72, 1.35)), 3)
    I.key(1.3, (0, .6, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 3.6)
        x = lerp(1.6, 0, ease(seg(u, 0, .32)))
        TR.location.x = .42 + x
        k = ease(seg(u, .36, .50))
        bu(T, t, lt, b, -.36 + x, .92, .32, z=.02, look=(.5, -.4), wide=.6 + .4 * k, brow=.9, nod=.06 + .04 * s, tilt=-.12, arms=(.9 + .2 * s, lerp(1.35, 2.35, k)), blink=lt - 1.6)
        CV.location = (.02 * k, .10 * k, .695 + .56 * k)
        CV.rotation_euler = (0, .5 * k, 0)
        CK.rotation_euler.z = lt * .9
        SN(lt, .7, .2, k)
        cam((lerp(1.2, .1, ease(u)), lerp(-1.75, -1.30, u), lerp(1.30, 1.18, u)), (.12, .7, .92), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_engine(S, T):
    """His engine has stopped, at fourteen kilometres! The camera hangs behind the dead mouth of the jet, black and smoking; it dives past the wing and looks down the whole height: the cloud tops like foam far below, the cloud tower next to it."""
    A.air("edge", 1.)
    I.clouds(-15, 1., 4, 50, (190, 150))
    I.tower((-9, 26, -17), 1.0, seed=3)
    J = I.Jet((0, 3.0, 0), 1.)
    J.hot.hide_render = True
    K.prim("uv_sphere", "hk", A.BLACK(), J.E, loc=(0, 2.98, 0), scale=(.25, .06, .28), segments=30, ring_count=18)
    SM = smoke(900, 3, r=(.02, .07))
    K.light("AREA", (-5, 4, 3), 500, (1, .66, .30), 3, (0, 4, 0)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(u)
        J.E.rotation_euler = (.10 * u, .16 * math.sin(lt * 1.4), PI + .30)
        SM((-.75, .30, 0), (-.25, -.9, .10), lt * .6, 1., 4., .22)
        cam((lerp(.6, 4.6, k), lerp(-3.6, 1.0, k), lerp(.35, 3.3, k)), (lerp(-.2, -1.4, k), lerp(3, 6.5, k), lerp(0, -3.0, k)), lerp(30, 24, k), roll=lerp(-.05, .20, k))
        return {}
    return anim


def s_everest(S, T):
    """That is higher than Everest! Burghi in a climber's knot of ropes has just planted his flag on a mountain top; a shadow; he bends back: the jet passes far, far above his head; the flag droops."""
    A.air("edge", 1.25)
    I.clouds(-6, 1., 9, 40, (150, 110))
    m = mat("t_ro", (.17, .12, .070), .95, bump=1., bscale=4, col2=(.52, .46, .32), cscale=1.1)

    def h(x, y):
        d = math.hypot(x, y - .9)
        return -.95 * max(0, d - .55) ** .86 + .5 * K.ridge(x * .5, y * .5, 2, 5) * min(1, d * .5) - .02
    K.terrain("pk", m, (26, 22), 260, lambda a, c: h(a, c + 6), None).location = (0, 6, 0)
    b = I.burghi()
    P = K.empty("fl", (.52, .78, h(.5, .78) - .05))
    K.tube("fl", [(0, 0, 0), (0, 0, .8), (0, 0, 1.6)], .018, A.WOOD(), P)
    FL = M.sheet("fs", 20, 10, lambda a, c: (0, 0, 0), I.SAFF(), P)
    X, Y = np.meshgrid(np.linspace(0, 1, 20), np.linspace(0, 1, 10))
    K.tube("rp", [(-.28, .60, .40), (0, .55, .30), (.28, .62, .42), (.10, .95, .55), (-.25, 1.1, .45)], .018, I.SILK())
    J = I.Jet((0, 0, 0), .30)
    I.key(1.35, (0, .8, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        k = ease(seg(u, .40, .58))
        bu(T, t, lt, b, -.18, .9, .10, z=.03, look=(.2, lerp(.0, 1., k)), wide=.3 + .8 * k, brow=lerp(.9, -.8, k), nod=-.42 * k, tilt=.05 * s, arms=(.6 + .5 * k, 1.9 - .7 * k), blink=lt - 1.2)
        d = 1 - k
        A.put(FL, np.column_stack([(X * lerp(.16, .60, d)).ravel(), (.06 * np.sin(X * 7 - lt * 9) * (X + .1) * (.4 + d)).ravel(), (1.56 - .40 * Y - (1 - d) * .50 * X ** 1.3 + .03 * np.sin(X * 6 - lt * 8)).ravel()]))
        J.E.location = (lerp(5.5, -2.5, seg(u, .3, 1)), 9, 7.2)
        J.E.rotation_euler = (0, 0, -PI / 2 + .1)
        cam((lerp(1.5, .5, ease(u)), lerp(-1.9, -2.3, u), lerp(1.0, .30, u)), (.05, 1.3, lerp(.95, 1.75, k)), lerp(26, 22, k), roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_frost(S, T):
    """The air there: fifty below zero. Ziad beside a brass thermometer as tall as himself; the red column drops out of the bottom, frost climbs over glass, over his collar, his breath falls as snow."""
    A.air("edge", 1.1)
    I.floor("ice", 7, flat=1.8)
    z = I.ziad((-.40, .95, 0), .20)
    TH = K.empty("th", (.52, .80, 0))
    K.prim("cube", "th", A.WOOD(), TH, loc=(0, .05, 1.05), scale=(.20, .030, .98), size=2, bevel=.04)
    K.prim("uv_sphere", "th", I.RED(), TH, loc=(0, -.03, .28), radius=.105, segments=36, ring_count=22)
    GLS = K.pbr("t_gt", (.70, .86, .66), .04, coat=1., alpha=.35)
    K.prim("cylinder", "th", GLS, TH, loc=(0, -.03, 1.12), radius=.045, depth=1.55, vertices=40)
    CO = K.prim("cylinder", "th", I.RED(), TH, loc=(0, -.03, .3), radius=.032, depth=1., vertices=30)
    for i in range(13):
        K.prim("cube", "th", A.INK(), TH, loc=(.105, .015, .46 + .11 * i), scale=(.030 if i % 2 else .045, .004, .005), size=2)
    FR = [I.stone((0, 0, 0), .045, i, TH, I.FROST(), .5, 3) for i in range(36)]
    q = random.Random(4)
    Q = [(q.choice((-1, 1)) * q.uniform(.10, .20), q.uniform(-.03, .03), .12 + 1.85 * i / 36) for i in range(36)]
    SN = I.snowdots(260, ((-2, 2), (-.3, 2.6), (0, 2.6)), 5)
    I.key(1.25, (0, .9, 1.3), (1, .80, .50), (.50, 1, .74))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .62))
        h = lerp(1.45, .10, k)
        CO.scale.z, CO.location.z = h, .30 + h / 2
        for i, (o, p) in enumerate(zip(FR, Q)):
            o.location = p
            o.scale = (max(1e-4, seg(u, .30 + .010 * i, .42 + .010 * i)),) * 3
        SN(lt, -.8, .6)
        s = math.sin(lt * 2.4)
        sh = seg(u, .5, .7) * math.sin(lt * 37) * .012
        g = A.grip(z, (.30, .66, 1.36), -1.2, .3)
        zi(T, t, z, (g[0], g[1], g[2] + .04 * s, g[3], g[4]), (-.14 + sh, -.22, 1.20, -.4, .8), ease(seg(u, .06, .26)), .8 * seg(u, .5, .7), yaw=.45 - .4 * seg(u, .55, .7), brows=.6, blink=lt - 1.1, lean=.05)
        cam((lerp(1.2, .05, ease(u)), lerp(-1.75, -1.40, u), lerp(1.55, 1.42, u)), (.05, .9, lerp(1.15, 1.28, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_coat(S, T):
    """He surely has a thick coat! Burghi wears five fur coats one over the other, a ball with a face; he waddles, tips over and rolls."""
    A.air("edge", 1.25)
    I.floor("lemon", 11, flat=2.4)
    b = I.burghi()
    B = bpy.data.objects["b_body"]
    F = [mat("t_f%d" % i, c, 1., bump=1.6, bscale=26, col2=tuple(.6 * q for q in c), cscale=8) for i, c in enumerate(((.42, .20, .06), (.70, .50, .24), (.18, .20, .07), (.52, .10, .02)))]
    for i, (m, r) in enumerate(zip(F, (.36, .43, .50, .57))):
        V.lathe("co", [(r * .55, .47 - .045 * i), (r * .98, .36 - .05 * i), (r * 1.06, .10 - .02 * i), (r * 1.02, -.12 - .02 * i), (r * .9, -.14 - .02 * i), (r * .85, .1)], m, B, n=60)
    for s in (-1, 1):
        K.prim("uv_sphere", "co", F[3], B, loc=(s * .60, -.06, .12), rot=(0, -s * .7, 0), scale=(.26, .15, .13), segments=40, ring_count=24)
    K.prim("torus", "co", F[1], B, loc=(0, 0, .44), major_radius=.26, minor_radius=.085, major_segments=60)
    SN = I.snowdots(260, ((-2, 2), (-.3, 2.6), (0, 2.6)), 6)
    I.key(1.35, (0, .8, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        k = seg(u, .72, 1)
        bu(T, t, lt, b, lerp(.35, -.05, seg(u, 0, .7)) - 1.1 * k ** 2, .95, .10 * s, z=.05 + .10 * math.sin(PI * min(1, k * 1.2)), look=(.1, .2), wide=.5 + .5 * k, brow=.8 - 1.6 * (k > 0), tilt=0, nod=-.05, arms=(1.2, 1.2), blink=lt - .9)
        b.rotation_euler = (0, .10 * s * (1 - k) - 1.5 * k ** 1.6, .10 * s)
        SN(lt, -.8, .6)
        cam((lerp(-1.4, .5, ease(u)), lerp(-1.9, -1.7, u), lerp(1.0, 1.2, u)), (.02 - .35 * k, .9, .92), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_light(S, T):
    """No: light clothes and no pressure suit. The pilot stands on a tailor's round stage like a doll and turns; from the left comes a cream pressure suit with a big ring, he may not have it; it walks on alone."""
    A.air("edge", 1.2)
    I.floor("lemon", 13, flat=2.2)
    V.lathe("st", [(0, .10), (.62, .10), (.66, .08), (.66, 0)], I.GOLD(), None, n=90)
    V.lathe("st", [(0, .108), (.56, .108), (.565, .10)], I.CARP(), None, n=90)
    p = I.Pilot((0, .75, 0))
    p.z0 = .108
    for n in [o for o in bpy.data.objects if o.name.startswith("st") and o.type == "MESH" and o.parent is None]:
        n.location.y = .75
    SU = A.Man((1.4, 1.5, 0), .0, (.80, .76, .56), hat=None, beard=None, s=1.02, pants=(.78, .74, .54), skin=(.80, .75, .55))
    for o in SU.H.children_recursive:
        o.hide_render = True
    K.prim("torus", "su", I.GOLD(), SU.H, loc=(0, 0, .0), major_radius=.150, minor_radius=.030, major_segments=60)
    K.prim("uv_sphere", "su", K.pbr("t_g3", (.40, .60, .42), .03, coat=1., alpha=.22), SU.H, loc=(0, 0, .19), radius=.235, segments=60, ring_count=36)
    for i in range(5):
        K.prim("torus", "su", I.SAFF(), SU.E, loc=(0, 0, .74 + .11 * i), scale=(1, .82, 1), major_radius=.268 - .012 * i, minor_radius=.012, major_segments=60)
    SN = I.snowdots(220, ((-2, 2), (-.3, 2.6), (0, 2.6)), 8)
    I.key(1.3, (0, .8, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        p.walk(0, 0)
        p.E.rotation_euler.z = -.9 + 1.5 * ease(seg(u, 0, .6)) + .05 * math.sin(lt * 23)
        c = seg(u, .45, .65)
        p.arm(-1, (lerp(-.42, .10, c), -.26, lerp(.98, 1.10, c)))
        p.arm(1, (lerp(.42, -.10, c), -.28, lerp(.98, 1.04, c)))
        p.H.rotation_euler = (.0, .04 * math.sin(lt * 31) * c, -.45 * c)
        p.look(.8 * c, 0, .1 if .30 < u < .33 else 1, .3 * c)
        d = lt * .55
        SU.E.location = (2.2 - d, 1.65, 0)
        SU.E.rotation_euler.z = -PI / 2 + .25
        SU.walk(lt * 5, 1.)
        SU.arm(1, (.32, -.12 * math.sin(lt * 5), .82))
        SU.arm(-1, (-.42, -.20, 1.55 + .08 * math.sin(lt * 9)))
        SN(lt, -.8, .6)
        cam((lerp(-1.2, .55, ease(u)), lerp(-1.95, -1.65, u), lerp(1.55, 1.40, u)), (.10, .9, lerp(.98, 1.10, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_under(S, T):
    """And what is under him? Burghi lies on his belly on the wing of the flying jet, holds his hat and looks over the edge; the camera swings over the edge with him: a black hole with green light in it."""
    A.air("edge", 1.1)
    I.clouds(-11, 1., 4, 46, (170, 130))
    I.tower((3.5, 11, -21), 1.0, "dark", seed=5)
    J = I.Jet((-3.0, 2.0, -.30), 1.5)
    J.E.rotation_euler.z = .0
    b = I.burghi()
    I.key(1.3, (0, .8, .7))
    LT = K.light("POINT", (3.2, 9, -7.5), 0, (.60, 1, .55), 2.)

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        LT.data.energy = 9000 * V.zap(lt, [1.0, 1.7])
        J.E.location.z = -.30 + .03 * math.sin(lt * 2.4)
        b.rotation_euler = (1.15, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.2, -.9), wide=.9, brow=-.7, nod=-.62, tilt=.05 * s, arms=(2.2, 1.5 + .1 * s), blink=lt - 1.0)
        b.location = (.62, 1.75, .33 + .03 * math.sin(lt * 2.4))
        k = ease(seg(u, .35, 1))
        cam((lerp(1.9, 2.5, k), lerp(-1.2, -.6, k), lerp(.55, 2.2, k)), (lerp(.62, 1.3, k), lerp(1.0, 2.4, k), lerp(.75, -.75, k)), lerp(26, 22, k), roll=lerp(-.05, .16, k))
        return {}
    return anim


def s_waits(S, T):
    """Black clouds, and in them something waits for him... Straight down on the anvil; the cloud opens like a pair of lift doors, and warm lamp light and one long bell come out of the slit."""
    A.air("edge", .8)
    q = random.Random(3)
    P = []
    for i in range(130):
        a, d = i * 2.4, 11 * math.sqrt((i + .5) / 130)
        P.append((I.puff((d * math.cos(a), 12 + .8 * d * math.sin(a), -3.4 + q.uniform(-.4, .4) - .02 * d * d), q.uniform(1.0, 1.8), "dark", None, i), d * math.cos(a)))
    DR = []
    for s in (-1, 1):
        E = K.empty("dr", (0, 11.2, -1.4))
        K.prim("cube", "dr", I.GOLD(), E, loc=(s * .85, 0, 0), scale=(.84, .06, 1.75), size=2, bevel=.03)
        for i in range(4):
            K.tube("dr", [(s * (.16 + .22 * i + .0), -.09, -1.5), (s * (.16 + .22 * i), -.09, 0), (s * (.16 + .22 * i), -.09, 1.5)], .018, I.RED(), E)
        DR.append((E, s))
    GW = K.prim("cube", "gw", K.pbr("t_gw", (1, .62, .20), .5, emit=(1, .50, .09), es=1.6), None, loc=(0, 11.9, -1.4), scale=(1.65, .04, 1.72), size=2)
    l = K.light("AREA", (0, 11.0, -1.4), 0, (1, .60, .20), 2.4, (0, 4, -.6))
    K.light("AREA", (-4, 6, 6), 700, (.60, 1, .66), 4, (0, 12, -2)).visible_glossy = False
    F = K.empty("dia", (0, 11.1, .55))
    K.mesh("df", [(0, 0, 0)] + [(1.0 * math.cos(a), 0, 1.0 * math.sin(a)) for a in np.linspace(0, PI, 41)], [(0, i + 2, i + 1) for i in range(40)], A.CREAM(), F, smooth=False)
    K.tube("df", [(1.0 * math.cos(a), -.01, 1.0 * math.sin(a)) for a in np.linspace(0, PI, 21)], .05, I.GOLD(), F)
    for i in range(11):
        a = PI * (.06 + .88 * i / 10)
        K.tube("df", [(.80 * math.cos(a), -.02, .80 * math.sin(a)), (.92 * math.cos(a), -.02, .92 * math.sin(a))], .018, A.INK(), F)
    N = K.empty("ne", (0, -.04, 0), F)
    K.tube("df", [(0, 0, -.05), (0, 0, .4), (0, 0, .78)], .035, I.RED(), N, [1.2, 1, .25])
    BL = [I.Bolt((-6, 14, 1), (-2.2, 10, -3), 3, .03), I.Bolt((6.5, 13, .5), (3, 9, -3), 5, .03)]

    def anim(t, lt, u):
        k = ease(seg(u, .42, .80))
        for E, s in DR:
            E.location.x = s * 1.30 * k
        l.data.energy = 900 * k
        N.rotation_euler.y = lerp(-1.3, 1.3, ease(seg(u, .1, .5))) + .05 * math.sin(lt * 20)
        for i, B in enumerate(BL):
            B.on(V.zap(lt, [.5 + .9 * i, 2.4 + .5 * i]))
        for i, (o, x) in enumerate(P):
            o.location.x = x + .12 * math.sin(lt + i)
        cam((lerp(1.6, 0, ease(u)), lerp(-2.5, 3.6, ease(u)), lerp(2.2, -.2, ease(u))), (0, 11, lerp(-2.2, -.9, u)), 26, roll=lerp(.16, 0, u))
        return {}
    return anim


def s_bang(S, T):
    """Two handles over his head; he pulls; bang: the glass flies off, the wind tears in; the seat of the man is empty."""
    A.air("edge", 1.)
    I.clouds(-9, 1., 4, 40, (150, 110))
    cockpit()
    p = I.Pilot((0, .02, 0))
    p.sit(.45)
    CN = K.empty("cn", (0, .1, 1.05))
    K.prim("uv_sphere", "gl", K.pbr("t_g2", (.30, .50, .34), .03, coat=1., alpha=.16), CN, scale=(.66, 1.15, .98), segments=70, ring_count=40).visible_shadow = False
    K.tube("fr", [(-.64, -.35, 0), (-.45, -.35, .67), (0, -.35, .93), (.45, -.35, .67), (.64, -.35, 0)], .030, A.STEEL(), CN)
    PF = W.Dots(420, (.86, .74, .46), .5, "pf")
    q = np.random.default_rng(2)
    d = q.normal(size=(420, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    v = q.uniform(.4, 1.6, 420)
    I.key(1., (0, 0, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .24))
        for s in (-1, 1):
            p.arm(s, (s * lerp(.22, .13, k), lerp(-.5, .10, k), lerp(1.0, 1.78 - .10 * seg(u, .28, .36), k)))
        b = seg(u, .38, 1)
        p.look(0, .6, 1 - .9 * (.26 < u < .40), .5)
        CN.location = (.4 * b, .1 + 5 * b, 1.05 + 5.5 * b ** .8 * (b > 0))
        CN.rotation_euler = (-2.2 * b, .6 * b, 0)
        g = seg(u, .44, 1)
        p.E.location = (0, .02 + 2.2 * g ** 1.6, p.z0 + 6.5 * g ** 1.2)
        p.E.rotation_euler.x = -.8 * g
        r = 1.6 * (1 - math.exp(-b * 6))
        PF.set(np.array([0, .1, 1.3])[None] + d * (r * v)[:, None] + np.array([0, 2.5 * b * b, 0])[None], .035 * (b > 0) * (1 - b) + 1e-5)
        sh = .03 * math.sin(lt * 60) * (0 < b < .4)
        cam((lerp(-1.3, -1.7, u) + sh, lerp(-1.5, -2.6, ease(b)), lerp(1.75, 1.2, b)), (.05, .1 + .5 * b, lerp(1.45, 2.3, ease(b)) + sh), lerp(25, 22, b), roll=lerp(.04, -.12, u))
        return {}
    return anim


def s_fall(S, T):
    """He has really jumped! Burghi hangs out of a cloud with opera glasses, mouth open; beside him the tiny man tumbles down past the whole tower and into the black."""
    A.air("edge", 1.2)
    I.tower((3.2, 13, -10.5), .75, "lemon", seed=3)
    I.clouds(-9, 1., 4, 46, (170, 130))
    I.bank([(-.9, 1.1, -.30, .55), (-.3, 1.2, -.42, .5), (-1.5, 1.3, -.2, .6), (.2, 1.4, -.55, .45), (-.8, 1.9, .0, .7)], "lemon", 4)
    b = I.burghi()
    p = I.Pilot((0, 0, 0), s=.62)
    BN = K.empty("bn", (0, -.36, .27), bpy.data.objects["b_head"])
    for s in (-1, 1):
        K.prim("cylinder", "bn", I.GOLD(), BN, loc=(s * .10, .0, 0), rot=(PI / 2, 0, 0), radius=.062, depth=.16, vertices=40, bevel=.01)
        K.prim("cylinder", "bn", K.pbr("t_ln", (.02, .05, .03), .02, coat=1.), BN, loc=(s * .10, -.082, 0), rot=(PI / 2, 0, 0), radius=.052, depth=.01, vertices=40)
    I.key(1.35, (-.4, .8, .8))

    def anim(t, lt, u):
        s = math.sin(lt * 8)
        k = ease(seg(u, .30, .42))
        BN.location = (0, -.38, lerp(.27, -.30, k))
        bu(T, t, lt, b, -.58, .82, .42, z=-.08, look=(.7, lerp(.4, -.7, ease(u))), wide=1.1, brow=.9, nod=lerp(-.12, .20, ease(u)), tilt=.06 * s, arms=(2.0 - .6 * k, 2.0 - .6 * k + .2 * s * k), blink=lt - 2.4)
        q = seg(u, 0, 1)
        p.E.location = (lerp(.9, 1.45, q), lerp(2.6, 7.5, q), lerp(2.6, -3.4, q ** 1.5))
        p.E.rotation_euler = (2.0 + lt * 1.9, .5 * math.sin(lt * 2), lt * 1.1)
        p.pose(t, ((-.62, -.10 + .2 * math.sin(lt * 9), 1.35), (.62, -.10 - .2 * math.sin(lt * 9), 1.30)), .8, 9)
        cam((lerp(.9, .35, ease(u)), lerp(-1.9, -1.6, u), lerp(.55, 1.15, u)), (.12, 1.4, lerp(.95, .60, u)), 23, roll=lerp(-.05, .08, u))
        return {}
    return anim
