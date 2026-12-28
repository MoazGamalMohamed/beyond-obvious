"""FILM 6, scene 15: dawn. We answer the letter. And the telegraph post asks for the floor.

Lines: 0 B and will she write to us again? | 1 Z yes. we do not know when. but today we watch her, night and day | 2 B and if she writes? | 3 Z we see the light first. then we warn the cities, and the satellites, and the astronauts | 4 B the hare arrives... so we get ready for the elephant! | 5 Z well done, Burghi |
6 B I will write her the reply. dear Sun. your letter has arrived. lower your voice a little. your friend Burghi | 7 Z and you, if the electricity went away for a whole week, what would you do?   (the post creaks, a green leaf grows out of it) |
8 B Ziad... the post wants to say something | 9 Z this wood was a tree. and trees do not forget | 10 B do not forget what? | 11 Z a night, more than a thousand years ago. stronger than this one, five times! | 12 Z follow us. the next witness... a tree!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f607_carrington import day
    from f608_race import Elephant, Hare, space, sun
    from f613_blackout import City, key, NB
    from f614_week import probe
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "NOAA NESDIS"), (3, 3, "NOAA NESDIS"), (11, 11, "Science History Institute")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dawn)), dict(t0=w(1) - .3, f=live(s_watch)), dict(t0=w(2) - .3, f=live(s_ear)), dict(t0=w(3) - .3, f=live(s_light)), dict(t0=w(3, 3) - .3, f=live(s_warn)), dict(t0=w(4) - .3, f=live(s_ready)), dict(t0=w(5) - .3, f=live(s_bravo)),
            dict(t0=w(6) - .3, f=live(s_write)), dict(t0=w(6, 3) - .2, f=live(s_flies)), dict(t0=w(6, 7) - .2, f=live(s_reads)), dict(t0=w(7) - .3, f=live(s_you)), dict(t0=T.we(7) + .25, f=live(s_leaf)), dict(t0=w(8) - .3, f=live(s_wants)),
            dict(t0=w(9) - .3, f=live(s_was)), dict(t0=w(10) - .3, f=live(s_rings)), dict(t0=w(11) - .3, f=live(s_night)), dict(t0=w(12) - .3, f=live(s_witness))]


def dawn(tgt=(0, 0, 1), k=1.):
    """First light in the desert: rose, peach, a low sun. Returns the sun ball."""
    K.world((.62, .30, .36), .75 * k)
    K.light("SUN", (-7, 5, 2.6), 3.0 * k, (1, .60, .32), .06, tgt)
    K.light("AREA", (3.5, -4.2, 3.6), 120 * k, (.55, .60, 1), 2., tgt)
    K.light("AREA", (-3.2, -3.4, 1.6), 60 * k, (1, .66, .44), 1.4, tgt)
    s = K.prim("ico_sphere", "sb", K.pbr("sbm", (1, .62, .22), .5, emit=(1, .46, .12), es=5.), None, loc=(-9, 34, 2.4), subdivisions=5, radius=2.0)
    for i in range(7):
        r = random.Random(i + 3)
        for k_ in range(5):
            K.prim("ico_sphere", "cb", K.pbr("cbm", (.95, .52, .50), 1., sss=.4, emit=(1, .35, .30), es=.12), None, loc=(-16 + 5.2 * i + .9 * k_, 36 + r.uniform(-2, 2), 8 + 2.5 * r.random() + .3 * math.sin(k_ * 2)), scale=(1.4, .7, .36), subdivisions=4, radius=.95 - .12 * abs(k_ - 2))
    return s


def sands(seed=1., flat=5., size=(80, 70)):
    g = K.pbr("dsd", (.72, .36, .20), .95, bump=.5, bscale=8, col2=(.60, .27, .17), cscale=.6)
    ph = seed * 3.7

    def h(x, y):
        k = K.ease(K.seg(math.hypot(x, y - .5), flat, flat + 14))
        return k * (1.3 * K.fbm(x * .06 + ph, y * .06, 0, 4) + .5) + .035 * math.sin(x * .9 + .6 * math.sin(y * .7) + ph)
    K.terrain("ds", g, size, 180, h)
    ms = K.pbr("msa", (.50, .17, .13), .95, bump=.8, bscale=3, col2=(.38, .11, .12), cscale=1.)
    for i in range(6):
        r = random.Random(seed * 10 + i)
        x = -20 + 8 * i + r.uniform(-1.5, 1.5)
        V.lathe("ms", [(2.3, 0), (1.9, .9), (1.55, 1.1), (1.45, 2.3 + r.random()), (1.35, 2.5 + r.random()), (0, 2.6 + r.random())], ms, None, n=30).location = (x, 29 + r.uniform(0, 4), -.2)
    return h


def s_dawn(S, T):
    """The real sun looks over the edge. The key lies on a stone and says nothing."""
    s = dawn((0, 0, .9))
    h = sands(1., 5.)
    L = W.Line((2.6, 1.2, 0), (-9, 26, 0), 8, 2.8, h)
    W.cactus((-3.0, 3.2, h(-3.0, 3.2)), 1.0, 3)
    st = K.pbr("rkd", (.42, .20, .15), .9, bump=.9, bscale=4)
    o = K.prim("ico_sphere", "rk", st, None, loc=(-.35, -.10, .22), scale=(.62, .46, .42), subdivisions=5)
    for v in o.data.vertices:
        v.co *= 1 + .16 * K.fbm(v.co.x * 2, v.co.y * 2, v.co.z * 2 + 3, 3)
        v.co.z = min(v.co.z, .82)
    E, A = key(None, 1.0)
    E.location = (-.35, -.12, .565)
    b = W.burghi()
    B, bf = W.bird((-3.05, 3.15, h(-3, 3.2) + 2.06), 1.1, (.95, .55, .08), 61)

    def anim(t, lt, u):
        s.location.z = lerp(.6, 2.8, u)
        L.pulse(t, 0)
        bf(lt, .7 * max(0, math.sin(lt * 2)), 0, (.3, .2), lt - 1)
        place(b, .62, .05, 0, -.38)
        C.act(t, T.amp(t, "B"), look=(-.75, -.35), wide=.4, brow=.7, tilt=.10 * math.sin(lt * 1.6), nod=.12, arms=(.9, .9), blink=lt - 1.0)
        cam((lerp(-1.9, .5, ease(u)), lerp(-2.6, -3.7, u), lerp(.75, 1.25, u)), (lerp(.0, .10, u), .2, lerp(.92, 1.15, u)), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_watch(S, T):
    """Day and night: five little craft on deck chairs in orbit, sunglasses on, never blinking."""
    space(41)
    SU, look = sun((-4.6, 9, 3.0), 2.4, True)
    P = []
    st = K.pbr("rls", (.55, .56, .60), .25, 1.)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for i in range(4):
        E, e, WG, m, D = probe(None, .60)
        for q in (-1, 1):
            K.prim("cylinder", "g", bk, E, loc=(q * .125, -.315, .07), rot=(PI / 2, 0, 0), scale=(1, .85, 1), radius=.115, depth=.03, vertices=40, bevel=.01)
        K.prim("cube", "g", bk, E, loc=(0, -.315, .11), scale=(.24, .012, .014), size=2)
        m.scale = (.06, .02, .012)
        P.append((E, WG, D, i))
    z = W.ziad((1.42, -.35, 0), -.40)
    K.prim("cylinder", "pd", K.pbr("asp", (.055, .06, .085), .5), None, loc=(1.42, -.30, -.05), radius=.5, depth=.08, vertices=50)
    NB_ = K.empty("nb", (1.05, -.70, 1.15))
    K.light("AREA", (-3.4, -.6, 2.6), 170, (1, .60, .28), 1.2, (0, 0, 1.2))
    K.light("AREA", (2.8, -2.8, 2.8), 80, (.55, .70, 1), 1.2, (.6, 0, 1.2))

    def anim(t, lt, u):
        look(t, (.45, -.3), .1, (lt % 2.2) - 1.0)
        for E, WG, D, i in P:
            E.location = (-2.1 + .72 * i, .3 + .45 * i, 1.0 + .38 * i + .06 * math.sin(lt * 1.6 + i))
            E.rotation_euler = (-.10, .06 * math.sin(lt * 1.3 + i * 2), -.85 + .10 * math.sin(lt * 1.1 + i))
            D.rotation_euler = (0, .3 * math.sin(lt * 2 + i), 0)
        k = ease(seg(lt, .8, 1.2))
        hands(z, HANG, ((.38, -.34, 1.10, .2, .5), (-.44, -.36, lerp(1.15, 1.66, k), .0, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=-.35 * k, pitch=-.08 * k, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(1.9, -.5, ease(u)), lerp(-4.0, -4.8, u), lerp(1.0, 1.7, u)), (lerp(.35, -.10, u), .3, lerp(1.25, 1.45, u)), 26, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_ear(S, T):
    """Flat on his stomach, one ear on the wire."""
    dawn((0, 0, .5))
    h = sands(2., 6.)
    L = W.Line((3.4, 3.0, 0), (-10, 22, 0), 7, 2.8, h)
    b = W.burghi()
    PL = [K.empty("pp", (x, .06, 0)) for x in (-1.5, 1.5)]
    wd = K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9)
    for p in PL:
        K.prim("cylinder", "p", wd, p, loc=(0, 0, .72), radius=.055, depth=1.5, vertices=18)
        V.lathe("p", [(0, 0), (.05, 0), (.06, .04), (.035, .06), (.045, .10), (0, .12)], K.pbr("ins", (.10, .55, .50), .15, coat=1.), p, n=24).location = (0, 0, 1.46)
    w = K.tube("w", [(-1.5 + .3 * i, .06, 1.52) for i in range(11)], .013, K.pbr("cop", (.95, .40, .16), .25, 1.))
    ST = K.tube("st", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3)], .018, K.pbr("5k", (.01, .01, .02), .04, coat=1.))
    ds = K.prim("cylinder", "st", K.pbr("rls", (.55, .56, .60), .25, 1.), None, rot=(PI / 2, 0, 0), radius=.075, depth=.045, vertices=40, bevel=.01)

    def anim(t, lt, u):
        for i, p in enumerate(w.data.splines[0].bezier_points):
            q = i / 10
            p.co = (-1.5 + 3 * q, .06, 1.52 - .10 * 4 * q * (1 - q) + .012 * math.sin(lt * 40 + i * 2) * math.sin(PI * q) * math.exp(-3 * (lt % 1.1)))
        place(b, -.18, .32, .0, .15)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 3), .4), wide=.6, brow=.5 * math.sin(lt * 4), tilt=.20, nod=-.02, arms=(1.9, 1.0), blink=lt - .8)
        bpy.context.view_layer.update()
        a = max((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda p: p.z)
        hd = bpy.data.objects["b_head"].matrix_world @ Vector((.40, 0, .08))
        x = .55
        tp = Vector((x, .02, 1.44))
        ds.location = tp
        for p, v in zip(ST.data.splines[0].bezier_points, (tp, tp + Vector((.0, -.12, -.25)), hd + Vector((.12, -.10, -.22)), hd)):
            p.co = v
        cam((lerp(1.5, -.5, ease(u)), lerp(-2.2, -2.9, u), lerp(1.75, 1.35, u)), (.10, 0, lerp(1.32, 1.28, u)), 28, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_light(S, T):
    """A white flash in the east. Every telescope of a small hill turns its head at once."""
    A = W.night(.7, W.VIOLET, (0, 0, 1), seed=151.)
    h = W.desert(151, flat=9)
    st, go, bk = K.pbr("whs", (.95, .92, .85), .4), K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    TS = []
    for i in range(9):
        x, y = -2.9 + .95 * (i % 5) + .45 * (i // 5), .5 + 1.5 * (i // 5)
        E = K.empty("ts", (x, y, h(x, y)))
        for k in range(3):
            a = 2 * PI * k / 3 + .4
            K.tube("t", [(0, 0, .62), (.24 * math.cos(a), .24 * math.sin(a), 0)], .018, K.pbr("rkw", (.30, .10, .04), .5, coat=.4), E)
        J = K.empty("tj", (0, 0, .68), E)
        cb = (K.pbr("tlt", (.03, .26, .30), .35, coat=.6), K.pbr("tlo", (.80, .26, .05), .4, coat=.5), K.pbr("tly", (.90, .56, .10), .4, coat=.5))[i % 3]
        for z0, z1, r_, m in ((-.30, -.22, .045, bk), (-.22, .0, .060, cb), (-.02, .02, .074, go), (.02, .26, .080, cb), (.24, .28, .094, go), (.28, .50, .104, cb), (.48, .54, .122, go)):   # square-shouldered tubes with brass rings
            K.prim("cylinder", "t", m, J, loc=(0, 0, (z0 + z1) / 2), radius=r_, depth=z1 - z0, vertices=48, bevel=.004)
        K.prim("cylinder", "t", K.pbr("lns2", (.35, .60, 1), .02, coat=1., emit=(.3, .6, 1), es=.35), J, loc=(0, 0, .538), radius=.105, depth=.01, vertices=36)
        TS.append((E, J, i))
    b = W.burghi()
    z = W.ziad((1.75, -.35, 0), -.3)
    FL = K.empty("fl", (-6.2, 15, 6.4))
    fm = K.pbr("wfl", (1, 1, 1), .4, emit=(.92, .96, 1), es=9.)
    K.prim("ico_sphere", "f", fm, FL, subdivisions=4, radius=.28)
    RY = [K.prim("cube", "f", fm, FL, rot=(0, PI * i / 4, 0), scale=(.022, .01, 1.6), size=2) for i in range(4)]
    L = K.light("AREA", (-4.5, -.5, 4.6), 0, (.85, .92, 1), 1., (0, 0, .8))
    a = .55

    def anim(t, lt, u):
        A.move(t, .8)
        k = seg(lt, a, a + .08)
        f = k * (.55 + .45 * math.exp(-2.5 * max(0, lt - a)))
        FL.scale = (max(1e-3, f * (1 + .1 * math.sin(t * 31))),) * 3
        for i, o in enumerate(RY):
            o.scale.z = 1.6 * (.6 + .4 * math.sin(t * 11 + i * 2) ** 2)
        L.data.energy = 620 * f
        for E, J, i in TS:
            q = ease(seg(lt, a + .18 + .03 * i, a + .42 + .03 * i))
            an = 2.2 * i + .6 * math.sin(lt * 1.2 + i)
            d = Vector((math.sin(an), math.cos(an) * .6 - .2, .9)).normalized().lerp(Vector((-.45, .55, .42)).normalized(), q)
            J.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        q = ease(seg(lt, a + .1, a + .3))
        hands(z, HANG, ((.38, -.34, 1.06, .2, .5), (-.46, -.30, lerp(1.10, 1.78, q), .0, .7)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.8, lids=0, jaw=T.amp(t, "Z"), yaw=-.45 * q, pitch=-.16 * q, blink=lt - 1.3)
        S3.wear(z)
        place(b, .72, -.55, .08 * math.sin(PI * seg(lt, a + .1, a + .4)), .5 * q)
        C.act(t, 0, look=(-.7 * q, .7 * q), wide=q, brow=.4, tilt=.05, nod=-.14 * q, arms=(.9, .9 + 1.2 * q), blink=9)
        cam((lerp(2.0, .6, ease(u)), lerp(-3.7, -4.6, u), lerp(.8, 1.4, u)), (lerp(.15, .0, u), .4, lerp(1.2, 1.42, u)), 25, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_warn(S, T):
    """The bell rings three times. The city shuts its big switches; a craft folds its wings; an astronaut dives indoors."""
    K.world((.012, .016, .05), 1)
    r = random.Random(2)
    ms = K.pbr("st1", (.7, .82, 1), .5, emit=(.7, .82, 1), es=2.4)
    for i in range(120):
        K.prim("ico_sphere", "s", ms, None, loc=(r.uniform(-14, 14), 18, r.uniform(-3, 13)), subdivisions=1, radius=r.uniform(.02, .06))
    PL = []
    for i, c in enumerate(((.10, .16, .34), (.20, .08, .30), (.05, .22, .26))):
        E = K.empty("pl", (-2.15 + 2.15 * i, .3, .25))
        K.prim("cylinder", "p", K.pbr("plq%d" % i, c, .35, coat=.6), E, loc=(0, 0, -.10), radius=.92, depth=.16, vertices=70, bevel=.02)
        K.prim("torus", "p", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, 0, -.03), major_radius=.92, minor_radius=.022, major_segments=80)
        PL.append(E)
    dk = K.pbr("cdk2", (.09, .12, .24), .7)
    wn = [K.pbr("wn%d" % i, (1, .60, .2), .4, emit=(1, .52, .14), es=2.6) for i in range(5)]
    SH = []
    for i in range(5):                                                                   # the city: windows with shutters
        x, h = -.62 + .31 * i, (.9, 1.45, 1.15, 1.7, .8)[i]
        K.prim("cube", "b", dk, PL[0], loc=(x, .12 * (i % 2), h / 2), scale=(.135, .15, h / 2), bevel=.01, size=2)
        for k in range(int(h / .26)):
            for q in (-1, 1):
                K.prim("cube", "b", wn[i], PL[0], loc=(x + q * .06, .12 * (i % 2) - .152, .16 + .25 * k), scale=(.035, .004, .055), size=2)
        s = K.prim("cube", "b", K.pbr("shu", (.80, .16, .10), .5, coat=.3), PL[0], loc=(x, .12 * (i % 2) - .165, h), scale=(.125, .008, .01), size=2)
        SH.append((s, h, i))
    E, e, WG, m, D = probe(PL[1], .72)
    E.location = (0, 0, .95)
    V.lathe("n", [(.05, 0), (.03, .45), (0, .46)], K.pbr("rls", (.55, .56, .60), .25, 1.), PL[1], n=20)
    wh, og, st = K.pbr("whs", (.95, .92, .85), .4), K.pbr("um0", (.95, .10, .08), .4, coat=.6), K.pbr("rls", (.55, .56, .60), .25, 1.)
    HB = K.empty("hb", (.30, .15, .62), PL[2])                                             # the station: a can with a round door
    K.prim("cylinder", "c", wh, HB, rot=(0, PI / 2, 0), radius=.42, depth=.75, vertices=60, bevel=.05)
    for x in (-.26, .0, .26):
        K.prim("torus", "c", st, HB, loc=(x, 0, 0), rot=(0, PI / 2, 0), major_radius=.425, minor_radius=.018, major_segments=60)
    K.prim("cylinder", "c", K.pbr("5k", (.01, .01, .02), .04, coat=1.), HB, loc=(-.385, 0, 0), rot=(0, PI / 2, 0), radius=.30, depth=.03, vertices=50)
    DR = K.empty("dr", (-.40, .30, 0), HB)
    K.prim("cylinder", "c", og, DR, loc=(0, -.30, 0), rot=(0, PI / 2, 0), radius=.31, depth=.05, vertices=50, bevel=.012)
    AS = K.empty("as", (0, 0, 0), PL[2])
    K.prim("ico_sphere", "a", wh, AS, loc=(0, 0, .20), scale=(.15, .13, .17), subdivisions=5)
    K.prim("ico_sphere", "a", wh, AS, loc=(0, 0, .46), subdivisions=5, radius=.155)
    K.prim("ico_sphere", "a", K.pbr("vis", (1, .55, .08), .08, 1., coat=1.), AS, loc=(0, -.055, .465), scale=(.118, .115, .095), subdivisions=5)
    K.prim("cube", "a", st, AS, loc=(0, .14, .24), scale=(.10, .05, .13), bevel=.02, size=2)
    for q in (-1, 1):
        K.tube("a", [(q * .12, 0, .28), (q * .24, -.05, .24), (q * .27, -.10, .36)], .045, wh, AS)
        K.tube("a", [(q * .07, 0, .10), (q * .10, .0, -.02), (q * .11, -.02, -.12)], .055, wh, AS)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    BE = K.empty("be", (0, -.75, 3.05))
    V.lathe("b", [(.30, -.42), (.27, -.40), (.19, -.22), (.165, -.06), (.10, 0), (0, .01)], go, BE, n=60)
    K.prim("ico_sphere", "b", go, BE, loc=(0, 0, -.44), subdivisions=3, radius=.06)
    K.prim("torus", "b", go, BE, loc=(0, 0, .05), rot=(PI / 2, 0, 0), major_radius=.06, minor_radius=.016)
    for x in (-2.15, 0, 2.15):
        K.light("AREA", (x - .6, -2.4, 2.8), 46, ((1, .74, .48), (.6, .8, 1), (1, .80, .62))[int(x / 2.15) + 1], .7, (x, .3, .8))
    K.light("AREA", (0, 2.4, 3.4), 60, (.4, .5, 1), 2., (0, 0, .8))
    L = K.light("POINT", (0, -1.3, 2.6), 10, (1, .75, .4), .3)
    W_ = [T.w(3, min(len(T.lines[3]["words"]) - 1, k)) - T.w(3, 3) + .3 for k in (4, 5, 6)] if len(T.lines[3]["words"]) > 5 else (.6, 1.4, 2.2)

    def anim(t, lt, u):
        BE.rotation_euler.y = .55 * math.sin(lt * 8.5)
        for s, h, i in SH:
            k = ease(seg(lt, W_[0] + .10 * i, W_[0] + .35 + .10 * i))
            s.scale.z = max(.004, (h - .06) / 2 * k)
            s.location.z = h - (h - .06) / 2 * k
        k = ease(seg(lt, W_[1], W_[1] + .5))
        for q, J in WG:
            J.rotation_euler = (0, 0, -q * 1.45 * k)
            J.location.x = q * lerp(.30, .27, k)
        E.rotation_euler = (0, .04 * math.sin(lt * 2), .1 * math.sin(lt * 1.3))
        Z5.look(e, .1, .3, .085, .09 if k > .8 else lt - .5, .5 * (1 - k))
        k = ease(seg(lt, W_[2], W_[2] + .45))
        AS.location = (lerp(-.55, -.02, k), lerp(-.10, .12, k), lerp(.42 + .06 * math.sin(lt * 2), .45, k))
        AS.rotation_euler = (0, 1.35 * k, .3 * math.sin(lt * 2) * (1 - k))
        AS.scale = (lerp(1, .55, seg(lt, W_[2] + .25, W_[2] + .45)),) * 3
        DR.rotation_euler.z = lerp(-1.9, 0, ease(seg(lt, W_[2] + .45, W_[2] + .65)))
        for o in AS.children:
            o.hide_render = lt > W_[2] + .6
        q = ease(seg(lt, W_[0], W_[2] + .3))
        cam((lerp(-2.4, 1.5, q), lerp(-4.6, -5.0, math.sin(PI * u)), lerp(1.8, 1.4, u)), (lerp(-1.0, .85, q), .2, lerp(1.35, 1.12, q)), 26, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_ready(S, T):
    """Mattresses, one on the other. The hare counts down on its fingers; the elephant jumps."""
    A = W.night(1.2, W.RED, (0, 0, 1.2), seed=153.)
    W.desert(153, flat=12)
    MT = []
    cs = ((.10, .55, .62), (.95, .45, .08), (.75, .12, .28), (.95, .80, .30), (.30, .25, .70))
    for i in range(5):
        E = K.empty("mt", (.15 + .06 * (-1) ** i, .5, .13 + .24 * i))
        E.rotation_euler.z = .06 * (-1) ** i
        m = K.pbr("mts%d" % i, cs[i], .9, sss=.25, bump=.3, bscale=30)
        K.prim("cube", "m", m, E, scale=(1.15, .72, .115), bevel=.09, size=2)
        for x in range(5):
            for y in range(3):
                K.prim("ico_sphere", "m", K.pbr("lin", (.92, .90, .86), .8, sss=.2), E, loc=(-.88 + .44 * x, -.44 + .44 * y, .112), scale=(1, 1, .4), subdivisions=2, radius=.030)
        MT.append((E, i))
    e = Elephant((0, 0, 0), 0, .55)
    hr = Hare((-1.55, -.35, 0), .45, 1.)
    b = W.burghi()
    d = T.w(5) - T.w(4) if len(T.lines) > 5 else 3.
    a = d * .62

    def anim(t, lt, u):
        A.move(t, 1.2)
        g = lt - a
        zt = 1.30
        y = 4.2 - 7.5 * max(0, g + .62) ** 2 if g < 0 else 0
        hit = math.exp(-3.2 * max(0, g)) * math.cos(max(0, g) * 13) if g >= 0 else 0
        zf = max(zt, zt + 7.5 * (.62 ** 2 - max(0, g + .62) ** 2)) if g < 0 else zt - .38 * hit * (g >= 0)
        e.R.location = (.15, .55, zf)
        e.R.rotation_euler = (0, 0, .15)
        e.pose(t, run=0, look=(-.2, -.4 if g < 0 else .3), wide=.9 if g < 0 else .3, brow=.5, trunk=1, blink=lt - a - .6)
        for E, i in MT:
            q = 1 - .30 * hit * (g >= 0)
            E.scale = (1 + .10 * hit * (g >= 0), 1 + .10 * hit * (g >= 0), q)
            E.location.z = (.13 + .24 * i) * q
        hr.pose(t, 0, look=(.7, .5), wide=.6, ears=.3 if g > 0 else 0, arms=(-2.4 + .3 * math.sin(lt * 9), -.4), blink=lt - .9, squat=.3 * abs(math.sin(lt * 5)))
        j = .22 * math.exp(-2.5 * max(0, g)) * abs(math.sin(max(0, g) * 8)) if g > 0 else 0
        place(b, 1.72, -.35, j, -.5)
        C.act(t, T.amp(t, "B"), look=(-.6, .6 if g < 0 else .3), wide=.7, brow=.6, tilt=.08 * math.sin(lt * 6), nod=-.10, arms=(2.0 + .4 * math.sin(lt * 8), 1.8), blink=lt - 1.3)
        sh = .04 * math.exp(-4 * max(0, g)) * (g > 0)
        cam((lerp(-2.0, .6, ease(u)), lerp(-4.6, -5.4, u), lerp(1.0, 1.7, u) + sh * math.sin(lt * 60)), (.08, .2, lerp(1.25, 1.42, u)), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_bravo(S, T):
    """Ziad puts the red cap on him. It fits. One size of proud."""
    dawn((0, 0, 1.2))
    sands(5., 7.)
    b = W.burghi()
    z = W.ziad((-.62, .18, 0), .75)
    MD = K.empty("md")
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "m", go, MD, loc=(0, 0, -.12), rot=(PI / 2, 0, 0), radius=.085, depth=.02, vertices=50, bevel=.006)
    K.mesh("m", [((.055 if i % 2 == 0 else .025) * math.sin(PI * i / 5), -.014, -.12 + (.055 if i % 2 == 0 else .025) * math.cos(PI * i / 5)) for i in range(10)], [tuple(range(10))], K.pbr("um0", (.95, .10, .08), .4), MD, smooth=False)
    for q in (-1, 1):
        K.prim("cube", "m", K.pbr("rbb", (.05, .45, .60), .7), MD, loc=(q * .025, 0, .0), rot=(0, q * .3, 0), scale=(.022, .005, .07), size=2)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .5))
        place(b, .42, -.05, .05 * abs(math.sin(lt * 7)), -.25)
        C.act(t, 0, look=(-.5, .5), wide=.6, brow=.9, tilt=.10 * math.sin(lt * 5), nod=-.10, arms=(1.0, 1.0), blink=lt - .7)
        bpy.context.view_layer.update()
        MD.location = bpy.data.objects["b_head"].matrix_world @ Vector((.0, -.30, -.52)) + Vector((-.04, -.14, 0))
        MD.rotation_euler.y = .1 * math.sin(lt * 7)
        hands(z, HANG, ((.52, -.42, lerp(1.0, 1.30, k), .1, .2), (-.34, -.32, 1.05, .2, .5)), k)
        K.face(z, brows=.7, lids=.12, jaw=T.amp(t, "Z"), yaw=.20, pitch=.06, blink=lt - .9)
        S3.wear(z)
        cam((lerp(1.2, -.2, ease(u)), lerp(-2.2, -2.8, u), lerp(1.75, 1.45, u)), (-.05, 0, lerp(1.35, 1.38, u)), 29, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_write(S, T):
    """He cracks his iron fingers, sits up straight, and writes a letter to a star."""
    dawn((0, 0, 1.))
    h = sands(6., 7.)
    L = W.Line((2.7, 1.6, 0), (-10, 24, 0), 8, 2.8, h)
    b = W.burghi()
    bx = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    W.planks(K.empty("cr", (0, -.55, .0)), 1.24, .72, .30, bx)
    K.prim("cube", "c", bx, None, loc=(0, -.55, .74), scale=(.62, .30, .025), bevel=.01, size=2)
    E, A = key(None, 1.05)
    E.location = (.18, -.58, .765)
    E.rotation_euler.z = .1
    V.lathe("c", [(0, 0), (.055, 0), (.065, .07), (.05, .09), (.03, .10), (0, .10)], K.pbr("ink", (.03, .05, .25), .1, coat=1.), None, n=30).location = (-.40, -.50, .765)
    FE = K.empty("fe", (-.40, -.50, .85))
    fe = K.pbr("whs", (.95, .92, .85), .4)
    K.tube("f", [(0, 0, 0), (.05, .02, .22), (.14, .04, .42)], .006, fe, FE)
    for i in range(14):
        q = .3 + .7 * i / 14
        for s in (-1, 1):
            K.prim("ico_sphere", "f", fe, FE, loc=(.14 * q * q + s * .028 * math.sin(PI * min(1, q)), .04 * q, .42 * q + .01), rot=(0, s * .7, 0), scale=(.036, .004, .012), subdivisions=2)
    L2 = K.tube("w", [(.42, -.52, .82), (.9, -.2, .55), (1.8, .8, 1.6), (2.7, 1.6, 2.72)], .011, K.pbr("cop", (.95, .40, .16), .25, 1.))
    PU = [K.prim("ico_sphere", "p", K.pbr("prt", (1, .8, .4), .4, emit=(1, .58, .14), es=5.), None, subdivisions=2, radius=.032) for _ in range(5)]

    def anim(t, lt, u):
        s = max(0, math.sin(lt * 15)) * (T.amp(t, "B") > .08)
        A.rotation_euler.y = -.10 * s
        place(b, 0, .02, .06, .05)
        C.act(t, T.amp(t, "B"), look=(.15, -.7 if (lt % 1.6) < 1. else .1), wide=.3, brow=.7, tilt=.08 * math.sin(lt * 2.4), nod=.14, arms=(1.15 + .10 * s, 1.35), blink=lt - .9)
        L.pulse(t, .8, .3)
        for i, o in enumerate(PU):
            q = (lt * .9 + i / 5) % 1
            P = [Vector(p.co) for p in L2.data.splines[0].bezier_points]
            j = min(2, int(q * 3))
            o.location = P[j].lerp(P[j + 1], q * 3 - j)
        cam((lerp(-1.4, .6, ease(u)), lerp(-2.6, -3.2, u), lerp(1.9, 1.45, u)), (.08, -.1, lerp(1.12, 1.18, u)), 28, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_flies(S, T):
    """The letter has a stamp, wings, and a very long way to go: past the Moon, past two tired planets."""
    space(43)
    SU, look = sun((7.5, 30, 7.5), 4.2, False)
    EV = K.empty("ev")
    cr, rd = K.pbr("lin", (.92, .90, .86), .8, sss=.2), K.pbr("um0", (.95, .10, .08), .4)
    K.prim("cube", "e", cr, EV, scale=(.42, .025, .27), bevel=.015, size=2)
    for q in (-1, 1):
        K.tube("e", [(q * .41, -.028, .26), (0, -.034, -.02)], .010, K.pbr("waf", (.85, .50, .18), .7), EV)
    K.prim("cylinder", "e", rd, EV, loc=(0, -.035, -.02), rot=(PI / 2, 0, 0), radius=.065, depth=.02, vertices=30, bevel=.006)
    K.prim("cube", "e", K.pbr("sq4", (.08, .60, .68), .6), EV, loc=(.31, -.028, .17), scale=(.07, .004, .075), size=2)
    K.prim("cylinder", "e", K.pbr("bcp2", (1, .66, .02), .5, emit=(1, .5, .02), es=.35), EV, loc=(.31, -.034, .17), rot=(PI / 2, 0, 0), radius=.04, depth=.006, vertices=30)
    WG = []
    for q in (-1, 1):
        J = K.empty("wg", (q * .40, .0, .10), EV)
        for k in range(5):
            K.prim("ico_sphere", "w", cr, J, loc=(q * (.10 + .10 * k), .02, .10 + .05 * k - .02 * k * k), rot=(0, -q * (1.0 - .22 * k), 0), scale=(.20 - .015 * k, .012, .055), subdivisions=3)
        WG.append((q, J))
    MO = K.empty("mo", (-2.1, 3.0, .2))
    K.prim("ico_sphere", "m", K.pbr("moo", (.62, .60, .58), .95, bump=1.2, bscale=3), MO, subdivisions=6, radius=.85)
    r = random.Random(3)
    for i in range(14):
        d = Vector((r.uniform(-1, 1), -r.uniform(.3, 1), r.uniform(-1, 1))).normalized()
        K.prim("torus", "m", K.pbr("moo2", (.48, .46, .46), .95), MO, loc=d * .84, rot=d.to_track_quat("Z", "Y").to_euler(), major_radius=r.uniform(.05, .17), minor_radius=.022, major_segments=30)
    P2 = K.prim("ico_sphere", "pv", K.pbr("ven", (.95, .62, .25), .6, bump=.3, bscale=1.5, col2=(.80, .40, .15), cscale=1.5), None, loc=(2.6, 9, -1.1), subdivisions=6, radius=1.3)
    P3 = K.prim("ico_sphere", "pm", K.pbr("mer", (.45, .38, .36), .9, bump=.9, bscale=3), None, loc=(-1.6, 15, 4.2), subdivisions=6, radius=.8)
    TR = [K.prim("ico_sphere", "tr", K.pbr("prt", (1, .8, .4), .4, emit=(1, .58, .14), es=4.), None, subdivisions=2, radius=.030) for _ in range(26)]
    K.light("AREA", (3.5, 4.0, 4.5), 330, (1, .72, .42), 1.2, (0, 0, 1))
    K.light("AREA", (-3, -3.2, 2.2), 120, (.55, .68, 1), 1.2, (0, 0, 1))

    def P(q):
        return Vector((-1.3 + 2.0 * q + .3 * math.sin(q * 7), -1.0 + 5.0 * q * q, .55 + 1.25 * q + .14 * math.sin(q * 11)))

    def anim(t, lt, u):
        p = P(u)
        EV.location = p
        EV.rotation_euler = (-.15, .25 * math.sin(lt * 3), .30 - .5 * u)
        for q, J in WG:
            J.rotation_euler.y = -q * (.45 * math.sin(lt * 15) - .1)
        MO.rotation_euler.z = lt * .3
        for i, o in enumerate(TR):
            q = u - .016 * (i + 2)
            o.location = P(q) + Vector((.05 * math.sin(i * 3), .1, .05 * math.cos(i * 5)))
            o.scale = ((1 - i / 26) * (.7 + .5 * math.sin(t * 20 + i * 2)),) * 3
        look(t)
        cam((lerp(-.2, .9, ease(u)), lerp(-4.2, -3.4, u), lerp(.7, 1.7, u)), (lerp(-.7, .85, ease(u)), 1.0, lerp(.85, 1.75, u)), 25, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_reads(S, T):
    """She puts on her reading glasses. She blushes. A finger of plasma: sh."""
    space(45)
    SU, look = sun((0, 5.5, 1.35), 2.35, True)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    GL = K.empty("gl", (0, -2.42, .30), SU)
    for q in (-1, 1):
        K.prim("torus", "g", go, GL, loc=(q * .40, -.12, 0), rot=(PI / 2, 0, 0), scale=(1, 1, 1), major_radius=.42, minor_radius=.035, major_segments=60)
    K.tube("g", [(-.05, -.12, .06), (0, -.16, .12), (.05, -.12, .06)], .03, go, GL)
    PP = K.empty("pp")
    K.prim("cube", "p", K.pbr("pap", (.95, .88, .70), .8, sss=.3), PP, scale=(.62, .012, .40), bevel=.02, size=2)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    r = random.Random(5)
    for j in range(5):                                                                  # dots and dashes, as he sent it
        x = -.52
        while x < .48:
            l = r.choice((.018, .06))
            K.prim("cube", "p", bk, PP, loc=(x + l, -.014, .27 - .125 * j), scale=(l, .003, .013), bevel=.003, size=2)
            x += 2 * l + .05
    pm, ck = K.pbr("plh", (1, .45, .08), .5, emit=(1, .28, .03), es=1.3), K.pbr("chk2", (1, .12, .10), .8, emit=(1, .05, .06), es=.8, alpha=.55)
    HN = []
    for q in (-1, 1):
        J = K.empty("hn")
        K.prim("ico_sphere", "h", pm, J, scale=(.13, .09, .13), subdivisions=4)
        for k in range(3):
            K.tube("h", [(-q * .05, -.03, .06 * k - .06), (-q * .16, -.07, .06 * k - .06), (-q * .17, -.10, .06 * k - .06)], .038, pm, J)
        HN.append((q, J))
    CK = [K.prim("ico_sphere", "ck", ck, SU, loc=(q * 1.02, -2.02, -.30), scale=(.30, .08, .19), subdivisions=4) for q in (-1, 1)]
    mo = K.tube("mo", [(-.24, -2.30, -.52), (0, -2.34, -.60), (.24, -2.30, -.52)], .045, K.pbr("gmo", (.22, .01, .015), .4), SU, taper=(.4, 1, .4))
    K.light("AREA", (-2.6, -2.4, 3), 70, (1, .82, .6), 1.1, (0, 1.5, 1))
    K.light("AREA", (2.8, -1.8, 1), 40, (.5, .6, 1), 1.1, (0, 1.5, 1))

    def anim(t, lt, u):
        k = ease(seg(lt, .35, .7))
        look(t, (.6 * math.sin(lt * 3.4) * (1 - seg(lt, 1.7, 1.9)), lerp(-.75, .0, seg(lt, 1.7, 1.9))), .2, lt - 1.8)
        GL.location.z = lerp(1.5, .30, k)
        PP.location = (0, 2.15, .30 + .03 * math.sin(lt * 4))
        PP.rotation_euler = (-.22, .04 * math.sin(lt * 2), 0)
        for q, J in HN:
            J.location = (q * .68, 2.05, .28 + .03 * math.sin(lt * 4))
        s = ease(seg(lt, .9, 1.5))
        for o in CK:
            o.scale = (.30 * s + .001, .08, .19 * s + .001)
        SU.rotation_euler = (.10, .05 * math.sin(lt * 2.2), 0)
        cam((lerp(1.6, -.3, ease(u)), lerp(-2.6, -3.4, u), lerp(1.9, 1.35, u)), (0, 3, lerp(1.1, 1.18, u)), 27, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_you(S, T):
    """He takes the camera by the shoulder, a lantern in the other hand, and asks the one who watches."""
    A = W.night(1.0, W.GREEN, (0, 0, 1.4), seed=155.)
    h = W.desert(155, flat=8)
    c = City(12, x=9, y0=9.5, y1=24)
    for i in range(NB):
        c.on(i, 0)
    z = W.ziad((.05, -.10, 0), 0)
    E, br = K.empty("lnt", (0, 0, 0)), K.pbr("gol", (1, .66, .22), .22, 1.)               # an old lantern with four posts and a roof
    for z_, r_, d_ in ((-.40, .100, .030), (-.375, .085, .02), (-.150, .085, .02), (-.125, .100, .030)):
        K.prim("cylinder", "l", br, E, loc=(0, 0, z_), radius=r_, depth=d_, vertices=48, bevel=.005)
    K.prim("cone", "l", br, E, loc=(0, 0, -.085), radius1=.092, radius2=.022, depth=.06, vertices=48)
    for q in range(4):
        x_, y_ = .078 * math.cos(q * PI / 2 + .4), .078 * math.sin(q * PI / 2 + .4)
        K.prim("cylinder", "l", br, E, loc=(x_, y_, -.262), radius=.007, depth=.23, vertices=12)
    K.tube("l", [(-.085, 0, -.13), (-.075, 0, -.03), (0, 0, .005), (.075, 0, -.03), (.085, 0, -.13)], .007, br, E)
    K.prim("cylinder", "l", K.pbr("lgl", (1, .85, .6), .05, coat=1., alpha=.18, emit=(1, .6, .2), es=.4), E, loc=(0, 0, -.262), radius=.070, depth=.21, vertices=48).visible_shadow = False
    fl = K.prim("ico_sphere", "l", K.pbr("lfl", (1, .7, .25), .4, emit=(1, .56, .12), es=9.), E, loc=(0, 0, -.28), scale=(.024, .024, .055), subdivisions=4)
    fl.visible_shadow = False
    L = K.light("POINT", (0, -.12, -.26), 13, (1, .62, .28), .06)
    L.parent = E
    d = T.we(7) - T.w(7) + .5

    def anim(t, lt, u):
        A.move(t)
        k = ease(seg(lt, d * .18, d * .35))
        n = seg(lt, 0, d * .9) * NB
        for i in range(NB):
            c.on(i, 1. if n < i else 0.)
        hands(z, HANG, ((.30, -.42, 1.50, .1, .2), (lerp(-.34, -.20, k), lerp(-.34, -.62, k), lerp(1.05, 1.36, k), .0, lerp(.5, .9, k))), ease(seg(lt, .05, .4)))
        K.face(z, brows=.6 + .2 * math.sin(lt * 2), lids=.02, jaw=T.amp(t, "Z"), yaw=.06 * math.sin(lt * 1.4), pitch=.02 - .05 * k, blink=(lt % 2.6) - 1.3)
        S3.wear(z)
        E.location = z.matrix_world @ Vector((.30, -.47, 1.52))
        E.rotation_euler = (.05 * math.sin(lt * 2.1), .09 * math.sin(lt * 2.6), .3)
        fl.scale = (.024, .024, .055 * (1 + .25 * math.sin(t * 21)))
        L.data.energy = 13 * (1 + .14 * math.sin(t * 17))
        q = ease(u)
        cam((lerp(-.8, .35, q), lerp(-2.7, -1.85, q), lerp(1.35, 1.58, q)), (.03, 0, lerp(1.34, 1.48, q)), 29, roll=lerp(-.07, .05, u))
        return {}
    return anim


def bark(E, h=2.6, r=.075, seed=1):
    wd = K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9)
    o = V.lathe("p", [(r * 1.25, 0), (r * 1.1, .4), (r, h * .6), (r * .92, h), (0, h + .01)], wd, E, n=40)
    return o


def leaf(par, m, s=1.):
    n = 12
    v = [(0, 0, 0)]
    f = []
    for i in range(n + 1):
        q = i / n
        w = .115 * math.sin(PI * q ** .8) * s
        x = .34 * q * s
        v += [(x, -w, .05 * s * math.sin(PI * q) - .5 * w), (x, 0, .05 * s * math.sin(PI * q)), (x, w, .05 * s * math.sin(PI * q) - .5 * w)]
    v = v[1:]
    for i in range(n):
        f += [(3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3), (3 * i + 1, 3 * i + 2, 3 * i + 5, 3 * i + 4)]
    o = K.mesh("lf", v, f, m, par)
    o.modifiers.new("t", "SOLIDIFY").thickness = .004
    K.tube("lf", [(-.04 * s, 0, -.02 * s), (0, 0, 0), (.17 * s, 0, .052 * s), (.33 * s, 0, .004)], .006 * s, K.pbr("lfs", (.45, .70, .20), .6), par)
    return o


def s_leaf(S, T):
    """Dry wood, forty years dead. A crack. A green point. A leaf unrolls and looks around."""
    dawn((0, 0, 1.4))
    h = sands(7., 7.)
    E = K.empty("pp", (0, 0, 0))
    bark(E, 2.6, .16)
    r = random.Random(5)
    ck = K.pbr("cld", (.03, .012, .008), .9)
    for i in range(16):
        a, z = r.uniform(-1.4, 1.4) - PI / 2, r.uniform(.5, 2.2)
        K.tube("ck", [(.168 * math.cos(a + .03 * math.sin(k * 2)), .168 * math.sin(a + .03 * math.sin(k * 2)), z + .09 * k) for k in range(5)], .0045, ck, E, taper=(.2, 1, 1, .8, .1))
    J = K.empty("lj", (.150, -.04, 1.42), E)
    gm = K.pbr("lfg", (.12, .60, .08), .45, coat=.4, sss=.35, emit=(.10, .8, .10), es=.10)
    ST = K.tube("s", [(0, 0, 0), (.06, -.02, .05), (.10, -.03, .13), (.11, -.03, .20)], .013, K.pbr("lfs", (.45, .70, .20), .6), J, taper=(1.3, 1, .8, .7))
    LJ = K.empty("ll", (.11, -.03, .20), J)
    leaf(LJ, gm, 1.)
    LK = K.empty("lk", (.11, -.03, .20), J)
    leaf(LK, gm, .6)
    CH = [(K.prim("cube", "ch", K.pbr("pst", (.15, .075, .04), .85), None, scale=(.012, .006, .02), size=2), r.uniform(.2, 1.), r.uniform(-.8, .1), r.uniform(.3, 1.4)) for _ in range(20)]
    d = max(1.6, T.w(8) - T.we(7) - .5)
    a = d * .34

    def anim(t, lt, u):
        c = math.sin(lt * 47) * .006 * (lt < a) * (.4 + .6 * math.sin(lt * 9) ** 2)
        E.rotation_euler = (0, c * 2 + .015 * math.sin(lt * 5) * (lt < a), 0)
        k = seg(lt, a, a + d * .30)
        q = ease(k) + .12 * math.sin(PI * seg(lt, a + d * .28, a + d * .42))
        J.scale = (max(1e-3, q),) * 3
        o = ease(seg(lt, a + d * .15, a + d * .45))
        LJ.rotation_euler = (.15 * math.sin(lt * 4), lerp(-1.4, .25 + .10 * math.sin(lt * 6), o), -.35)
        LK.rotation_euler = (0, lerp(-1.5, -.35, o) + .1 * math.sin(lt * 5), PI - .5)
        for o_, x, y, v in CH:
            g = lt - a
            o_.location = Vector((.17, -.06, 1.44)) + Vector((x * g, y * g, v * g - 4.9 * g * g))
            o_.rotation_euler = (g * 9, g * 7 * x, 0)
            o_.hide_render = g < 0
        cam((lerp(.9, .25, ease(u)), lerp(-1.7, -1.35, ease(u)), lerp(1.25, 1.62, u)), (lerp(.04, .15, ease(u)), 0, lerp(1.45, 1.55, u)), 30, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_wants(S, T):
    """Burghi, nose to leaf. The leaf bows. Burghi bows."""
    dawn((0, 0, 1.3))
    h = sands(8., 7.)
    E = K.empty("pp", (.55, .1, 0))
    bark(E, 3.0, .11)
    K.prim("cube", "a", K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9), E, loc=(0, -.02, 2.62), scale=(.62, .05, .05), bevel=.01, size=2)
    for x in (-.5, .5):
        V.lathe("a", [(0, 0), (.05, 0), (.06, .04), (.035, .06), (.045, .10), (0, .12)], K.pbr("ins", (.10, .55, .50), .15, coat=1.), E, n=24).location = (x, -.02, 2.67)
    gm = K.pbr("lfg", (.12, .60, .08), .45, coat=.4, sss=.35, emit=(.10, .8, .10), es=.10)
    J = K.empty("lj", (-.10, -.05, 1.38), E)
    K.tube("s", [(0, 0, 0), (-.05, -.02, .04), (-.08, -.03, .10)], .011, K.pbr("lfs", (.45, .70, .20), .6), J)
    LJ = K.empty("ll", (-.08, -.03, .10), J)
    leaf(LJ, gm, .9)
    LK = K.empty("lk", (.10, -.05, 1.62), E)
    leaf(LK, gm, .7)
    b = W.burghi()
    z = W.ziad((1.45, .25, 0), -.65)

    def anim(t, lt, u):
        n = math.sin(PI * seg(lt, .8, 1.3))
        m = math.sin(PI * seg(lt, 1.4, 1.9))
        LJ.rotation_euler = (.1 * math.sin(lt * 4), lerp(-.45, .55, n), PI - .25)
        LK.rotation_euler = (0, -.35 + .12 * math.sin(lt * 5), -.4)
        place(b, -.30, -.08, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.7, .1), wide=.9, brow=.6, tilt=.06 * math.sin(lt * 3), nod=-.05 + .28 * m, arms=(.8, 1.3), blink=lt - .6)
        hands(z, HANG, ((.36, -.32, 1.05, .2, .5), (-.40, -.34, 1.28, .1, .5)), .8)
        K.face(z, brows=.6, lids=.05, jaw=0, yaw=-.30, pitch=.05, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.4, .3, ease(u)), lerp(-2.4, -3.1, u), lerp(1.1, 1.45, u)), (.32, 0, lerp(1.38, 1.42, u)), 28, roll=lerp(-.10, .07, u))
        return {}
    return anim


def crown(E, z0=2.4, n=22, seed=1, R=1.2, cs=((.10, .40, .07), (.17, .52, .09), (.06, .30, .08))):
    r = random.Random(seed)
    O = []
    for i in range(n):
        a, e = 2 * PI * i * .618, r.uniform(-.3, 1.4)
        q = r.uniform(.45, 1.) * R
        p = Vector((q * math.cos(a) * math.cos(e), q * math.sin(a) * math.cos(e), z0 + .75 * q * math.sin(e) + .3))
        o = K.prim("ico_sphere", "cr", K.pbr("cr%d_%.1f" % (i % 3, cs[i % 3][0]), cs[i % 3], .85, bump=1., bscale=7, sss=.15), E, loc=p, subdivisions=5, radius=r.uniform(.42, .68) * R / 1.2)
        for v in o.data.vertices:
            v.co *= 1 + .30 * K.fbm(v.co.x * 3 + i, v.co.y * 3, v.co.z * 3, 3)
        O.append((o, p, i))
    return O


def s_was(S, T):
    """He lays his hand on the post, and it remembers: roots, arms, a whole green head."""
    dawn((0, 0, 1.6), 1.1)
    h = sands(9., 7.)
    E = K.empty("pp", (.45, .55, 0))
    bark(E, 2.7, .12)
    O = crown(E, 2.6, 26, 3, 1.35)
    wd = K.pbr("pst", (.15, .075, .04), .85, bump=.7, bscale=9)
    BR = []
    for i in range(9):
        a = 2 * PI * i / 9
        J = K.empty("bj", (0, 0, 1.75 + .10 * i), E)
        J.rotation_euler.z = a
        K.tube("b", [(0, 0, 0), (.35, 0, .28), (.62, .05, .62), (.80, .05, 1.0)], .055, wd, J, taper=(1.4, 1, .6, .25))
        BR.append((J, i))
        R_ = K.empty("rj", (0, 0, .10), E)
        R_.rotation_euler.z = a + .3
        K.tube("b", [(.06, 0, .12), (.28, 0, .05), (.55, .06, -.02), (.80, .02, -.12)], .06, wd, R_, taper=(1.4, 1, .7, .3))
        BR.append((R_, i))
    z = W.ziad((-.50, -.10, 0), .55)
    b = W.burghi()
    r = random.Random(4)
    LV = []
    gm = K.pbr("lfg", (.12, .60, .08), .45, coat=.4, sss=.35, emit=(.10, .8, .10), es=.10)
    for i in range(18):
        J = K.empty("fl")
        leaf(J, gm, .32)
        LV.append((J, r.uniform(-1.6, 2.2), r.uniform(-1., .8), r.random()))
    BB = [W.bird((0, 0, 0), .9, c, 80 + i) for i, c in enumerate(((.95, .55, .08), (.2, .6, .85)))]
    a = .55

    def anim(t, lt, u):
        for J, i in BR:
            k = ease(seg(lt, a + .05 * i, a + .55 + .05 * i))
            J.scale = (max(1e-3, k),) * 3
        for o, p, i in O:
            k = ease(seg(lt, a + .45 + .03 * i, a + .95 + .03 * i))
            s = k + .15 * math.sin(PI * k)
            o.scale = (max(1e-3, s * (1 + .03 * math.sin(t * 2 + i))),) * 3
            o.location = Vector((0, 0, 2.2)).lerp(p, k)
        g0 = lt - a - .7
        for J, x, y, p in LV:
            g = max(0, g0 - p)
            J.location = (x + .3 * math.sin(g * 3 + 9 * p), y, 2.6 - .7 * g)
            J.rotation_euler = (g * 2 + p, math.sin(g * 4), g)
            for o in J.children:
                o.hide_render = g <= 0
        for i, (B, f) in enumerate(BB):
            k = ease(seg(lt, a + 1.3 + .3 * i, a + 2.0 + .3 * i))
            f(lt + i, k, 0, (0, 0), 9)
            B.location = Vector((3.2 * (-1) ** i, -.6, 4.2)).lerp(Vector((.15 + .55 * i, -.65, 2.62)), k)
        k = ease(seg(lt, .05, .45))
        hands(z, HANG, ((lerp(.40, .56, k), -.42, lerp(1.0, 1.42, k), .0, .8), (-.34, -.32, 1.05, .2, .5)), k)
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=.30, pitch=lerp(.0, -.16, seg(lt, a, a + 1)), blink=lt - 1.0)
        S3.wear(z)
        place(b, 1.52, -.35, .12 * abs(math.sin(lt * 6)) * (g0 > 0), -.45)
        C.act(t, 0, look=(-.3, .9), wide=.9, brow=.7, nod=-.24, tilt=.06 * math.sin(lt * 4), arms=(1.3, 1.9), blink=lt - 1.6)
        q = ease(u)
        cam((lerp(-1.6, .4, q), lerp(-3.0, -5.6, q), lerp(1.3, 1.1, q)), (lerp(.0, .35, q), .2, lerp(1.35, 1.95, q)), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_rings(S, T):
    """A slice of a very old tree, as big as a dance floor. He rolls along the years, magnifying glass in hand."""
    K.world((.03, .018, .02), 1)
    K.Fog(6, 20, (.14, .07, .04), .8)
    r = random.Random(7)
    n = 220
    R = 3.4
    rr = [0.]
    while rr[-1] < R:
        rr.append(rr[-1] + r.uniform(.035, .10))
    wob = lambda a, q: 1 + .035 * math.sin(3 * a + 1) + .02 * math.sin(5 * a + 2 * q) + .012 * math.sin(11 * a + q)
    lg, dk, ht = K.pbr("tr0", (.86, .56, .28), .55, coat=.25, bump=.3, bscale=30), K.pbr("tr1", (.42, .19, .07), .6, coat=.25), K.pbr("tr2", (1, .45, .08), .5, emit=(1, .28, .03), es=2.2)
    hot = len(rr) - 13
    CX, CY = .5, 1.6
    for i, (a, b) in enumerate(zip(rr, rr[1:])):
        for k, (p, q, m) in enumerate(((a, a + (b - a) * .72, lg), (a + (b - a) * .72, b, ht if i == hot else dk))):
            v = []
            for j in range(n):
                an = 2 * PI * j / n
                for x in (p, q):
                    v.append((CX + x * wob(an, x) * math.cos(an), CY + .8 * x * wob(an, x) * math.sin(an), .004 * (k == 1 and i == hot)))
            K.mesh("tr", v, [(2 * j, 2 * j + 1, 2 * ((j + 1) % n) + 1, 2 * ((j + 1) % n)) for j in range(n)], m, smooth=False)
    bk = K.pbr("brk", (.16, .08, .045), .95, bump=1.4, bscale=4)
    v = []
    for z, q in ((.03, 1.01), (.10, 1.07), (.02, 1.13), (-.8, 1.15)):
        for j in range(n):
            an = 2 * PI * j / n
            x = rr[-1] * (q + .02 * math.sin(23 * an) + .015 * math.sin(37 * an))
            v.append((CX + x * wob(an, rr[-1]) * math.cos(an), CY + .8 * x * wob(an, rr[-1]) * math.sin(an), z))
    K.mesh("bk", v, [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for k in range(3) for j in range(n)], bk)
    b = W.burghi()
    MG = K.empty("mg")
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("torus", "g", go, MG, rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.018, major_segments=50)
    K.prim("cylinder", "g", K.pbr("gls", (.8, .95, 1), .02, coat=1., alpha=.10), MG, rot=(PI / 2, 0, 0), radius=.165, depth=.008, vertices=50)
    K.prim("cylinder", "g", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), MG, loc=(0, 0, -.30), radius=.022, depth=.26, vertices=20)
    K.light("AREA", (-2.8, -2.4, 3.4), 170, (1, .78, .52), 1.2, (.2, .6, .2))
    K.light("AREA", (3.4, 1.0, 2.8), 120, (.35, .55, 1), 1.2, (.2, .6, .2))
    rh = rr[hot]
    L = K.light("POINT", (0, 0, .2), 6, (1, .4, .08), .2)

    def anim(t, lt, u):
        an = -2.25 + .75 * ease(u)
        p = Vector((CX + (rh + .42) * math.cos(an) * .86, CY + .8 * (rh + .42) * math.sin(an) * .86, 0))
        place(b, p.x, p.y, .0, .35 - .25 * u)
        C.act(t, T.amp(t, "B"), look=(.3, -.8 if u < .55 else .2), wide=.8, brow=.5, tilt=.10 * math.sin(lt * 4), nod=lerp(.24, .0, ease(seg(u, .5, .65))), arms=(1.3, 1.0), blink=lt - .8)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda q: q.x)
        MG.location, MG.rotation_euler = h + Vector((.03, -.10, .20)), (.2, .25 + .1 * math.sin(lt * 5), 0)
        L.location = (CX + rh * math.cos(an + .15), CY + .8 * rh * math.sin(an + .15), .25)
        q = ease(u)
        cam((lerp(-1.2, .3, q), lerp(-3.0, -3.9, u), lerp(1.2, 2.5, q)), (lerp(-.5, .15, q), lerp(-.3, .35, q), lerp(.85, .55, q)), 28, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_night(S, T):
    """More than a thousand years ago: an old forest, one deer, and a sky five times too bright."""
    A = W.night(1.9, W.RED, (0, 0, 1.4), bands=((W.RED, W.VIOLET, 13, 1.0, 12, 1.5), ((1, .55, .12), W.RED, 17, 3.0, 12, 1.4), (W.GREEN, W.RED, 21, 1.5, 15, 1.4), (W.VIOLET, W.RED, 25, 5., 18, 1.3), (W.RED, (1, .3, .5), 30, 8., 20, 1.3)), seed=157.)
    g = K.pbr("fgr", (.05, .11, .08), .95, bump=.8, bscale=8, col2=(.09, .15, .08), cscale=.8)
    hh = lambda x, y: .30 * K.fbm(x * .25, y * .25, 0, 3) + 1.2 * K.ease(K.seg(math.hypot(x, y - 1), 6, 16)) * (.4 + K.fbm(x * .1, y * .1, 2, 3))
    K.terrain("fg", g, (60, 50), 150, hh)
    r = random.Random(11)
    wd = K.pbr("trk2", (.10, .05, .035), .95, bump=1., bscale=6)
    TR = []
    for i in range(24):
        x = r.uniform(2.2, 13) * (-1) ** i
        y = r.uniform(1.5, 13)
        s = r.uniform(.9, 1.7)
        E = K.empty("tr", (x, y, hh(x, y) - .05))
        E.scale = (s,) * 3
        K.tube("t", [(0, 0, 0), (.05, 0, 1.0), (-.03, 0, 2.2)], .15, wd, E, taper=(1.6, 1, .7))
        for k in range(5):
            K.prim("cone", "t", K.pbr("fir%d" % (i % 3), ((.02, .13, .10), (.03, .10, .12), (.05, .13, .07))[i % 3], .9, bump=.8, bscale=6), E, loc=(0, 0, 1.0 + .52 * k), rot=(0, 0, r.random()), radius1=.95 - .16 * k, radius2=.05, depth=.85, vertices=11)
        TR.append((E, r.random()))
    OT = K.empty("ot", (.95, 1.9, 0))                                                    # the witness, young: a face in its bark, looking up
    bk = K.pbr("brk", (.16, .08, .045), .95, bump=1.4, bscale=4)
    V.lathe("o", [(.62, -.1), (.42, .3), (.34, 1.0), (.32, 1.7), (.38, 2.3), (.2, 2.6)], bk, OT, n=60, wave=.10)
    CR = crown(OT, 2.5, 26, 6, 1.45, ((.05, .22, .09), (.09, .30, .08), (.12, .24, .05)))
    ey = Z5.eyes(OT, .105, .15, -.33, 1.55)
    mo = K.prim("uv_sphere", "om", K.pbr("gmo", (.22, .01, .015), .4), OT, loc=(0, -.36, 1.20), scale=(.09, .03, .07), segments=30, ring_count=18)
    DE = K.empty("de", (-1.15, .55, hh(-1.15, .55)))                                      # a deer
    dm, dw = K.pbr("dee", (.48, .22, .09), .85, sss=.1, bump=.4, bscale=40), K.pbr("sww", (.95, .90, .82), .8, sss=.2)
    K.prim("ico_sphere", "d", dm, DE, loc=(0, .1, .72), scale=(.17, .34, .19), subdivisions=5)
    K.prim("ico_sphere", "d", dw, DE, loc=(0, .42, .80), scale=(.05, .06, .09), subdivisions=4)
    for x in (-.09, .09):
        for y in (-.12, .32):
            K.tube("d", [(x, y, .66), (x * 1.1, y + .02, .34), (x, y, 0)], .032, dm, DE, taper=(1.5, .9, .8))
    DH = K.empty("dh", (0, -.26, 1.12), DE)
    K.tube("d", [(0, -.10, .78), (0, -.22, .98), (0, -.26, 1.14)], .085, dm, DE, taper=(1.4, 1, .9))
    K.prim("ico_sphere", "d", dm, DH, loc=(0, -.05, .05), scale=(.105, .13, .105), subdivisions=5)
    K.prim("ico_sphere", "d", dw, DH, loc=(0, -.17, .01), scale=(.06, .075, .055), subdivisions=4)
    K.prim("ico_sphere", "d", K.pbr("5k", (.01, .01, .02), .04, coat=1.), DH, loc=(0, -.245, .025), scale=(.026, .018, .020), subdivisions=3)
    for q in (-1, 1):
        K.prim("ico_sphere", "d", dm, DH, loc=(q * .13, .02, .12), rot=(0, q * 1.0, 0), scale=(.035, .025, .09), subdivisions=4)
        K.tube("d", [(q * .05, .0, .14), (q * .11, .03, .30), (q * .09, .0, .46)], .014, K.pbr("whg2", (.80, .66, .45), .6), DH)
        K.tube("d", [(q * .11, .03, .30), (q * .20, .0, .38)], .011, K.pbr("whg2", (.80, .66, .45), .6), DH)
    de = Z5.eyes(DH, .032, .055, -.125, .085)

    def anim(t, lt, u):
        A.move(t, 1.5 + .4 * math.sin(lt * 3))
        for E, p in TR:
            E.rotation_euler = (0, .02 * math.sin(lt * 2 + 9 * p), 0)
        for o, p, i in CR:
            o.scale = (1 + .03 * math.sin(t * 2 + i),) * 3
        Z5.look(ey, -.1 + .3 * math.sin(lt), .95, .105, lt - 1.4, .9)
        mo.scale = (.08, .03, .05 + .03 * math.sin(lt * 3))
        DH.rotation_euler = (-.40 * ease(seg(lt, .4, .9)), 0, .3 * math.sin(lt * 1.2))
        Z5.look(de, 0, .9, .032, lt - 1.8, .9)
        q = ease(u)
        cam((lerp(-1.7, .3, q), lerp(-4.0, -4.9, u), lerp(1.7, .75, q)), (lerp(-.2, .1, u), 1.5, lerp(1.25, 2.25, q)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_witness(S, T):
    """A door, two spotlights, and in it, hat and coat and dark glasses: a tree."""
    K.world((.012, .010, .022), 1)
    K.Fog(5, 16, (.09, .05, .14), .75)
    K.prim("cube", "f", K.pbr("msf", (.42, .40, .46), .16, coat=.8, bump=.05, bscale=5, col2=(.30, .28, .36), cscale=1.2), None, loc=(0, 1, -.05), scale=(8, 6, .05), size=2)
    wl, wd, go = K.pbr("wtw", (.16, .05, .13), .8, bump=.2, bscale=8), K.pbr("clb", (.24, .085, .035), .4, coat=.5, bump=.4, bscale=6), K.pbr("gol", (1, .66, .22), .22, 1.)
    for q in (-1, 1):
        K.prim("cube", "w", wl, None, loc=(q * 3.15, 3.0, 2.2), scale=(2.05, .08, 2.6), size=2)
        K.prim("cube", "w", wd, None, loc=(q * 1.12, 2.9, 1.55), scale=(.07, .12, 1.55), bevel=.02, size=2)
    K.prim("cube", "w", wl, None, loc=(0, 3.0, 4.2), scale=(1.2, .08, 1.0), size=2)
    K.prim("cube", "w", wd, None, loc=(0, 2.9, 3.15), scale=(1.2, .12, .08), bevel=.02, size=2)
    K.prim("cube", "w", K.pbr("dgl", (1, .70, .35), .6, emit=(1, .55, .22), es=1.5), None, loc=(0, 4.2, 1.6), scale=(1.6, .05, 2), size=2)
    DR = []
    for q in (-1, 1):
        J = K.empty("dr", (q * 1.06, 2.9, 0))
        K.prim("cube", "d", wd, J, loc=(-q * .52, 0, 1.53), scale=(.52, .045, 1.53), bevel=.015, size=2)
        for z in (.75, 2.2):
            K.prim("cube", "d", K.pbr("cld", (.10, .035, .018), .45, coat=.4), J, loc=(-q * .52, -.045, z), scale=(.36, .015, .52), bevel=.02, size=2)
        K.prim("ico_sphere", "d", go, J, loc=(-q * .95, -.09, 1.45), subdivisions=3, radius=.05)
        DR.append((q, J))
    TR = K.empty("tr", (0, 3.6, 0))
    bk = K.pbr("brk", (.16, .08, .045), .95, bump=1.4, bscale=4)
    V.lathe("o", [(.40, .10), (.30, .4), (.27, 1.0), (.27, 1.7), (.24, 2.0), (0, 2.05)], bk, TR, n=60, wave=.10)
    CR = crown(TR, 1.95, 20, 9, .72)
    ct = K.pbr("coa", (.62, .42, .20), .85, sss=.1, bump=.3, bscale=40)
    V.lathe("c", [(.52, .20), (.44, .7), (.37, 1.1), (.36, 1.32), (.30, 1.42)], ct, TR, n=60, sy=.95)
    K.prim("torus", "c", K.pbr("cld", (.10, .035, .018), .45, coat=.4), TR, loc=(0, 0, .82), scale=(1, .95, 1.6), major_radius=.43, minor_radius=.028, major_segments=60)
    for q in (-1, 1):
        K.prim("cube", "c", ct, TR, loc=(q * .15, -.33, 1.28), rot=(-.25, q * .5, 0), scale=(.13, .02, .16), bevel=.02, size=2)
        for z in (.55, .95):
            K.prim("uv_sphere", "c", go, TR, loc=(q * .10, -.42 + .03 * (z > .8), z), scale=(.022, .015, .022), segments=14, ring_count=10)
    bl = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    SG = K.empty("sg", (0, -.30, 1.68), TR)
    ey = Z5.eyes(TR, .070, .105, -.255, 1.66)
    for q in (-1, 1):
        K.prim("cylinder", "g", bl, SG, loc=(q * .115, -.05, 0), rot=(PI / 2, 0, 0), scale=(1, .8, 1), radius=.105, depth=.025, vertices=50, bevel=.008)
    K.prim("cube", "g", bl, SG, loc=(0, -.05, .04), scale=(.22, .012, .014), size=2)
    mo = K.tube("m", [(-.07, -.29, 1.47), (0, -.30, 1.45), (.07, -.29, 1.48)], .013, bl, TR)
    ft = K.pbr("fdo", (.24, .15, .10), .85)
    HT = K.empty("ht", (0, 0, 2.66), TR)
    V.lathe("h", [(.46, .03), (.44, .0), (.30, .02), (.28, .20), (.20, .28), (.08, .26), (0, .24)], ft, HT, n=60)
    K.prim("torus", "h", K.pbr("um0", (.95, .10, .08), .4), HT, loc=(0, 0, .07), scale=(1, 1, 1.8), major_radius=.292, minor_radius=.018, major_segments=60)
    BR = []
    for q in (-1, 1):
        J = K.empty("ba", (q * .33, -.02, 1.18), TR)
        K.tube("b", [(0, 0, 0), (q * .22, -.06, -.14), (q * .30, -.20, .06), (q * .30, -.28, .22)], .05, ct, J, taper=(1.4, 1.2, 1, .9))
        for k in (-1, 0, 1):
            K.tube("b", [(q * .30, -.28, .22), (q * .30 + .05 * k, -.32, .33), (q * .30 + .09 * k, -.33, .40)], .016, bk, J, taper=(1.2, 1, .4))
        BR.append((q, J))
    z = W.ziad((-1.55, .55, 0), .30)
    b = W.burghi()
    K.light("SPOT", (-1.5, -2.5, 5), 700, (1, .88, .66), .1, (0, 1.6, 1.3), angle=26)
    K.light("SPOT", (1.8, -2.5, 5), 600, (.75, .82, 1), .1, (0, 1.6, 1.3), angle=26)
    K.light("AREA", (-3, -2.4, 2.4), 75, (1, .62, .40), 1.1, (-1, .5, 1.1))
    K.light("AREA", (3, -2.0, 2.4), 60, (.35, .5, 1), 1.1, (1, .5, 1.1))
    a = max(.5, T.w(12, 1) - T.w(12) + .2)
    e = max(a + .9, T.w(12, len(T.lines[12]["words"]) - 1) - T.w(12) + .15)

    def anim(t, lt, u):
        k = ease(seg(lt, a, a + .4))
        for q, J in DR:
            J.rotation_euler.z = q * 1.75 * k
        s = seg(lt, a + .2, e)
        TR.location = (0, lerp(4.0, 1.55, ease(s)), .07 * abs(math.sin(lt * 9)) * (0 < s < 1))
        TR.rotation_euler = (0, .07 * math.sin(lt * 9) * (0 < s < 1), .05 * math.sin(lt * 2))
        g = ease(seg(lt, e, e + .22))
        SG.location.z = lerp(1.68, 1.56, g)
        SG.location.y = lerp(-.30, -.34, g)
        Z5.look(ey, .0, .1, .070, lt - e - .7, .4 * g)
        HT.rotation_euler = (.0, .18 * math.sin(PI * seg(lt, e + .2, e + .7)), 0)
        HT.location.z = 2.62 + .12 * math.sin(PI * seg(lt, e + .2, e + .7))
        for q, J in BR:
            J.rotation_euler = (0, .10 * math.sin(lt * 9 + q), 0)
        for o, p, i in CR:
            o.scale = (1 + .04 * math.sin(t * 3 + i),) * 3
        hands(z, HANG, ((.52, -.26, lerp(1.10, 1.40, k), .0, .8), (-.34, -.34, 1.08, .2, .5)), ease(seg(lt, .05, .35)))
        K.face(z, brows=.7, lids=.02, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .30, k), pitch=0, blink=lt - .9)
        S3.wear(z)
        place(b, 1.55, .45, .15 * math.sin(PI * seg(lt, e, e + .35)), -.30 - .4 * k)
        C.act(t, 0, look=(-.7 * k, .4 * k), wide=.4 + .6 * k, brow=lerp(.4, -.5, k), tilt=.08 * math.sin(lt * 5), nod=-.08 * k, arms=(1.0, 1.0 + 1.0 * k), blink=lt - 1.2)
        q = ease(u)
        cam((lerp(-1.3, .15, q), lerp(-4.6, -3.7, q), lerp(1.0, 1.5, u)), (0, 1, lerp(1.35, 1.52, u)), 27, roll=lerp(-.07, .03, u))
        return {}
    return anim
