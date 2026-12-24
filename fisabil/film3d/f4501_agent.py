"""FILM 45, scene 1: the password.

Lines: 0 B shh! I am the secret agent number zero! | 1 Z Burghi?! and why do you wear a moustache?! | 2 B I am not Burghi! I'm an ordinary man... with one wheel! | 3 Z we are under the meat market in London... and behind this door is a great secret! | 4 B there is a man who guards the door! and he wants a secret word! | 5 Z say anything... and don't laugh! | 6 B hmm... hot kofta! | 7 Z it opened! I don't believe it! | 8 B oh my! hanging meat... and behind it scholars who shiver!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_zero)), dict(t0=w(1) - .3, f=live(s_tash)), dict(t0=w(2) - .3, f=live(s_wheel)), dict(t0=w(3) - .3, f=live(s_market)),
            dict(t0=w(4) - .3, f=live(s_guard)), dict(t0=w(5) - .3, f=live(s_advice)), dict(t0=w(6) - .3, f=live(s_kofta)), dict(t0=w(7) - .3, f=live(s_opens)),
            dict(t0=w(8) - .3, f=live(s_hams))]


def _lane(seed=2, lit=1.):
    """A narrow lane at night: brick fronts left and right, wet cobbles, one lamp."""
    hb(K.pbr("i_wet", (.050, .045, .034), .12, bump=1.6, bscale=8, coat=1., kind="voronoi"), None, (0, 6, -.05), (5, 9, .05), bevel=0)
    r = random.Random(seed)
    for q in (-1, 1):
        for i in range(5):
            y, h = 3.0 + 2.3 * i, r.uniform(2.6, 3.9)
            hb(BRICK(), None, (q * 2.75, y, h / 2), (.75, 1.13, h / 2), bevel=.02)
            hb(STONE(), None, (q * 2.72, y, h), (.82, 1.16, .07), bevel=.02)
            for z in (1.05, 2.15):
                hb(glow("i_wnd", (1, .60, .20), 1.1) if r.random() < .5 * lit else INK(), None, (q * 1.985, y - .3 + .2 * i % .5, z), (.02, .24, .30), bevel=0)
                hb(CREAM(), None, (q * 1.98, y - .3 + .2 * i % .5, z), (.022, .012, .30), bevel=0)


def _lamp(loc):
    x, y, z = loc
    cyl(INK(), None, (x, y, z + 1.1), .035, 2.2)
    V.lathe("slp", [(.10, 0), (.15, .05), (.17, .32), (.05, .42), (0, .46)], glow("i_slp", (1, .70, .30), 2.6), None, n=8).location = (x, y, z + 2.2)
    V.lathe("slp", [(.19, 0), (.08, .12), (0, .16)], INK(), None, n=8).location = (x, y, z + 2.60)
    l = K.light("POINT", (x, y - .25, z + 2.3), 70, (1, .72, .36), .12)
    l.visible_glossy = False


def s_zero(S, T):
    """Night, lane, wet stones; a hat and two eyes slide out from behind a lamp post far too thin for him; he puts a claw on his mouth; long shadow; he rolls on tiptoe... on his wheel, leaves a squeak at every turn."""
    P.air("noir45", 1.1)
    _lane()
    _lamp((.62, 3.1, 0))
    b, ts = agent()
    fg = K.pbr("i_fog", (.60, .50, .30), 1., alpha=.05)
    for i in range(6):
        ball(fg, None, (-2 + .8 * i, 6 + 1.1 * i, .5), (2.4, .6, .55)).visible_shadow = False
    keylight(.75, (0, 3, 1.5))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .34))
        g = ease(seg(u, .66, 1.))
        x = lerp(.78, .28, k) - .85 * g
        w = math.sin(12 * t) * (g > 0) * (g < 1)
        bu(T, t, lt, b, x, 3.42 - .7 * g, lerp(.35, -.2, k), z=.03 * abs(w), look=(.8 * math.sin(2.2 * t), .0), wide=.72, brow=-.5, tilt=lerp(.32, .0, k) + .05 * w, arms=(lerp(1.1, 2.15, seg(u, .30, .40)), 1.0), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.45, -.85, 1.05), (-.25, -.65, 1.35), (.15, 3.4, 1.12), (-.10, 3.3, 1.12), 27, (.08, -.06))
        return {}
    return anim


def s_tash(S, T):
    """Ziad steps out of a door with a lantern, sees at once who it is; bends down, looks at the moustache from close by and pulls it with two fingers: it is on a rubber band; snap."""
    P.air("noir45", 1.15)
    _lane(4)
    _lamp((-1.55, 4.4, 0))
    b, ts = agent()
    H_ = bpy.data.objects["b_head"]
    RB = [K.tube("rub", [(0, 0, 0)] * 6, .006, CREAM(), H_) for _ in range(2)]
    z = D0.ziad()
    pc = parcel(None, (0, 0, 0), .85)
    keylight(.95, (0, 2.8, 1.5))

    def anim(t, lt, u):
        p = ease(seg(u, .40, .60)) * (1 if u < .72 else max(0, 1 - 18 * (u - .72)))
        ho = .06 * math.exp(-9 * max(0, u - .77) * 3) * math.sin(50 * max(0, u - .77)) if u > .77 else 0
        bu(T, t, lt, b, -.42, 2.75, .30, look=(.75, .25), wide=lerp(.8, 1.15, p), brow=lerp(-.4, .8, p), tilt=.05 * math.sin(2 * t) + ho, arms=(1.0, 1.25), blink=lt - 1.3)
        ts.put(t, 0)
        ts.E.location = (.24 * p, -.318 - .20 * p, .105 + .02 * p)
        for q, o in zip((-1, 1), RB):
            A.pts(o, [Vector((q * .30, .02, .13)).lerp(Vector((.24 * p + q * .14, -.32 - .19 * p, .115)), f) + Vector((q * .06 * math.sin(PI * f) * (1 - p), -.10 * math.sin(PI * f) * (1 - p), 0)) for f in np.linspace(0, 1, 6)])
        z.location = (.72, 3.05, 0)
        hx = -.42 + .30 + .26 * p
        zi(T, t, z, (.30, -.18, .92, .1, .2), (lerp(-.22, hx - .72, ease(seg(u, .22, .40))), lerp(-.25, -.62, ease(seg(u, .22, .40))), lerp(1.0, 1.13, ease(seg(u, .22, .40))), -.2, .4), 1, yaw=-.55, pitch=.16, lean=.12 * seg(u, .15, .4), brows=.7, blink=lt - .8)
        pc.location, pc.rotation_euler = z.location + Vector((.30, -.24, .80)), (0, .1, .2)
        dolly(u, (.35, -.95, 1.45), (-.15, -.55, 1.45), (.05, 2.9, 1.18), (.05, 2.9, 1.22), 27, (.05, -.05))
        return {}
    return anim


def s_wheel(S, T):
    """Offended he straightens the collar and strides off like an ordinary man: a shoe on a stick is fixed to his wheel: slap, slap, slap; a hat stand walks into him; a cat on a dust bin follows him with its head."""
    P.air("noir45", 1.15)
    _lane(7)
    _lamp((1.55, 5.2, 0))
    b, ts = agent()
    SH = []
    for i in range(4):
        E = K.empty("sho", (0, 0, 0))
        ball(LEATHER(), E, (0, -.05, .03), (.055, .115, .045))
        ball(LEATHER(), E, (0, .03, .06), (.05, .05, .06))
        SH.append(E)
    cyl(K.pbr("i_bin", (.12, .13, .10), .5, metal=.6, bump=.5), None, (-1.45, 3.7, .32), .28, .64, n=40)
    cyl(K.pbr("i_bin", (.12, .13, .10), .5, metal=.6, bump=.5), None, (-1.45, 3.7, .66), .31, .05, n=40)
    CT = K.empty("cat", (-1.45, 3.7, .69))
    cm = K.pbr("i_cat", (.42, .20, .050), .9, bump=.8, bscale=40)
    ball(cm, CT, (0, .06, .17), (.13, .16, .18))
    CH = K.empty("cat", (0, -.06, .40), CT)
    ball(cm, CH, (0, 0, 0), (.13, .11, .11))
    for q in (-1, 1):
        K.prim("cone", "cat", cm, CH, loc=(q * .08, 0, .12), radius1=.045, radius2=.004, depth=.10, vertices=14)
    ey = Eyes(CH, (0, -.095, .02), .42)
    TL = K.tube("cat", [(0, 0, 0)] * 6, .025, cm, CT, [1, 1, 1, 1, .9, .7])
    keylight(.95, (0, 2.9, 1.4))

    def anim(t, lt, u):
        x = lerp(-.55, .95, u)
        w = 7.5 * t
        bu(T, t, lt, b, x, 2.9, .55, z=.05 + .03 * abs(math.sin(w)), look=(.2, .35), wide=.75, brow=-.2, tilt=.05 * math.sin(w), nod=-.12, arms=(1.1 + .35 * math.sin(w), 1.1 - .35 * math.sin(w)), blink=lt - 1.2)
        ts.put(t, .0)
        for i, E in enumerate(SH):
            a = w * .5 + i * PI / 2
            c, s = math.cos(a), math.sin(a)
            E.location = (x + .20 * s * math.sin(.55) * 1., 2.9 - .20 * s * math.cos(.55), .20 - .15 * c)
            E.rotation_euler = (a, 0, .55)
        CH.rotation_euler = (.0, 0, lerp(.35, 1.15, u))
        ey.put(look=(.4, 0), wide=.8, blink=lt - 1.6, brow=.1)
        A.pts(TL, [(.10, .16, .08), (.24, .18, .05), (.34, .12, .10 + .03 * math.sin(3 * t)), (.38, .06, .22), (.34, .02, .32 + .03 * math.sin(3 * t)), (.26, .0, .36)])
        dolly(u, (-.35, -1.05, 1.15), (.50, -.95, 1.15), (-.10, 3.0, 1.0), (.45, 3.0, 1.0), 26, (-.05, .05))
        return {}
    return anim


def s_market(S, T):
    """The market above, open like a doll's house: stalls, sausages, scales; the camera sinks down through the floor, along a stair, past pipes and rats with scarves, to a steel door in the deep; Ziad's lantern moves down the stair."""
    P.air("warm45", 1.05)
    hb(STONE(), None, (0, 4.2, .0), (3.6, 1.2, .10), bevel=.02)                           # the street floor
    hb(BRICK(), None, (0, 5.35, 1.35), (3.6, .06, 1.35), bevel=0)
    r = random.Random(4)
    for i in range(4):
        x = -2.4 + 1.6 * i
        hb(O.WOOD(1), None, (x, 4.4, .42), (.58, .35, .32), bevel=.03)
        n, k = 40, 8
        a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
        o = K.mesh("awn", np.stack([x + .72 * a, 3.75 + .9 * c, 1.42 + .40 * c + .03 * np.abs(np.sin(PI * 4 * a)) * (1 - c)], -1).reshape(-1, 3), OK.grid(n, k), CREAM(), None)
        o.data.materials.append((S0.TOM(), MUST(), PETR(), S0.TOM())[i])
        for j, p in enumerate(o.data.polygons):
            p.material_index = ((j % (n - 1)) // 5) % 2
        for j in range(3):
            h = ham((x - .36 + .36 * j, 4.6, 1.42), .55, 7 * i + j)
            h(0, .02, .3 * j)
    FK = [Z.folk(k, (-1.6 + 1.6 * i, 3.75, .10), .5 - .5 * i, .62) for i, k in enumerate(("mason", "lady", "clerk1"))]
    hb(BRICK(), None, (0, 5.6, -1.7), (3.6, .06, 1.7), bevel=0)
    hb(STONE(), None, (0, 4.3, -3.45), (3.6, 1.4, .10), bevel=0)
    for i in range(17):                                                                   # the stair
        hb(STONE(), None, (-2.6 + .22 * i, 4.35, -.30 - .185 * i), (.13, .42, .06), bevel=.01)
    for z, y in ((-.6, 5.4), (-.85, 5.42), (-1.1, 5.4)):
        K.tube("pip", [(-3.5, y, z), (.5, y, z), (.7, y, z - .3), (.7, y, -2.0), (.95, y, -2.2), (3.5, y, -2.2)], .06, O.BRASS(), None)
    put, D = door((2.05, 5.0, -3.35), .95)
    put(0, 0)
    z = D0.ziad()
    z.scale = tuple(.62 * q for q in z.scale)
    LL = K.light("POINT", (0, 0, 0), 30, (1, .72, .36), .06)
    LL.visible_glossy = False
    LB = ball(glow("i_blb", (1, .72, .34), 3.), None, (0, 0, 0), .05)
    l = K.light("POINT", (2.0, 4.2, -1.6), 40, (1, .74, .40), .1)
    l.visible_glossy = False
    keylight(.9, (0, 4, 1.2))

    def anim(t, lt, u):
        for i, f in enumerate(FK):
            f.pose(t + i, look=(.3 * math.sin(t + i), 0), wide=1., brow=.4, yaw=.3 * math.sin(.8 * t + i), nod=.05, tilt=0, lean=0, talk=.5 * abs(math.sin(6 * t + i)), blink=(t + i) % 3 - 1, a=(.34, -.30, 1.0 + .06 * math.sin(4 * t + i)), b=(-.30, -.28, .9), bob=.01)
        k = seg(u, .22, .95)
        s_ = k * 16
        x, zz = -2.6 + .22 * s_, -.24 - .185 * s_
        z.location = (x, 4.30, zz + .03 * abs(math.sin(PI * s_)))
        zi(T, t, z, (.40, -.30, 1.12, .2, .4), (-.24, -.24, .95, -.1, .1), 1, yaw=.7, lean=.05, brows=.6, blink=lt - .8)
        LB.location = (x + .28, 4.05, zz + .62)
        LL.location = (x + .28, 3.9, zz + .66)
        q = ease(seg(u, .10, .92))
        cz = lerp(1.15, -2.45, q)
        cx = lerp(-.4, 1.1, q)
        cam((cx * .8, -2.0 + 1.0 * q, cz + .25), (cx, 4.3, cz), 27 + 2 * q, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_guard(S, T):
    """The hatch slides: two eyes under a huge fur cap, breath like smoke; the eyes look left, right, down; an arm comes out with an empty speech plate and waits; Burghi whispers to us behind his claw."""
    P.air("noir45", 1.0)
    cellar(6., 5.2, 3.2, lamps=((-1.3, 3.0),), power=70)
    put, D = door((.55, 4.95, 0), 1.08)
    hb(INK(), None, (.55, 5.12, 1.4), (.45, .02, .45), bevel=0)
    f = sci("captain", .92)
    ST = Puffs(12, (.72, .74, .58), .22)
    b, ts = agent()
    keylight(.95, (0, 2.8, 1.5))

    def anim(t, lt, u):
        h = ease(seg(u, .10, .22))
        put(0, h)
        f.R.location = (.55, 5.42, .28)
        e = math.sin(2.1 * t)
        f.pose(t, look=(.8 * e, -.35), wide=lerp(.3, .95, seg(u, .22, .30)), brow=-.9, yaw=.25 * e, nod=.10, tilt=0, lean=.02, talk=.3 * abs(math.sin(6 * t)) * (u > .5), blink=lt - 2., a=(.3, -.2, .8), b=(-.3, -.2, .8), bob=0)
        ST.put(t, (.55, 4.80, 1.36) if h > .5 else (0, 0, -9), (.0, -.5, .1), .10)
        w = math.sin(9 * t)
        bu(T, t, lt, b, -.62, 2.75, lerp(.6, -.05, ease(seg(u, .36, .46))), look=(lerp(.7, 0., seg(u, .36, .46)), 0), wide=1., brow=.6, tilt=-.12 + .03 * w, arms=(1.0, lerp(1.1, 2.3, ease(seg(u, .40, .52)))), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.25, -.85, 1.35), (-.25, -.65, 1.45), (.02, 3.6, 1.22), (.02, 3.6, 1.22), 27, (.05, -.05))
        return {}
    return anim


def s_advice(S, T):
    """Two shadows on the brick wall, sharp like cut paper: Ziad's shadow bends to the hat's shadow and whispers; in front only the backs; the hat shadow nods, and giggles till its brim shakes."""
    P.air("noir45", .55)
    hb(BRICK(), None, (0, 5.3, 1.8), (5, .06, 2.2), bevel=0)
    hb(STONE(), None, (0, 3., -.05), (5, 4., .05), bevel=0)
    b, ts = agent()
    z = D0.ziad()
    SP = K.light("SPOT", (.0, -1.3, .55), 950, (1, .74, .38), .03)
    SP.data.spot_size, SP.data.spot_blend = 1.05, .25
    SP.visible_glossy = False
    SP.rotation_euler = (Vector((0, 5.3, 1.75)) - Vector((0, -1.3, .55))).to_track_quat("-Z", "Y").to_euler()

    def anim(t, lt, u):
        g = seg(u, .55, .62)
        w = math.sin(19 * t) * g
        bu(T, t, lt, b, -.50, 3.05, PI - .45, z=.02 * abs(w), look=(0, 0), wide=1., brow=.2, tilt=-.06 + .07 * w, arms=(1.1, 1.2 + .1 * w), blink=9)
        ts.put(t, 0)
        z.location, z.rotation_euler = (.48, 3.10, 0), (0, 0, PI - .15)
        n = ease(seg(u, .05, .25))
        zi(T, t, z, (.05, -.28, 1.40 * n + 1.0 * (1 - n), .1, .7), (.24, -.12, .92, -.1, .1), 1, yaw=.75 * n, pitch=.10 * n, lean=.20 * n, brows=.6, blink=9)
        z.rotation_euler = (0, 0, PI - .15)
        dolly(u, (.55, .15, 1.75), (-.45, .35, 1.85), (.0, 5.2, 1.65), (.0, 5.2, 1.70), 28, (.07, -.07))
        return {}
    return anim


def s_kofta(S, T):
    """Burghi's thinking: his eyes go up, out of the hat brim a thought cloud with a grill plate, skewers that sizzle and turn; he says it: and his moustache slips to one side; behind the hatch the eyes grow big and hungry."""
    P.air("warm45", 1.0)
    cellar(6., 5.2, 3.2, lamps=((1.5, 3.2),), power=50)
    b, ts = agent()
    cl = K.pbr("i_tht", (.78, .68, .46), 1., sss=.5)
    TC = K.empty("tht", (.72, 3.6, 1.62))
    r = random.Random(5)
    for i in range(16):
        a = i * PI / 8
        ball(cl, TC, (.62 * math.cos(a), .18, .40 * math.sin(a)), (r.uniform(.17, .25), .12, r.uniform(.15, .22)))
    ball(cl, TC, (0, .22, 0), (.60, .10, .40))
    DT = [ball(cl, None, (0, 0, -9), s) for s in (.05, .075, .11)]
    hb(INK(), TC, (0, .02, -.16), (.42, .13, .02), bevel=.01)
    for i in range(9):
        cyl(O.BRASS(), TC, (-.36 + .09 * i, .0, -.13), .006, .26, (PI / 2, 0, 0))
    fm = glow("i_ember", (1, .30, .05), 1.6)
    EM = [ball(fm, TC, (r.uniform(-.36, .36), r.uniform(-.06, .08), -.20), r.uniform(.02, .035)) for _ in range(18)]
    SK = []
    km = K.pbr("i_kft", (.17, .070, .024), .6, coat=.5, bump=1.5, bscale=26, col2=(.27, .12, .04), cscale=8)
    for i in range(3):
        E = K.empty("skw", (0, -.04 - .06 * i, -.06 + .115 * i), TC)
        cyl(O.BRASS(), E, (0, 0, 0), .007, .96, (0, PI / 2, 0))
        for j in range(4):
            ball(km, E, (-.27 + .18 * j, 0, 0), (.080, .045, .045))
        SK.append(E)
    SM = Puffs(14, (.80, .72, .52), .22)
    keylight(1.1, (0, 2.8, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .28))
        sy = seg(u, .52, .58)
        TC.scale = (max(.001, .98 * k),) * 3
        TC.location = (.76, 3.6, 1.66 + .02 * math.sin(2 * t))
        for i, o in enumerate(DT):
            o.location = (-.05 + .13 * i, 3.1 + .1 * i, 1.52 + .02 * i + .03 * math.sin(3 * t + i)) if k > .1 * i else (0, 0, -9)
        for i, E in enumerate(SK):
            E.rotation_euler = (2.2 * t + i, 0, 0)
        for i, o in enumerate(EM):
            o.scale = (.026 + .010 * math.sin(7 * t + 2 * i),) * 3
        SM.put(t, (.76, 3.5, 1.80) if k > .9 else (0, 0, -9), (.05, 0, .45), .10)
        bu(T, t, lt, b, -.55, 2.75, .15, z=.05 * abs(math.sin(6 * t)) * sy, look=(lerp(.5, .0, sy), lerp(.7, .0, sy)), wide=lerp(.9, 1.25, sy), brow=.7, tilt=.06 * math.sin(2 * t), nod=-.10 * (1 - sy), arms=(1.1, lerp(1.9, 2.2, sy)), blink=lt - 1.)
        ts.put(t, sy)
        dolly(u, (-.35, -.85, 1.45), (.20, -.65, 1.45), (.08, 3.1, 1.30), (.10, 3.1, 1.32), 27, (-.05, .05))
        return {}
    return anim


def s_opens(S, T):
    """The door swings with a groan, cold rolls out over the floor like milk, celadon light; both stand black against it, long shadows towards us; Ziad's mouth open, the hat blows off and hangs on a hook."""
    P.air("noir45", .7)
    cellar(6., 5.2, 3.2, lamps=(), power=0)
    put, D = door((0, 4.95, 0), 1.10)
    hb(glow("i_cld", (.62, .84, .58), 1.5), None, (0, 5.13, 1.15), (.66, .02, 1.12), bevel=0)
    CL = K.light("AREA", (0, 4.6, 1.3), 0, (.74, .98, .70), 1.2)
    CL.rotation_euler = (-PI / 2, 0, PI)
    CL.visible_glossy = False
    r = random.Random(3)
    fg = K.pbr("i_mlk", (.66, .76, .56), 1., alpha=.10, sss=.3)
    FG = [(ball(fg, None, (0, 0, -9), 1), r.uniform(-1, 1), r.random(), r.uniform(.25, .6)) for _ in range(30)]
    for o, *_ in FG:
        o.visible_shadow = False
    b, ts = agent(hat_=False)
    z = D0.ziad()
    h = hat(None, (0, 0, 0))
    hb(O.WOOD(1), None, (-1.72, 4.9, 1.9), (.12, .05, .08), bevel=.01)
    cyl(O.BRASS(), None, (-1.72, 4.78, 1.90), .02, .20, (PI / 2 - .3, 0, 0))
    keylight(.5, (0, 2.8, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .50))
        put(k, 1)
        CL.data.energy = 130 * k
        for o, x, p, s in FG:
            f = (.35 * t + p) % 1
            o.location = (x * (.5 + 2.0 * f), 4.9 - 3.6 * f, .10 + .12 * f) if k > .1 else (0, 0, -9)
            q = s * (.4 + f) * min(1, 6 * (1 - f)) * k
            o.scale = (1.4 * q + .001, q + .001, .30 * q + .001)
        bu(T, t, lt, b, -.48, 3.0, PI - .35 - .9 * seg(u, .62, .74), look=(.4, .1), wide=1.35, brow=1., tilt=.05 * math.sin(2 * t), arms=(1.3 + .5 * k, 1.3 + .5 * k), blink=lt - 1.)
        ts.put(t, 0)
        g = seg(u, .22, .52)
        h.location = Vector((-.48, 3.0, 1.52)).lerp(Vector((-1.72, 4.66, 1.98)), ease(g)) + Vector((0, 0, .75 * math.sin(PI * g)))
        h.rotation_euler = (-.16 + 6.28 * g, .6 * math.sin(PI * g), 0)
        z.location, z.rotation_euler = (.55, 3.1, 0), (0, 0, 0)
        zi(T, t, z, (.34, -.26, 1.16, .2, .6), (-.30, -.30, 1.10, -.2, .6), 1, yaw=.55 - 1.0 * seg(u, .6, .75), brows=1., blink=lt - 1.2)
        dolly(u, (.15, -1.25, 1.55), (-.10, -.55, 1.35), (.0, 4.0, 1.12), (.0, 4.0, 1.15), 27, (.06, -.05))
        return {}
    return anim


def s_hams(S, T):
    """In the cold store: rows of hams on hooks; they swing aside like curtains, and behind them three scholars in fur caps, blue... pale noses, tea cups that rattle, chalk and a block of ice under a cloth; all look at us, caught; one hides behind a ham."""
    P.air("cold45", .95)
    cellar(6.4, 6.4, 3.3, lamps=((-1.2, 4.4), (1.2, 4.4)), power=70)
    HM = [(ham((-2.1 + .60 * i, 3.0 + .25 * (i % 2), 2.45), .95, i), -2.1 + .60 * i, 3.0 + .25 * (i % 2)) for i in range(8)]
    BK = [(ham((-2.4 + .9 * i, 5.8, 2.7), 1.05, 20 + i), i) for i in range(6)]
    K.tube("ral", [(-3.2, 3.12, 3.0), (3.2, 3.12, 3.0)], .035, O.BRASS(), None)
    FK = [sci(k, .86) for k in ("expert1", "curator", "clerk1")]
    hb(O.WOOD(1), None, (0, 4.25, .62), (1.25, .40, .04), bevel=.02)
    for x in (-1.1, 1.1):
        hb(O.WOOD(1), None, (x, 4.25, .30), (.05, .32, .30), bevel=.01)
    block(None, (.0, 4.2, .90), (.30, .22, .22), False)
    CP = [V.lathe("cup", [(.045, 0), (.07, .05), (.075, .11), (.068, .11), (.06, .04), (0, .02)], (CREAM(), MUST(), CREAM())[i], None, n=30) for i in range(3)]
    b, ts = agent()
    ST = [Puffs(8, (.74, .78, .60), .2) for _ in range(3)]
    keylight(1.05, (0, 3.0, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .46))
        for (h, x, y) in HM:
            q = 1 if x > 0 else -1
            h.E.location = (x + q * k * (1.05 - .28 * abs(x)), y, 2.45)
            h(t, .05 + .20 * k * (1 - seg(u, .5, .9)), .3 * q)
        for h, i in BK:
            h(t + i, .02)
        for i, f in enumerate(FK):
            x = (-1.0, .05, 1.05)[i]
            c = ease(seg(u, .74, .84)) if i == 2 else 0
            f.R.location = (x + .55 * c + D0.shiver(t + i, 1.3), 4.95 - .3 * (i == 1), .02)
            f.pose(t + i, look=(-.1, .0), wide=1.25, brow=1., yaw=-.1 * (i - 1), nod=0, tilt=D0.shiver(t + 2 * i, 3), lean=0, talk=.35 * (u > .5), blink=(t + .6 * i) % 3 - 1, a=(.26, -.32, 1.02), b=(-.24, -.32, 1.02), bob=0)
            CP[i].location = (x + .02 + D0.shiver(t * 1.1 + i, 1.6), 4.62 - .3 * (i == 1), .84 + abs(D0.shiver(t + i, 2))) if i != 1 else (-.55, 4.2, .665)
            ST[i].put(t + .4 * i, (x, 4.5, 1.12), (0, -.3, .15), .07)
        bu(T, t, lt, b, -1.52, 2.45, .65, look=(.7, .1), wide=1.3, brow=1.1, tilt=.05 * math.sin(3 * t), arms=(lerp(1.2, 2.2, k), 1.6), blink=lt - 1.)
        ts.put(t, 0)
        dolly(u, (.35, -1.45, 1.45), (-.15, -.65, 1.45), (-.05, 4.0, 1.22), (-.10, 4.0, 1.15), 27, (.05, -.04))
        return {}
    return anim
