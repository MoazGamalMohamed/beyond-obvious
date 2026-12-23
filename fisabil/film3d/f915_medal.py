"""FILM 9, scene 15: the podium. A medal, a small thief, a small winner, Karen's secret; and the door to film 10: the sea that dried up.

Lines: 0 B and now the gold medal! | 1 Z Burghi, what is in your belly? | 2 B nothing... well, a very small stone | 3 Z many take them; outside the lake their magic is lost | 4 B I am sorry, little one, back to the stadium | (a last thin pane takes her along) | 5 B my little one leads, she has won! | 6 Z one secret remains: nobody has seen Karen and the giants move | 7 B perhaps she waits for a better commentator | 8 Z and you, who was your accused? tell us | 9 B and follow us! the lake dried up, that is easy | 10 Z but what if the whole sea dried up? | 11 B impossible! which sea? | 12 Z the Mediterranean; it has happened before
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f905_devil import Dancer
    from f908_karen import lantern
    from f913_race import Plates, sunny, bigpane
    from f914_secret import eyes, trio
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "Smithsonian Magazine"), (6, 6, "Scripps, UC San Diego"), (12, 12, "Garcia-Castellanos et al., Nature 2009")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_medal)), dict(t0=w(1) - .3, f=live(s_belly)), dict(t0=w(2) - .3, f=live(s_tiny)), dict(t0=w(3) - .3, f=live(s_shelf)), dict(t0=w(4) - .3, f=live(s_sorry)), dict(t0=T.we(4) + .2, f=live(s_takes)), dict(t0=w(5) - .3, f=live(s_won)),
            dict(t0=w(6) - .3, f=live(s_karen)), dict(t0=w(7) - .3, f=live(s_better)), dict(t0=w(8) - .3, f=live(s_lineup)), dict(t0=w(9) - .3, f=live(s_plug)), dict(t0=w(10) - .3, f=live(s_sea)), dict(t0=w(11) - .3, f=live(s_which)), dict(t0=w(12) - .3, f=live(s_med))]


def medal(col=(1, .66, .22), n=1, r=.13):
    """A medal on a ribbon, faces -y, hangs from (0, 0, 0)."""
    E = K.empty("md", (0, 0, 0))
    g = K.pbr("mdl%.2f" % col[1], col, .22, 1.)
    for s in (-1, 1):
        K.tube("md", [(s * .10, 0, 0), (s * .05, -.01, -.13), (0, -.015, -.25)], .022, K.pbr("rbn", (.62, .06, .02), .6), E)
    K.prim("cylinder", "md", g, E, loc=(0, -.02, -.25 - r), rot=(PI / 2, 0, 0), radius=r, depth=.028, vertices=70, bevel=.008)
    K.prim("torus", "md", g, E, loc=(0, -.034, -.25 - r), rot=(PI / 2, 0, 0), major_radius=r * .84, minor_radius=.007, major_segments=60)
    P = K.empty("mdn", (0, -.040, -.25 - r), E)
    d = V.digits(R.ar(n), K.pbr("bbn", (.70, .03, .01), .4), .34, .004, .003, P, (0, 0, 0))
    bpy.context.view_layer.update()
    bb = [Vector(c) for c in d.bound_box]
    d.location = (-(bb[0].x + bb[6].x) / 2, 0, -(bb[0].y + bb[6].y) / 2)
    return E


def small(s=.095, name="tny", face=True):
    """The little one from the belly: a pebble with a red band and two big eyes."""
    E = R.stone(s, seed=41, band=R.RED, name=name, col=(.30, .19, .12))
    if face:
        eyes(E, (0, -.80 * s, .62 * s), s * 2.2, mouth=False)
    return E


def ribbons(n, seed=1, cols=((1, .52, .04), (1, .76, .18), (.04, .42, .30)), top=3.2):
    q = random.Random(seed)
    CF = [W.Dots(n, c, .8, "cf%d" % i) for i, c in enumerate(cols)]
    A0 = [np.array([(q.uniform(-2.6, 2.6), q.uniform(-.6, 3.0), q.random(), q.uniform(.7, 1.3), q.uniform(0, 6)) for _ in range(n)]) for _ in cols]

    def move(t, k=1.):
        for D, a in zip(CF, A0):
            s = (a[:, 2] + t * .30 * a[:, 3]) % 1
            D.set(np.stack([a[:, 0] + .22 * np.sin(t * 3 + a[:, 4]), a[:, 1], top * (1 - s)], 1), (.009 + .010 * np.abs(np.sin(t * 6 + a[:, 4]))) * k + .0001)
    return move


def s_medal(S, T):
    """And now the gold medal! A podium of dried mud before the setting sun: Lightning, Nancy, and on the third step the stone that looks like a tortoise. Burghi hangs a medal round the first one's neck, which she has not got."""
    R.lake("dusk", seed=230, sunx=-3)
    cl = K.pbr("pdc", (.46, .25, .12), .9, bump=.7, bscale=7, col2=(.30, .15, .07), cscale=3.)
    ST = []
    for x, h, n in ((0, .62, 1), (-.92, .42, 2), (.92, .28, 3)):
        K.prim("cube", "pod", cl, None, loc=(x, .35, h / 2), scale=(.45, .42, h / 2), size=2, bevel=.05)
        d = V.digits(R.ar(n), K.pbr("cnt", (1, .52, .02), .3, coat=.6, emit=(1, .35, .01), es=.4), .55, .012, .004, None, (x, -.085, 0))
        bpy.context.view_layer.update()
        bb = [Vector(c) for c in d.bound_box]
        d.location = (x - (bb[0].x + bb[6].x) / 2, -.085, h / 2 - (bb[0].y + bb[6].y) / 2)
        s = R.bolt(.33) if n == 1 else R.stone(.30, seed=52, num=2, band=(.03, .36, .26), name="nan") if n == 2 else R.stone(.27, seed=33, num=3, band=(1, .52, .04), name="thr")
        s.location = (x, .35, h)
        ST.append((s, x, h))
    M = [medal(c, n) for c, n in (((1, .66, .22), 1), ((.72, .74, .70), 2), ((.72, .32, .10), 3))]
    for m in M:
        m.scale = (.85,) * 3
    mv = ribbons(60, 4)
    b = R.burghi()
    z = R.ziad((1.95, .75, 0), -.45)

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, .5, 1.2))
        place(b, -.02, .98, .60 + .0 * k, 0)
        C.act(t, T.amp(t, "B"), look=(0, -.4), wide=.9, brow=.8, yaw=.1 * math.sin(lt * 2), nod=.12, arms=(1.5 - .5 * k, 1.5 - .5 * k), blink=lt - 1.5)
        M[0].location = (0, lerp(.55, -.02, k), lerp(1.85, .62 + .36, k))
        M[1].location, M[2].location = (-.92, -.02, .42 + .32), (.92, .02, .28 + .30)
        for i, m in enumerate(M):
            m.rotation_euler = (.12, .12 * math.sin(lt * 4 + i) * math.exp(-.6 * max(0, lt - 1.1)), 0)
        for s, x, h in ST:
            s.location.z = h + .04 * abs(math.sin(lt * 7 + x)) * (lt > 1.2)
        hands(z, HANG, ((.14 + .05 * math.sin(lt * 14), -.40, 1.12, .0, .6), (-.14 - .05 * math.sin(lt * 14), -.40, 1.12, .0, .6)), ease(seg(lt, .2, .5)))
        K.face(z, brows=.8, lids=.15, jaw=.25, yaw=-.2, blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-1.8, .5, ease(u)), lerp(-3.4, -4.4, u), lerp(.45, 1.25, u)), (lerp(-.1, .15, u), .2, lerp(.82, .98, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_belly(S, T):
    """Burghi. What is in your belly? Ziad knocks on it, as at a door: something rolls from left to right in there, and the belly follows."""
    R.lake("dusk", seed=231, sunx=4)
    b = R.burghi()
    z = R.ziad((-.98, .10, 0), .95)
    RG = [K.prim("torus", "rg", K.pbr("rng", (1, .74, .30), .6, alpha=.5, emit=(1, .6, .2), es=.4), None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.03, major_segments=50) for _ in range(3)]
    kn = (1.1, 1.4, 1.7)

    def anim(t, lt, u):
        h = sum(math.exp(-12 * (lt - a)) for a in kn if lt > a)
        place(b, .30, .0, 0, -.45)
        b.rotation_euler.y = .06 * math.sin(max(0, lt - 1.1) * 7) * (lt > 1.1) * math.exp(-.4 * max(0, lt - 1.1))
        C.act(t, 0, look=(lerp(.2, -.9, seg(lt, .8, 1.0)) if lt < 2 else .8, .3 * (lt > 2)), wide=lerp(.3, 1., seg(lt, .9, 1.1)), brow=-.7, yaw=lerp(.0, .3, seg(lt, 1.9, 2.1)), arms=(.6, .6), blink=lt - 2.2, shake=.3)
        z.rotation_euler.x = .10
        hands(z, HANG, ((.24, -.62 - .10 * h, .74, .0, .3), (-.28, -.18, .95, .2, .9)), ease(seg(lt, .4, .9)))
        K.face(z, brows=.8 * (lt > .9), lids=.3, jaw=T.amp(t, "Z"), yaw=.05, pitch=.22, blink=lt - 2.)
        S3.wear(z)
        for a, r in zip(kn, RG):
            f = lt - a
            r.location, r.scale = (-.08, -.05, .60) if 0 < f < .5 else (0, 0, -9), (.05 + .6 * max(0, f), .05 + .6 * max(0, f), .2)
        cam((lerp(1.2, -.1, ease(u)), lerp(-2.7, -2.6, u), lerp(.55, .95, u)), (lerp(-.20, -.22, u), .0, lerp(.92, .95, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_tiny(S, T):
    """Nothing... well, a very small stone. The little one sits on his claw in the light of the evening, red band, two big eyes, and looks up at him, then at us."""
    R.lake("dusk", seed=232, sunx=5)
    b = R.burghi()
    LT = small(.115)
    PU = [o for o in LT.children if o.name.startswith("ey")]
    K.light("SPOT", (-1.4, -2.2, 3.0), 260, (1, .84, .55), .1, (0, -.4, .8), angle=24, blend=.4)

    def anim(t, lt, u):
        k = ease(seg(lt, .7, 1.25))
        place(b, .22, .25, 0, -.15)
        C.act(t, T.amp(t, "B"), look=(lerp(.7, -.45, k), lerp(.4, -.7, k)), wide=lerp(.2, .8, k), brow=lerp(-.6, -.9, k), yaw=lerp(.25, -.15, k), nod=.16 * k, tilt=.10 * k, arms=(lerp(.5, 1.25, k), .6), blink=lt - .4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        LT.location = (h.x - .02, h.y - .06, h.z + .045 + .015 * abs(math.sin(lt * 6)))
        LT.scale = (max(.001, k),) * 3
        LT.rotation_euler = (0, .06 * math.sin(lt * 4), lerp(.8, .1, seg(lt, 1.6, 2.1)))
        cam((lerp(1.0, -.5, ease(u)), lerp(-2.5, -1.85, ease(u)), lerp(.65, 1.0, u)), (lerp(.12, -.06, u), .0, lerp(.92, .90, u)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_shelf(S, T):
    """Many take them away; and outside the lake their magic is lost. A shelf in somebody's flat, rain on the window: between a plastic cactus, a snow globe and an old bill stands a small grey stone under dust, and a spider has hung its hammock from its head."""
    K.world((.05, .05, .045), 1)
    wall = K.pbr("wll", (.24, .30, .24), .9, bump=.3, bscale=30)
    K.mesh("wl", [(-9, 1.2, -4), (9, 1.2, -4), (9, 1.2, 7), (-9, 1.2, 7)], [(0, 1, 2, 3)], wall, None, smooth=False)
    wd = K.pbr("shw", (.26, .10, .035), .5, coat=.3, bump=.3, bscale=6)
    for z_ in (0, 1.75):
        K.prim("cube", "shl", wd, None, loc=(0, .70, z_ - .05), scale=(4, .52, .05), size=2, bevel=.012)
    ST = R.stone(.30, seed=41, name="gry", col=(.16, .15, .13))
    ST.location = (0, .52, 0)
    DS = K.prim("uv_sphere", "ds", K.pbr("dsm", (.52, .48, .40), 1., alpha=.55), None, loc=(0, .52, .30), scale=(.36, .30, .10), segments=40, ring_count=16)
    GP = K.empty("sg", (-1.02, .50, 0))                                                    # snow globe with a mountain
    K.prim("cylinder", "sg", K.pbr("cup", R.RED, .3, coat=.8), GP, loc=(0, 0, .08), radius=.27, depth=.16, vertices=60, bevel=.03)
    K.prim("cone", "sg", K.pbr("mtc", (.10, .30, .24), .8), GP, loc=(0, 0, .28), radius1=.20, radius2=.01, depth=.26, vertices=7)
    K.prim("uv_sphere", "sg", K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.16), GP, loc=(0, 0, .37), radius=.30, segments=50, ring_count=30)
    GD = W.Dots(40, (1, .92, .78), .6, "gd")
    A0 = np.random.default_rng(2).random((40, 4))
    CC = K.empty("cc", (1.02, .55, 0))                                                     # plastic cactus
    cg = K.pbr("cct", (.10, .42, .10), .35, coat=.8)
    K.prim("cylinder", "cc", K.pbr("cpt", (.80, .34, .08), .7), CC, loc=(0, 0, .12), radius=.17, depth=.24, vertices=50, bevel=.02)
    K.tube("cc", [(0, 0, .2), (0, 0, .55), (0, 0, .92)], .10, cg, CC, [1, 1.05, .8])
    for s, z_ in ((-1, .45), (1, .58)):
        K.tube("cc", [(0, 0, z_), (s * .22, 0, z_ + .02), (s * .24, 0, z_ + .24)], .058, cg, CC, [1, 1, .8])
    for x, h, c in ((-2.0, .92, (.62, .30, .06)), (-1.84, 1.05, (.03, .24, .20)), (-1.66, .86, (.50, .07, .03)), (1.62, .98, (.70, .46, .10)), (1.80, .88, (.03, .30, .22)), (1.98, 1.06, (.46, .16, .04))):
        K.prim("cube", "bk", K.pbr("bk%.2f" % c[0], c, .6), None, loc=(x, .62, h / 2), scale=(.070, .28, h / 2), size=2, bevel=.012)
    th = K.pbr("thr", (.9, .86, .74), .6, alpha=.6)
    HK = Vector((.17, .34, .32))
    for a_, c in ((HK, Vector((.95, .50, .80))), (HK, Vector((.90, .48, .46))), (Vector((.10, .34, .40)), Vector((.98, .52, .90)))):
        K.tube("wb", [a_, (a_ + c) / 2 - Vector((0, 0, .07)), c], .003, th)
    SP = K.empty("spd", (0, 0, 0))
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    K.prim("uv_sphere", "spd", bk, SP, scale=(.050, .042, .042), segments=24, ring_count=16)
    K.prim("uv_sphere", "spd", bk, SP, loc=(-.052, -.01, .005), radius=.028, segments=20, ring_count=12)
    for i in range(4):
        for s in (-1, 1):
            K.tube("spd", [(-.03 + .02 * i, 0, 0), (-.06 + .04 * i, s * .05, .055), (-.08 + .055 * i, s * .085, -.02)], .004, bk, SP)
    K.light("AREA", (3.4, -1.6, 2.6), 60, (.50, .95, .82), 1.6, (0, .5, .3))
    K.light("AREA", (-2.6, -2.6, 2.4), 75, (1, .74, .42), 1.4, (0, .5, .3))
    RS = K.light("SPOT", (4.5, -4.5, 3.2), 420, (.70, 1, .86), .02, (0, 1.0, .5), angle=34, blend=.2)
    b = R.burghi()

    def anim(t, lt, u):
        s = (A0[:, 0] + lt * .12) % 1
        r, a = .24 * np.sqrt(A0[:, 1]), A0[:, 2] * 6.28 + lt * .4
        GD.set(np.stack([-1.02 + r * np.cos(a) * np.sqrt(np.maximum(.05, 1 - (2 * s - 1) ** 2)), .50 + r * np.sin(a) * .8, .17 + .44 * (1 - s)], 1), .007 + .005 * A0[:, 3])
        p = .5 + .32 * math.sin(lt * .9)
        q = HK.lerp(Vector((.95, .50, .80)), p)
        SP.location = q + Vector((0, 0, -.07 * 4 * p * (1 - p) - .04))
        SP.rotation_euler.y = -.5
        RS.data.energy = 420 * (.8 + .2 * math.sin(lt * 2.3) * math.sin(lt * 5.1))
        place(b, 0, 9, -9, 0)
        cam((lerp(1.6, -.35, ease(u)), lerp(-2.7, -1.65, ease(u)), lerp(.75, .55, u)), (lerp(.05, .06, u), .5, lerp(.42, .30, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_sorry(S, T):
    """I am sorry, little one. Back to the stadium. He kneels as well as one can on one wheel, sets her down on the shallow water, and strokes her with one claw."""
    o, mv = sunny(234, sunx=-5)
    PL = Plates(8, 6, (12, 8), (0, 5.0), seed=31, a=.66)
    PL.put(1.)
    b = R.burghi()
    LT = small(.14)

    def anim(t, lt, u):
        mv(t, .7)
        k = ease(seg(lt, .5, 1.5))
        place(b, .38, .15, 0, -.45)
        b.rotation_euler.x = .20 * k
        C.act(t, T.amp(t, "B"), look=(-.5, -.8), wide=.5, brow=-1., yaw=-.12, nod=.22, tilt=.08 * math.sin(lt * 2), arms=(lerp(1.2, .55, k) + .10 * math.sin(lt * 7) * (lt > 1.7), .5), blink=lt - 2.1)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        q = Vector((-.36, -.42, .02))
        LT.location = Vector((h.x, h.y - .05, h.z + .04)).lerp(q, k)
        LT.rotation_euler = (0, .05 * math.sin(lt * 5), lerp(-.4, .5, k))
        cam((lerp(-1.4, -.2, ease(u)), lerp(-3.0, -2.3, ease(u)), lerp(.75, .50, u)), (lerp(.12, .0, u), .0, lerp(.80, .62, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_takes(S, T):
    """Silence. A last thin pane of ice comes over the lake, touches her, waits... and takes her along. A small thin track begins."""
    o, mv = sunny(235, sunx=3)
    PL = Plates(8, 6, (12, 8), (0, 5.4), seed=33, a=.66)
    TR = R.Track(lambda u: (-.75 + 2.6 * u, -.55 + .10 * math.sin(u * 4)), .075, 90)
    TR.o.location.z = .012
    LT = small(.16)
    BP = bigpane(15, .62)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, .7)
        PL.put(1., (.2 * lt, 0), t)
        tc = 1.25
        k = .26 + .32 * max(0, lt - tc - .25) / 1.8 if lt > tc + .25 else .26
        TR.cut(k)
        x, y = TR.path(k)
        LT.location = (x, y, .02 + .012 * abs(math.sin(lt * 15)) * (lt > tc + .25))
        LT.rotation_euler = (0, .04 * math.sin(lt * 13) * (lt > tc + .25), .30)
        BP.location = (min(x - .14, lerp(-2.6, x - .14, ease(seg(lt, 0, tc)))), y, .045)
        place(b, .95, .85, .0, -.50)
        C.act(t, 0, look=(-.6, -.7), wide=lerp(.3, 1., seg(lt, tc, tc + .4)), brow=lerp(-.8, .9, seg(lt, tc, tc + .5)), yaw=-.25, nod=.15, arms=(1.5, 1.5), blink=lt - .8)
        cam((lerp(-.9, .4, ease(u)), lerp(-2.6, -2.9, u), lerp(.35, .80, u)), (lerp(-.15, .20, u), .1, lerp(.42, .52, u)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_won(S, T):
    """My little one leads! She has won! Low before the finish line: a ribbon across the lake, the little one breaks it; behind her Burghi, claws in the air; the ribbon flies."""
    o, mv = sunny(236, sunx=-4)
    PL = Plates(8, 6, (12, 8), (0, 5.4), seed=35, a=.66)
    for x in (-.95, .95):
        K.tube("fp", [(x, -.35, 0), (x, -.35, 1.75)], .035, K.pbr("cup", R.RED, .3, coat=.8), None)
    GA = [K.prim("cube", "ga", K.pbr("gg%d" % (i % 2), ((1, .82, .50), (.02, .03, .03))[i % 2], .6), None, loc=(-.86 + .19 * (i % 10), -.35, 1.56 + .12 * (i // 10)), scale=(.095, .03, .06), size=2) for i in range(20) if True]
    for i, g in enumerate(GA):
        g.data.materials[0] = K.pbr("gg%d" % ((i + i // 10) % 2), ((1, .82, .50), (.02, .03, .03))[(i + i // 10) % 2], .6)
    LT = small(.19)
    BP = bigpane(17, .75)
    BP.rotation_euler.z = -PI / 2
    n = 40
    RB = [K.mesh("rb", [(0, 0, -9)] * (2 * n), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)], K.pbr("rbn2", (1, .52, .04), .5), None) for _ in range(2)]
    cf = ribbons(60, 7)
    b = R.burghi()
    hit = .75

    def anim(t, lt, u):
        mv(t, 1.)
        PL.put(1., (0, -.2 * lt), t)
        cf(t, seg(lt, hit, hit + .4))
        y = .35 - .80 * min(lt, 2.4) - .05 * max(0, lt - 2.4)
        LT.location, LT.rotation_euler = (0, y, .02 + .03 * abs(math.sin(lt * 12))), (0, .06 * math.sin(lt * 11), 0)
        BP.location = (0, y + .16, .045)
        v = max(0, lt - hit)
        for s, o_ in zip((-1, 1), RB):
            co = []
            for i in range(n):
                q = i / (n - 1)                                                          # 0 at the post, 1 in the middle
                x_ = s * .92 * (1 - q)
                yy = -.35 - .35 * min(1, v * 3) * q ** 1.5 - .10 * math.sin(q * 8 - lt * 9) * q * min(1, v * 3)
                zz = .24 + (.75 * min(1, v * 2) * q * (1 - .5 * min(1, v)) + .10 * math.sin(q * 6 - lt * 8) * q) * (v > 0)
                x_ += s * .55 * min(1, v * 2) * q
                co += [(x_, yy, zz - .035), (x_, yy, zz + .035)]
            o_.data.vertices.foreach_set("co", np.asarray(co, np.float32).ravel())
            o_.data.update()
        w = math.sin(lt * 10)
        place(b, .10, .95, .16 * abs(math.sin(lt * 8)), .3 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(0, -.6), wide=1., brow=1., yaw=.2 * math.sin(lt * 3), nod=.05, arms=(2.7 + .2 * w, 2.7 - .2 * w), blink=lt - 1.4)
        cam((lerp(-1.1, .6, ease(u)), lerp(-3.4, -3.8, u), lerp(.28, .95, u)), (lerp(.0, .02, u), .0, lerp(.78, .84, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_karen(S, T):
    """One secret remains. Karen and the giants: nobody has ever seen them move. Night; three black shoulders against the stars, as high as a house; Ziad with a lantern before the biggest, his light creeps up the stone."""
    R.lake("night", seed=238, key=.55)
    KR = [R.stone(s, seed=sd, name=nm, col=(.25, .17, .13)) for s, sd, nm in ((1.25, 5, "kar"), (.95, 9, "gi1"), (.85, 14, "gi2"))]
    for k_, (x, y, r) in zip(KR, ((.75, 1.9, .2), (-1.9, 3.4, -.3), (3.4, 4.2, .5))):
        k_.location, k_.rotation_euler.z = (x, y, -.08), r
    z = R.ziad((-.85, .25, 0), -2.35)
    LN = lantern(None, (0, 0, 0), 1.)
    L = K.light("POINT", (0, 0, 0), 46, (1, .66, .28), .05)
    b = R.burghi()

    def anim(t, lt, u):
        z.rotation_euler.z = lerp(2.5, 2.2, u)
        hands(z, HANG, ((.26, -.46, lerp(1.12, 1.42, ease(seg(lt, .4, 2.2))), .0, .5), (-.32, -.20, 1.0, .1, .8)), 1)
        K.face(z, brows=.4, lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(-.75, -.3, u), pitch=-.10, blink=lt - 2.3)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.27, -.52, lerp(1.10, 1.40, ease(seg(lt, .4, 2.2)))))
        LN.location, LN.rotation_euler = h, (.06 * math.sin(lt * 3), .08 * math.sin(lt * 2.4), 0)
        L.location = h + Vector((0, 0, -.20))
        L.data.energy = 46 * (1 + .08 * math.sin(lt * 13) * math.sin(lt * 7))
        place(b, -1.55, .30, 0, 2.6)
        C.act(t, 0, look=(.3, .6), wide=1., brow=.3, yaw=-.1, nod=-.15, arms=(.9, .9), blink=9)
        cam((lerp(-2.0, .5, ease(u)), lerp(-3.8, -4.8, u), lerp(.45, 1.15, u)), (lerp(-.35, .05, u), .8, lerp(1.0, 1.02, u)), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_better(S, T):
    """Perhaps she is waiting for a better commentator. Burghi on tiptoe holds the microphone to Karen; she says nothing; he wipes the microphone and tries once more, in a bow tie."""
    R.lake("night", seed=239, key=1.)
    KR = R.stone(.95, seed=5, name="kar", col=(.25, .17, .13))
    KR.location, KR.rotation_euler.z = (.85, .45, -.05), .2
    b = R.burghi(cap=False)
    HD = bpy.data.objects["b_head"]
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    HT = K.empty("ht", (0, .0, .56), HD)                                                   # a top hat
    K.prim("cylinder", "ht", bk, HT, loc=(0, 0, .02), radius=.33, depth=.025, vertices=60, bevel=.008)
    K.prim("cylinder", "ht", bk, HT, loc=(0, 0, .18), radius=.21, depth=.32, vertices=60, bevel=.015)
    K.prim("cylinder", "ht", K.pbr("cup", R.RED, .3, coat=.8), HT, loc=(0, 0, .075), radius=.215, depth=.06, vertices=60)
    for s in (-1, 1):
        K.prim("cone", "bt", K.pbr("cup", R.RED, .3, coat=.8), HD, loc=(s * .075, -.26, -.12), rot=(0, -s * PI / 2, 0), scale=(1, .5, 1), radius1=.065, radius2=.012, depth=.14, vertices=24)
    MC = K.empty("mc", (0, 0, 0))
    K.tube("mc", [(0, 0, 0), (.13, 0, .03), (.26, 0, .06)], .024, bk, MC, [.8, 1, 1.2])
    K.prim("uv_sphere", "mc", K.pbr("5s", (.75, .78, .80), .15, 1.), MC, loc=(.30, 0, .07), radius=.055, segments=30, ring_count=20)
    K.prim("torus", "mc", K.pbr("gol", (1, .66, .22), .22, 1.), MC, loc=(.265, 0, .062), rot=(0, 1.35, 0), major_radius=.045, minor_radius=.010, major_segments=36)
    K.light("SPOT", (-1.8, -2.4, 4.4), 800, (1, .85, .55), .06, (.2, .1, .7), angle=30, blend=.25)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .62, d * .72))
        w = math.sin(lt * 3)
        place(b, -.62, -.05, 0, .55)
        b.rotation_euler.y = .07 * k
        C.act(t, T.amp(t, "B"), look=(lerp(.0, .7, k), .1), wide=lerp(.2, .8, k), brow=lerp(.5, .9, k), yaw=lerp(-.2, .3, k), nod=-.04, arms=(.8 + .2 * w, lerp(1.55, 1.35, k)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        MC.location = h + Vector((0, -.02, .02))
        MC.rotation_euler = (0, lerp(-1.0, -.10, k), lerp(-1.6, .15, k))
        HT.rotation_euler = (0, .06 * w, 0)
        cam((lerp(-1.5, .2, ease(u)), lerp(-3.1, -3.4, u), lerp(.6, 1.1, u)), (lerp(-.05, .08, u), .1, lerp(.92, .95, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_lineup(S, T):
    """And you: who was your accused? A line-up against the measuring wall: the wind, the dust devil's hat, the ghost, Burghi with his hands up, and the ice, who blushes. A lamp goes from one to the next."""
    K.world((.05, .06, .05), 1)
    K.mesh("wl", [(-9, 1.0, 0), (9, 1.0, 0), (9, 1.0, 6), (-9, 1.0, 6)], [(0, 1, 2, 3)], K.pbr("lwl", (.80, .52, .24), .9), None, smooth=False)
    K.mesh("fl", [(-9, -9, 0), (9, -9, 0), (9, 1.0, 0), (-9, 1.0, 0)], [(0, 1, 2, 3)], K.pbr("lfl", (.12, .05, .02), .35, coat=.6), None, smooth=False)
    for i in range(1, 8):
        K.prim("cube", "ln", K.pbr("lnk", (.30, .10, .03), .8), None, loc=(0, .99, .32 * i), scale=(9, .004, .010 if i % 2 else .020), size=2)
    A, B, D = trio()
    D[0].location = (0, 0, -20)
    G = K.empty("gh", (0, 0, 0))
    m = K.pbr("ghm", (.75, 1, .85), .5, alpha=.80, emit=(.25, .85, .55), es=.35)
    V.lathe("gh", [(.44, .04), (.36, .34), (.31, .66), (.27, .92), (.22, 1.10), (.13, 1.20), (0, 1.22)], m, G, n=60)
    for x_, zz in ((-.09, .98), (.09, .98), (0, .80)):
        K.prim("uv_sphere", "gh", K.pbr("5k", (.012, .012, .02), .3, coat=.6), G, loc=(x_, -.25, zz), scale=(.045, .02, .065), segments=24, ring_count=16)
    DV = Dancer(1.75, 3)
    b = R.burghi()
    X = (-2.05, -1.05, .0, 1.02, 1.95)
    pc = K.pbr("bbc", (1, .80, .46), .6)
    CD = []
    for i, x in enumerate(X):                                                             # number cards
        P = K.empty("cd", (x, -.52, .42))
        K.prim("cube", "cd", pc, P, scale=(.17, .010, .115), size=2, bevel=.008)
        d = V.digits(R.ar(i + 1), K.pbr("bbn", (.70, .03, .01), .4), .42, .004, .005, P, (0, -.016, 0))
        bpy.context.view_layer.update()
        bb = [Vector(c) for c in d.bound_box]
        d.location = (-(bb[0].x + bb[6].x) / 2, -.016, -(bb[0].y + bb[6].y) / 2)
        CD.append(P)
    K.light("AREA", (0, -4.5, 3.6), 150, (1, .84, .60), 2.4, (0, 0, .8))
    SP = K.light("SPOT", (0, -3.0, 4.2), 900, (1, .90, .66), .05, (0, 0, .7), angle=20, blend=.25)
    dd = T.we(8) - T.w(8) + .2

    def anim(t, lt, u):
        k = min(4.0, 5.2 * lt / dd)
        i, f = int(k), ease(seg(k % 1, .45, 1.))
        xs = lerp(X[i], X[min(4, i + 1)], f)
        a = Vector((xs, 0, .7)) - Vector((xs * .4, -3.0, 4.2))
        SP.location.x = xs * .4
        SP.rotation_euler = a.to_track_quat("-Z", "Y").to_euler()
        near = [max(0, 1 - abs(xs - x) * 1.4) for x in X]
        A[0].location = (X[0], 0, .62 + .06 * math.sin(lt * 3) + .06 * near[0])
        A[2].scale = (.05 * (1 + .6 * near[0]), .02, .022 * (1 + 1.6 * near[0]))
        DV.move(t, (X[1], .30, 0), .10, 1. - .06 * near[1], look=(.6 * near[1], .3), blink=lt - .9)
        G.location, G.rotation_euler = (X[2], .1, .06 + .05 * math.sin(lt * 2.4)), (0, .08 * math.sin(lt * 5) * near[2], .1 * math.sin(lt * 2))
        place(b, X[3], .1, .08 * near[3] * abs(math.sin(lt * 10)), 0)
        b.scale = (.86,) * 3
        C.act(t, 0, look=(lerp(-.8, .0, near[3]), 0), wide=.3 + .7 * near[3], brow=-.8, yaw=-.15, arms=(2.6, 2.6), blink=lt - 1.6, shake=near[3])
        B[0].location, B[0].scale = (X[4], 0, 0), (1.15, 1, 1.15 - .12 * near[4])
        B[0].rotation_euler.y = .05 * math.sin(lt * 14) * near[4]
        for P, n_ in zip(CD, near):
            P.location.z = .42 + .03 * n_
            P.rotation_euler = (-.1, .05 * math.sin(lt * 5) * n_, 0)
        cam((lerp(-1.5, .9, ease(u)), lerp(-4.7, -5.5, u), lerp(1.2, 1.5, u)), (lerp(-.35, .0, u), .2, lerp(.86, .92, u)), 28, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_plug(S, T):
    """And follow us! The lake dried up, that was easy: Burghi pulls a bath plug as big as a table out of the ground; the water turns, gurgles and goes; the duck goes round with it."""
    R.lake("noon", seed=241, sunx=-6)
    n, nr = 90, 34
    rr = np.concatenate([np.linspace(.16, 2.2, nr - 8), np.linspace(2.6, 34, 8)])
    v0 = np.array([(r * math.cos(2 * PI * i / n), .1 + r * math.sin(2 * PI * i / n), 0) for r in rr for i in range(n)])
    WT = K.mesh("wtr", v0.tolist(), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(nr - 1) for i in range(n)], K.pbr("lkw0.05", (.02, .30, .28), .05, coat=1., alpha=.80), None)
    rad, ang = np.repeat(rr, n), np.tile(2 * PI * np.arange(n) / n, nr)
    K.prim("cylinder", "hl", K.pbr("5k", (.012, .012, .02), .3, coat=.6), None, loc=(0, .1, .006), radius=.30, depth=.01, vertices=60)
    K.prim("torus", "hl", K.pbr("5s", (.75, .78, .80), .15, 1.), None, loc=(0, .1, .012), major_radius=.32, minor_radius=.03, major_segments=70)
    PG = K.empty("pg", (0, 0, 0))
    K.prim("cylinder", "pg", K.pbr("cup", R.RED, .3, coat=.8), PG, loc=(0, 0, 0), radius=.30, depth=.13, vertices=60, bevel=.03)
    K.prim("torus", "pg", K.pbr("5s", (.75, .78, .80), .15, 1.), PG, loc=(0, 0, .12), rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.014, major_segments=40)
    CH = [K.prim("torus", "ch", K.pbr("5s", (.75, .78, .80), .15, 1.), None, scale=(1, .65, 1), major_radius=.040, minor_radius=.011, major_segments=30) for _ in range(12)]
    DK = K.empty("dk", (0, 0, 0))
    dy = K.pbr("dky", (1, .62, .03), .5)
    K.prim("uv_sphere", "dk", dy, DK, loc=(0, 0, .08), scale=(.15, .12, .10), segments=36, ring_count=22)
    K.prim("uv_sphere", "dk", dy, DK, loc=(-.09, 0, .22), radius=.082, segments=30, ring_count=20)
    K.prim("cone", "dk", K.pbr("crt", (1, .38, .02), .5), DK, loc=(-.18, 0, .21), rot=(0, -PI / 2, 0), scale=(.6, 1, 1), radius1=.038, radius2=.012, depth=.07, vertices=20)
    for s in (-1, 1):
        K.prim("uv_sphere", "dk", K.pbr("5k", (.012, .012, .02), .3, coat=.6), DK, loc=(-.145, s * .046, .245), radius=.013, segments=12, ring_count=8)
    b = R.burghi()
    d = T.we(9) - T.w(9) + .3
    p0 = d * .30

    def anim(t, lt, u):
        k = ease(seg(lt, p0, p0 + .35))
        s = ease(seg(lt, p0 + .1, d + .3))
        zz = lerp(.14, .02, s) - .30 * k * np.exp(-(rad / .55) ** 1.4) * (1 - .4 * s)
        zz += .012 * np.sin(3 * ang + 5 * np.log(rad + .1) * 2 - lt * 9) * k * np.exp(-rad / 1.6) + .004 * np.sin(rad * 5 - lt * 5)
        v = v0.copy()
        v[:, 2] = zz
        WT.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        WT.data.update()
        j = ease(seg(lt, p0, p0 + .3))
        place(b, .92 + .15 * j, .35, .20 * math.sin(PI * seg(lt, p0, p0 + .5)), -.55)
        b.rotation_euler.y = .16 * (1 - j) + .02 * math.sin(lt * 20) * (1 - j)
        C.act(t, T.amp(t, "B"), look=(-.5, -.5), wide=.9, brow=lerp(-.6, .9, j), yaw=-.15, nod=.08, arms=(lerp(1.0, 2.1, j), lerp(1.0, 1.2, j)), blink=lt - 1.9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        q = Vector((0, .1, .06)).lerp(Vector((h.x - .28, h.y - .25, h.z - .55 + .05 * math.sin(lt * 6))), j)
        PG.location, PG.rotation_euler = q, (.5 * j, .4 * j + .1 * math.sin(lt * 5) * j, 0)
        tp = q + Vector((0, 0, .17))
        for i, c in enumerate(CH):
            f = (i + .5) / 12
            c.location = tp.lerp(h, f) + Vector((0, 0, -.10 * math.sin(PI * f)))
            c.rotation_euler = (PI / 2 if i % 2 else 0, .9, .4)
        a = 2.4 + lt * 1.0 + 4.0 * k * max(0, lt - p0) ** 1.3 * .6
        r = lerp(1.05, .42, s)
        DK.location = (r * math.cos(a), .1 + .8 * r * math.sin(a), lerp(.14, .02, s) - .30 * k * math.exp(-(r / .55) ** 1.4) * (1 - .4 * s))
        DK.rotation_euler = (.2 * k, 0, a - PI / 2)
        cam((lerp(-1.5, .3, ease(u)), lerp(-3.2, -3.7, u), lerp(1.0, 1.75, u)), (lerp(.25, .32, u), .15, lerp(.58, .62, u)), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_sea(S, T):
    """But what if the whole sea dried up? A harbour: the boats lie at the pier; then the water goes down, and down; the boats hang from their ropes like laundry, the ladder ends in the air, and behind the wall opens a valley without a floor."""
    K.world((.20, .30, .28), 1)
    R.gradient((0, 40, -16.0), (120, 60), [(0, (.10, .05, .02)), (12, (.55, .26, .08)), (18, (1, .66, .28)), (24, (.70, .72, .46)), (36, (.05, .42, .46))], 1.)
    K.light("SUN", (0, 0, 9), 3.2, (1, .74, .44), .03, None).rotation_euler = (-.75, .6, 0)
    K.light("AREA", (-3, -4, 4), 260, (1, .84, .62), 1.8, (0, 0, .8)).visible_glossy = False
    st = K.pbr("qst", (.52, .34, .18), .9, bump=.6, bscale=6, col2=(.36, .22, .11), cscale=3.)
    K.prim("cube", "qy", st, None, loc=(-1.6, .2, -4.0), scale=(1.55, 1.6, 4.0), size=2, bevel=.05)
    for i in range(16):                                                                   # the wall below the water: courses, weeds
        K.prim("cube", "qy", K.pbr("qsg", (.10, .20, .07), .8, bump=.6, bscale=9), None, loc=(-.04, .2, -.75 - .50 * i), scale=(.012, 1.58, .012), size=2)
    K.mesh("ff", [(x, y, -9 + 1.6 * K.fbm(x * .12, y * .12, 3, 4) + .10 * max(0, abs(x) - 14) ** 1.2) for y in np.linspace(-6, 36, 60) for x in np.linspace(-30, 34, 90)], [(j * 90 + i, j * 90 + i + 1, (j + 1) * 90 + i + 1, (j + 1) * 90 + i) for j in range(59) for i in range(89)], K.pbr("sbd", (.56, .33, .14), .9, bump=.7, bscale=2, col2=(.80, .62, .34), cscale=.6), None)
    WT = K.mesh("ws", [(-40, -7, 0), (40, -7, 0), (40, 36, 0), (-40, 36, 0)], [(0, 1, 2, 3)], K.pbr("wsm", (.01, .26, .28), .06, coat=1., alpha=.90, bump=.25, bscale=1.2), None, smooth=False)
    BO, q = [], random.Random(5)
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    n = 22
    for i, c in enumerate(((.80, .10, .02), (.03, .40, .30), (1, .56, .06))):
        E = K.empty("bo", (0, 0, 0))
        prof = [[((.62 + .08 * j / 3) * (2 * k / (n - 1) - 1), w * math.sqrt(max(0, 1 - abs(2 * k / (n - 1) - 1) ** 2.6)), z_ + .10 * (2 * k / (n - 1) - 1) ** 2 * (j / 3)) for k in range(n)] for j, (w, z_) in enumerate(((.0, .02), (.18, .05), (.27, .16), (.30, .32)))]
        v = [p for r in prof for p in r] + [(x, -y, z_) for r in prof for x, y, z_ in r]
        f = [(j * n + k, j * n + k + 1, (j + 1) * n + k + 1, (j + 1) * n + k) for j in range(3) for k in range(n - 1)]
        f += [tuple(4 * n + p for p in reversed(g)) for g in f]
        K.mesh("bo", v, f, K.pbr("boc%d" % i, c, .35, coat=.8), E).modifiers.new("t", "SOLIDIFY").thickness = .025
        K.prim("cube", "bo", wd, E, loc=(0, 0, .24), scale=(.08, .26, .015), size=2, bevel=.006)
        P = K.prim("cylinder", "bp", wd, None, loc=(-.28, -.75 + .85 * i, .12), radius=.055, depth=.30, vertices=30, bevel=.015)
        rp = K.mesh("rp", [(0, 0, 0)] * 8, [], K.pbr("rop", (.72, .48, .20), .9), None)
        RO = [K.prim("cylinder", "ro", K.pbr("rop", (.72, .48, .20), .9), None, radius=.012, depth=1, vertices=10) for _ in range(6)]
        BO.append((E, Vector((-.28, -.75 + .85 * i, .20)), RO, q.uniform(0, 6)))
    LD = K.empty("ld", (.03, 1.35, 0))
    for y in (-.13, .13):
        K.tube("ld", [(0, y, .3), (0, y, -1.3), (0, y, -2.6)], .018, K.pbr("5s", (.75, .78, .80), .15, 1.), LD)
    for i in range(11):
        K.tube("ld", [(0, -.13, .1 - .25 * i), (0, .13, .1 - .25 * i)], .014, K.pbr("5s", (.75, .78, .80), .15, 1.), LD)
    z = R.ziad((-1.0, -.35, 0), .55)
    b = R.burghi()
    d = T.we(10) - T.w(10) + .3

    def anim(t, lt, u):
        lv = -.12 - 9.4 * ease(seg(lt, d * .22, d + .5)) ** 1.25
        WT.location.z = lv
        for E, p, RO, a in BO:
            fl = Vector((.62, p.y, lv - .06 + .02 * math.sin(lt * 2.4 + a)))
            L_ = 1.25
            hang = Vector((.20 + .04 * math.sin(lt * 1.8 + a), p.y, p.z - L_ - .55))
            k = ease(seg(-lv, .75, 1.75))
            E.location = Vector((fl.x, fl.y, max(fl.z, hang.z))).lerp(hang, k)
            E.rotation_euler = (.05 * math.sin(lt * 2 + a), 1.42 * k + .05 * math.sin(lt * 3 + a), .12 * math.sin(a))
            bpy.context.view_layer.update()
            e = E.matrix_world @ Vector((-.66, 0, .34))
            for i, o_ in enumerate(RO):
                f0, f1 = i / 6, (i + 1) / 6
                sg = .25 * (1 - k)
                a0, a1 = p.lerp(e, f0) - Vector((0, 0, sg * math.sin(PI * f0))), p.lerp(e, f1) - Vector((0, 0, sg * math.sin(PI * f1)))
                o_.location, o_.scale = (a0 + a1) / 2, (1, 1, (a1 - a0).length)
                o_.rotation_euler = (a1 - a0).to_track_quat("Z", "Y").to_euler()
        hands(z, HANG, ((.44, -.42, 1.10, .0, 1.), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.8, lids=.10, jaw=T.amp(t, "Z"), yaw=.45, pitch=.15, blink=lt - 1.6)
        S3.wear(z)
        place(b, -2.0, -.95, 0, .60)
        C.act(t, 0, look=(.7, -.5), wide=1., brow=.8, yaw=.2, nod=.1, arms=(1.6, 1.6), blink=lt - 1.2)
        cam((lerp(3.0, 3.6, u), lerp(-4.4, -4.8, u), lerp(1.1, 1.7, u)), (lerp(-.65, -.35, u), .4, lerp(.75, -.10, ease(u))), 32, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_which(S, T):
    """Impossible! Which sea? Burghi in a swimming ring stands on a dry sea floor beside an anchor and a wreck; a fish in a puddle looks at him, and he looks at the fish."""
    K.world((.24, .22, .14), 1)
    R.gradient((0, 34, -2.0), (120, 45), [(0, (.62, .30, .10)), (4, (1, .66, .30)), (10, (.80, .74, .46)), (22, (.05, .44, .48))], 1.)
    K.terrain("sb", K.pbr("sbd2", (.86, .66, .38), .9, bump=.7, bscale=5, col2=(.62, .40, .18), cscale=2.), (70, 46), 150, lambda x, y: .10 * K.fbm(x * .5, y * .5, 5, 4) * min(1, .15 + (x * x + y * y) / 12) + .05 * max(0, y - 8) * (1 + .7 * K.fbm(x * .15, y * .1, 2, 4)))
    K.light("SUN", (0, 0, 9), 3.0, (1, .76, .46), .03, None).rotation_euler = (-.8, -.6, 0)
    K.light("AREA", (-2.8, -4, 3.2), 200, (1, .84, .62), 1.8, (0, 0, .8)).visible_glossy = False
    K.light("AREA", (3.2, -2.6, 2.2), 80, (.40, .90, .86), 1.5, (0, 0, .8)).visible_glossy = False
    wd = K.pbr("wrk", (.24, .10, .04), .85, bump=.6, bscale=7)
    WR = K.empty("wr", (2.6, 5.2, .1))                                                     # the ribs of a wreck
    WR.rotation_euler = (0, .18, .5)
    K.tube("wr", [(-2.4, 0, .1), (0, 0, 0), (2.2, 0, .15), (2.9, 0, 1.1)], .14, wd, WR)
    for i in range(8):
        x = -2.1 + .58 * i
        w = .95 * math.sqrt(max(.1, 1 - (x / 2.7) ** 2))
        for s in (-1, 1):
            K.tube("wr", [(x, 0, .05), (x, s * w * .7, .22), (x, s * w, .95), (x, s * w * .92, 1.5 - .3 * (i % 3 == 1))], .055, wd, WR, [1.2, 1, .9, .5])
    ir = K.pbr("irn", (.30, .10, .04), .7, .4, bump=.5, bscale=12)
    AN = K.empty("an", (-1.75, 1.2, .05))
    AN.rotation_euler = (-.35, .30, .3)
    K.tube("an", [(0, 0, 0), (0, 0, .7), (0, 0, 1.35)], .07, ir, AN)
    K.tube("an", [(-.52, 0, .38), (-.34, 0, .08), (0, 0, -.04), (.34, 0, .08), (.52, 0, .38)], .075, ir, AN, [.5, 1, 1.3, 1, .5])
    K.tube("an", [(-.32, 0, 1.18), (.32, 0, 1.18)], .045, ir, AN)
    K.prim("torus", "an", ir, AN, loc=(0, 0, 1.46), rot=(PI / 2, 0, 0), major_radius=.11, minor_radius=.032, major_segments=40)
    PD = K.prim("cylinder", "pd", K.pbr("lkw0.05", (.02, .30, .28), .05, coat=1., alpha=.85), None, loc=(-.72, -.55, .012), scale=(1.35, .85, 1), radius=.36, depth=.02, vertices=70)
    FI = K.empty("fi", (0, 0, 0))
    mf = K.pbr("fsh", (1, .46, .03), .3, coat=1.)
    K.prim("uv_sphere", "fi", mf, FI, scale=(.17, .075, .115), segments=40, ring_count=26)
    K.mesh("fi", [(-.13, 0, 0), (-.30, 0, .13), (-.25, 0, 0), (-.30, 0, -.13)], [(0, 1, 2), (0, 2, 3)], mf, FI, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .015
    K.mesh("fi", [(-.06, 0, .09), (-.08, 0, .20), (.05, 0, .11)], [(0, 1, 2)], mf, FI, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    for s in (-1, 1):
        K.prim("uv_sphere", "fi", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), FI, loc=(.10, s * .055, .035), radius=.036, segments=20, ring_count=14)
        K.prim("uv_sphere", "fi", K.pbr("5k", (.012, .012, .02), .3, coat=.6), FI, loc=(.112, s * .083, .037), radius=.017, segments=14, ring_count=10)
    b = R.burghi(cap=False)
    RG = K.empty("rg", (0, 0, 0))
    K.prim("torus", "rg", K.pbr("dky", (1, .62, .03), .5), RG, major_radius=.40, minor_radius=.115, major_segments=80, minor_segments=26)
    for i in range(6):
        a = PI * i / 3
        K.prim("uv_sphere", "rg", K.pbr("cup", R.RED, .3, coat=.8), RG, loc=(.44 * math.cos(a), .44 * math.sin(a), .05), scale=(.085, .085, .075), segments=20, ring_count=14)
    HD = bpy.data.objects["b_head"]
    for s in (-1, 1):
        K.prim("torus", "gg", K.pbr("gol", (1, .66, .22), .22, 1.), HD, loc=(s * .13, -.32, .30), rot=(PI / 2, 0, 0), major_radius=.125, minor_radius=.018, major_segments=50)
    d = T.we(11) - T.w(11)

    def anim(t, lt, u):
        k = ease(seg(lt, d * .45, d * .6))
        hop = abs(math.sin(lt * 7)) * (1 - k)
        place(b, .42, .05, .08 * hop, lerp(.0, -.45, k))
        C.act(t, T.amp(t, "B"), look=(lerp(0, -.6, k), lerp(.2, -.8, k)), wide=1., brow=lerp(-.8, .6, k), yaw=lerp(.3 * math.sin(lt * 8) * (1 - k), -.1, k), nod=.16 * k, arms=(lerp(2.2, .8, k), lerp(2.2, .8, k)), blink=lt - d * .5)
        RG.location, RG.rotation_euler = (.42, .05, .60 + .08 * hop), (.10, .08 * math.sin(lt * 4), lt * .4)
        FI.location = (-.72 + .05 * math.sin(lt * 1.7), -.55, .13 + .02 * math.sin(lt * 3))
        FI.rotation_euler = (.25, -.5, -.10 + .15 * math.sin(lt * 5))
        cam((lerp(-1.6, .3, ease(u)), lerp(-3.2, -3.9, u), lerp(.40, 1.05, u)), (lerp(-.1, -.05, u), .1, lerp(.80, .84, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


MED = [(-5.6, 36.0), (-4.4, 36.7), (-2.2, 36.8), (-.7, 37.6), (.2, 38.8), (-.3, 39.5), (.8, 40.8), (3.2, 41.9), (3.1, 43.2), (4.8, 43.4), (6.6, 43.2), (8.8, 44.4), (10.2, 43.8), (11.1, 42.4), (12.3, 41.7), (14.0, 40.8), (15.6, 40.0), (16.1, 38.8), (15.7, 37.95), (16.6, 38.4), (17.1, 39.0), (16.6, 39.8), (17.0, 40.5), (18.4, 39.8), (18.5, 40.2), (17.0, 41.1), (16.0, 41.5), (16.1, 41.9), (14.7, 42.2), (13.6, 43.5), (12.4, 44.3), (12.4, 45.4), (13.7, 45.6), (13.9, 44.8), (15.0, 44.6), (16.0, 43.5), (18.4, 42.4), (19.5, 41.6), (19.4, 40.4), (20.3, 39.5), (21.2, 38.3), (21.6, 37.0), (22.4, 36.5), (23.1, 36.5), (23.2, 37.4), (24.0, 37.7), (23.0, 39.0), (22.8, 40.4), (24.0, 40.3), (25.0, 40.9), (26.2, 40.7), (26.2, 39.4), (26.9, 38.4), (27.3, 37.2), (28.2, 36.7), (30.6, 36.8), (32.2, 36.1), (34.0, 36.3), (35.6, 36.6), (35.9, 35.5), (35.4, 33.5), (34.5, 31.6), (32.5, 31.2), (31.0, 31.5), (29.0, 30.9), (25.2, 31.6), (23.1, 32.4), (21.6, 32.9), (20.1, 32.2), (20.0, 30.8), (19.0, 30.3), (15.5, 31.6), (15.2, 32.4), (12.0, 32.9), (10.3, 33.8), (10.1, 34.5), (11.1, 35.3), (10.6, 36.4), (11.0, 37.1), (9.8, 37.3), (7.0, 37.0), (3.0, 36.9), (-1.0, 35.8), (-3.0, 35.2), (-5.4, 35.8), (-5.6, 35.9)]
ISL = [[(12.5, 38.0), (15.6, 38.2), (15.1, 36.7), (12.6, 37.6)], [(8.2, 40.9), (9.6, 41.1), (9.7, 39.2), (8.5, 38.9)], [(8.6, 42.5), (9.4, 43.0), (9.5, 42.0), (9.1, 41.4)], [(23.5, 35.6), (26.3, 35.3), (24.8, 34.9)], [(32.3, 35.1), (34.5, 35.7), (33.8, 34.9), (32.8, 34.6)], [(2.4, 39.6), (3.4, 39.8), (3.0, 39.3)]]


def inside(X, Y, P):
    r = np.zeros(X.shape, bool)
    for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
        c = (y0 > Y) != (y1 > Y)
        r ^= c & (X < (x1 - x0) * (Y - y0) / (y1 - y0 + 1e-9) + x0)
    return r


def sdist(X, Y, P):
    d = np.full(X.shape, 1e9)
    for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
        dx, dy = x1 - x0, y1 - y0
        s = np.clip(((X - x0) * dx + (Y - y0) * dy) / (dx * dx + dy * dy), 0, 1)
        d = np.minimum(d, np.hypot(X - x0 - s * dx, Y - y0 - s * dy))
    return d


def basin(nx=300, ny=130):
    """The Mediterranean as a relief: x = (lon - 15) / 7, y = (lat - 38) / 5.6. Returns (mesh, height array)."""
    gx, gy = np.meshgrid(np.linspace(-9, 39, nx), np.linspace(27, 49, ny))
    wob = np.vectorize(lambda a, b: K.fbm(a, b, 1, 3))(gx * .9, gy * .9)
    X, Y = gx + .35 * wob, gy + .35 * np.roll(wob, 17, 1)
    s = inside(X, Y, MED)
    d = sdist(X, Y, MED)
    for I in ISL:
        i = inside(X, Y, I)
        d = np.where(i, sdist(X, Y, I), np.where(s, np.minimum(d, sdist(X, Y, I)), d))
        s = s & ~i
    at = (gx < -5.6) & (gy > 28) & ~((gy > 36.9) & (gx > -9 + (gy > 43.5) * 9)) & ~(gx > -9 + 3.6 * np.clip((gy - 29) / 6, 0, 1) + .2)     # the ocean outside
    n = np.vectorize(lambda a, b: K.fbm(a, b, 7, 5))(gx * .55, gy * .55)
    land = .03 + .045 * np.minimum(1, d / 1.5) * (1 + 2.2 * np.abs(n)) + .008 * n
    sea = -(.05 + .42 * np.minimum(1, d / 2.4) ** .8) * (1 + .25 * n)
    h = np.where(s, sea, np.where(at, -.20, land))
    v = np.stack([(gx - 15) / 7, (gy - 38) / 5.6, h], -1).reshape(-1, 3)
    o = K.mesh("med", v.tolist(), [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], K.pbr("mld", (.13, .24, .04), .9, bump=.5, bscale=12, col2=(.36, .24, .07), cscale=2.), None)
    o.data.materials.append(K.pbr("mst", (.96, .80, .52), .55, coat=.3, bump=.5, bscale=16, col2=(.86, .58, .28), cscale=5.))
    f = np.array([p.vertices[0] for p in o.data.polygons])
    o.data.polygons.foreach_set("material_index", s.ravel()[f].astype(np.int32))
    o.data.update()
    return o


def s_med(S, T):
    """It is the Mediterranean; and it has happened before. The two stand like giants at the edge of the relief: turquoise water between Europe and Africa; it sinks, islands become mountains, the floor comes up, all salt, until two last pools glitter."""
    K.world((.05, .10, .09), 1)
    R.gradient((0, 9, -5.0), (60, 24), [(0, (.01, .04, .04)), (5, (.04, .17, .15)), (9, (.52, .30, .10)), (15, (.02, .10, .12))], 1.)
    basin()
    WT = K.mesh("wm", [(-3.42, -1.95, 0), (3.4, -1.95, 0), (3.4, 1.95, 0), (-3.42, 1.95, 0)], [(0, 1, 2, 3)], K.pbr("wmm", (.01, .34, .34), .06, coat=1., alpha=.86), None, smooth=False)
    K.prim("cube", "fr", K.pbr("dwd", (.42, .17, .05), .45, coat=.4), None, loc=(0, 0, -.68), scale=(3.55, 2.12, .20), size=2, bevel=.05)
    fr = K.pbr("shw", (.26, .10, .035), .5, coat=.3)
    for x in (-3.47, 3.47):
        K.prim("cube", "fr", fr, None, loc=(x, 0, -.25), scale=(.05, 2.06, .42), size=2, bevel=.02)
    for y in (-2.01, 2.01):
        K.prim("cube", "fr", fr, None, loc=(0, y, -.25), scale=(3.52, .05, .42), size=2, bevel=.02)
    z = R.ziad((-1.35, 2.45, -.55), .30)
    b = R.burghi()
    K.light("AREA", (-3.6, -2.8, 3.6), 380, (1, .82, .54), 1.6, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (3.8, 3.2, 3.0), 300, (.45, 1, .86), 1.6, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (0, -4.2, 2.6), 160, (1, .86, .62), 1.6, (0, 2.2, 1.)).visible_glossy = False
    BT = K.empty("bt", (0, 0, 0))
    pp = K.pbr("ppb", (1, .84, .56), .8)
    K.mesh("bt", [(-.22, 0, .10), (.22, 0, .10), (-.11, 0, 0), (.11, 0, 0), (0, -.08, .07), (0, .08, .07), (0, 0, .22)], [(0, 2, 3, 1, 4), (0, 5, 1, 3, 2), (2, 3, 6)], pp, BT, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .01
    BT.scale = (.55,) * 3
    d = T.we(12) - T.w(12) + .9

    def anim(t, lt, u):
        k = ease(seg(lt, d * .26, d * .88))
        lv = lerp(-.012, -.445, k) + .002 * math.sin(lt * 4)
        WT.location.z = lv
        BT.location = (.55 + .05 * math.sin(lt), -.42, max(lv, -.43))
        BT.rotation_euler = (.1 * math.sin(lt * 3), .1 * math.sin(lt * 2.5) + .3 * k, .4 + .3 * lt)
        hands(z, HANG, ((.46, -.46, 1.02, .1, 1.), (-.38, -.40, 1.08, .1, .9)), ease(seg(lt, .2, .7)))
        K.face(z, brows=lerp(.3, .9, k), lids=.12, jaw=T.amp(t, "Z"), yaw=.10, pitch=.14, blink=lt - 2.4)
        S3.wear(z)
        place(b, 1.05, 2.45, -.55, -.12)
        C.act(t, 0, look=(-.1, -.9), wide=lerp(.5, 1., k), brow=lerp(-.2, 1., k), yaw=-.1, nod=.20, arms=(lerp(.6, 1.9, k), lerp(.6, 1.9, k)), blink=lt - 1.4)
        cam((lerp(-1.9, .7, ease(u)), lerp(-4.9, -3.3, ease(u)), lerp(2.6, 4.9, ease(u))), (lerp(-.1, .05, u), lerp(.6, .70, u), lerp(.20, -.02, ease(u))), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim
