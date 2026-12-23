"""FILM 5, scene 5: the contest of horror stories.

Lines: 0 Z the rain locked them in here, for days | 1 B what do they do all day | 2 Z they read, they talk, they look at the rain | 3 B without a television | 4 Z without electricity! | 5 B now that is the horror story |
6 Z so the poet said: let us all write horror stories | 7 B me first! once upon a time... a screw without a battery | 8 Z and then what | 9 B the story ended, and so did the screw | (nobody laughs, the doctor falls) |
10 B you see, my story killed the doctor | 11 Z he fell asleep | 12 Z all right, I have a story, a true one | 13 B is there a monster in it | 14 Z yes, and nobody saw it
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import villa as V
    from f402_crowd import place
    from f409_hit import vapour
    from f503_spots import lakehouse, tempest
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_silence", "s_poet")
SOURCES = [(0, 0, "UCAR"), (6, 6, "NBC News")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cage)), dict(t0=w(1) - .3, f=live(s_clock)), dict(t0=w(2) - .3, f=live(s_glass)), dict(t0=w(3) - .3, f=live(s_remote)), dict(t0=w(4) - .3, f=live(s_plug)), dict(t0=w(5) - .3, f=live(s_chin)),
            dict(t0=w(6) - .3, f=live(s_poet)), dict(t0=w(7) - .3, f=live(s_stage)), dict(t0=w(8) - .3, f=live(s_lean)), dict(t0=w(9) - .3, f=live(s_fall)), dict(t0=T.we(9) + .25, f=live(s_silence)),
            dict(t0=w(10) - .3, f=live(s_shoes)), dict(t0=w(11) - .3, f=live(s_bubble)), dict(t0=w(12) - .3, f=live(s_true)), dict(t0=w(13) - .3, f=live(s_hide)), dict(t0=w(14) - .3, f=live(s_mountain))]


def warm(k=1., tgt=(0, 0, 1.1)):
    return [K.light("AREA", (-1.8, -2.8, 2.6), 110 * k, (1, .72, .46), 1.1, tgt), K.light("AREA", (2.2, -2.2, 1.8), 30 * k, (.55, .70, 1), 1., tgt)]


def s_cage(S, T):
    """The whole villa in a bird cage, and the cage hangs in the rain."""
    mv = tempest(51)
    HG = K.empty("hg", (0, 0, 3.6))
    CG = K.empty("cg", (0, 0, -3.0), HG)
    E = lakehouse((0, 0, .06), .36)
    E.parent = CG
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "c0", go, CG, loc=(0, 0, 0), radius=1.10, depth=.10, vertices=96, bevel=.03)
    K.prim("cylinder", "c1", K.pbr("snf", (.86, .91, .98), .75, sss=.3, bump=.35, bscale=10, col2=(.78, .85, .96), cscale=1.2), CG, loc=(0, 0, .055), radius=1.05, depth=.03, vertices=96)
    for i in range(20):
        a = 2 * PI * i / 20
        K.tube("c2", [(1.05 * math.cos(a) * r, 1.05 * math.sin(a) * r, z) for r, z in ((1, .04), (1.02, .7), (1, 1.25), (.80, 1.72), (.42, 2.0), (.0, 2.12))], .013, go, CG)
    for z, r in ((.72, 1.07), (1.26, 1.05)):
        K.prim("torus", "c3", go, CG, loc=(0, 0, z), major_radius=r, minor_radius=.017, major_segments=90)
    K.tube("c4", [(0, 0, 2.1), (0, 0, 3.4)], .02, go, CG)
    K.prim("torus", "c5", go, CG, loc=(0, 0, 2.2), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.02)
    lk = K.pbr("lbk", (.02, .02, .025), .4, .8)
    LK = K.empty("lk", (.32, -1.10, .62), CG)
    K.prim("cube", "l0", go, LK, scale=(.12, .035, .10), bevel=.02, size=2)
    K.tube("l1", [(-.07, 0, .09), (-.07, 0, .19), (0, 0, .25), (.07, 0, .19), (.07, 0, .09)], .018, lk, LK)
    K.prim("cylinder", "l2", lk, LK, loc=(0, -.038, .01), rot=(PI / 2, 0, 0), radius=.018, depth=.01)
    # the padlock is made of ice and wears a small cloud
    CL = [K.prim("ico_sphere", "cl", vapour("cld3", (.45, .52, .68), .55), None, loc=(x, .3, 3.7 + .2 * y), scale=(s, s * .7, s * .5), subdivisions=4, radius=1.) for x, y, s in ((-1.5, 0, 1.1), (-.3, .5, 1.2), (1.0, .1, 1.1), (1.9, .6, .8))]

    def anim(t, lt, u):
        mv(t, lt, (1.3,))
        HG.rotation_euler = (.05 * math.sin(lt * 1.7), .13 * math.sin(lt * 1.3), .4 * lt - .5)
        for i, o in enumerate(CL):
            o.location.z = 3.75 + .06 * math.sin(lt + i)
        cam((lerp(-1.6, .8, ease(u)), lerp(-3.0, -5.0, ease(u)), lerp(.9, 1.7, u)), (0, 0, lerp(1.15, 1.75, ease(u))), 29, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_clock(S, T):
    """A clock runs like mad and it is still Tuesday."""
    H = V.Hall(9)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    CK = K.empty("clk", (.85, .55, 0))
    CK.rotation_euler.z = -.25
    for z, x, h in ((.16, .36, .16), (.95, .26, .65), (1.92, .36, .36)):
        K.prim("cube", "k0", wd, CK, loc=(0, 0, z), scale=(x, .20, h), bevel=.03, size=2)
    K.prim("cylinder", "k1", wd, CK, loc=(0, 0, 2.26), rot=(PI / 2, 0, 0), radius=.30, depth=.36, vertices=60, bevel=.02)
    K.prim("cylinder", "k2", K.pbr("fce", (.95, .90, .76), .5, coat=.5), CK, loc=(0, -.21, 1.95), rot=(PI / 2, 0, 0), radius=.27, depth=.03, vertices=80)
    K.prim("torus", "k3", go, CK, loc=(0, -.225, 1.95), rot=(PI / 2, 0, 0), major_radius=.275, minor_radius=.018, major_segments=80)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for i in range(12):
        a = PI / 6 * i
        K.prim("cube", "k4", bk, CK, loc=(.225 * math.sin(a), -.230, 1.95 + .225 * math.cos(a)), rot=(0, a, 0), scale=(.006, .003, .022 if i % 3 else .034), size=2)
    HM, HH = K.empty("hm", (0, -.236, 1.95), CK), K.empty("hh", (0, -.240, 1.95), CK)
    K.prim("cube", "k5", bk, HM, loc=(0, 0, .10), scale=(.007, .003, .11), size=2)
    K.prim("cube", "k6", bk, HH, loc=(0, 0, .065), scale=(.011, .003, .07), size=2)
    K.prim("cube", "k7", K.pbr("kgl", (.02, .03, .03), .1, coat=1.), CK, loc=(0, -.19, .95), scale=(.17, .02, .52), size=2)
    PD = K.empty("pd", (0, -.225, 1.42), CK)
    K.prim("cylinder", "k8", go, PD, loc=(0, 0, -.34), radius=.008, depth=.68)
    K.prim("cylinder", "k9", go, PD, loc=(0, 0, -.70), rot=(PI / 2, 0, 0), radius=.085, depth=.02, vertices=50, bevel=.008)
    b = V.burghi()
    P = V.Guest("poet", (-1.55, .9, 0), .35)
    V.armchair((-1.55, 1.05, 0), .3, (.05, .16, .22))
    warm(1.)

    def anim(t, lt, u):
        H.move(t, (1.1,))
        HM.rotation_euler.y, HH.rotation_euler.y = lt * 15, lt * 1.6 + 1
        PD.rotation_euler.y = .22 * math.sin(lt * 13)
        P.pose(t, look=(.3, -.5), lids=.55, brow=-.2, smile=-.5, roll=.35, pitch=.15, hands=[None, (.22, -.20, 1.12)])
        place(b, -.35, -.10, 0, .75)
        a = lt * 15
        C.act(t, T.amp(t, "B"), look=(.5 + .35 * math.sin(a), .35 + .35 * math.cos(a)), wide=.5, brow=-.3, nod=-.14, tilt=.05, arms=(.6, 1.6), blink=9)
        cam((lerp(1.0, -.5, ease(u)), lerp(-2.4, -3.1, u), lerp(1.9, 1.35, u)), (lerp(.45, .10, u), .2, lerp(1.62, 1.38, u)), 29, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_glass(S, T):
    """From outside: three noses against the glass. One reads, one talks, one looks at the rain."""
    mv = tempest(52)
    wl = K.pbr("pwl", (.20, .22, .28), .85, bump=.6, bscale=5, col2=(.13, .15, .20), cscale=1.5)
    for x0, x1, z0, z1 in ((-5, -1.18, -1, 5), (1.18, 5, -1, 5), (-1.18, 1.18, 2.35, 5), (-1.18, 1.18, -1, .42)):
        K.prim("cube", "p0", wl, None, loc=((x0 + x1) / 2, .12, (z0 + z1) / 2), scale=((x1 - x0) / 2, .12, (z1 - z0) / 2), size=2)
    fr = K.pbr("wfr", (.88, .82, .70), .5, coat=.3, bump=.2, bscale=20)
    for p in ([(-1.18, -.02, .42), (-1.18, -.02, 2.35)], [(1.18, -.02, .42), (1.18, -.02, 2.35)], [(-1.2, -.02, 2.35), (1.2, -.02, 2.35)], [(-1.3, -.05, .42), (1.3, -.05, .42)], [(-.39, .05, .42), (-.39, .05, 2.35)], [(.39, .05, .42), (.39, .05, 2.35)]):
        K.tube("f0", p, .05 if abs(p[0][0]) > .5 else .022, fr)
    from f415_snow import snowcap
    snowcap(None, (0, -.10, .50), (1.25, .14, .08), 21)
    G = [V.Guest("poet", (-.78, .52, .10), .1), V.Guest("mary", (.0, .50, .25), 0), V.Guest("doctor", (.78, .52, .12), -.1)]
    K.prim("cube", "iw", K.pbr("wrm", (.40, .16, .05), .9, col2=(.30, .10, .03), cscale=2), None, loc=(0, 3.2, 1.5), scale=(3, .05, 2.5), size=2)
    K.light("AREA", (0, -.0, 2.9), 60, (1, .66, .34), .8, (0, 1.2, 1))
    K.light("POINT", (0, 1.9, 2.0), 60, (1, .5, .2), .3)
    K.light("AREA", (-1.4, -2.6, 1.6), 60, (.75, .85, 1), 1., (0, .5, 1.3))
    bo = K.pbr("bkc", (.40, .03, .03), .6, coat=.2)
    BK = K.empty("bok", (.78, .16, 1.02))
    for q in (-1, 1):
        K.prim("cube", "b0", bo, BK, loc=(q * .11, 0, 0), rot=(0, 0, q * .25), scale=(.11, .008, .15), size=2)
    r = random.Random(7)
    dr = K.pbr("drp", (.7, .85, 1), .02, coat=1., alpha=.75, emit=(.5, .7, 1), es=.15)
    DR = [(K.prim("uv_sphere", "dr", dr, None, scale=(.012, .006, .022), segments=14, ring_count=10), r.uniform(-1.1, 1.1), r.random(), r.uniform(.15, .5)) for _ in range(60)]

    def anim(t, lt, u):
        mv(t, lt, (2.2,))
        s = math.sin(lt * 1.5)
        G[0].pose(t, look=(.6, .0), brow=.6, mouth=.3 + .3 * math.sin(lt * 10), yaw=.3, hands=[(-.12, -.28, 1.35 + .08 * s), (.36, -.24, 1.20 - .08 * s)], blink=lt - 1.3)
        G[1].pose(t, look=(.15 * s, lerp(.7, -.3, (lt * .8) % 1)), wide=.3, brow=.3, smile=-.3, roll=.18, blink=lt - .8, hands=[(-.10, -.34, .85), (.10, -.34, .85)])
        G[2].pose(t, look=(.1 * math.sin(lt * 5), -.6), lids=.3, brow=-.3, smile=-.2, pitch=.12, blink=lt - 1.9, hands=[(-.14, -.32, .92), (.14, -.32, .92)])
        BK.rotation_euler = (.35, 0, 0)
        for o, x, p, v in DR:
            q = (lt * v + p) % 1
            o.location = (x + .02 * math.sin(q * 20), .085, lerp(2.3, .5, q))
        cam((lerp(1.5, -.6, ease(u)), lerp(-2.3, -2.9, u), lerp(1.7, 1.35, u)), (0, .3, 1.36), 30, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_remote(S, T):
    """He points a remote control at the fire. Only one channel."""
    H = V.Hall(10)
    b = V.burghi()
    RC = K.empty("rc", (0, 0, 0))
    K.prim("cube", "r0", K.pbr("rcb", (.02, .02, .03), .35, coat=.5), RC, scale=(.035, .11, .015), bevel=.01, size=2)
    for i in range(3):
        for j in range(4):
            K.prim("uv_sphere", "r1", K.pbr("rc%d" % (i if j else 3), ((.9, .1, .1), (.1, .6, .9), (.9, .75, .1), (.8, .8, .8))[i if j else 3], .4), RC, loc=(-.02 + .02 * i, -.06 + .035 * j, .016), scale=(.006, .006, .004), segments=14, ring_count=10)
    K.light("AREA", (-3.0, .8, 1.0), 95, (1, .46, .16), .8, (-.8, 0, 1.1))
    warm(.45, (-.6, 0, 1.1))

    def anim(t, lt, u):
        k = 1 if (lt * 2.2) % 1 < .5 else .55
        H.move(t, (), fire=k)
        place(b, -.95, .55, 0, -1.25)
        C.act(t, T.amp(t, "B"), look=(-.6, -.2), wide=.4, brow=-.5, tilt=-.12, arms=(1.5, .5), blink=lt - .6)
        RC.location, RC.rotation_euler = (-1.46, .42, 1.06 + .015 * math.sin(lt * 14)), (.1, 0, 1.45)
        cam((lerp(-2.3, -1.6, ease(u)), lerp(-2.0, -2.5, u), lerp(1.5, 1.15, u)), (lerp(-1.45, -1.60, u), .9, 1.12), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_plug(S, T):
    """His charger, a fine wall, and no hole in it for the next seventy years."""
    H = V.Hall(11, fire=False)
    z, sc, A = V.ziad((.95, 1.1, 0), -.75)
    b = V.burghi()
    PL = K.empty("plg", (0, 0, 0))
    wh = K.pbr("plw", (.94, .94, .92), .4, coat=.4)
    K.prim("cylinder", "p0", wh, PL, rot=(PI / 2, 0, 0), radius=.05, depth=.12, vertices=40, bevel=.012)
    for q in (-1, 1):
        K.prim("cylinder", "p1", K.pbr("lme", (.75, .77, .80), .2, 1., bump=.15, bscale=8), PL, loc=(q * .022, .10, 0), rot=(PI / 2, 0, 0), radius=.008, depth=.09, vertices=14)
    CB = K.tube("p2", [(-.95, 1.7, .45), (-1.15, 1.75, .12), (-.60, 1.6, .03), (-.35, 1.9, .30), (-.42, 2.10, .72)], .014, wh)
    cn = V.candle((-1.55, 2.62, 1.06), .18, None, 30)
    K.light("AREA", (-2.2, .4, 2.3), 75, (1, .72, .46), .8, (-.4, 1.8, 1.1))
    K.light("AREA", (2.0, -1.2, 2.0), 45, (.55, .70, 1), 1., (.6, 1.2, 1.1))

    def anim(t, lt, u):
        H.move(t, (.9,))
        V.flick(cn, t)
        q = max(0, math.sin(lt * 7))
        PL.location, PL.rotation_euler = (-.42 + .10 * math.sin(lt * 2.4), 2.42 + .10 * q, .92 + .05 * math.sin(lt * 3.4)), (0, 0, 0)
        place(b, -.86, 1.75, 0, PI - .55)
        C.act(t, 0, look=(.4, -.3), wide=.5, brow=-.6, arms=(.4, 1.3 + .15 * q), blink=9)
        k = ease(seg(lt, .1, .45))
        hands(z, HANG, ((.36, -.42, 1.12, .2, .8), (-.36, -.42, 1.12, .2, .8)), k)
        K.face(z, brows=.5, lids=0, jaw=1.1 * T.amp(t, "Z"), yaw=-.25, pitch=.02, blink=lt - .9)
        sc.rotation_euler = (.12 * math.sin(lt * 3), .1, 0)
        cam((lerp(1.5, .6, ease(u)), lerp(-1.6, -2.0, u), lerp(1.1, 1.5, u)), (.05, 1.6, 1.12), 29, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_chin(S, T):
    """A candle under the chin is all the effects department he needs."""
    H = V.Hall(12, fire=False)
    b = V.burghi()
    cn = V.candle((0, 0, 0), .14, None, 34)
    K.light("AREA", (1.6, 1.6, 2.4), 40, (.35, .55, 1), .8, (0, 0, 1.3))
    K.light("AREA", (.05, -.95, .55), 34, (1, .42, .12), .25, (0, 0, 1.4))

    def anim(t, lt, u):
        H.move(t, (.25, 1.5))
        V.flick(cn, t)
        place(b, 0, 0, 0, .12 * math.sin(lt * 2))
        C.act(t, 1.1 * T.amp(t, "B"), look=(.3 * math.sin(lt * 2), 0), wide=.95, brow=-1., nod=-.05, tilt=.14 * math.sin(lt * 1.7), arms=(1.6, 1.6), blink=9)
        cn[0].location = (.0, -.52, .80 + .02 * math.sin(lt * 5))
        cam((lerp(.5, -.15, ease(u)), lerp(-1.9, -1.55, u), lerp(.95, 1.18, u)), (0, 0, 1.30), 29, roll=lerp(-.14, .09, u))
        return {}
    return anim


def s_poet(S, T):
    """The poet needs a table, a wind and a lightning for one sentence. He gets all three."""
    H = V.Hall(13)
    V.desk((.05, .55, 0), .0)
    P = V.Guest("poet", (.05, .55, .725), 0)
    z, sc, A = V.ziad((1.25, -.35, 0), .65)
    b = V.burghi()
    G = V.Guest("doctor", (-1.45, -.05, 0), .95)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30)
    r = random.Random(5)
    PG = [(K.prim("cube", "pg", pp, None, scale=(.10, .13, .001), size=2), r.uniform(0, 6.3), r.uniform(.5, 1.5), r.uniform(.5, 1.)) for _ in range(24)]
    K.light("AREA", (.0, -2.0, .35), 75, (1, .62, .32), .8, (0, .5, 1.8))
    warm(.8, (0, .3, 1.5))

    def anim(t, lt, u):
        s1 = T.w(6, 2) - T.w(6) + .3 if len(T.lines[6]["words"]) > 2 else 1.
        k = ease(seg(lt, s1 - .3, s1))
        H.move(t, (s1, s1 + 1.3))
        P.pose(t, look=(.0, .25), wide=.4 * k, brow=.8, mad=.3, mouth=(.35 + .4 * abs(math.sin(lt * 8))) * k, pitch=-.10 * k, roll=.10 * math.sin(lt * 2), lean=-.05 * k, turn=.25 * math.sin(lt * 1.6), blink=lt - .5, hands=[(-.62 * k - .1, -.18, lerp(.8, 1.62, k)), (.55 * k + .1, -.25, lerp(.8, 1.35, k))])
        G.pose(t, look=(.8, .7), wide=.9, brow=-1, smile=-.6, hands=[(-.08, -.24, 1.02), (.08, -.24, 1.02)])
        hands(z, HANG, ((.36, -.46, 1.20, .2, .8), (-.30, -.30, 1.0, .1, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.2, lids=0, jaw=T.amp(t, "Z"), yaw=-.35, pitch=0, blink=lt - .9)
        sc.rotation_euler = (.12 * math.sin(lt * 3), .1, 0)
        place(b, -.90, -.55, 0, PI - .7)
        C.act(t, 0, look=(.5, .8), wide=.7, brow=-.6, nod=-.15, arms=(.6, .6), blink=9)
        for o, a, d, v in PG:
            q = max(0, lt - s1)
            ang = a + 1.6 * q * v
            o.location = (.05 + d * math.cos(ang), .55 + .6 * d * math.sin(ang), .76 + (1 - math.exp(-1.8 * q)) * 2.2 * v)
            o.rotation_euler = (3 * q * v, 2 * q, ang)
        cam((lerp(-.8, .5, ease(u)), lerp(-3.2, -3.9, u), lerp(.6, 1.0, u)), (.05, .4, lerp(1.45, 1.55, u)), 28, roll=lerp(-.10, .07, u))
        return {}
    return anim


def bolt_hero(par=None, s=1.):
    """The hero of Burghi's story: a small steel screw with a face."""
    import sea5 as Z5
    E = K.empty("bhe", (0, 0, 0), par)
    E.scale = (s,) * 3
    me = K.pbr("bhm", (.62, .65, .70), .25, 1., bump=.1, bscale=10)
    V.lathe("h0", [(0, .0), (.05, .05), (.12, .16), (.13, .20), (.13, .72), (.30, .84), (.33, .92), (.31, 1.00), (.16, 1.05), (0, 1.06)], me, E, n=60)
    pts = [(.155 * math.cos(a), .155 * math.sin(a), .16 + .052 * a / PI * 1.45) for a in [i * PI / 8 for i in range(int(8 * 7.4))]]
    K.tube("h1", pts, .020, me, E)
    K.prim("cube", "h2", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(0, 0, 1.055), scale=(.24, .028, .02), size=2)
    e = Z5.eyes(E, .062, .085, -.285, .90)
    return E, e


def s_stage(S, T):
    """A little theatre: red curtain, one spotlight, one screw. The battery is empty; so is the hall."""
    import sea5 as Z5
    K.world((.004, .003, .006), 1)
    fl = K.pbr("hfl", (.20, .085, .035), .28, coat=.6, bump=.25, bscale=4, col2=(.13, .05, .022), cscale=1.5)
    for i in range(14):
        K.prim("cube", "f", fl, None, loc=(-3.9 + .6 * i, 0, -.03), scale=(.296, 3, .03), bevel=.006, size=2)
    cu = K.pbr("wcu", (.36, .01, .03), .85, sss=.08, bump=.4, bscale=80)
    CU = []
    for q in (-1, 1):
        n, m, v = 90, 10, []
        for j in range(m + 1):
            for i in range(n + 1):
                x = i / n
                v.append((q * 2.9 * x, .14 * math.sin(x * 58), lerp(3.6, 0, j / m)))
        o = K.mesh("cu", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], cu)
        o.location = (0, .9, 0)
        CU.append((q, o))
    K.prim("plane", "bk", K.pbr("bkd", (.02, .035, .09), .9), None, loc=(0, 2.4, 2), rot=(PI / 2, 0, 0), size=9)
    E, e = bolt_hero(None, 1.15)
    BT = K.empty("bat", (.95, -.05, .16))
    gr = K.pbr("btb", (.08, .08, .09), .4, coat=.4)
    K.prim("cylinder", "b0", gr, BT, rot=(0, PI / 2, 0), radius=.16, depth=.55, vertices=60, bevel=.015)
    K.prim("cylinder", "b1", K.pbr("cop", (.80, .32, .10), .3, 1.), BT, loc=(-.16, 0, 0), rot=(0, PI / 2, 0), radius=.162, depth=.18, vertices=60)
    K.prim("cylinder", "b2", K.pbr("lme", (.75, .77, .80), .2, 1., bump=.15, bscale=8), BT, loc=(-.30, 0, 0), rot=(0, PI / 2, 0), radius=.055, depth=.07, vertices=30)
    K.prim("cube", "b3", K.pbr("rdb", (.9, .02, .02), .5, emit=(1, .02, .01), es=1.4), BT, loc=(.22, -.155, .02), scale=(.018, .01, .05), size=2)
    SP = K.light("SPOT", (0, -2.2, 4.6), 1500, (1, .90, .72), .10, (0, 0, .4))
    SP.data.spot_size, SP.data.spot_blend = .50, .15
    K.light("AREA", (0, -2.6, .3), 26, (1, .42, .18), .8, (0, .8, 1.6))
    K.light("AREA", (2.5, 1.6, 2.5), 140, (.45, .6, 1), .8, (0, 0, .5))
    b = V.burghi(False)

    def anim(t, lt, u):
        k = ease(seg(lt, .75, 1.7))
        for q, o in CU:
            o.scale.x = lerp(1, .30, k)
            o.location.x = q * lerp(0, 2.0, k)
        place(b, lerp(.0, -1.35, k), -.55, 0, lerp(.1, .75, k))
        C.act(t, T.amp(t, "B"), look=(.4 * k, .2 - .4 * k), wide=.4, brow=-.4, tilt=.10 * math.sin(lt * 4), arms=(lerp(1.2, .5, k), lerp(2.4, 1.9, k)), blink=lt - .5)
        E.rotation_euler = (0, .05 * math.sin(lt * 2), .15 * math.sin(lt * 1.3))
        Z5.look(e, lerp(-.1, .8, seg(lt, 2.6, 2.8)), -.3, .062, lt - 2.4)
        cam((lerp(-.8, .5, ease(u)), lerp(-3.3, -3.6, u), lerp(1.1, .95, u)), (lerp(-.05, -.12, u), 0, lerp(1.25, .85, u)), 29, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_lean(S, T):
    """Four faces come nearer. Even the fire listens."""
    H = V.Hall(14)
    G = [V.Guest("doctor", (-1.05, .35, 0), .35), V.Guest("mary", (-.42, -.05, 0), .15), V.Guest("poet", (1.02, .25, 0), -.35)]
    z, sc, A = V.ziad((.33, .40, 0), 0)
    K.light("AREA", (0, -2.0, .8), 46, (1, .55, .24), .7, (0, 0, 1.3))
    warm(.6, (0, 0, 1.2))

    def anim(t, lt, u):
        H.move(t, ())
        k = ease(seg(lt, 0, 1.2))
        for i, g in enumerate(G):
            g.pose(t, look=(-.3 * (i - 1), -.1), wide=.8, brow=.8, smile=.1, lean=.26 * k, pitch=-.20 * k, blink=lt - .5 - .22 * i, hands=[(-.12, -.34, 1.0 * g.h), (.12, -.34, 1.0 * g.h)])
        z.rotation_euler.x = A.rotation_euler.x = .12 * k
        hands(z, HANG, ((.22, -.40, 1.30, .3, .6), (-.26, -.34, 1.05, .1, .5)), 1)
        K.face(z, brows=.5, lids=-.05, jaw=T.amp(t, "Z"), yaw=-.05, pitch=-.05, blink=lt - 1.0)
        sc.rotation_euler = (.2, .1, 0)
        cam((lerp(-.8, .25, ease(u)), lerp(-2.7, -2.2, u), lerp(1.0, 1.30, u)), (0, 0, 1.32), 29, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_fall(S, T):
    """The hero falls over. Dust. That is all of it."""
    import sea5 as Z5
    K.world((.004, .003, .006), 1)
    fl = K.pbr("hfl", (.20, .085, .035), .28, coat=.6, bump=.25, bscale=4, col2=(.13, .05, .022), cscale=1.5)
    for i in range(14):
        K.prim("cube", "f", fl, None, loc=(-3.9 + .6 * i, 0, -.03), scale=(.296, 3, .03), bevel=.006, size=2)
    K.prim("plane", "bk", K.pbr("bkd", (.02, .035, .09), .9), None, loc=(0, 2.4, 2), rot=(PI / 2, 0, 0), size=9)
    PV = K.empty("pv", (-.35, 0, 0))
    E, e = bolt_hero(PV, 1.25)
    SP = K.light("SPOT", (0, -2.0, 4.4), 1500, (1, .90, .72), .10, (0, 0, .3))
    SP.data.spot_size, SP.data.spot_blend = .46, .15
    K.light("AREA", (2.5, 1.6, 2.5), 140, (.45, .6, 1), .8, (0, 0, .5))
    r = random.Random(5)
    DU = [(K.prim("ico_sphere", "du", vapour("dus", (.75, .62, .50), .35), None, subdivisions=4, radius=1.), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.6, 1.2)) for _ in range(12)]
    TO = K.empty("tmb", (.25, .55, 0))
    st = K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2)
    K.prim("cube", "t0", st, TO, loc=(0, 0, .35), scale=(.30, .07, .36), bevel=.03, size=2)
    K.prim("cylinder", "t1", st, TO, loc=(0, 0, .71), rot=(PI / 2, 0, 0), radius=.30, depth=.14, vertices=50, bevel=.02)
    K.prim("cube", "t2", K.pbr("5k", (.01, .01, .02), .04, coat=1.), TO, loc=(0, -.075, .62), rot=(0, .7, 0), scale=(.13, .006, .018), size=2)     # his portrait: a slot

    def anim(t, lt, u):
        hit = max(.6, T.we(9, 1) - T.w(9) + .30)
        k = seg(lt, hit - .5, hit) ** 2
        wob = .10 * math.exp(-5 * max(0, lt - hit)) * abs(math.sin(16 * (lt - hit))) * (lt > hit)
        PV.rotation_euler = (0, (PI / 2 + .03) * k - wob, .25 * k)
        PV.location.z = .20 * k
        Z5.look(e, 0, .2 - .4 * k, .062, 0 if lt > hit + .15 else 9, .6 * k)
        for o, a, c, s in DU:
            q = seg(lt, hit, hit + 1.1)
            o.location = (.35 + a * (.3 + .9 * q), -.05 + c * .5, .08 + .22 * q * s)
            o.scale = (.30 * s * math.sin(PI * min(1, q * .98 + .02)) + 1e-4,) * 3 if q > 0 else (1e-4,) * 3
        g = ease(seg(lt, hit + .35, hit + .75))
        TO.location.z = lerp(-1.1, 0, g)
        cam((lerp(.9, -.1, ease(u)), lerp(-3.2, -2.7, u), lerp(1.0, .75, u)), (.10, 0, lerp(.75, .45, u)), 29, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_silence(S, T):
    """Nobody claps. The fire coughs. Then the doctor goes down like a tree."""
    H = V.Hall(15)
    P = V.Guest("poet", (-1.05, .55, 0), .3)
    M = V.Guest("mary", (1.10, .45, 0), -.35)
    D = V.Guest("doctor", (.40, .55, 0), -.1)
    b = V.burghi()
    TW = V.lathe("tw", [(.16, 0), (.10, .01), (.02, .04), (0, .05)], K.pbr("spi", (.02, .02, .02), .6), None, n=20)
    warm(1., (0, 0, 1.1))
    WB = K.prim("cylinder", "wb", K.pbr("web", (.8, .85, .9), .5, emit=(1, 1, 1), es=.2), None, radius=.002, depth=1., vertices=6)
    TW.scale = (.25, .25, .8)

    def anim(t, lt, u):
        H.move(t, ())
        k = seg(lt, .95, 1.45) ** 2.2
        P.pose(t, look=(lerp(.2, .9, seg(lt, 1.3, 1.4)), -.1), lids=.45, brow=-.2, smile=-.3, blink=lt - .35)
        M.pose(t, look=(lerp(-.4, -.8, seg(lt, 1.3, 1.4)), -.1 - .6 * k), lids=.1, wide=.6 * k, brow=.2 + .6 * k, smile=-.1, blink=lt - .6)
        D.pose(t, look=(0, .5), lids=.9 * seg(lt, .5, .7), brow=-1, smile=-.5)
        bn = .08 * math.exp(-7 * max(0, lt - 1.45)) * abs(math.sin(20 * (lt - 1.45))) * (lt > 1.45)
        D.R.rotation_euler = (-(PI / 2 - .02) * k + bn, .06 * math.sin(lt * 7) * seg(lt, .4, .8) * (1 - k), -.1)
        D.R.location = (.40, .55 - .25 * k, .17 * k)
        place(b, -.32, -.35, 0, .05 + .5 * seg(lt, 1.4, 1.55))
        C.act(t, 0, look=(lerp(.0, .8, seg(lt, 1.4, 1.5)), 0), wide=.3 + .6 * seg(lt, 1.4, 1.5), brow=-.4, arms=(lerp(2.2, .8, seg(lt, .2, .8)),) * 2, blink=lt - .8)
        q = .5 + .06 * math.sin(lt * 2)                       # a spider comes to look too
        TW.location = (-.75, -.7, 2.35 - .55 * ease(seg(lt, 0, .8)))
        WB.location, WB.scale = (-.75, -.7, TW.location.z + .55), (1, 1, 1)
        cam((lerp(-.9, .3, ease(u)), lerp(-3.7, -3.5, u), lerp(1.7, 1.25, u)), (.05, 0, lerp(1.15, .98, u)), 28, roll=lerp(-.05, .05, u) + .03 * math.exp(-8 * max(0, lt - 1.45)) * (lt > 1.45) * math.sin(lt * 60))
        return {}
    return anim


def s_shoes(S, T):
    """From behind two very correct shoes: a proud author."""
    H = V.Hall(16)
    D = V.Guest("doctor", (.12, -1.05, .17), 0)
    b = V.burghi()
    M = V.Guest("mary", (.95, .7, 0), -.4)
    warm(1., (0, 0, .8))
    K.light("AREA", (.3, -3.2, 1.2), 26, (1, .8, .6), .6, (.1, -1.0, .2))

    def anim(t, lt, u):
        H.move(t, (.3,))
        D.pose(t, lids=1., smile=.2, brow=-.3)
        D.R.rotation_euler.x = -PI / 2 + .02
        place(b, -.42, .05, .04 * abs(math.sin(lt * 7)), .20)
        C.act(t, T.amp(t, "B"), look=(.5, -.4), wide=.4, brow=-.2, tilt=.10 * math.sin(lt * 5), arms=(.7, 2.3), blink=lt - .7)
        M.pose(t, look=(-.6, -.6), wide=.6, brow=1, smile=-.2, hands=[(-.04, -.30, 1.10), None], blink=lt - 1.1)
        cam((lerp(.75, .0, ease(u)), lerp(-2.5, -2.75, u), lerp(.32, .75, u)), (.0, -.2, lerp(.70, .82, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_bubble(S, T):
    """A bubble at the end of a scientific nose."""
    H = V.Hall(17)
    D = V.Guest("doctor", (0, 1.05, .16), 0)
    BU = K.prim("uv_sphere", "bu", K.pbr("bub", (.75, .90, 1), .03, alpha=.35, coat=1., emit=(.5, .8, 1), es=.08), None, scale=(.1,) * 3, segments=60, ring_count=40)
    K.prim("cube", "ru", K.pbr("rug", (.30, .03, .04), .95, bump=.5, bscale=90, col2=(.42, .20, .05), cscale=3), None, loc=(0, .2, .005), scale=(1.1, 1.3, .006), size=2)
    warm(.8, (0, 0, .3))
    z, sc, A = V.ziad((.85, .75, 0), -.6)

    def anim(t, lt, u):
        H.move(t, ())
        D.pose(t, lids=1., smile=.6, mouth=0, hands=[(-.12, -.22, .86), (.12, -.22, .86)])
        D.R.rotation_euler.x = -PI / 2 + .02
        D.R.location = (0, -.95, .17)
        s = .055 + .045 * (.5 - .5 * math.cos(lt * 3.4))
        BU.scale = (s, s, s)
        BU.location = (.03, .42, .47 + s * .9)
        hands(z, HANG, ((.24, -.45, .95, .1, .9), (-.28, -.34, 1.0, .1, .5)), 1)
        z.rotation_euler.x = A.rotation_euler.x = .10
        K.face(z, brows=-.05, lids=.30, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.22, blink=lt - .5)
        cam((lerp(-1.1, -.55, ease(u)), lerp(-2.0, -1.8, u), lerp(1.35, 1.65, u)), (.36, .4, lerp(.86, .94, u)), 25, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_true(S, T):
    """He takes the candle. All the other lights in the room know that it is time to go out."""
    H = V.Hall(18)
    z, sc, A = V.ziad((0, .1, 0), 0)
    cn = V.candle((0, 0, 0), .18, None, 26)
    W = warm(1., (0, 0, 1.3))
    K.light("AREA", (1.4, 1.5, 2.6), 40, (.35, .55, 1), .8, (0, 0, 1.4))

    def anim(t, lt, u):
        k = ease(seg(lt, .3, 1.7))
        H.move(t, (), fire=lerp(1, .10, k))
        for i, l in enumerate(W):
            l.data.energy = (110, 30)[i] * lerp(1, .06, k)
        V.flick(cn, t, lerp(.7, 1.15, k))
        h = lerp(1.0, 1.14, k)
        p = (.0, -.44, h)
        hands(z, HANG, ((.06, -.40, h, .1, .3), (-.34, -.32, 1.05, .1, .5)), 1)
        cn[0].location = (.03, -.40, h + .03)
        K.face(z, brows=lerp(.15, .30, k), lids=lerp(0, .22, k), jaw=T.amp(t, "Z"), yaw=lerp(.3, 0, k), pitch=.05, blink=lt - .8)
        sc.rotation_euler = (.05 * math.sin(lt * 2), .05, 0)
        cam((lerp(-.7, .15, ease(u)), lerp(-2.1, -1.35, ease(u)), lerp(1.25, 1.50, u)), (0, 0, lerp(1.35, 1.50, u)), 30, roll=lerp(-.08, .03, u))
        return {}
    return anim


def s_hide(S, T):
    """Two eyes over the back of an armchair."""
    H = V.Hall(19)
    V.armchair((-.05, .0, 0), PI, (.42, .20, .03), 1.15)
    b = V.burghi()
    M = V.Guest("mary", (.95, .30, 0), -.35)
    warm(.75, (0, 0, 1.1))

    def anim(t, lt, u):
        H.move(t, (1.0,))
        k = ease(seg(lt, .0, .45))
        s = .012 * math.sin(lt * 38)
        place(b, -.05 + s, .55, lerp(-.45, .24, k), 0)
        C.act(t, T.amp(t, "B"), look=(.35 * math.sin(lt * 3), .1), wide=.9, brow=-1., arms=(1.4, 1.4), blink=9)
        M.pose(t, look=(-.8, .0), wide=.2, brow=.4, smile=.5, blink=lt - .6, hands=[(-.05, -.34, 1.0 + .012 * math.sin(lt * 22)), (.20, -.32, .94)])
        cam((lerp(-.6, .3, ease(u)), lerp(-2.5, -2.1, u), lerp(1.45, 1.25, u)), (.15, 0, 1.12), 29, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_mountain(S, T):
    """Ten fingers in front of a flame, and on the wall a mountain wakes up."""
    K.world((.006, .006, .012), 1)
    wl = K.pbr("sww", (.86, .60, .34), .95, bump=.25, bscale=20, col2=(.74, .48, .26), cscale=1.5)
    K.prim("plane", "w", wl, None, loc=(0, 2.6, 2.2), rot=(PI / 2, 0, 0), size=12)
    sh = K.pbr("shw", (.035, .014, .008), 1.)
    pr = [(-3.2, 0), (-2.4, .18), (-1.7, .55), (-1.1, 1.15), (-.62, 1.80), (-.34, 2.12), (-.16, 2.04), (.05, 2.10), (.22, 2.02), (.40, 2.14), (.72, 1.72), (1.2, 1.08), (1.8, .50), (2.5, .15), (3.2, 0)]
    MO = K.mesh("mo", [(x, 0, z) for x, z in pr] + [(3.2, 0, -.6), (-3.2, 0, -.6)], [tuple(range(len(pr) + 2))], sh, smooth=False)
    MO.location = (.35, 2.56, .35)
    z, sc, A = V.ziad((-.75, .3, 0), PI - .55)
    CP = [(K.prim("cylinder", "pf", sh, None, rot=(PI / 2, 0, 0), radius=1., depth=.004, vertices=40), i / 9) for i in range(9)]
    pal = []
    for x, s in ((-2.1, .9), (2.5, .8), (2.05, .6)):                  # shadow palms that lean in the wind
        E = K.empty("pl", (x, 2.55, .30))
        E.scale = (s,) * 3
        K.tube("p0", [(0, 0, 0), (.05, 0, .5), (.18, 0, 1.0)], .035, sh, E)
        for a in (-.4, .3, 1.0, 1.9, 2.7, 3.5):
            K.tube("p1", [(.18, 0, 1.0), (.18 + .28 * math.cos(a), 0, 1.0 + .22 * math.sin(a) + .06), (.18 + .52 * math.cos(a), 0, .92 + .22 * math.sin(a))], .035, sh, E, taper=(.7, 1.2, .1))
        pal.append((E, x))
    cn = V.candle((.35, -.75, .55), .22, None, 60)
    b = V.burghi()
    K.light("AREA", (.3, -.6, 1.0), 85, (1, .62, .28), .4, (.3, 2.6, 1.8))
    K.light("AREA", (2.4, -1.6, 2.6), 26, (.4, .6, 1), .8, (-.5, .2, 1.2))
    M = V.Guest("mary", (1.55, .35, 0), PI + .35)

    def anim(t, lt, u):
        V.flick(cn, t)
        k = ease(seg(lt, .05, .9))
        n = 1 + .02 * K.fbm(t * 4, 1, 1, 2)
        MO.scale = (lerp(.4, 1, k) * n, 1, lerp(.05, 1, k) * n)
        for E, x in pal:
            E.rotation_euler.y = .06 * math.sin(lt * 2.4 + x)
        for o, p in CP:
            q = (lt * .35 + p) % 1
            o.location = (.40 + .15 * math.sin(q * 7) + .5 * q, 2.55, .35 + 2.12 * k + 1.5 * q)
            s = (.06 + .24 * q) * (1 - q) ** .4 * k + 1e-4
            o.scale = (s, s, 1)
        hands(z, HANG, ((.22, -.55, 1.52, .3, .1), (-.10, -.58, 1.52, .3, .1)), k)
        K.face(z, brows=.2, lids=0, jaw=T.amp(t, "Z"), yaw=-.45, pitch=-.05, blink=9)
        sc.rotation_euler = (.05, .05, 0)
        place(b, -1.75, .1, 0, PI - .75)
        C.act(t, 0, look=(.5, .6), wide=1., brow=-.8, nod=-.14, arms=(.9, .9), blink=9)
        M.pose(t, hands=[(-.12, -.34, .95), (.22, -.32, .95)])
        cam((lerp(-1.1, .2, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.55, u)), (lerp(-.1, .25, u), 1, lerp(1.35, 1.75, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim
