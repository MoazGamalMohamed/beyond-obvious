"""FILM 53, scene 6: the jelly kitchen

Lines: 0 Z this is the first kitchen: a small creature whose name is Nostoc! | 1 B green jelly? it looks like a failed dessert! | 2 Z it sleeps dry in the soil... then drinks the rain and grows! | 3 B so people think it fell with the rain! | 4 Z well done, Burghi! and it never flew a single day! | 5 B we caught it! come, let us close the file! | 6 Z slowly! did rain fall on that day? | 7 B no... the sky was clear! | 8 Z this jelly is innocent, Burghi... and thirsty!"""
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
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import Blaze, Camel, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, phone, rig, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import skymeat as M3
    from skymeat import BONEW, FAT, bear, bear_arms, deer, frog, sheep, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Wikipedia"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_curtain)), dict(t0=w(1) - .3, f=live(s_cherry)), dict(t0=w(2) - .3, f=live(s_drink)), dict(t0=w(3) - .3, f=live(s_popup)),
            dict(t0=w(4) - .3, f=live(s_wings)), dict(t0=w(5) - .3, f=live(s_cage)), dict(t0=w(6) - .3, f=live(s_gauge)), dict(t0=w(7) - .3, f=live(s_dry)),
            dict(t0=w(8) - .3, f=live(s_free))]


def _hill(seed=1, z=-.03):
    """Damp moss ground with stones, big ferns behind, warm mist."""
    h = meadow(z, seed)
    r = random.Random(seed)
    for i in range(11):
        x, y = r.uniform(-7, 7), r.uniform(8.6, 13)
        ball(STONE9(), None, (x, y, h(x, y) + .1), (r.uniform(.4, 1.1), r.uniform(.3, .7), r.uniform(.3, .9)), (0, 0, r.uniform(0, 3)))
    g = K.pbr("g_frn", (.085, .20, .040), .7, bump=.3, bscale=20)
    for i in range(9):
        x, y = -7 + 1.75 * i + r.uniform(-.4, .4), r.uniform(8.2, 11)
        for k in range(7):
            a = 2 * PI * k / 7 + i
            L_ = r.uniform(.9, 1.7)
            K.tube("frn", [(x, y, h(x, y)), (x + .35 * L_ * math.cos(a), y + .3 * L_ * math.sin(a), h(x, y) + .8 * L_), (x + .9 * L_ * math.cos(a), y + .7 * L_ * math.sin(a), h(x, y) + .62 * L_)], .075, g, None, [.5, 1, .1])
    return h


def _rain(n=120, seed=4, box=((-5, 5), (3.6, 9))):
    r = random.Random(seed)
    m = K.pbr("g_rdr", (.62, .74, .60), .05, coat=1., alpha=.45)
    D = [(ball(m, None, (0, 0, -30), (.008, .008, .075)), r.uniform(*box[0]), r.uniform(*box[1]), r.random()) for _ in range(n)]

    def put(t, on=1.):
        for i, (o, x, y, p) in enumerate(D):
            f = (1.5 * t + p) % 1
            o.location = (x, y, 4.2 * (1 - f)) if i < on * n else (0, 0, -30)
    return put


def s_curtain(S, T):
    """A small theatre in the moss: two curtains run apart, a lamp goes on: on a cushion of gold sits Nostoc, very sleepy, with a chef's hat; it bows, the hat slides over its eyes; Ziad presents it, Burghi claps."""
    P.air("jell53", 1.6)
    _hill(61)
    hb(O.WOOD(1), None, (.15, 6.2, .20), (1.35, .75, .20), bevel=.03)
    for q in (-1, 1):
        cyl(BRAS(), None, (.15 + q * 1.28, 5.7, 1.35), .045, 2.0)
        ball(BRAS(), None, (.15 + q * 1.28, 5.7, 2.40), .09)
    cyl(BRAS(), None, (.15, 5.7, 2.28), .030, 2.6, (0, PI / 2, 0))
    n, m = 60, 8
    cm = K.pbr("g_crt", (.42, .10, .028), .8, bump=.4, bscale=30)
    CU = [K.mesh("crt", np.zeros((n * m, 3)), OK.grid(n, m), cm, None) for _ in range(2)]
    for o in CU:
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
    hb(K.pbr("g_cs1", (.62, .36, .055), .7, bump=.5, bscale=40), None, (.15, 6.1, .50), (.46, .34, .09), bevel=.08)
    for x in (-.31, .61):
        ball(BRAS(), None, (x, 5.80, .50), .045)
    J_ = Jelly(None, 1)
    HT = K.empty("jht", (0, 0, 0))
    toque(HT, 0, 1.0)
    LI = K.light("SPOT", (.15, 4.6, 3.4), 0, (1, .82, .50), .15)
    LI.data.spot_size, LI.data.spot_blend = .55, .6
    LI.rotation_euler = (.48, 0, 0)
    z, b = ziad(), burghi()
    keylight(1.3, (0, 1.6, 2.0))

    def anim(t, lt, u):
        o_ = ease(seg(u, .08, .34))
        LI.data.energy = 260 * seg(u, .24, .32)
        v, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
        for q, o in zip((-1, 1), CU):
            w = lerp(1.24, .30, o_)
            x = .15 + q * (1.26 - w * v)
            y = 5.70 + .06 * np.sin(38 * v) * (1 + o_) + .02 * np.sin(5 * t + 9 * v) * (1 - a)
            A.put(o, np.stack([x, y, .42 + 1.84 * (1 - a)], -1).reshape(-1, 3))
        bw = math.sin(PI * seg(u, .60, .80))
        J_.put(t, (.15, 6.05, .56), 1.10, 1., (0, -.2), .55 + .2 * seg(u, .3, .4), lt - 1.9, .2, .5 + 1.2 * bw, .8)
        HT.location, HT.rotation_euler = (.15, 5.98 - .12 * bw, 1.09 - .14 * bw + .015 * math.sin(7 * t)), (.55 * bw, .08 * math.sin(5 * t), 0)
        z.location = (1.95, 5.5, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.44, -.34, 1.12 + .10 * o_, -.5, .3), 1, yaw=-.35, pitch=.06, tilt=-.04, brows=.8, blink=lt - 1.4)
        cl = .5 + .5 * math.sin(16 * t)
        bu(T, t, lt, b, -1.65, 5.5, .45, z=.02, look=(.7, -.2), wide=1.0 + .4 * o_, brow=.9, tilt=.05 * math.sin(4 * t), arms=(1.5 + .25 * cl, 1.5 + .25 * cl) if u > .38 else (1.2, 1.2), blink=lt - 2.5)
        dolly(ease(u), (-.25, .45, 1.45), (.25, 1.45, 1.35), (.15, 6, 1.22), (.12, 6, 1.10), lerp(22, 26, u), (-.03, .04))
        return {}
    return anim


def s_cherry(S, T):
    """The jelly on a cake stand with a swirl of cream and a cherry; Burghi pokes it with a spoon as long as himself: the whole thing swings; it becomes angry, holds its breath, and shoots the cherry at his forehead."""
    P.air("kitc53", 1.6)
    room(4, 7.6)
    table(0, 5.0, 1.5, .55, .66)
    V.lathe("cks", [(.26, .66), (.24, .69), (.05, .73), (.045, .92), (.10, .95), (.50, .965), (.52, 1.0), (.50, .985), (0, .98)], IVOR(), None, n=80).location = (.45, 4.95, 0)
    J_ = Jelly(None, 4)
    CM = K.empty("crm", (0, 0, 0))
    cm = K.pbr("g_crm", (.86, .77, .54), .45, coat=.4, sss=.2)
    for k, (r_, z_) in enumerate(((.105, 0), (.080, .055), (.050, .10))):
        for i in range(9):
            a = 2 * PI * i / 9 + .3 * k
            ball(cm, CM, (r_ * math.cos(a), r_ * math.sin(a), z_), (.048, .048, .036))
    ball(cm, CM, (0, 0, .05), (.09, .09, .07))
    CH = K.empty("chr", (0, 0, 0))
    ball(K.pbr("g_chr", (.36, .018, .008), .1, coat=1.), CH, (0, 0, 0), .062)
    K.tube("chs", [(0, 0, .05), (.02, 0, .12), (.07, 0, .17)], .007, LEATHER(), CH, [1, 1, 1.4])
    b, z = burghi(), ziad()
    SP = K.empty("spn", (0, 0, 0))
    K.tube("spn", [(0, 0, 0), (-.45, 0, .02), (-.90, 0, .03)], .018, STEEL(), SP)
    ball(STEEL(), SP, (.07, 0, 0), (.10, .065, .025))
    keylight(1.4, (0, 1.4, 1.9))

    def anim(t, lt, u):
        pk = math.sin(PI * seg(u, .16, .30)) + math.sin(PI * seg(u, .32, .46))
        an = ease(seg(u, .50, .66))
        fi = seg(u, .74, .80)
        w = .5 + 2.6 * max(0, pk) + 1.5 * math.exp(-8 * fi) * (fi > 0)
        s = 1.15 + .13 * an * (1 - ease(fi))
        J_.put(t, (.45, 4.93, .985), s, 1., (-.75, .1), .75 + .3 * an, lt - 1.0, .3 - 1.5 * an, w, .6 - 1.8 * an)
        top = Vector((.45 + .05 * s * w * math.sin(5 * t), 4.93, .985 + s * .50 * (1 + .05 * w * math.sin(7 * t))))
        CM.location, CM.rotation_euler = top, (0, .10 * w * math.sin(5 * t), 0)
        bx = -.85
        hd = Vector((bx + .02, 5.02, 1.50))
        if fi <= 0:
            CH.location = top + Vector((0, 0, .18))
        elif fi < 1:
            CH.location = (top + Vector((0, 0, .18))).lerp(hd, fi) + Vector((0, 0, .25 * math.sin(PI * fi)))
        else:
            q = seg(u, .80, .98)
            CH.location = hd + Vector((-.25 * q, -.5 * q, .5 * q - 1.6 * q * q))
        CH.rotation_euler = (0, -9 * fi, 0)
        hit = seg(u, .80, .84)
        tip = Vector((lerp(-.10, .10, min(1, max(0, pk))), 4.80, 1.26))
        SP.location, SP.rotation_euler = tip if u < .74 else (-.05, 4.7, .72), (0, .15 if u < .74 else 0, .25)
        bu(T, t, lt, b, bx - .10 * hit, 5.35, .45, z=.02, look=(.8, -.1), wide=1.0 + .6 * hit, brow=-.3 + 1.4 * hit, tilt=.08 * math.sin(3 * t) - .3 * math.sin(PI * seg(u, .80, .92)), nod=-.35 * math.sin(PI * seg(u, .80, .92)), arms=(1.9, 1.4), blink=lt - 1.8)
        z.location = (1.85, 5.95, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.10, -.30, 1.40, -1.2, .3), 1, yaw=-.45, pitch=.04, brows=1.0, blink=lt - 2.4)
        dolly(ease(u), (.75, 1.15, 1.55), (-.35, 1.25, 1.65), (.25, 6, 1.32), (.0, 6, 1.35), lerp(27, 28, u), (.04, -.04))
        return {}
    return anim


def s_drink(S, T):
    """Cracked soil, one dry crumpled leaf; Ziad tilts a watering can: a drop, a stream; the leaf rolls up, opens two eyes, swells and swells, lifts the can on its head; a snail that sat on the leaf goes up like in a lift."""
    P.air("jell53", 1.6)
    _hill(62)
    r = random.Random(3)
    so = K.pbr("g_soi", (.16, .090, .040), .95, bump=1.2, bscale=20)
    for i in range(34):
        a, d = r.uniform(0, 2 * PI), 1.05 * math.sqrt(r.random())
        cyl(so, None, (d * math.cos(a) - .1, 4.5 + .62 * d * math.sin(a), .0006 * i), r.uniform(.13, .20), .07, (0, 0, r.uniform(0, 3)), n=6, bevel=.012)
    J_ = Jelly(None, 1)
    SN = K.empty("snl", (0, 0, 0))
    ball(K.pbr("g_shl", (.50, .28, .09), .3, coat=.8), SN, (.02, 0, .065), (.065, .045, .065))
    K.tube("snl", [(.10, 0, .0), (0, 0, .012), (-.09, 0, .02), (-.13, 0, .06)], .024, HON2(), SN, [.4, 1, 1, .8])
    for q in (-1, 1):
        K.tube("snl", [(-.13, q * .012, .07), (-.15, q * .025, .13)], .006, HON2(), SN)
        ball(INK(), SN, (-.152, q * .026, .135), .012)
    CN = K.empty("wcn", (0, 0, 0))
    V.lathe("wcn", [(0, 0), (.17, 0), (.18, .03), (.15, .30), (.13, .32), (.14, .30), (.16, .03), (0, .02)], PETR(), CN, n=60)
    K.tube("wcs", [(-.15, 0, .08), (-.30, 0, .22), (-.42, 0, .36)], .030, PETR(), CN, [1.2, 1, .8])
    V.lathe("wcr", [(.03, 0), (.075, .06), (0, .065)], BRAS(), CN, n=40)
    bpy.context.view_layer.update()
    rs = [o for o in CN.children if o.name.startswith("wcr")][0]
    rs.location, rs.rotation_euler = (-.42, 0, .36), (0, -.75, 0)
    K.tube("wch", [(.13, 0, .28), (.28, 0, .32), (.30, 0, .15), (.17, 0, .08)], .018, BRAS(), CN)
    dm = K.pbr("g_rdr", (.62, .74, .60), .05, coat=1., alpha=.45)
    D = [(ball(dm, None, (0, 0, -30), (.012, .012, .035)), r.random(), r.uniform(-.10, .10), r.uniform(-.07, .07)) for _ in range(46)]
    z = ziad()
    keylight(1.3, (0, 1.4, 1.5))

    def anim(t, lt, u):
        g = ease(seg(u, .44, .80))
        w = ease(seg(u, .40, .56))
        s = lerp(.70, 2.15, g)
        J_.put(t, (-.10, 4.55, .035), s, w, (.35, .9), .85 + .3 * g, lt - 3.6, .3 + .5 * g, .4 + .8 * (0 < g < 1), .9)
        tp = .52 * w * s + .035
        SN.location, SN.rotation_euler = (-.22 - .1 * g, 4.50, tp + .02 + .05 * (1 - w)), (0, .06 * math.sin(6 * t), 0)
        pour = ease(seg(u, .26, .36)) * (1 - ease(seg(u, .80, .88)))
        cz = max(1.12, tp + .30)
        CN.location, CN.rotation_euler = (.55, 4.66, cz), (0, -.75 * pour, 0)
        sp = Vector((.55, 4.66, cz)) + Matrix.Rotation(-.75 * pour, 3, "Y") @ Vector((-.46, 0, .40))
        for i, (o, p, dx, dy) in enumerate(D):
            f = (2.4 * t + p) % 1
            on = seg(u, .33, .42) if u < .84 else 0
            q = Vector((sp.x - .16 * f + dx * f, sp.y + dy * f, lerp(sp.z, tp, f * f)))
            o.location = q if i < on * 46 and sp.z > tp else (0, 0, -30)
        z.location = (1.15, 5.15, .02)
        h1 = Vector((.55 + .22, 4.66, cz + .22)) - Vector(z.location)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h1.x + .05, h1.y + .02, h1.z, -.6, .2), 1, yaw=-.55, pitch=.16 - .10 * g, lean=.06, brows=.6 + .5 * g, blink=lt - 2.0)
        dolly(ease(u), (-.55, 2.15, .42), (-.15, .75, 1.05), (-.10, 6, .30), (.10, 6, 1.05), lerp(27, 24, u), (.03, -.03))
        return {}
    return anim


def s_popup(S, T):
    """A gentleman walks a path in the rain under his umbrella; behind his back a jelly pops up at every step, plop, plop; he turns: eleven eyes pairs look at him; he looks at the sky, and turns his umbrella over to catch the next."""
    P.air("jell53", 1.7)
    h = _hill(63)
    pt = _rain(130, 5)
    f = taster(0, 1.0)
    UM = K.empty("umb", (0, 0, 0))
    n, m = 64, 8
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .72 * v * (1 - .05 * (1 - np.abs(np.cos(4 * a))) * v)
    K.mesh("umb", np.stack([rr * np.cos(a), rr * np.sin(a), .80 - .30 * v ** 2], -1).reshape(-1, 3), OK.grid(n, m), MUST(), UM).modifiers.new("s", "SOLIDIFY").thickness = .012
    cyl(STEEL(), UM, (0, 0, .36), .012, .90)
    K.tube("umh", [(0, 0, -.08), (0, 0, -.14), (.05, 0, -.17), (.09, 0, -.13)], .016, LEATHER(), UM)
    r = random.Random(8)
    JS = [(Jelly(None, i), -1.9 + .42 * i + r.uniform(-.1, .1), 4.4 + .85 * (i % 3) + r.uniform(-.1, .1), r.uniform(.42, .85)) for i in range(9)]
    keylight(1.3, (0, 1.4, 1.7))

    def anim(t, lt, u):
        pt(t, 1 - .8 * seg(u, .5, .7))
        w = seg(u, .02, .52)
        x = lerp(-1.75, 1.45, w)
        mv = 0 < w < 1
        tr = ease(seg(u, .54, .62))
        up = ease(seg(u, .70, .78))
        fl = ease(seg(u, .84, .94))
        f.R.location, f.R.rotation_euler = (x, 5.95, .02 + .035 * abs(math.sin(8 * t)) * mv), (0, .04 * math.sin(8 * t) * mv, lerp(1.1, -.55, tr))
        hd = (.34, -.28, 1.02)
        f.pose(t, look=(.2, .1) if tr < .5 else (-.6, -.5 + 1.5 * up), wide=.95 + .5 * tr, brow=.2 + .9 * tr, nod=-.18 * up, talk=.3 * tr, blink=lt - 1.4, a=hd, b=(-.34, -.14 - .16 * math.sin(8 * t) * mv, .60))
        p = Vector(f.R.location) + Matrix.Rotation(f.R.rotation_euler.z, 3, "Z") @ Vector((hd[0], hd[1], 1.10))
        UM.location, UM.rotation_euler = p + Vector((0, 0, .75 * fl)), (0, PI * fl, 0)
        for i, (j, jx, jy, s) in enumerate(JS):
            t0 = .02 + .50 * (jx + 1.75) / 3.2 + .035
            q = seg(u, t0, t0 + .05)
            k = s * ease(q) * (1 + .35 * math.sin(PI * seg(u, t0 + .03, t0 + .09)))
            j.put(t + i, (jx, jy, .0), max(k, 1e-3), 1., (max(-1, min(1, (x - jx) * .6)), .4), 1.0, lt - 2.8 - .13 * i, .4, .5 + 1.2 * math.exp(-9 * max(0, u - t0)), .8)
        dolly(ease(u), (-.75, .95, 1.25), (.45, .55, 1.45), (-.40, 6, 1.0), (.10, 6, 1.02), lerp(23, 22, u), (-.04, .04))
        return {}
    return anim


def s_wings(S, T):
    """Nostoc wears paper wings on a ramp of books; Ziad counts with a flag; it leans, slides, flaps with all its might: a second in the air, then plop, flat as a pancake on the target; Burghi holds up a card: 0."""
    P.air("noon53", 1.6)
    yard(64, (4.9, 14.5), -.3, ((-5.4, 13.5, 1.4, 1),), ((-9, 1.4, 11.8),))
    r = random.Random(4)
    for i in range(6):
        hb((RED(), PETR(), MUST(), OLIV(), LEATHER())[i % 5], None, (-1.75, 5.2, .09 + .17 * i), (.42 - .01 * i, .32, .080), (0, 0, r.uniform(-.12, .12)), bevel=.012)
        hb(IVOR(), None, (-1.75, 5.18, .09 + .17 * i), (.40 - .01 * i, .325, .060), (0, 0, 0), bevel=.004)
    K.mesh("rmp", [(-1.35, 4.92, 1.02), (-1.35, 5.48, 1.02), (-.55, 5.48, .42), (-.55, 4.92, .42), (-.40, 4.92, .55), (-.40, 5.48, .55)], [(0, 1, 2, 3), (3, 2, 5, 4)], O.WOOD(1), None, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .04
    hb(O.WOOD(1), None, (-.55, 5.2, .20), (.03, .26, .20), bevel=.01)
    for i, (r_, m) in enumerate(((.62, RED()), (.42, IVOR()), (.20, MUST()))):
        cyl(m, None, (.55, 5.05, .012 + .008 * i), r_, .012, n=70)
    J_ = Jelly(None, 1)
    WG = K.empty("pwg", (0, 0, 0))
    pp = K.pbr("g_npp", (.80, .72, .50), .9, bump=.2, bscale=30)
    WQ = []
    for q in (-1, 1):
        e = K.empty("pwq", (0, q * .20, 0), WG)
        K.mesh("pwg", [(-.12, 0, 0), (.14, 0, 0), (.16, q * .46, .06), (.02, q * .52, .05), (-.16, q * .34, .02)], [(0, 1, 2, 3, 4)], pp, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .010
        WQ.append((q, e))
    z, b = ziad(), burghi()
    CD = K.empty("crd", (0, 0, 0))
    hb(IVOR(), CD, (0, 0, 0), (.20, .008, .24), bevel=.004)
    ring(INK(), CD, (0, -.014, 0), .095, .024, (PI / 2, 0, 0)).scale.x = .75
    PF = Puff(12, (.40, .46, .16), .5, 4)
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        a = ease(seg(u, .30, .44))
        f_ = seg(u, .44, .56)
        ld = seg(u, .56, .60)
        P0, P1, P2 = Vector((-1.62, 5.2, 1.03)), Vector((-.42, 5.2, .56)), Vector((.55, 5.05, .035))
        if f_ <= 0:
            p = P0.lerp(P1, a) - Vector((0, 0, .10 * math.sin(PI * a)))
        else:
            p = P1.lerp(P2, f_) + Vector((0, 0, .62 * math.sin(PI * f_ * .98)))
        sq = 1 - .72 * ld * (1 - .55 * ease(seg(u, .66, .82)))
        J_.put(t, p, .85, 1. if ld <= 0 else sq, (.6, .1) if u < .56 else (0, .4), 1.1 + .3 * (f_ > 0), 9 if u < .7 else lt - 4.4, .8, .5 + 1.4 * (0 < f_ < 1), .5 if ld < 1 else -.3, rot=.2)
        WG.location = p + Vector((0, .02, .30 * sq + .06))
        fl = math.sin(38 * t) * (.25 < u < .57)
        for q, e in WQ:
            e.rotation_euler = (q * (.25 + .75 * fl - .5 * ld), 0, 0)
        WG.rotation_euler = (0, .15 * (f_ > 0), 0)
        PF.put(seg(u, .56, .80), (.55, 5.0, .08), 1.1, .5)
        z.location = (1.75, 5.9, .02)
        c = seg(u, .22, .30)
        zi(T, t, z, (.42, -.20, 1.62 - .75 * ease(c), -.9 + 1.6 * c, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.40, pitch=.02 + .10 * ld, brows=.8, blink=lt - 2.0)
        cu = ease(seg(u, .70, .78))
        bu(T, t, lt, b, -.45, 6.35, .1, z=.02, look=(-.7 + 1.4 * seg(u, .3, .56), -.2), wide=1.1, brow=.8 - 1.2 * cu, tilt=.05 * math.sin(3 * t), arms=(1.4 + 1.0 * cu, 1.4), blink=lt - 3.0)
        CD.location, CD.rotation_euler = (.12, 5.92, lerp(-.5, 1.72, cu)), (0, .06 * math.sin(6 * t), 0)
        dolly(ease(u), (-.65, .95, 1.35), (.45, 1.05, 1.15), (-.45, 6, .98), (.30, 6, .92), lerp(23, 25, u), (-.04, .05))
        return {}
    return anim


def s_cage(S, T):
    """Bang! Burghi drops a bird cage over the jelly and shuts the padlock, dances with the key; behind his back the jelly flows out between the bars, forms again outside, and looks into the empty cage with him."""
    P.air("labo53", 1.6)
    room(0, 7.8)
    table(.25, 5.2, 1.35, .60, .62)
    J_ = Jelly(None, 1)
    CG = K.empty("cge", (0, 0, 0))
    go = BRAS()
    ring(go, CG, (0, 0, .02), .52, .022)
    ring(go, CG, (0, 0, .52), .52, .014)
    for i in range(18):
        a = 2 * PI * i / 18
        K.tube("cgb", [(.52 * math.cos(a) * k, .52 * math.sin(a) * k, z_) for k, z_ in ((1, .0), (1, .62), (.86, .86), (.5, 1.02), (.05, 1.08))], .010, go, CG)
    ball(go, CG, (0, 0, 1.10), .05)
    ring(go, CG, (0, 0, 1.20), .07, .012, (PI / 2, 0, 0))
    LK = K.empty("lck", (0, -.55, .22), CG)
    hb(go, LK, (0, 0, 0), (.075, .025, .065), bevel=.01)
    ring(STEEL(), LK, (0, 0, .085), .045, .012, (PI / 2, 0, 0))
    KY = K.empty("key", (0, 0, 0))
    ring(go, KY, (0, 0, .06), .045, .012, (PI / 2, 0, 0))
    cyl(go, KY, (0, 0, -.05), .011, .14)
    hb(go, KY, (.025, 0, -.10), (.025, .006, .018), bevel=0)
    BL = [ball(K.pbr("g_jlf", (.20, .30, .040), .3, coat=.6), None, (0, 0, -30), .05) for _ in range(12)]
    b = burghi()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        dr = seg(u, .06, .14)
        CG.location = (-.15, 5.1, .62 + 1.6 * (1 - dr) ** 2 + .05 * math.sin(PI * seg(u, .14, .20)))
        CG.rotation_euler = (0, .05 * math.sin(26 * t) * math.exp(-14 * seg(u, .14, 1)) * (u > .14), 0)
        LK.rotation_euler = (0, .15 * math.sin(7 * t), 0)
        g1, g2 = ease(seg(u, .46, .60)), ease(seg(u, .56, .72))
        if g1 < 1:
            J_.put(t, (-.15 + .25 * g1, 5.08, .625), 1.0 * (1 - .75 * g1), 1., (.3, .2), 1.1, 9 if u < .2 else lt - 1.7, .8, .6 + g1, .4)
        else:
            J_.put(t, (1.02, 5.0, .625), max(.05, g2), 1., (-.8, .1) if u > .76 else (-.3, .3), 1.0, lt - 3.6, .5, .6 + 1.2 * (1 - g2), .9)
        for i, o in enumerate(BL):
            q = seg(u, .46 + .012 * i, .58 + .012 * i)
            o.location = Vector((.10, 5.05, .72)).lerp(Vector((1.02, 5.0, .70)), q) + Vector((0, .10 * math.sin(2 * i), .06 * math.sin(3 * i) - .02)) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.10, .05, .05)
        dn = (.18 < u < .74)
        tr = ease(seg(u, .74, .80))
        bx = lerp(-1.35, -1.30, u)
        bu(T, t, lt, b, bx + .06 * math.sin(8 * t) * dn, 5.45, .25 + (.5 * math.sin(4 * t) if dn else 0) * (1 - tr) + .2 * tr, z=.02 + .07 * abs(math.sin(8 * t)) * dn, look=(.1, .3) if u < .74 else (.85, -.1), wide=1.0 + .7 * tr, brow=1.0, tilt=.12 * math.sin(8 * t) * dn, arms=(2.5 if dn else 1.6, 2.2 + .3 * math.sin(8 * t) if dn else 1.5), blink=lt - 2.4)
        KY.location, KY.rotation_euler = (bx - .52 + .06 * math.sin(8 * t) * dn, 5.15, (1.50 + .06 * abs(math.sin(8 * t))) if dn else 1.05), (0, .5 * math.sin(9 * t) * dn, 0)
        dolly(ease(u), (.65, .75, 1.55), (-.15, .95, 1.35), (-.15, 6, 1.20), (.05, 6, 1.12), lerp(24, 24, u), (-.05, .04))
        return {}
    return anim


def s_gauge(S, T):
    """A glass as high as a man to measure rain, with brass lines; Ziad climbs a step and looks in from above with a magnifier; there is no drop in it: only the cat, rolled up, who opens one eye."""
    P.air("yard53", 1.6)
    yard(65, (-4.8, 14.5), .3, ((5.4, 13.5, 1.4, 2),), ((.6, 9, 12.5),))
    gl = K.pbr("g_gau", (.80, .86, .64), .04, coat=1., alpha=.05)
    V.lathe("gau", [(0, .06), (.46, .06), (.50, .10), (.50, 1.42), (.56, 1.50), (.53, 1.50), (.47, 1.42), (.47, .12), (0, .10)], gl, None, n=90).location = (-.25, 5.0, 0)
    cyl(BRAS(), None, (-.25, 5.0, .04), .60, .08, n=80, bevel=.01)
    for i in range(9):
        K.tube("mrk", [(-.25 + .505 * math.sin(a), 5.0 - .505 * math.cos(a), .22 + .135 * i) for a in np.linspace(-.35, .05 if i % 2 else .35, 8)], .007, BRAS(), None)
    CT = Cat()
    hb(O.WOOD(1), None, (.82, 5.35, .17), (.34, .30, .17), bevel=.02)
    MG = K.empty("mag", (0, 0, 0))
    ring(BRAS(), MG, (0, 0, 0), .115, .014)
    cyl(K.pbr("g_lns", (.70, .80, .62), .03, coat=1., alpha=.25), MG, (0, 0, 0), .112, .008, n=60)
    K.tube("mgh", [(.12, 0, 0), (.30, 0, .0)], .016, LEATHER(), MG)
    DS = [ball(K.pbr("g_dst", (.62, .48, .24), .95), None, (0, 0, -30), .010) for _ in range(20)]
    z, b = ziad(), burghi()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        op = seg(u, .60, .66)
        CT.put(t, (-.25, 5.0, .11), .25, .98, (.3, .9) if u > .6 else (0, -.8), (.02 if u < .60 else 1.0 * op + .02), 9, -.4 + .7 * op, .25 * (1 - op) - .15 * op, .9 * (u > .84), .55, .2 * op)
        ln = ease(seg(u, .10, .26))
        z.location = (.82, 5.35, .35)
        h = Vector((-.12 + .06 * math.sin(2.5 * t), 4.90, 1.72))
        MG.location, MG.rotation_euler = h, (0, .25, 0)
        d = h + Vector((.30, 0, -.06)) - Vector(z.location)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (d.x, d.y, d.z, -.3, .2), 1, yaw=-.55 * ln, pitch=.34 * ln, lean=.16 * ln, brows=.6 + .6 * op, blink=lt - 1.3)
        for i, o in enumerate(DS):
            f = (.12 * t + i / 20) % 1
            o.location = (-.25 + .40 * math.sin(2.4 * i + t), 5.0 + .35 * math.cos(2.4 * i), .2 + 1.2 * f)
        bu(T, t, lt, b, -1.60, 5.35, .5, z=.02, look=(.7, -.3), wide=1.0 + .5 * op, brow=.9, nod=.10, tilt=.05 * math.sin(3 * t), arms=(1.6, 1.4), blink=lt - 1.9)
        dolly(ease(u), (-.95, .85, 1.95), (.25, 1.35, 1.10), (-.25, 6, 1.25), (-.30, 6, .92), lerp(23, 27, u), (.05, -.03))
        return {}
    return anim


def s_dry(S, T):
    """The sun alone in a clean sky; under it lies the jelly in a deck chair, with a fan; it gets smaller, wrinkled, sinks with a sigh to a dry leaf; the fan falls; Burghi lifts the leaf: it flutters like a flag."""
    P.air("noon53", 1.8)
    yard(66, (4.8, 15.5), -.3, ((-5.8, 13.5, 1.4, 1),), ((-9, 9, 12.8),))
    SU = K.empty("sun", (1.9, 16, 5.2))
    ball(glow("g_sun", (1, .76, .28), 2.0), SU, (0, 0, 0), .80)
    ry = [K.mesh("ray", [(-.13, 0, 1.0), (.13, 0, 1.0), (0, 0, 1.45)], [(0, 1, 2)], glow("g_sun", (1, .76, .28), 2.0), K.empty("rye", (0, 0, 0), SU), smooth=False) for _ in range(12)]
    CHR = K.empty("dck", (.25, 5.0, 0))
    for q in (-1, 1):
        K.tube("dck", [(-.62, q * .34, .02), (.62, q * .34, .92)], .024, O.WOOD(2), CHR)
        K.tube("dck", [(.42, q * .37, .02), (-.52, q * .37, .52)], .024, O.WOOD(2), CHR)
    K.mesh("dcc", [(-.50 + 1.08 * v, y, .52 + .38 * v - .42 * math.sin(PI * v) * .62) for v in np.linspace(0, 1, 14) for y in (-.33, .33)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(13)], CANV(), CHR).modifiers.new("s", "SOLIDIFY").thickness = .015
    J_ = Jelly(None, 1)
    FN = K.empty("fan", (0, 0, 0))
    for i in range(9):
        a = -1.0 + 2.0 * i / 8
        K.mesh("fan", [(0, 0, 0), (.30 * math.sin(a - .125), -.006 * (i % 2), .30 * math.cos(a - .125)), (.30 * math.sin(a + .125), .006, .30 * math.cos(a + .125))], [(0, 1, 2)], (MUST(), IVOR())[i % 2], FN, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
    DR = [ball(K.pbr("g_rdr", (.62, .74, .60), .05, coat=1., alpha=.45), None, (0, 0, -30), .016) for _ in range(8)]
    b = burghi()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        for i, o in enumerate(ry):
            o.parent.rotation_euler = (0, 2 * PI * i / 12 + .25 * t, 0)
        d = ease(seg(u, .22, .66))
        up = ease(seg(u, .74, .84))
        w = 1 - d
        base = Vector((.18, 4.88, .42))
        lf = Vector((-.62, 4.95, 1.62))
        J_.put(t, base.lerp(lf, up), lerp(1.0, .62, d), w, (0, .5), .8 - .35 * d, lt - 1.1, .1 - .5 * d, .4 + .8 * up, .2 - .9 * d)
        J_.E.rotation_euler = (1.35 * up + .2 * up * math.sin(8 * t), .3 * up * math.sin(7 * t), .3 * up)
        ff = seg(u, .54, .64)
        FN.location = Vector((.62, 4.72, .72)).lerp(Vector((.85, 4.45, .05)), ff) if u > .54 else Vector((.62, 4.72, .72))
        FN.rotation_euler = (1.4 * ff, .35 * math.sin(9 * t) * (1 - d) - .3, 0)
        for i, o in enumerate(DR):
            q = (.7 * t + i / 8) % 1
            o.location = (.18 + .36 * math.sin(2.2 * i), 4.70 + .1 * math.cos(i), .70 + .30 * q) if d < .9 and u < .7 else (0, 0, -30)
            o.scale = (.016 * (1 - q),) * 3
        lk = seg(u, .02, .30)
        bu(T, t, lt, b, -1.15, 5.3, .35, z=.02, look=(.5, .95) if u < .45 else (.6, .2 + .3 * up), wide=1.0 + .3 * d, brow=.6 + .5 * d, nod=-.22 * (u < .45), tilt=.04 * math.sin(3 * t), arms=(1.5 + .75 * up, 1.4 + .9 * math.sin(PI * seg(u, 0, .4))), blink=lt - 2.2)
        dolly(ease(u), (.35, .25, 1.05), (-.25, .95, 1.25), (.05, 6, 1.45), (-.05, 6, 1.12), lerp(21, 24, u), (-.03, .04))
        return {}
    return anim


def s_free(S, T):
    """Ziad stamps a paper and opens a small gate; the dry leaf crawls out on its edge; a glass of water with a straw: gurgle; the glass empties, the jelly grows to a hill and hugs Burghi until only his cook's hat looks out."""
    P.air("jell53", 1.6)
    _hill(67)
    J_ = Jelly(None, 1)
    GL_ = K.empty("wgl", (.42, 4.35, .02))
    V.lathe("wgl", [(0, 0), (.14, 0), (.17, .40), (.16, .40), (.13, .02), (0, .02)], K.pbr("g_jar", (.80, .86, .64), .04, coat=1., alpha=.15), GL_, n=60)
    WT = cyl(K.pbr("g_wtr", (.34, .52, .36), .04, coat=1., alpha=.5), GL_, (0, 0, .19), .140, .33, n=50)
    ST_ = K.tube("str", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3)], .016, RED(), None)
    GT = K.empty("gte", (-1.15, 4.75, 0))
    for q in (0, .62):
        hb(O.WOOD(1), GT, (q, 0, .30), (.025, .03, .30), bevel=.005)
    for z_ in (.14, .32, .50):
        hb(O.WOOD(1), GT, (.31, 0, z_), (.31, .018, .030), bevel=.004)
    for x in (-1.22, -.42):
        cyl(O.WOOD(1), None, (x, 4.78, .35), .05, .75)
    PP = K.empty("ppr", (0, 0, 0))
    hb(L0.PAPR(), PP, (0, 0, 0), (.15, .005, .20), bevel=0)
    ring(RED(), PP, (.02, -.010, -.05), .065, .010, (PI / 2, 0, 0))
    K.tube("chk", [(-.015, -.012, -.05), (.012, -.012, -.08), (.055, -.012, -.02)], .009, RED(), PP)
    z, b = ziad(), burghi()
    keylight(1.3, (0, 1.4, 1.6))

    def anim(t, lt, u):
        GT.rotation_euler = (0, 0, -1.6 * ease(seg(u, .08, .18)))
        cr = ease(seg(u, .16, .34))
        dk = seg(u, .38, .60)
        g = ease(seg(u, .42, .72))
        hg = ease(seg(u, .72, .84))
        w = ease(seg(u, .38, .48))
        s = lerp(.55, 2.45, g)
        x = lerp(-.80, .02, cr) - .55 * hg
        y = lerp(4.9, 4.45, cr) + .9 * g
        J_.put(t, (x, y, .02 + .04 * abs(math.sin(14 * t)) * (0 < cr < 1)), s, w, (.3, .0) if u < .7 else (-.6, .5), .95, lt - 4.6 if u < .9 else 9, .5, .5 + .7 * (g > 0) * (hg < 1), 1.0)
        J_.E.rotation_euler = (0, .25 * math.sin(14 * t) * (0 < cr < 1), 0)
        WT.scale.z = max(1e-3, 1 - dk)
        WT.location.z = .025 + .165 * (1 - dk)
        m = Vector((x + .02, y - .38 * s, .16 * s))
        vis = .37 < u < .72
        A.pts(ST_, [(.42, 4.35, .08), (.40, 4.33, .46), Vector((.40, 4.33, .46)).lerp(m, .5) + Vector((0, -.02, .10)), m] if vis else [(.42, 4.35, .08), (.44, 4.34, .30), (.48, 4.32, .50), (.52, 4.31, .56)])
        z.location = (1.45, 5.35, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.30, -.42, 1.22 + .03 * math.sin(4 * t), -.4, .2), 1, yaw=-.35, pitch=.16 - .12 * g, brows=.7 + .4 * g, blink=lt - 2.0)
        PP.location, PP.rotation_euler = Vector(z.location) + Vector((-.36, -.46, 1.38 + .03 * math.sin(4 * t))), (0, .1, .1)
        sq = hg
        bu(T, t, lt, b, -1.35 + .45 * hg, lerp(5.45, 5.55, hg), .35, z=.02, look=(.6, -.3) if u < .7 else (.6, .3), wide=1.0 + .7 * g, brow=1.0, tilt=.10 * sq * math.sin(5 * t), arms=(1.5 + .9 * sq, 1.4 + .9 * sq), blink=lt - 2.6)
        dolly(ease(u), (-.35, 1.55, .85), (.35, .15, 1.45), (-.15, 6, .62), (.05, 6, 1.02), lerp(25, 23, u), (.04, -.04))
        return {}
    return anim
