"""FILM 16, scene 2: Radio Seabed.

Lines: 0 B good evening! this is Burghi, from Radio Seabed! | 1 Z who will hear us here? | 2 B everybody who has an ear under water! | 3 Z and there are very many sounds in the sea | 4 B whoever knows the owner of this voice, call us! | (all the lights go on, ten telephones ring) 5 B Ziad! all the lines are busy! |
6 Z careful; some sounds have fooled people for years | 7 B nobody fools Burghi! | 8 Z we will see; here is the first caller | 9 B we hear you, my friend; speak! | (tick tick tick, very fast) 10 B is this... a bomb?!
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
SOURCES = []


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_show)), dict(t0=w(1) - .3, f=live(s_us)), dict(t0=w(2) - .3, f=live(s_ears)), dict(t0=w(3) - .3, f=live(s_many)), dict(t0=w(4) - .3, f=live(s_call)), dict(t0=T.we(4) + .15, f=live(s_ring)), dict(t0=w(5) - .3, f=live(s_busy)),
            dict(t0=w(6) - .3, f=live(s_fool)), dict(t0=w(7) - .3, f=live(s_proud)), dict(t0=w(8) - .3, f=live(s_plug)), dict(t0=w(9) - .3, f=live(s_speak)), dict(t0=T.we(9) + .1, f=live(s_tick)), dict(t0=w(10) - .3, f=live(s_bomb))]


def host(T, t, lt, b, x=-.05, y=.62, rot=0., **k):
    """Burghi behind the desk."""
    bu(T, t, lt, b, x, y, rot, z=.02, **k)


def s_show(S, T):
    """Good evening! The lamp room lights up lamp by lamp: tall windows over a black sea, dials, records, tins of beans; Burghi in his mustard jacket spins once round, throws both arms up; the sign goes red."""
    tk = D.studio()
    b, z = D.burghi(), D.ziad((1.35, 1.15, 0), -.5)
    M = D.Mic((-.05, -.05, .82), .40)
    P = D.Phone((.62, -.05, .83), .85, -.3)
    D.beans((-.72, -.12, .83), 1., None, .3)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .22))
        tk(t, .1 + .3 * k, .5 * k, k)
        host(T, t, lt, b, rot=2 * PI * (1 - ease(seg(u, .02, .30))), look=(0, .1), wide=.5, brow=1., tilt=.07 * math.sin(lt * 4), arms=(2.5 + .3 * math.sin(lt * 5), 2.5 - .3 * math.sin(lt * 5)), blink=lt - 1.9)
        P.lift()
        M.P.rotation_euler.x = .05 * math.sin(lt * 3)
        zi(T, t, z, (.24, -.42, 1.02, -1.1, .3), None, 1., brows=.4, yaw=-.3, blink=lt - 1.4)
        cam((lerp(-1.9, .5, ease(u)), lerp(-4.3, -3.0, ease(u)), lerp(2.2, 1.5, ease(u))), (lerp(.1, .15, u), .6, lerp(1.35, 1.25, u)), lerp(24, 27, u), roll=lerp(.08, -.03, u))
        return {}
    return anim


def s_us(S, T):
    """Who will hear us here? Ziad at the window with a cup of tea; outside the beam of the lighthouse goes round over a sea without one single light."""
    tk = D.studio(sign=False)
    z = D.ziad((.35, .55, 0), .55)
    CU = K.empty("cup", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.030, 0), (.042, .03), (.045, .08), (.041, .08), (.036, .03), (0, .012)], D.CREAM(), CU, n=40)
    m = K.beam_mat("lbm", (1, .78, .36), .16, 1.4)
    e = K.empty("bm", (0, 3.4, 3.3))
    o = K.prim("cone", "lbm", m, e, loc=(9, 0, 0), rot=(0, -PI / 2, 0), radius1=1.5, radius2=.2, depth=17.5, vertices=48)
    o.visible_shadow = False

    def anim(t, lt, u):
        tk(t, .15)
        e.rotation_euler = (0, .03, lerp(2.6, .5, u))
        zi(T, t, z, (.16, -.42, 1.22, -1.5, .5), None, 1., brows=.5, yaw=lerp(.7, -.35, ease(seg(u, .3, .6))), blink=lt - 1.2)
        bpy.context.view_layer.update()
        CU.location = z.matrix_world @ Vector((.13, -.51, 1.22))
        cam((lerp(-.8, .5, ease(u)), lerp(-1.9, -1.6, u), lerp(1.75, 1.5, u)), (.35, .7, lerp(1.45, 1.5, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ears(S, T):
    """Everybody who has an ear under water! On the floor of the sea an old wooden radio glows; round it, close together like a family, listen a crab, two fishes, an octopus with its head on two arms, a lobster; they sway."""
    import aqua as AQ
    tk = D.deep(.9, "green", 240)
    AQ.sea((.010, .13, .085), .55, .05, 30, (.46, .36, .17), 2.6, 3., (0, 0, .5))
    RD = K.empty("rdo", (0, .9, 0))
    K.prim("cube", "rd", D.WOOD(), RD, loc=(0, 0, .42), scale=(.48, .20, .40), size=2, bevel=.09)
    K.prim("cylinder", "rd", D.AMBER(.8), RD, loc=(-.13, -.20, .50), rot=(PI / 2, 0, 0), radius=.22, depth=.02, vertices=60)
    for i in range(6):
        K.prim("cube", "rd", D.WOOD(), RD, loc=(-.13 + (i - 2.5) * .075, -.215, .50), scale=(.013, .012, .215), size=2, bevel=.004)
    dl = D.Dial((.27, -.205, .55), .085, RD)
    for x in (.20, .34):
        K.prim("cylinder", "rd", D.BRASS(), RD, loc=(x, -.215, .27), rot=(PI / 2, 0, 0), radius=.036, depth=.05, vertices=30, bevel=.008)
    K.light("POINT", (-.1, -.05, .55), 9, (1, .60, .18), .2).visible_glossy = False
    K.light("AREA", (.2, -3.2, 2.6), 70, (.55, 1, .75), 2, (0, .4, .5)).visible_glossy = False
    CR, crm = AQ.crab(None, (.70, .10, .02), 1.7), None
    F = [AQ.fish(None, (.85, .42, .04), (.05, .20, .10), 1.5, 1), AQ.fish(None, (.50, .55, .08), (.05, .22, .12), 1.2, 2)]
    OC = W.Eight((.45, .12, .03), (1, .55, .10), (.95, .75, .45), .80, .055)
    LO = Q.Lobster((-1.25, 1.5, 0), .55, .9, True)
    BU = W.Dots(60, (.7, 1, .85), .5, "bub")
    q = np.random.default_rng(1)
    B0 = np.column_stack([q.uniform(-3, 3, 60), q.uniform(-1, 5, 60), q.uniform(0, 3.4, 60)])

    def unpack(X):
        return X if isinstance(X, (tuple, list)) else (X, None)

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 4.4)
        dl.set(.5 + .3 * math.sin(lt * 5))
        E, mv = unpack(CR)
        E.location, E.rotation_euler = (-.72, .10, .02), (0, .06 * s, .5)
        if mv:
            mv(t, .5 + .4 * s)
        for i, (f, p) in enumerate(zip(F, ((.95, .15, .62), (1.25, .75, 1.05)))):
            E, mv = unpack(f)
            E.location, E.rotation_euler = (p[0], p[1], p[2] + .05 * math.sin(lt * 4.4 + i)), (0, 0, -.2 + .1 * s)
            if mv:
                mv(t, .6)
        OC.pose(t, (.05, .95, 1.02), -.35 + .06 * s, None, 0.)
        LO.set(t, (.5 + .2 * s, .5 - .2 * s), (max(0, s), max(0, -s)), 0, 0, .3)
        BU.set(np.column_stack([B0[:, 0], B0[:, 1], (B0[:, 2] + .35 * t) % 3.4]), .018)
        cam((lerp(1.4, -.6, ease(u)), lerp(-3.4, -2.8, u), lerp(.8, 1.2, u)), (0, .5, .55), 28, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_many(S, T):
    """And there are very many sounds in the sea. The dark water is full of voices that one can see: wide slow bands of green, quick copper zigzags, rows of small lime sparks; Burghi in a diving bell of glass floats through them like through a fair."""
    tk = D.deep(1., "green", 420)
    col = [((.10, .75, .30), 1.0, .10, 3, 1.6, .45), ((.06, .55, .30), 1.0, .14, 2, 1.2, .6), ((.95, .32, .04), 1.6, .022, 34, 9, .16), ((.62, .90, .12), 1.3, .018, 60, 14, .10), ((.80, .45, .06), 1.5, .030, 16, 6, .22), ((.10, .70, .42), 1.1, .07, 5, 2.4, .3)]
    VS = []
    for i, (c, es, wd, wv, sp, am) in enumerate(col * 2):
        VS.append((D.Voice(260, c, es, "mv%d" % i), wd, wv, sp, am, i))
    b = D.burghi()
    BE = K.empty("bel", (0, 0, 0))
    K.prim("uv_sphere", "be", K.pbr("bgl", (.7, 1, .85), .02, coat=1., alpha=.10), BE, loc=(0, 0, .75), radius=1.0, segments=70, ring_count=44).visible_shadow = False
    K.prim("torus", "be", D.BRASS(), BE, loc=(0, 0, .12), major_radius=.80, minor_radius=.05, major_segments=70)
    K.prim("cylinder", "be", D.WOOD(), BE, loc=(0, 0, .02), radius=.74, depth=.07, vertices=60, bevel=.02)
    D.key(.8, (0, 0, 1.0))
    X = np.linspace(-14, 14, 120)

    def anim(t, lt, u):
        tk(t)
        z = .10 * math.sin(lt * 1.2)
        BE.location = (0, 0, z)
        bu(T, t, lt, b, 0, 0, .8 * math.sin(lt * 1.1), z=z + .06, look=(.8 * math.sin(lt * 1.6), .3), wide=.9, brow=.7, arms=(1.6, 1.4), blink=lt - 1.2)
        for V_, wd, wv, sp, am, i in VS:
            y = 2.2 + 1.1 * (i % 6) + 2.2 * (i // 6)
            zz = -1.6 + (i * 1.37 % 5.2)
            P = np.column_stack([X, y + .8 * np.sin(X * .3 + i), zz + .5 * np.sin(X * .22 + i * 2 + .3 * t)])
            c = lerp(-.3, 1.4, (lt * .22 + i * .137) % 1)
            V_.set(P, t, am, wd, lambda a, c=c, w=.12 + .25 * (wv < 6): math.exp(-((a - c) / w) ** 2), wv, sp)
        cam((lerp(-1.8, 1.6, ease(u)), lerp(-4.6, -4.0, u), lerp(.6, 1.4, u)), (0, 1, 1.0), 25, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_call(S, T):
    """Whoever knows the owner of this voice, call us! He bends over the desk right into the microphone, one claw at the phone, the other points through the picture at us."""
    tk = D.studio(seed=2)
    b = D.burghi()
    M = D.Mic((-.34, -.12, .82), .40)
    P = D.Phone((.42, -.10, .83), .95, -.35)

    def anim(t, lt, u):
        tk(t, .15, .6)
        k = ease(seg(u, .35, .6))
        host(T, t, lt, b, .02, .46, .05, look=(-.1, 0), wide=.7, brow=.6, nod=.12, tilt=.05 * math.sin(lt * 4), arms=(1.35 + .1 * math.sin(lt * 8), lerp(.9, 1.75, k)), blink=lt - 1.6)
        P.lift()
        cam((lerp(.7, -.25, ease(u)), lerp(-2.4, -1.75, ease(u)), lerp(1.5, 1.35, u)), (0, .3, 1.18), 27, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_ring(S, T):
    """Every light on the desk goes on at once. Ten telephones in every colour of an old kitchen ring, jump, dance towards the edge of the table; one falls and rings on in the air."""
    tk = D.studio(seed=3, sign=False)
    cs = [None, ((.60, .33, .03)), ((.03, .20, .09)), ((.72, .60, .36)), ((.30, .07, .02))]
    PH = []
    q = random.Random(3)
    for i in range(10):
        c = cs[i % 5]
        m = K.pbr("pm%d" % (i % 5), c, .2, coat=1.) if c else None
        x = lerp(-.82, .82, (i % 5) / 4) + (.09 if i > 4 else 0)
        y = -.17 if i < 5 else .10
        PH.append((D.Phone((x, y, .83), .84, q.uniform(-.4, .4), None, m), x, y, q.random() * 6, q.uniform(-.4, .4)))

    def anim(t, lt, u):
        n = 10 * ease(seg(u, .05, .55))
        tk(t, .1 + .1 * n, n / 10)
        for i, (P, x, y, p, r) in enumerate(PH):
            on = (i * 7 % 10) < n
            P.ring(t + p, 1.3 * on)
            hop = .045 * abs(math.sin(t * 13 + p)) * on
            d = .10 * on * max(0, u - .3) * (i < 5)
            P.E.location = (x + .012 * math.sin(t * 31 + p) * on, y - d, .83 + hop)
            P.E.rotation_euler.z = r + .10 * math.sin(t * 17 + p) * on
            if i == 1 and u > .72:
                a = (u - .72) / .28
                P.E.location = (x, y - .10 - .32 * a, .83 + .25 * a - 1.1 * a * a)
                P.E.rotation_euler.x = 1.9 * a
        cam((lerp(-1.3, .9, ease(u)), lerp(-1.9, -2.3, u), lerp(1.6, 1.35, u)), (0, 0, lerp(.92, .86, u)), 26, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_busy(S, T):
    """Ziad! All the lines are busy! He has a receiver in each claw, one under the chin of his headphones, cords round his neck like seaweed, and turns from one to the other."""
    tk = D.studio(seed=2, sign=False)
    b = D.burghi()
    PH = [D.Phone((-.55, -.08, .83), .9, .3), D.Phone((.52, -.06, .83), .9, -.3, None, K.pbr("pmg", (.03, .20, .09), .2, coat=1.)), D.Phone((0, -.16, .83), .8, 0, None, K.pbr("pmc", (.60, .33, .03), .2, coat=1.))]
    HB = [K.empty("hx%d" % i, (0, 0, 0)) for i in range(2)]
    B = bpy.data.objects["b_body"]
    for i in range(4):
        a = np.linspace(0, 2 * PI * 1.15, 40)
        K.tube("scr", [((.24 + .02 * i) * math.cos(q + i), (.24 + .015 * i) * math.sin(q + i), .47 + .035 * i + .03 * math.sin(3 * q + i)) for q in a], .012, D.BLACK(), B)

    def anim(t, lt, u):
        tk(t, 1., 1.)
        g = 1 if (lt * 1.7) % 2 < 1 else -1
        r = lerp(-g, g, ease(min(1, ((lt * 1.7) % 1) * 3)))
        host(T, t, lt, b, 0, .62, .15 * r, look=(.9 * r, .1), wide=1.1, brow=-.9, yaw=.55 * r, tilt=.12 * r, arms=(2.2, 2.2), blink=9)
        for i, (P, sd) in enumerate(zip(PH[:2], (-1, 1))):
            P.ring(t + i, .0)
            p = P.E.matrix_world.inverted() @ Vector((sd * .50, .42 - .03 * sd, 1.36 + .02 * math.sin(lt * 9 + i)))
            P.H.location, P.H.rotation_euler = p, (0, PI / 2 * sd + .3, .2)
            P.cord()
        PH[2].ring(t, 1.4)
        cam((lerp(.8, -.6, ease(u)), lerp(-2.7, -2.2, u), lerp(1.4, 1.55, u)), (0, .4, 1.2), 28, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_fool(S, T):
    """Careful; some sounds have fooled people for years. Ziad holds a small tin fish in front of the lamp; on the round wall behind him its shadow is a submarine as long as the room."""
    K.world((.020, .016, .010), 1)
    H_.gradient((0, 7, -5), (30, 16), [(0, (.03, .014, .005)), (.45, (.13, .055, .014)), (1, (.05, .030, .012))], .8)
    wl = R.mat("wlm", (.60, .38, .15), .9, bump=.2, bscale=6)
    n = 60
    K.mesh("wal", [(3.4 * math.sin(a), 3.4 * math.cos(a) - .3, z) for a in np.linspace(-1.5, 1.5, n) for z in (-.1, 4.)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], wl)
    z = D.ziad((.95, .55, 0), -.35)
    SH = K.empty("shd", (-.7, 3.0, 1.75))                                       # the shadow is a thin dark shape on the wall
    dk = K.pbr("shm", (.045, .022, .008), 1.)
    K.prim("uv_sphere", "sh", dk, SH, scale=(1.35, .015, .30), segments=60, ring_count=30)
    K.prim("cube", "sh", dk, SH, loc=(-.10, 0, .34), scale=(.26, .012, .16), size=2, bevel=.06)
    K.prim("cube", "sh", dk, SH, loc=(-.05, 0, .60), scale=(.018, .012, .16), size=2)
    for s in (-1, 1):
        K.prim("cube", "sh", dk, SH, loc=(1.32, 0, s * .16), rot=(0, s * .5, 0), scale=(.10, .012, .16), size=2, bevel=.03)
    FI = K.empty("tfi", (0, 0, 0))
    K.prim("uv_sphere", "tf", D.STEEL(), FI, scale=(.13, .022, .045), segments=40, ring_count=24)
    K.mesh("tf", [(.11, 0, 0), (.19, 0, .055), (.17, 0, 0), (.19, 0, -.055)], [(0, 1, 2, 3)], D.STEEL(), FI, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    K.prim("uv_sphere", "tf", D.BLACK(), FI, loc=(-.085, -.021, .010), radius=.010, segments=16, ring_count=10)
    LM = K.empty("lmp", (.05, -.35, .95))
    V.lathe("lm", [(0, -.12), (.09, -.12), (.10, -.10), (.02, -.06), (.02, 0)], D.BRASS(), LM, n=40)
    K.prim("uv_sphere", "lm", D.AMBER(6.), LM, loc=(0, 0, .06), radius=.055, segments=26, ring_count=16)
    K.prim("cube", "tb", D.WOOD(), None, loc=(.3, -.45, .78), scale=(1.0, .35, .04), size=2, bevel=.02)
    K.light("SPOT", (.05, -.35, 1.0), 230, (1, .66, .26), .1, (-.7, 3.0, 1.75), None, 75, .9).visible_glossy = False
    K.light("AREA", (.3, -2.2, 2.1), 65, (1, .74, .40), .9, (.7, .4, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        zi(T, t, z, None, (-.30, -.44, 1.22, -1.5, .4), 1., brows=-.3, yaw=-.2, blink=lt - 1.2)
        s = .05 * math.sin(lt * 1.7)
        bpy.context.view_layer.update()
        FI.location, FI.rotation_euler = z.matrix_world @ Vector((-.32, -.52, 1.33)), (0, s, .15 * math.sin(lt * 1.2))
        SH.rotation_euler.y = -s
        SH.location.x = lerp(-.55, -.95, u)
        SH.scale = (1, 1, 1 + .04 * math.sin(lt * 11) * math.sin(lt * 3))
        cam((lerp(.9, -.5, ease(u)), lerp(-3.3, -3.0, u), lerp(1.3, 1.6, u)), (lerp(.2, 0, u), 1, 1.5), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_proud(S, T):
    """Nobody fools Burghi! He leans on the desk, very cool, and speaks into... the tin of beans. The microphone stands next to it."""
    tk = D.studio(seed=2, sign=False)
    b = D.burghi()
    M = D.Mic((.48, -.10, .82), .40)
    BN = D.beans((0, 0, 0), 1.5, None, .2)

    def anim(t, lt, u):
        tk(t, .4, .3)
        host(T, t, lt, b, -.08, .52, -.12, look=(0, .1), wide=.1, brow=1., tilt=-.12, arms=(1.2, 1.95), blink=lt - 1.1)
        bpy.context.view_layer.update()
        BN.location = (-.40, .10, 1.10 + .012 * math.sin(lt * 7))
        BN.rotation_euler = (-.25, .3, .4)
        cam((lerp(-.8, .6, ease(u)), lerp(-2.1, -2.0, u), lerp(1.25, 1.4, u)), (0, .4, 1.22), 29, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_plug(S, T):
    """We will see; here is the first caller. The switchboard close: rows of brass holes; Ziad's hand takes a cord and pushes the plug in; a green lamp wakes up over it."""
    K.world((.030, .024, .014), 1)
    K.prim("cube", "swb", D.WOOD(), None, loc=(0, .5, 1.3), scale=(1.5, .06, .9), size=2, bevel=.03)
    LM = {}
    for j in range(4):
        for i in range(9):
            x, zz = lerp(-1.05, 1.05, i / 8), 1.72 - j * .26
            K.prim("torus", "jk", D.BRASS(), None, loc=(x, .43, zz), rot=(PI / 2, 0, 0), major_radius=.030, minor_radius=.010, major_segments=30)
            K.prim("cylinder", "jk", D.BLACK(), None, loc=(x, .435, zz), rot=(PI / 2, 0, 0), radius=.024, depth=.01, vertices=24)
            m = K.pbr("jl", (.25, .16, .04), .3, emit=(.12, 1, .34) if (i, j) == (5, 1) else (1, .5, .06), es=.06)
            K.prim("uv_sphere", "jk", m, None, loc=(x, .425, zz + .085), radius=.018, segments=20, ring_count=12)
            LM[i, j] = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    q = random.Random(2)
    CD = [D.REDB(), D.MUST(), D.CREAM(), mat_g()]
    for k in range(7):
        a, c = (q.randrange(9), q.randrange(4)), (q.randrange(9), q.randrange(4))
        if (5, 1) in (a, c) or a == c:
            continue
        p, r = [Vector((lerp(-1.05, 1.05, s[0] / 8), .42, 1.72 - s[1] * .26)) for s in (a, c)]
        K.tube("cdd", [p, p + Vector((0, -.10, -.02)), p.lerp(r, .5) + Vector((0, -.16, -.30 - .1 * q.random())), r + Vector((0, -.10, -.02)), r], .010, CD[k % 4])
    z = D.ziad((.72, -.20, 0), 2.6)
    PL = K.empty("plg", (0, 0, 0))
    K.prim("cylinder", "pl", D.BRASS(), PL, loc=(0, .05, 0), rot=(PI / 2, 0, 0), radius=.012, depth=.08, vertices=20)
    K.prim("cylinder", "pl", D.REDB(), PL, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), radius=.021, depth=.09, vertices=26, bevel=.006)
    cu = K.tube("plc", [(0, 0, 0)] * 5, .011, D.REDB())
    J = Vector((lerp(-1.05, 1.05, 5 / 8), .42, 1.46))
    GL = K.light("POINT", tuple(J + Vector((0, -.12, .09))), 0, (.2, 1, .4), .03)
    K.light("AREA", (-1.6, -2.2, 2.6), 90, (1, .74, .38), 1.2, (0, .4, 1.3)).visible_glossy = False
    K.light("AREA", (1.9, -1.2, 1.2), 22, (.4, 1, .65), 1.0, (0, .4, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .18, .52))
        p = Vector((.62, -.18, 1.05)).lerp(J + Vector((0, -.085, 0)), k)
        PL.location = p
        z.location.x = .95
        inv = z.matrix_world.inverted() @ (p + Vector((.03, -.10, -.05)))
        zi(T, t, z, None, (inv.x, inv.y, inv.z, -1.3, .3), 1., brows=.3, yaw=.2, blink=lt - 1.5)
        for i, bp in enumerate(cu.data.splines[0].bezier_points):
            a = i / 4
            bp.co = Vector((-.2, -.15, .45)).lerp(p + Vector((0, -.06, 0)), a) + Vector((0, -.05, -.22 * math.sin(PI * a)))
        for (i, j), e in LM.items():
            e.default_value = (5. * ease(seg(u, .55, .60)) if (i, j) == (5, 1) else 2.6 * ((i * 5 + j * 3) % 7 < 2) * (.5 + .5 * math.sin(t * 5 + i))) + .05
        GL.data.energy = 5 * ease(seg(u, .55, .60))
        cam((lerp(-.5, .12, ease(u)), lerp(-1.75, -1.15, ease(u)), lerp(1.55, 1.50, u)), (lerp(.1, .25, u), .4, lerp(1.35, 1.45, u)), 30, roll=lerp(-.06, .04, u))
        return {}
    return anim


def mat_g():
    return R.mat("r_gc", (.03, .22, .10), .4, coat=.5)


def s_speak(S, T):
    """We hear you, my friend; speak! Very near: the microphone's ring of springs in front, behind it Burghi's big eyes, his voice soft as velvet."""
    tk = D.studio(seed=2, sign=False)
    b = D.burghi()
    M = D.Mic((.10, -.18, .86), .40, 1.15)

    def anim(t, lt, u):
        tk(t, .15, .4)
        host(T, t, lt, b, -.12, .36, .10, look=(.25, -.1), wide=lerp(.1, .7, u), brow=.7, tilt=.10 * math.sin(lt * 1.6), nod=.06, arms=(1.1, 1.0), blink=lt - 1.0)
        M.P.rotation_euler = (.04 * math.sin(lt * 2), 0, .1)
        M.P.scale = (1 + .015 * T.amp(t, "B") * math.sin(t * 60),) * 3
        cam((lerp(.75, .20, ease(u)), lerp(-1.55, -1.25, u), lerp(1.32, 1.40, u)), (-.02, .2, 1.28), 31, roll=lerp(.07, -.02, u))
        return {}
    return anim


def s_tick(S, T):
    """Tick tick tick tick. The receiver lies on the desk; from it jump small amber sparks in one straight line, faster and faster, tap against the lamp, the tin, the glass; everything on the table trembles in time."""
    tk = D.studio(seed=2, sign=False)
    P = D.Phone((.42, .0, .83), 1.05, -.5)
    BN = D.beans((-.55, .02, .83), 1.25, None, .2)
    M = D.Mic((-.1, .22, .82), .36)
    n = 46
    SP = W.Dots(n, (1, .60, .12), 2.4, "spk")
    b = D.burghi()

    def anim(t, lt, u):
        r = 11.
        j = abs(math.sin(lt * PI * r)) ** 6
        tk(t, .15, .9)
        host(T, t, lt, b, .30, 1.10, -.15, look=(-.1, -.8), wide=1.2, brow=-1., nod=.25, arms=(1.8, 1.8), blink=9)
        P.lift((-.24, -.20, .048 + .006 * j), (0, 0, .3))
        BN.location.z, BN.rotation_euler.y = .83 + .010 * j, .03 * math.sin(lt * 33)
        a = P.E.matrix_world @ Vector((-.37, -.24, .06))
        ps, rs = [], []
        for i in range(n):
            q = lt * r - i
            f = q / 16
            on = 0 <= f <= 1
            h = abs(math.sin(q * PI * .5)) * .16 * (1 - f)
            ps.append((a.x - 1.35 * f, a.y - .02 + .05 * math.sin(i * 2.1) * f, .855 + h))
            rs.append((.013 if on else 0) * (1 - .6 * f))
        SP.set(ps, rs)
        cam((lerp(-.9, .1, ease(u)), lerp(-1.75, -1.35, u), lerp(1.35, 1.12, u)), (lerp(-.05, 0, u), 0, .95), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_bomb(S, T):
    """Is this... a bomb?! Nobody behind the desk any more. Slowly a cooking pot comes up over the edge, under it two eyes; a claw pushes the receiver away with a ruler."""
    tk = D.studio(seed=2, sign=True)
    b = D.burghi()
    P = D.Phone((.52, -.02, .83), 1.0, -.4)
    PT = K.empty("pot", (0, 0, .40), bpy.data.objects["b_head"])
    V.lathe("pt", [(.400, .0), (.405, .02), (.385, .24), (.33, .30), (0, .31), (0, .30), (.32, .29), (.375, .24), (.392, .02)], D.STEEL(), PT, n=70)
    for s in (-1, 1):
        K.tube("pt", [(s * .39, -.06, .13), (s * .47, -.04, .14), (s * .47, .04, .14), (s * .39, .06, .13)], .015, D.BLACK(), PT)
    for o in bpy.data.objects["rhp"].children_recursive:
        o.hide_render = o.name.startswith("hpb")

    def anim(t, lt, u):
        j = abs(math.sin(lt * PI * 11)) ** 6
        tk(t, .15, .7)
        k = ease(seg(u, .05, .4))
        bu(T, t, lt, b, -.10, .66, .12, z=lerp(-.95, -.30, k), look=(.8, -.5), wide=1.25, brow=-1., tilt=.05 * math.sin(lt * 30), arms=(.6, 1.9), blink=lt - 2.4)
        PT.rotation_euler = (-.10, .05, 0)
        P.lift((-.24 + .06 * seg(u, .6, .8), -.18, .048 + .006 * j), (0, 0, .3))
        cam((lerp(-.7, .5, ease(u)), lerp(-2.6, -2.1, u), lerp(1.15, 1.25, u)), (.08, .3, lerp(1.0, 1.08, u)), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim
