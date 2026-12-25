"""FILM 45, scene 6: the secret recipe, a cooking show.

Lines: 0 B welcome to the kitchen of agent zero! | 1 Z today we cook a ship! first... the water! | 2 B water! and what next? an onion? | 3 Z no, crumbs of wood! fourteen out of a hundred! | 4 B wood?! in a sweet?! | 5 Z we mix it well... then into the fridge! | 6 B done! and now the hammer! | 7 Z everybody stand back! | 8 B ouch! it is the hammer that broke!"""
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
    return [dict(t0=0, f=live(s_show)), dict(t0=w(1) - .3, f=live(s_water)), dict(t0=w(2) - .3, f=live(s_onion)), dict(t0=w(3) - .3, f=live(s_crumbs)),
            dict(t0=w(4) - .3, f=live(s_sweet)), dict(t0=w(5) - .3, f=live(s_mix)), dict(t0=w(6) - .3, f=live(s_ding)), dict(t0=w(7) - .3, f=live(s_away)),
            dict(t0=w(8) - .3, f=live(s_broken))]


def _toque(par, loc=(0, .05, .30), s=1.):
    """A cook's hat."""
    E = K.empty("toq", loc, par)
    E.scale = (s,) * 3
    cyl(CREAM(), E, (0, 0, .08), .27, .18, n=60)
    r = random.Random(2)
    for i in range(9):
        a = i * 2 * PI / 9
        ball(CREAM(), E, (.20 * math.cos(a), .20 * math.sin(a), .25), (.14, .14, .13))
    ball(CREAM(), E, (0, 0, .31), (.23, .23, .14))
    return E


def _kitchen(cur=True):
    """The studio: checkered floor, tiles, shelves with pots, a long counter with a coral front, two studio lamps."""
    for i in range(9):
        for j in range(6):
            hb(CREAM() if (i + j) % 2 else PETR(), None, (-3.2 + .8 * i, 2.6 + .8 * j, -.04), (.40, .40, .04), bevel=0)
    hb(MUST(), None, (0, 6.2, 1.6), (4.5, .05, 2.2), bevel=0)
    for i in range(16):
        hb(CREAM(), None, (-3. + .4 * i, 6.13, 1.02), (.185, .02, .185), bevel=.01)
    hb(O.WOOD(1), None, (0, 6.0, 1.95), (2.6, .16, .03), bevel=.01)
    r = random.Random(4)
    for i in range(9):
        x = -2.3 + .56 * i
        V.lathe("pot", [(0, 0), (.13, 0), (.16, .06), (.15, .22), (.17, .23)], (S0.TOM(), O.BRASS(), PETR())[i % 3], None, n=40).location = (x, 5.98, 1.98)
    hb(S0.TOM(), None, (0, 3.55, .42), (2.1, .36, .42), bevel=.03)
    hb(O.WOOD(2), None, (0, 3.50, .87), (2.2, .44, .035), bevel=.015)
    if cur:
        for q in (-1, 1):
            n, k = 40, 8
            x = np.linspace(0, 1.1, n)
            K.mesh("cur", np.concatenate([np.stack([q * (3.05 - x), 5.2 + .09 * np.sin(22 * x), 0 * x + z_], -1) for z_ in np.linspace(0, 3.6, k)]), OK.grid(n, k), S0.TOM(), None)


def _mould(par, s=1., m=None):
    """A copper baking tin in the shape of a ship. Rim at z .26."""
    E = K.empty("mld", (0, 0, 0), par)
    E.scale = (s,) * 3
    n = 40
    a = np.linspace(0, 2 * PI, n)
    ox, oy = np.cos(a) * np.where(np.cos(a) > 0, .52, .42), np.sin(a) * .20
    k = [(.80, 0), (1., .24), (1.07, .26)]
    K.mesh("mld", np.concatenate([np.stack([ox * q, oy * q, 0 * ox + z_], -1) for q, z_ in k]), OK.grid(n, 3), m or K.pbr("i_cop", (.62, .24, .085), .25, metal=.85, coat=.3), E).modifiers.new("s", "SOLIDIFY").thickness = .014
    K.mesh("mld", np.concatenate([np.stack([ox * .8, oy * .8, 0 * ox + .01], -1), [[0, 0, .01]]]), [(i, i + 1, n) for i in range(n - 1)], m or K.pbr("i_cop", (.62, .24, .085), .25, metal=.85, coat=.3), E)
    W_ = K.mesh("mlw", np.concatenate([np.stack([ox * .93, oy * .93, 0 * ox], -1), [[0, 0, 0]]]), [(i, i + 1, n) for i in range(n - 1)], K.pbr("i_wcb2", (.02, .22, .18), .03, coat=1.), E)
    return E, W_


def s_show(S, T):
    """The show opens: lamps swing on, the curtain runs apart; Burghi with a cook's hat, moustache and apron slides behind the counter, juggles three spoons, stops, bows; steam from two pots in time."""
    P.air("warm45", 1.1)
    _kitchen(False)
    CU = []
    n, k = 60, 6
    for q in (-1, 1):
        o = K.mesh("cur", np.zeros((n * k, 3)), OK.grid(n, k), S0.TOM(), None)
        CU.append((q, o))
    b, ts = agent(hat_=False, coat=False)
    H_ = bpy.data.objects["b_head"]
    _toque(H_, (0, .05, .28), 1.05)
    SP = []
    for i in range(3):
        E = K.empty("spn", (0, 0, 0))
        cyl(O.WOOD(2), E, (0, 0, 0), .014, .36)
        ball(O.WOOD(2), E, (0, 0, .22), (.05, .025, .07))
        SP.append(E)
    for x in (-1.35, 1.35):
        V.lathe("pot", [(0, 0), (.20, 0), (.23, .06), (.22, .26), (.24, .27)], O.BRASS(), None, n=50).location = (x, 3.5, .905)
    PF = [Puffs(12, (.80, .84, .66), .2) for _ in range(2)]
    L_ = []
    for x in (-1.7, 1.7):
        l = K.light("SPOT", (x, 1.6, 3.2), 420, (1, .86, .60), .3)
        l.data.spot_size = .55
        L_.append((l, x))
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        o_ = ease(seg(u, .04, .38))
        for q, o in CU:
            w = lerp(2.3, .55, o_)
            x = np.linspace(0, 1, n)
            P_ = [np.stack([q * (2.35 - w * x), 2.75 + lerp(.05, .12, o_) * np.sin(38 * x), 0 * x + z_], -1) for z_ in np.linspace(0, 3.4, k)]
            A.put(o, np.concatenate(P_))
        for l, x in L_:
            a = .35 * math.sin(3 * t + x) * (1 - .8 * u)
            v = Vector((a * 1.5, 3.4, 1.1)) - Vector((x, 1.6, 3.2))
            l.rotation_euler = v.to_track_quat("-Z", "Y").to_euler()
        bw = math.sin(PI * seg(u, .78, .98))
        x = lerp(-1.3, 0, ease(seg(u, .10, .36)))
        bu(T, t, lt, b, x, 4.15, 0, z=.12, look=(0, .3 * (1 - bw) * (u < .75)), wide=1.15, brow=.9, tilt=.08 * math.sin(4 * t) * (1 - bw), nod=.28 * bw, arms=(1.5 + .3 * math.sin(8 * t), 1.5 - .3 * math.sin(8 * t)), blink=lt - 1.4)
        ts.put(t, 0)
        for i, o in enumerate(SP):
            f = (1.15 * t + i / 3) % 1
            s = -1 if int(1.15 * t + i / 3) % 2 else 1
            if u < .76:
                o.location = (x + s * lerp(-.55, .55, f), 3.80, 1.15 + 3.2 * f * (1 - f))
                o.rotation_euler = (0, 9 * t + i, 0)
            else:
                o.location, o.rotation_euler = (x + (-.6, .55, .72)[i], 3.62, 1.02), (.1, .3 * (i - 1), 0)
        for i, p in enumerate(PF):
            p.put(t + i, ((-1.35, 1.35)[i], 3.5, 1.2), (0, 0, .5), .13)
        dolly(u, (.05, -1.45, 1.35), (0, -.85, 1.40), (0, 3.8, 1.25), (0, 3.8, 1.28), 26, (0, 0))
        return {}
    return anim


def s_water(S, T):
    """Ziad pours water in a high thin arc from a tin jug into a copper mould in the shape of a ship; the level climbs, a paper flag stands ready beside it."""
    P.air("warm45", 1.15)
    _kitchen()
    E, W_ = _mould(None, 1.25)
    E.location = (-.35, 3.32, .905)
    JG = K.empty("jug", (0, 0, 0))
    V.lathe("jug", [(0, 0), (.13, 0), (.15, .04), (.12, .30), (.13, .36)], K.pbr("i_tin", (.40, .44, .34), .3, metal=.8), JG, n=50)
    K.tube("jug", [(.12, 0, .30), (.24, 0, .26), (.22, 0, .10), (.14, 0, .06)], .016, K.pbr("i_tin", (.40, .44, .34), .3, metal=.8), JG)
    wm = K.pbr("i_wcb2", (.02, .22, .18), .03, coat=1.)
    SR = K.tube("str", [(0, 0, 0)] * 10, .026, wm, None, [1] * 5 + [.8, .7, .7, .8, 1.])
    DR = [(ball(wm, None, (0, 0, -9), .014), random.Random(i).uniform(-1, 1), random.Random(i + 40).random()) for i in range(18)]
    FG = K.empty("flg", (.62, 3.35, .905))
    cyl(O.WOOD(1), FG, (0, 0, .22), .008, .44)
    hb(S0.TOM(), FG, (.10, 0, .37), (.10, .003, .06), bevel=0)
    cyl(O.WOOD(1), FG, (0, 0, .02), .06, .04)
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        p = ease(seg(u, .26, .40)) * (1 - ease(seg(u, .93, 1)))
        z.location = (.42, 4.18, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.34, -.42, 1.56 + .10 * p, -.1, .6), 1, yaw=-.10 - .15 * p, pitch=.05, brows=.8, blink=lt - .8)
        JG.location, JG.rotation_euler = (.16, 3.66, 1.42 + .10 * p), (0, -1.25 * p, 0)
        a = Vector((.16 - .34 * p, 3.66, 1.52 + .10 * p))
        lv = .03 + .20 * ease(seg(u, .36, .95))
        W_.location = (0, 0, lv)
        c = Vector((-.55, 3.32, .905 + 1.25 * lv))
        q = seg(u, .36, .44)
        pts = []
        for i in range(10):
            f = q * i / 9
            pts.append(a.lerp(c, f) + Vector((-.10 * math.sin(PI * f), 0, .10 * math.sin(PI * f))) if p > .3 else Vector((0, 0, -9 - .01 * i)))
        A.pts(SR, pts)
        for o, x, s in DR:
            f = (3 * t + s) % 1
            o.location = (c.x + .22 * x * f, c.y - .1 * f, c.z + 1.1 * f * (1 - f)) if q >= 1 and p > .5 else (0, 0, -9)
        FG.rotation_euler = (0, 0, .2 * math.sin(3 * t))
        dolly(u, (-.75, -.55, 1.55), (.15, -.35, 1.75), (.0, 3.6, 1.22), (-.05, 3.5, 1.16), 27, (-.05, .04))
        return {}
    return anim


def s_onion(S, T):
    """Burghi holds an onion with hopeful eyes over the tin like a treasure; from the side comes a slow no no no with a wooden spoon; the onion's leaves sink; it jumps out of the frame by itself."""
    P.air("warm45", 1.15)
    _kitchen()
    E, W_ = _mould(None, 1.15)
    E.location, W_.location = (.15, 3.30, .905), (0, 0, .22)
    ON = K.empty("oni", (0, 0, 0))
    om = K.pbr("i_oni", (.52, .27, .065), .3, coat=.6, bump=.4, bscale=7)
    V.lathe("oni", [(0, 0), (.05, .01), (.17, .10), (.17, .20), (.07, .30), (.03, .36)], om, ON, n=50)
    for i in range(7):
        a = i * 2 * PI / 7
        K.tube("oni", [(.171 * math.cos(a), .171 * math.sin(a), .10), (.178 * math.cos(a), .178 * math.sin(a), .19), (.07 * math.cos(a), .07 * math.sin(a), .305)], .004, LEATHER(), ON)
    ey = Eyes(ON, (0, -.165, .17), .62)
    LV = [K.tube("onl", [(0, 0, 0)] * 6, .022, K.pbr("i_onl", (.09, .28, .035), .5), ON, [1, 1, .9, .7, .4, .1]) for _ in range(4)]
    b, ts = agent(hat_=False, coat=False)
    _toque(bpy.data.objects["b_head"], (0, .05, .28), 1.05)
    SP = K.empty("spn", (0, 0, 0))
    cyl(O.WOOD(1), SP, (0, 0, -.35), .022, .9)
    ball(O.WOOD(1), SP, (0, 0, .20), (.10, .035, .15))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        no = ease(seg(u, .48, .56))
        j = seg(u, .80, .98)
        w = math.sin(7 * t) * no * (u < .82)
        hp = .03 * abs(math.sin(6 * t)) * (1 - no)
        bu(T, t, lt, b, -.50, 4.08, .20, z=.12, look=(lerp(.35, .8, no), -.1), wide=lerp(1.2, .9, no), brow=lerp(.9, -.2, no), tilt=lerp(.06, -.12, no), arms=(1.95 - .25 * j, 1.1), blink=lt - 1.)
        ts.put(t, 0)
        ON.location = (-.02 + 1.7 * j, 3.42, 1.22 + hp + 2.4 * j * (1 - j))
        ON.rotation_euler = (0, -7 * j, 0)
        ey.put(look=(0, .1 + .5 * no), wide=1.2 - .2 * no, blink=lt - .7, brow=lerp(.9, -.8, no))
        for i, o in enumerate(LV):
            a = 1.57 * i + .5
            up = lerp(1., -.35, no)
            A.pts(o, [(.02 * math.cos(a) + .035 * math.cos(a) * f * f * (1 + 1.4 * (1 - up)), .02 * math.sin(a) + .035 * math.sin(a) * f * f, .34 + .055 * f * (1 if up > 0 else 1) - (1 - up) * .006 * f * f) for f in range(6)])
        SP.location, SP.rotation_euler = (lerp(1.9, .92, no), 3.25, 1.25), (0, -.35 + .35 * w, 0)
        dolly(u, (.45, -.45, 1.40), (.05, -.45, 1.45), (-.05, 3.6, 1.22), (.10, 3.6, 1.24), 28, (.04, -.03))
        return {}
    return anim


def s_crumbs(S, T):
    """A log in a pepper mill as tall as Ziad; he turns the crank, golden crumbs rain on a tray; beside it a hundred little cubes in a square: fourteen turn from ice into wood, one after the other."""
    P.air("warm45", 1.15)
    _kitchen()
    ML = K.empty("mil", (.62, 3.45, .905))
    V.lathe("mil", [(.16, .22), (.19, .25), (.17, .34), (.13, .46), (.16, .60), (.20, .74), (.21, .76)], O.WOOD(0), ML, n=60)
    for a in range(3):
        K.tube("mil", [(.16 * math.cos(2.1 * a + .5), .16 * math.sin(2.1 * a + .5), .26), (.24 * math.cos(2.1 * a + .5), .24 * math.sin(2.1 * a + .5), 0)], .018, O.BRASS(), ML)
    LG = cyl(O.WOOD(2), ML, (0, 0, .95), .13, .55, n=40)
    cyl(CREAM(), LG, (0, 0, .277), .11, .006, n=40)
    CR = K.empty("crk", (-.20, 0, .52), ML)
    cyl(O.BRASS(), CR, (-.07, 0, 0), .016, .16, (0, PI / 2, 0))
    hb(O.BRASS(), CR, (-.15, 0, .08), (.012, .016, .10), bevel=.005)
    ball(O.WOOD(1), CR, (-.20, 0, .17), .04)
    gm = K.pbr("i_crb", (.52, .30, .095), .8)
    r = random.Random(5)
    FC = [(hb(gm, None, (0, 0, -9), [r.uniform(.006, .018) for _ in range(3)], (r.random() * 3, r.random() * 3, 0), 0), r.uniform(-.13, .13), r.uniform(-.13, .13), r.random()) for _ in range(90)]
    HP = [(hb(gm, None, (0, 0, -9), [r.uniform(.010, .024) for _ in range(3)], (r.random() * 3, r.random() * 3, 0), 0), abs(r.gauss(0, .09)), r.uniform(0, 2 * PI), i / 130) for i in range(130)]
    im = ICE(.85)
    CB = []
    ids = [i for i in range(100)]
    r.shuffle(ids)
    wd = set(ids[:14])
    od = {v: i for i, v in enumerate(ids[:14])}
    BD = K.empty("brd", (-.78, 3.55, .95))
    BD.rotation_euler = (-.50, 0, .12)
    hb(INK(), BD, (0, .045, .42), (.50, .02, .50), bevel=.02)
    for i in range(100):
        x, y = -.405 + .09 * (i % 10), .015 + .09 * (i // 10)
        c = hb(im, BD, (x, 0, y), (.036, .030, .036), bevel=.006)
        w_ = None
        if i in wd:
            w_ = hb(O.WOOD(2), BD, (x, -.012, y), (.039, .034, .039), bevel=.006)
        CB.append((c, w_, od.get(i, 0)))
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        a = 5.2 * lt
        CR.rotation_euler = (a, 0, 0)
        LG.location.z = .98 - .20 * u
        LG.rotation_euler = (0, 0, .5 * a)
        bpy.context.view_layer.update()
        h = CR.matrix_world @ Vector((-.20, 0, .17))
        z.location = (.02, 4.18, 0)
        hh = h - z.location
        zi(T, t, z, (hh.x + .02, hh.y - .02, hh.z, .1, .3), (-.38, -.32, 1.22, -.3, .7), 1, yaw=lerp(.25, -.4, ease(seg(u, .45, .6))), lean=.04, brows=.8, blink=lt - .8)
        for o, x, y, p in FC:
            f = (2.6 * t + p) % 1
            o.location = (.62 + x * .8, 3.40 + y * .5, 1.13 - .21 * f * f)
        for o, q, b_, k in HP:
            s = min(1, 8 * max(0, u - .9 * k))
            o.location = (.62 + q * math.cos(b_), 3.38 + q * .8 * math.sin(b_), .915 + max(0, .12 - .7 * q) * u) if s > 0 else (0, 0, -9)
        for c, w_, i in CB:
            if w_:
                q = seg(u, .50 + .028 * i, .54 + .028 * i)
                e = q * (1 + .5 * math.sin(PI * q))
                w_.scale = (max(.001, e),) * 3
        dolly(u, (.55, -.35, 1.55), (-.35, -.45, 1.55), (.32, 3.5, 1.32), (-.12, 3.5, 1.32), 27, (.05, -.05))
        return {}
    return anim


def s_sweet(S, T):
    """Burghi puts a spoon of crumbs into his mouth, chews like a saw mill, stops; out of both ears comes sawdust; a tiny woodpecker sits down on his hat."""
    P.air("warm45", 1.15)
    _kitchen()
    b, ts = agent(hat_=False, coat=False)
    H_ = bpy.data.objects["b_head"]
    TQ = _toque(H_, (0, .05, .28), 1.05)
    SP = K.empty("spn", (0, 0, 0))
    cyl(O.WOOD(1), SP, (.20, 0, 0), .014, .36, (0, PI / 2, 0))
    ball(O.WOOD(1), SP, (0, 0, 0), (.08, .055, .022))
    gm = K.pbr("i_crb", (.52, .30, .095), .8)
    r = random.Random(5)
    CB = [hb(gm, SP, (r.gauss(0, .03), r.gauss(0, .02), .03 + .02 * r.random()), [r.uniform(.006, .016) for _ in range(3)], (r.random() * 3, 0, r.random() * 3), 0) for _ in range(40)]
    DU = [(hb(gm, None, (0, 0, -9), [r.uniform(.006, .017) for _ in range(3)], (r.random() * 3, 0, 0), 0), (-1, 1)[i % 2], r.random(), r.uniform(-.3, .3), r.uniform(.6, 1.3)) for i in range(120)]
    WP = K.empty("wpk", (0, 0, 0))
    ball(INK(), WP, (0, 0, .10), (.055, .08, .10))
    ball(S0.TOM(), WP, (0, -.03, .22), (.052, .06, .052))
    K.prim("cone", "wpb", MUST(), WP, loc=(0, -.13, .215), rot=(PI / 2, 0, 0), radius1=.016, radius2=.002, depth=.12, vertices=12)
    for q in (-1, 1):
        ball(CREAM(), WP, (q * .035, -.065, .235), .016)
        ball(INK(), WP, (q * .037, -.079, .235), .008)
    K.prim("cone", "wpc", S0.TOM(), WP, loc=(0, .02, .28), rot=(-.6, 0, 0), radius1=.03, radius2=.002, depth=.10, vertices=12)
    E, W_ = _mould(None, 1.)
    E.location, W_.location = (1.1, 3.35, .905), (0, 0, .22)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        g = ease(seg(u, .02, .22))
        ch = math.sin(17 * t) * (.24 < u < .56)
        st = seg(u, .56, .62)
        bu(T, t, lt, b, 0, 3.95, .05, z=.14 + .012 * ch, look=(0, lerp(-.4, 0, g) if st < 1 else .5 * seg(u, .74, .8)), wide=lerp(.75, 1.45, st), brow=lerp(.2, 1., st), tilt=.05 * ch, arms=(lerp(1.5, 2.1, g), 1.1), blink=lt - .5 if u < .3 else 9)
        ts.put(t, 0)
        SP.location = Vector((.75, 3.3, 1.10)).lerp(Vector((.10, 3.52, 1.12)), g) + Vector((.5 * seg(u, .26, .4), 0, -.3 * seg(u, .26, .4)))
        for o in CB:
            o.scale = (1,) * 3 if u < .24 else (.001,) * 3
        d = max(0, u - .60) * lt / max(u, 1e-6)
        for o, q, p, v, w in DU:
            f = d - .9 * p
            zz = 1.30 + .5 * w * f - 4.0 * f * f
            o.location = (q * (.44 + .75 * w * f), 3.95 + v * f, max(.915, zz)) if f > 0 else (0, 0, -9)
        k = ease(seg(u, .68, .78))
        pk = max(0, math.sin(24 * t)) * (u > .82)
        WP.location = Vector((1.6, 4.0, 2.7)).lerp(Vector((.24, 3.90, 1.98)), k)
        WP.rotation_euler = (.5 * pk, 0, -1.0 + .1 * math.sin(3 * t))
        dolly(u, (.35, -.35, 1.35), (-.05, -.15, 1.42), (.05, 3.6, 1.28), (.05, 3.6, 1.42), 28, (-.04, .04))
        return {}
    return anim


def s_mix(S, T):
    """Mixing: a whisk as large as an oar with Ziad hanging on it goes round in the bucket, splashes hop; then the tin slides along the counter, by itself, into an open fridge which licks its lips and shuts."""
    P.air("warm45", 1.15)
    _kitchen()
    BK = V.lathe("bkt", [(0, 0), (.26, 0), (.28, .03), (.36, .44), (.38, .45)], K.pbr("i_cop", (.62, .24, .085), .25, metal=.85, coat=.3), None, n=70)
    BK.location = (-.70, 3.45, .905)
    pm = PYK()
    n, k = 60, 10
    DG = K.mesh("dgh", np.zeros((n * k, 3)), OK.grid(n, k), pm, None)
    WH = K.empty("whk", (0, 0, 0))
    cyl(O.WOOD(1), WH, (0, 0, .62), .03, .5)
    for a in range(5):
        q = a * PI / 5
        K.tube("whk", [(.0, 0, .40), (.10 * math.cos(q), .10 * math.sin(q), .25), (.13 * math.cos(q), .13 * math.sin(q), .10), (0, 0, 0), (-.13 * math.cos(q), -.13 * math.sin(q), .10), (-.10 * math.cos(q), -.10 * math.sin(q), .25), (0, 0, .40)], .008, O.BRASS(), WH)
    SPL = [(ball(pm, None, (0, 0, -9), random.Random(i).uniform(.012, .035)), random.Random(i + 9).random(), random.Random(i + 70).uniform(0, 6.3)) for i in range(26)]
    FR = K.empty("fri", (1.42, 3.75, 0))
    hb(CREAM(), FR, (0, .25, .95), (.48, .06, .95), bevel=.04)
    for q in (-1, 1):
        hb(CREAM(), FR, (q * .45, 0, .95), (.05, .30, .95), bevel=.03)
    for zz in (.04, .88, 1.86):
        hb(CREAM(), FR, (0, 0, zz), (.48, .30, .045), bevel=.02)
    DO = K.empty("frd", (.48, -.30, 0), FR)
    hb(CREAM(), DO, (-.48, -.05, .95), (.48, .05, .95), bevel=.05)
    hb(O.BRASS(), DO, (-.86, -.13, 1.05), (.02, .03, .16), bevel=.015)
    ey = Eyes(DO, (-.48, -.115, 1.52), 1.1)
    MO = K.tube("fmo", [(0, 0, 0)] * 7, .022, INK(), DO)
    TG = ball(S0.TOM(), DO, (-.40, -.12, 1.20), (.09, .03, .05))
    fl = K.light("POINT", (1.42, 3.7, 1.35), 16, (.75, 1, .78), .1)
    fl.visible_glossy = False
    E, W_ = _mould(None, .82)
    W_.location = (0, 0, .235)
    W_.data.materials[0] = pm
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        m = 1 - ease(seg(u, .46, .52))
        a = -7.5 * lt
        r_ = np.linspace(.001, .325, k)
        q = np.linspace(0, 2 * PI, n)
        R, Q = np.meshgrid(r_, q, indexing="ij")
        zz = 1.20 + .30 * R * R * m + .022 * m * np.sin(3 * Q - 7.5 * t + 20 * R)
        A.put(DG, np.stack([-.70 + R * np.cos(Q), 3.45 + R * np.sin(Q), zz], -1).reshape(-1, 3))
        px, py = .15 * math.cos(a) * m, .15 * math.sin(a) * m
        WH.location, WH.rotation_euler = (-.70 + px, 3.45 + py, 1.06), (.25 * math.sin(a) * m, -.25 * math.cos(a) * m, a)
        z.location = (-.62 + .06 * math.cos(a) * m, 4.18, .03 * abs(math.sin(a)) * m)
        h = Vector((-.70 + px * 1.7, 3.45 + py * 1.5, 1.72)) - z.location
        g = ease(seg(u, .52, .62))
        zi(T, t, z, (lerp(h.x + .05, .52, g), lerp(h.y, -.28, g), lerp(h.z, 1.20, g), .1, .3), (h.x - .05, h.y, h.z - .16, -.1, .3), 1, yaw=.5 * g, tilt=.06 * math.sin(a) * m, brows=.8, blink=lt - .8)
        for o, p, b_ in SPL:
            f = (1.6 * t + p) % 1
            o.location = (-.70 + (.30 + .5 * f) * math.cos(b_), 3.45 + (.2 + .3 * f) * math.sin(b_), 1.34 + 1.9 * f * (1 - f) - .35 * f) if m > .5 else (0, 0, -9)
        s = ease(seg(u, .54, .76))
        E.location = (lerp(-.10, 1.42, s), lerp(3.28, 3.78, seg(s, .6, 1)), .93)
        E.rotation_euler = (0, 0, PI / 2 * seg(s, .55, 1))
        c = ease(seg(u, .78, .86))
        DO.rotation_euler = (0, 0, 2.0 * (1 - c))
        ey.put(look=(0, 0), wide=1.1, blink=u * 0 + (lt - .9), brow=.8)
        A.pts(MO, [(-.48 + .15 * x, -.115, 1.26 - .05 * (1 - x * x)) for x in np.linspace(-1, 1, 7)])
        lk = seg(u, .86, .98)
        TG.location = (-.48 + .13 * math.cos(PI * lk), -.12, 1.225)
        TG.scale = tuple(v * max(.001, math.sin(PI * lk)) for v in (.055, .02, .035))
        fl.data.energy = 16 * (1 - c)
        dolly(u, (-.45, -.65, 1.65), (.55, -.85, 1.45), (-.35, 3.6, 1.18), (.62, 3.6, 1.12), 26, (-.05, .05))
        return {}
    return anim


def s_ding(S, T):
    """Ding! the fridge opens: fog rolls over the tiles, in it, in a beam of light, on a silver tray, the sandy white ship cake; Burghi rolls into the picture backwards, dragging a hammer larger than himself."""
    P.air("cold45", 1.0)
    _kitchen(False)
    FR = K.empty("fri", (.55, 4.55, 0))
    hb(CREAM(), FR, (0, .45, 1.2), (.80, .06, 1.2), bevel=.04)
    for q in (-1, 1):
        hb(CREAM(), FR, (q * .78, 0, 1.2), (.06, .50, 1.2), bevel=.03)
    hb(CREAM(), FR, (0, 0, 2.36), (.80, .50, .05), bevel=.02)
    hb(CREAM(), FR, (0, 0, .30), (.75, .48, .30), bevel=.02)
    pm = PYK()
    E = K.empty("cak", (.55, 4.35, .64))
    n = 40
    a = np.linspace(0, 2 * PI, n)
    ox, oy = np.cos(a) * np.where(np.cos(a) > 0, .52, .42), np.sin(a) * .22
    K.mesh("cak", np.concatenate([np.stack([ox * q, oy * q, 0 * ox + z_], -1) for q, z_ in ((1.06, .03), (1., .06), (.82, .32), (.78, .335), (.001, .335))]), OK.grid(n, 5), pm, E)
    hb(pm, E, (.08, 0, .40), (.16, .09, .07), bevel=.02)
    hb(pm, E, (.10, 0, .50), (.08, .06, .05), bevel=.02)
    cyl(K.pbr("i_slv", (.62, .60, .46), .18, metal=.9), E, (0, 0, .015), .62, .02, n=70)
    DO = K.empty("frd", (1.35, 4.05, 0))
    hb(CREAM(), DO, (-.80, -.05, 1.2), (.80, .05, 1.2), bevel=.05)
    LL = K.light("SPOT", (.55, 4.2, 2.2), 260, (.80, 1, .74), .15)
    LL.data.spot_size = .95
    FG = Puffs(40, (.72, .82, .64), .22)
    BH = _hm(1.9)
    b, ts = agent(hat_=False, coat=False)
    _toque(bpy.data.objects["b_head"], (0, .05, .28), 1.05)
    keylight(1.05, (0, 2.9, 1.3))

    def anim(t, lt, u):
        o_ = ease(seg(u, .06, .26))
        DO.rotation_euler = (0, 0, 1.9 * o_)
        E.rotation_euler = (0, 0, .35 + .5 * u)
        FG.put(t, (.45, 3.85, .35), (-.35, -.8, -.10), .30 * o_ + .001)
        k = ease(seg(u, .40, .85))
        x = lerp(-2.6, -.62, k)
        s = math.sin(9 * t) * (k < 1)
        bu(T, t, lt, b, x, 3.05, lerp(-1.1, .55, seg(u, .82, .94)), look=(.4, .1), wide=1.1, brow=lerp(-.4, .7, seg(u, .82, .94)), tilt=.10 * s, arms=(1.35, 1.35), blink=lt - 1.2)
        ts.put(t, 0)
        BH.location, BH.rotation_euler = (x - .05, 2.78, .72 + .02 * s), (0, -1.95, .25)
        dolly(u, (.45, -.85, 1.25), (-.25, -1.15, 1.35), (.45, 4.2, 1.02), (.02, 4.0, 1.0), 26, (.05, -.05))
        return {}
    return anim


def _hm(s=1.):
    E = K.empty("hmr", (0, 0, 0))
    E.scale = (s,) * 3
    cyl(O.WOOD(1), E, (0, 0, .20), .018, .44)
    cyl(K.pbr("i_irn", (.24, .25, .20), .3, metal=.9), E, (0, 0, .43), .062, .24, (0, PI / 2, 0), n=40)
    return E


def s_away(S, T):
    """Everybody away: the camera man, the lady with the script and three scientists dive behind the counter one after the other, up come saucepans as helmets; Ziad pulls a colander over his curls."""
    P.air("warm45", 1.15)
    _kitchen()
    ks = ("expert1", "clerk1", "lady", "mason")
    ff = [Z.folk(k, (0, 0, 0), 0, .82) for k in ks]
    PT = []
    for i, f in enumerate(ff):
        E = K.empty("hlm", (0, 0, 0), f.H)
        o = V.lathe("hlm", [(.30, 0), (.31, .01), (.29, .24), (.26, .28), (0, .285)], (O.BRASS(), S0.TOM(), PETR(), O.BRASS())[i], E, n=50)
        cyl(INK(), E, (.45, 0, .10), .022, .32, (0, PI / 2, 0))
        E.rotation_euler = (0, .06, -.6 + .5 * i)
        PT.append(E)
    z = D0.ziad()
    CL = K.empty("cln", (0, 0, 0))
    V.lathe("cln", [(.245, 0), (.25, .01), (.22, .12), (.12, .20), (0, .215)], K.pbr("i_tin", (.40, .44, .34), .3, metal=.8), CL, n=50)
    for i in range(16):
        a = i * PI / 8
        ball(INK(), CL, (.215 * math.cos(a), .215 * math.sin(a), .10 + .035 * (i % 2)), .016)
    for q in (-1, 1):
        K.tube("cln", [(q * .245, -.05, .02), (q * .31, -.03, .03), (q * .31, .03, .03), (q * .245, .05, .02)], .012, O.BRASS(), CL)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, f in enumerate(ff):
            d = ease(seg(u, .06 + .07 * i, .22 + .07 * i))
            p = ease(seg(u, .50 + .06 * i, .62 + .06 * i))
            x = (-1.55, -.85, .85, 1.55)[i]
            zz = lerp(.02, -1.05, d) + .72 * p
            f.R.location, f.R.rotation_euler = (x * (1 - .06 * d), 4.35, zz + .22 * math.sin(PI * d) * (d < 1)), (-.5 * math.sin(PI * d), 0, 0)
            f.pose(t, look=(.5 * math.sin(2 * t + i), 0), wide=1.35, brow=1., yaw=.2 * math.sin(2 * t + i) * p, nod=0, tilt=0, lean=0, talk=0, blink=lt - 1.9 - .2 * i, a=(.30, -.30, lerp(1.7, 1.0, p)), b=(-.30, -.30, lerp(1.7, 1.0, p)), bob=.02)
            s = 1 if p > 0 else .001
            PT[i].location, PT[i].scale = (0, .02, lerp(.9, .16, p)), (s,) * 3
        g = ease(seg(u, .62, .76))
        z.location = (0, 4.20, -.16 * g)
        hz = lerp(1.32, 1.86, ease(seg(u, .50, .62))) - .16 * g
        zi(T, t, z, (.34, -.18 - .12 * (1 - g), hz, .3, .6), (-.34, -.18 - .12 * (1 - g), hz, -.3, .6), 1, yaw=.25 * math.sin(3 * t) * (1 - g), brows=1., blink=lt - .9)
        CL.location = (0, 4.17, lerp(1.95, 1.80 - .16, g) if u > .45 else -9)
        if u > .45 and g <= 0:
            CL.location = (0, 4.05, lerp(1.35, 1.95, ease(seg(u, .50, .62))))
        dolly(u, (.65, -1.25, 1.45), (-.05, -.95, 1.35), (.05, 4.0, 1.25), (0, 4.0, 1.18), 26, (.05, -.02))
        return {}
    return anim


def s_broken(S, T):
    """Burghi swings the great hammer in a full circle: bonnng: the block stands there without a scratch; the hammer's head bursts like an egg, the wave runs down the handle into Burghi and shakes hat, moustache, apron and all."""
    P.air("warm45", 1.15)
    _kitchen()
    hb(STONE(), None, (.55, 3.30, .20), (.50, .40, .20), bevel=.03)
    BL = block(None, (.55, 3.30, .72), (.38, .30, .32), True)
    b, ts = agent(hat_=False, coat=False)
    H_ = bpy.data.objects["b_head"]
    TQ = _toque(H_, (0, .05, .28), 1.05)
    HD = K.empty("hnd", (0, 0, 0))
    cyl(O.WOOD(1), HD, (0, 0, .42), .036, .84)
    ir = K.pbr("i_irn", (.24, .25, .20), .3, metal=.9)
    HE = cyl(ir, HD, (0, 0, .84), .125, .46, (0, PI / 2, 0), n=50)
    FX = Shards(46, ir, (.02, .07), 9)
    RN = [ring(MUST(), None, (.55, 2.95, 1.05), 1., .012, (PI / 2, 0, 0)) for _ in range(3)]
    keylight(1.2, (0, 2.8, 1.3))
    hit = .30

    def anim(t, lt, u):
        d = (u - hit) * lt / max(u, 1e-6)
        k = ease(seg(u, .0, .20))
        s = seg(u, .20, hit) ** 2
        a = lerp(lerp(.2, -1.25, k), 1.45, s) if u < hit else lerp(1.45, .9, min(1, 5 * d)) + .25 * math.sin(60 * d) * math.exp(-1.6 * d)
        v = math.sin(70 * d) * math.exp(-1.3 * d) if d > 0 else 0
        bu(T, t, lt, b, -.78 + .03 * v, 3.25, .55, z=.0, look=(.5, .1), wide=1.5 if d > 0 else .8, brow=1. if d > 0 else -.6, tilt=.14 * v, arms=(2.6 if u < .2 else lerp(2.6, 1.3, s), 2.2 if u < .2 else 1.3), blink=9)
        ts.put(t, .0 if d < .5 else min(1, 2 * (d - .5)))
        TQ.rotation_euler = (.10 * v, .22 * v, 0)
        HD.location, HD.rotation_euler = (-.42, 2.88, 1.02 + .25 * (1 - s) * (u < hit)), (0, a, .15)
        HE.scale = (1, 1, 1) if d <= 0 else (.001,) * 3
        FX.put(d, (.42, 2.95, 1.08), 1.1, .03)
        for i, o in enumerate(RN):
            q = max(0, d - .10 * i)
            o.scale = (.12 + 1.6 * q,) * 3 if 0 < q < .7 else (.001,) * 3
        BL.location.z = .72
        dolly(u, (.15, -1.05, 1.35), (-.15, -.75, 1.35), (.05, 3.4, 1.08), (-.10, 3.3, 1.05), 27, (.04, -.05))
        return {}
    return anim
