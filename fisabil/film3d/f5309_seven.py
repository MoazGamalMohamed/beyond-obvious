"""FILM 53, scene 9: seven pieces

Lines: 0 Z the scholars put seven pieces under the microscope! | 1 B and what did they see? salt and pepper? | 2 Z they saw muscles in three pieces! | 3 B these are for the grill! and where is the rest? | 4 Z two pieces of cartilage... and two of lung! | 5 B what?! this is the worst dish in the world! | 6 Z but it is real meat of an animal! no jelly... and no eggs! | 7 B different pieces... mixed together! who eats like that? | 8 Z an excellent question, cook! who eats everything?"""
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
SOURCES = [(0, 0, "Scientific American"), (2, 2, "Scientific American"), (4, 4, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_chain)), dict(t0=w(1) - .3, f=live(s_lens)), dict(t0=w(2) - .3, f=live(s_strong)), dict(t0=w(3) - .3, f=live(s_grill)),
            dict(t0=w(4) - .3, f=live(s_bounce)), dict(t0=w(5) - .3, f=live(s_dish)), dict(t0=w(6) - .3, f=live(s_podium)), dict(t0=w(7) - .3, f=live(s_mark)),
            dict(t0=w(8) - .3, f=live(s_feather))]


def s_chain(S, T):
    """The big microscope on the table; three scholars pass seven glass plates from hand to hand like firemen their buckets; every plate gets a click; the microscope bends its neck, nods; the plates pile up in Burghi's arms on the other side to a tower that sways."""
    P.air("labo53", 1.6)
    room(0, 8.0)
    table(.15, 5.5, .85, .50, .60)
    SC = Scope()
    fs = [prof(i, .90) for i in range(3)]
    b = burghi()
    GP = []
    for i in range(7):
        e = K.empty("gls", (0, 0, 0))
        hb(K.pbr("g_lns", (.70, .80, .62), .03, coat=1., alpha=.25), e, (0, 0, 0), (.17, .085, .007), bevel=0)
        for q in (-1, 1):
            hb(IVOR(), e, (q * .14, 0, .008), (.03, .08, .002), bevel=0)
        s = steak(3, e, .26)
        s.location, s.rotation_euler = (0, 0, .022), (-PI / 2, 0, i)
        GP.append(e)
    FS = K.mesh("fls", [(0, 0, .14), (.018, 0, .018), (.14, 0, 0), (.018, 0, -.018), (0, 0, -.14), (-.018, 0, -.018), (-.14, 0, 0), (-.018, 0, .018)], [tuple(range(8))], glow("g_fls", (1, .90, .62), 2.0), None, smooth=False)
    keylight(1.4, (0, 1.6, 2.2))
    HX = [(-2.35, 5.75), (-1.62, 5.75), (-.92, 5.75)]

    def anim(t, lt, u):
        k = 7.6 * u
        ps = [Vector((-2.75, 5.35, 1.05)), Vector((-1.98, 5.30, 1.05)), Vector((-1.25, 5.30, 1.05)), Vector((-.55, 5.32, 1.05)), Vector((.15, 5.30, 1.10)), Vector((1.42, 5.15, 1.05))]
        got = 0
        fl = 0
        for i, e in enumerate(GP):
            q = (k - i) * 1.35 + 1.6
            if q <= 0:
                e.location = (0, 0, -30)
                continue
            j = min(4, int(q))
            if q >= 5:
                e.location = Vector((1.42 + .035 * i * math.sin(3 * t), 5.12, 1.02 + .060 * i))
                e.rotation_euler = (0, .03 * math.sin(3 * t), .1 * math.sin(5 * i))
                got += 1
                continue
            f_ = ease(seg(q - j, .35, 1.0))
            e.location = ps[j].lerp(ps[j + 1] if j < 4 else Vector((1.42, 5.12, 1.02 + .060 * i)), f_) + Vector((0, 0, .16 * math.sin(PI * f_)))
            e.rotation_euler = (0, 0, .2 * math.sin(4 * q))
            if j == 4 and f_ <= 0:
                fl = seg(q - 4, 0, .35)
        for i, f in enumerate(fs):
            f.R.location, f.R.rotation_euler = (HX[i][0], HX[i][1], .02 + .02 * abs(math.sin(8 * t + i))), (0, .05 * math.sin(8 * t + i), .15)
            w = math.sin(8 * t + 2 * i)
            f.pose(t, look=(.5 * w, -.4), wide=.95, brow=.5, yaw=.25 * w, blink=lt - 1.4 - .6 * i, a=(.36 + .06 * w, -.36, .98), b=(-.30 + .06 * w, -.36, .98))
        SC.put(t, (.15, 5.75, .60), -.1, 1.0, .25 * math.sin(PI * fl), math.sin(4 * t))
        FS.location, FS.scale, FS.rotation_euler = (.15, 5.15, 1.12), (max(1e-4, 1.6 * math.sin(PI * fl)),) * 3, (0, 2 * fl, 0)
        bu(T, t, lt, b, 1.45, 5.55, -.15, z=.02, look=(-.4, .1 + .1 * got), wide=1.0 + .08 * got, brow=.6 + .06 * got, tilt=-.05 * math.sin(3 * t) * (1 + .15 * got), arms=(1.55, 1.55), blink=lt - 2.6)
        dolly(ease(u), (-.95, .55, 1.75), (.35, .35, 1.55), (-.75, 6, 1.18), (-.10, 6, 1.18), lerp(22, 21, u), (.04, -.04))
        return {}
    return anim


def s_lens(S, T):
    """Seen from the glass plate upwards: a dark tube, at the end a round window with Burghi's huge eyes; a salt cellar shakes, grains fall like boulders; pepper; he sneezes: the picture jumps; on the plate the piece holds a leaf over itself."""
    P.air("spac53", 1.6)
    n, m = 90, 14
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    tb = K.mesh("tub", np.stack([(1.45 + .9 * (1 - v)) * np.cos(a), 6.6 - 3.8 * (1 - v), 1.45 + (1.45 + .9 * (1 - v)) * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("g_tbi", (.060, .046, .024), .45, metal=.4, coat=.4, bump=.3, bscale=9), None)
    tb.modifiers.new("s", "SOLIDIFY").thickness = .05
    for y, r_ in ((6.55, 1.46), (5.6, 1.70), (4.7, 1.92)):
        ring(BRAS(), None, (0, y, 1.45), r_ - .02, .035, (PI / 2, 0, 0))
    hb(glow("g_skl", (.92, .72, .36), .75), None, (0, 10.5, 1.45), (4, .02, 4), bevel=0)
    b = burghi()
    SA = K.empty("slt", (0, 0, 0))
    V.lathe("slt", [(0, 0), (.13, 0), (.15, .05), (.12, .30), (.10, .32), (0, .32)], K.pbr("g_jar", (.80, .86, .64), .04, coat=1., alpha=.15), SA, n=40)
    V.lathe("slt", [(.105, .32), (.09, .40), (.04, .43), (0, .43)], STEEL(), SA, n=40)
    cyl(IVOR(), SA, (0, 0, .12), .11, .20, n=30)
    PE = K.empty("ppr", (0, 0, 0))
    V.lathe("ppr", [(0, 0), (.13, 0), (.15, .05), (.12, .30), (.10, .32), (0, .32)], LEATHER(), PE, n=40)
    V.lathe("ppr", [(.105, .32), (.09, .40), (.04, .43), (0, .43)], STEEL(), PE, n=40)
    r = random.Random(4)
    GR = [(hb(IVOR() if i % 2 else INK(), None, (0, 0, -30), (.030, .030, .030), bevel=.006), r.uniform(-.8, .8), r.random(), r.uniform(3.2, 4.4), i % 2) for i in range(44)]
    SK = steak(3, None, 1.3)
    SK.location, SK.rotation_euler = (.05, 3.55, .55), (-1.0, 0, .2)
    SE = Eyes(None, (.05, 3.18, .66), .62, .09)
    LF = K.mesh("lef", [(0, 0, 0), (.28, 0, .10), (.52, 0, .0), (.28, 0, -.10)], [(0, 1, 2, 3)], K.pbr("g_gb0", (.13, .24, .045), .8), None, smooth=False)
    LF.modifiers.new("s", "SOLIDIFY").thickness = .012
    keylight(.9, (0, 1.4, 1.6))

    def anim(t, lt, u):
        sz = seg(u, .78, .82)
        pre = seg(u, .62, .78)
        j = math.sin(50 * t) * math.exp(-9 * max(0, u - .80)) * (u > .80)
        z_ = -1.35 + .10 * pre
        y = 8.0 - .75 * ease(seg(u, .05, .25)) - .35 * sz * (1 - seg(u, .84, .95))
        bu(T, t, lt, b, .05 * math.sin(1.3 * t), y, 0, z=z_ + 1.15 - .0, look=(.25 * math.sin(2 * t), -.6), wide=1.3 if u < .62 else 1.3 - .9 * pre, brow=.8, nod=.25 - .35 * pre + .5 * sz, tilt=.05 * math.sin(3 * t), arms=(1.9, 1.9), blink=.05 if .77 < u < .86 else lt - 1.2)
        sh = math.sin(22 * t)
        SA.location, SA.rotation_euler = (-.95, 7.2, 2.05 + .06 * sh), (2.5, .2, 0)
        PE.location, PE.rotation_euler = (.98, 7.2, 2.0 - .06 * sh) if u > .34 else (0, 0, -30), (2.5, -.2, 0)
        for i, (o, x, p, y0, s) in enumerate(GR):
            q = (.7 * t + p) % 1
            on = u < .80 and (s or u > .36)
            o.location = Vector((-.95 if s else .98, 7.0, 1.6)).lerp(Vector((x, y0, .38)), q) + Vector((0, 0, .3 * math.sin(PI * q))) if on else (0, 0, -30)
            o.scale = (.018 + .034 * q,) * 3
            o.rotation_euler = (5 * q + i, 4 * q, i)
        SE.put((.1, .9), 1.1 + .3 * (u > .78), lt - 1.7, .9)
        LF.location, LF.rotation_euler = (-.20 + .02 * sh, 3.10, 1.02), (.5, .10 * math.sin(6 * t), 0)
        dolly(ease(u), (.25 + .05 * j, .15, .62), (-.15, .55 + .05 * j, .85), (0, 6, 1.35), (0, 6, 1.48), lerp(24, 27, u), (-.10, .08))
        return {}
    return anim


def _fibres(par, r_=1.3, n=13):
    """Muscle under the glass: a bundle of long striped fibres in a round field."""
    m = K.pbr("g_fib", (.40, .075, .030), .5, coat=.4, bump=.2, bscale=9)
    d = K.pbr("g_fid", (.25, .035, .014), .6)
    F = []
    for i in range(n):
        z_ = -r_ + 2 * r_ * (i + .5) / n
        w = math.sqrt(max(.02, r_ * r_ - z_ * z_))
        o = K.tube("fib", [(-w + 2 * w * k / 8, 0, z_ + .03 * math.sin(k + i)) for k in range(9)], r_ / n * .92, m, par, [.7] + [1] * 7 + [.7])
        for k in range(int(w * 11)):
            ring(d, par, (-w + .09 + k * 2 * (w - .09) / max(1, int(w * 11) - 1), 0, z_ + .03 * math.sin(8 * (k / (w * 11)) + i)), r_ / n * .93, .008, (0, PI / 2, 0))
        F.append(o)
    return F


def s_strong(S, T):
    """A round field of light with striped fibres behind; before it on a stage three pieces with thin arms and big biceps: one lifts a dumb-bell of olives, one bends an iron bar, one shows its back; medals; Ziad measures a biceps with a tape."""
    P.air("labo53", 1.6)
    room(0, 9.4)
    DS = K.empty("dsk", (0, 8.4, 1.75))
    cyl(glow("g_fld", (.96, .72, .38), .7), DS, (0, .10, 0), 1.62, .02, (PI / 2, 0, 0), n=100)
    _fibres(DS, 1.42, 13)
    ring(BRAS(), DS, (0, 0, 0), 1.66, .06, (PI / 2, 0, 0))
    hb(O.WOOD(1), None, (0, 5.9, .16), (2.05, .62, .16), bevel=.03)
    ST_ = []
    mm = MEAT()
    for i, x in enumerate((-1.25, 0, 1.25)):
        E = K.empty("mus", (x, 5.8, .32))
        s = steak((0, 3, 0)[i], E, (1.35, 1.9, 1.25)[i])
        s.location = (0, 0, .58)
        ey = Eyes(E, (0, -.13, .72), .72, .10, brow=INK())
        mo = K.tube("mou", [(-.09, -.145, .50), (0, -.155, .465), (.09, -.145, .50)], .012, INK(), E)
        for q in (-1, 1):
            K.tube("leg", [(q * .10, 0, .32), (q * .12, 0, .16), (q * .12, -.04, .02)], .035, mm, E, [1, 1, 1.3])
            ball(mm, E, (q * .12, -.06, .03), (.06, .09, .035))
        ar = [(q, K.tube("arm", [(0, 0, .1 * k) for k in range(4)], .055, mm, E, [1.1, 1.1, .8, .8]), ball(mm, E, (0, 0, 0), .10), ball(mm, E, (0, 0, 0), .075)) for q in (-1, 1)]
        ring(MUST(), E, (.0, -.17, .36), .05, .016, (PI / 2, 0, 0))
        ST_.append((E, ey, ar, i))
    DB = K.empty("dbl", (0, 0, 0))
    cyl(STEEL(), DB, (0, 0, 0), .018, .62, (0, PI / 2, 0))
    for q in (-1, 1):
        ball(OLIV(), DB, (q * .34, 0, 0), (.15, .13, .13))
        ball(RED(), DB, (q * .485, 0, 0), .035)
    BR = K.tube("bar", [(0, 0, .1 * i) for i in range(7)], .026, STEEL(), None)
    TP = K.tube("tap", [(0, 0, .1 * i) for i in range(16)], .018, MUST(), None)
    z = ziad()
    keylight(1.4, (0, 1.6, 2.2))

    def arms(E, ar, pa, pb, fl):
        for (q, o, bi, ha), p in zip(ar, (pb, pa)):
            s_, p = Vector((q * .24, -.02, .62)), Vector(p)
            el = (s_ + p) / 2 + Vector((q * .14, 0, -.10))
            A.pts(o, [s_, s_.lerp(el, .6), el, p])
            bi.location = s_.lerp(el, .55) + Vector((0, 0, .05))
            k = .070 + .050 * fl
            bi.scale = (k * 1.1, k, k)
            ha.location = p

    def anim(t, lt, u):
        DS.rotation_euler = (0, .10 * math.sin(.7 * t), 0)
        w = .5 + .5 * math.sin(4.5 * t)
        for E, ey, ar, i in ST_:
            E.location.z = .32 + .03 * abs(math.sin(4.5 * t + i))
            E.rotation_euler = (0, .06 * math.sin(4.5 * t + 2 * i), .25 * math.sin(2 * t + i) if i == 2 else 0)
            ey.put((.2 * math.sin(2 * t + i), .2), .8, lt - 1.2 - .7 * i, -.5 + .9 * (i == 2))
            if i == 0:
                h = lerp(.70, 1.42, w)
                arms(E, ar, (.24, -.16, h), (-.24, -.16, h), w)
                DB.location = E.location + Vector((0, -.18, h + .06))
            elif i == 2:
                arms(E, ar, (.42, -.05, 1.12 + .08 * w), (-.42, -.05, 1.12 + .08 * w), w)
            else:
                bd = ease(seg(u, .20, .66))
                arms(E, ar, (.40 - .16 * bd, -.22, .82), (-.40 + .16 * bd, -.22, .82), .4 + .6 * w)
                c = E.location + Vector((0, -.24, .82))
                A.pts(BR, [c + Vector(((.55 - .24 * bd) * q, 0, .36 * bd * (1 - abs(q) ** 1.6) + .02 * math.sin(30 * t) * (0 < bd < 1))) for q in np.linspace(-1, 1, 7)])
        z.location = (2.15, 5.0, .02)
        c = ST_[2][0].location + Vector((.31, -.05, .86))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (c.x - 2.15 + .16, c.y - 5.0 - .06, c.z + .10, -.2, .1), 1, yaw=-.5, pitch=.02, brows=1.0, blink=lt - 2.2)
        A.pts(TP, [c + Vector((.13 * math.cos(.52 * j), .13 * math.sin(.52 * j), .0)) if j < 13 else c + Vector((.13, .0, 0)) + Vector((.02, -.10, -.10)) * (j - 12) for j in range(16)])
        dolly(ease(u), (-.95, .85, 1.35), (.05, 1.15, 1.45), (-.35, 6, 1.18), (.05, 6, 1.22), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_grill(S, T):
    """Burghi at a red ball grill turns the three pieces with a ladle in either hand; he throws one up, it turns twice in the air; smoke; the pieces run away on their thin legs over the edge, one after another; he looks at the empty grate."""
    P.air("yard53", 1.6)
    yard(93, (4.8, 14.5), -.3, ((-5.4, 13.5, 1.4, 1),), ((-9, 1, 12.0),))
    G_ = K.empty("grl", (.15, 5.0, 0))
    V.lathe("grb", [(0, .50), (.30, .56), (.52, .74), (.56, .90), (.54, .90), (.28, .60), (0, .55)], RED(), G_, n=80)
    for i in range(3):
        a = 2 * PI * i / 3 + .5
        K.tube("grg", [(.30 * math.cos(a), .30 * math.sin(a), .60), (.50 * math.cos(a), .50 * math.sin(a), 0)], .026, INK(), G_)
    for i in range(11):
        x = -.48 + .096 * i
        w = math.sqrt(.53 ** 2 - x * x)
        cyl(STEEL(), G_, (x, 0, .90), .009, 2 * w, (PI / 2, 0, 0))
    for i in range(14):
        a = 2.4 * i
        ball(glow("g_col", (1, .30, .05), .9), G_, (.09 * math.sqrt(i) * math.cos(a), .09 * math.sqrt(i) * math.sin(a), .74), (.07, .07, .05))
    LI = K.light("POINT", (.15, 4.9, 1.05), 16, (1, .50, .16), .2)
    PS = []
    for i in range(3):
        E = K.empty("pcs", (0, 0, 0))
        s = steak((0, 3, 0)[i], E, .52)
        ey = Eyes(E, (0, -.06, .05), .34, .045)
        lg = [K.tube("leg", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .014, MEAT(), None, [1, 1, 1.6]) for _ in range(2)]
        PS.append((E, ey, lg))
    b = burghi()
    PF = [Puff(8, (.50, .46, .34), .40, 50 + i) for i in range(4)]
    LD = ladle(None, .9)
    CT = Cat()
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        LI.data.energy = 16 + 5 * math.sin(13 * t)
        for i, p in enumerate(PF):
            p.put((.45 * t + i / 4) % 1, (.15 + .1 * math.sin(2 * i), 5.0, 1.15 + 1.3 * ((.45 * t + i / 4) % 1)), .55, 1.)
        for i, (E, ey, lg) in enumerate(PS):
            r0 = .46 + .10 * i
            run = seg(u, r0, r0 + .34)
            seat = Vector((-.12 + .27 * i, 4.98 - .08 * (i % 2), .945))
            if run <= 0:
                th = seg(u, .12, .32) if i == 1 else 0
                E.location = seat + Vector((0, 0, 1.15 * math.sin(PI * th)))
                E.rotation_euler = (-PI / 2 + 4 * PI * th if th > 0 else -PI / 2 + .1 * math.sin(20 * t + i), 0, .2)
                up = seg(u, r0 - .06, r0)
                if up > 0:
                    E.rotation_euler = (-PI / 2 * (1 - up), 0, 0)
                    E.location = seat + Vector((0, 0, .24 * up))
            else:
                e1 = seg(run, 0, .18)
                if e1 < 1:
                    p = (seat + Vector((0, 0, .24))).lerp(Vector((.90, 4.75, .24)), e1) + Vector((0, 0, .35 * math.sin(PI * e1)))
                else:
                    p = Vector((lerp(.90, 3.9, seg(run, .18, 1)), 4.75 - .5 * seg(run, .18, 1), .24 + .05 * abs(math.sin(24 * t + i))))
                E.location, E.rotation_euler = p, (0, .15 * math.sin(24 * t + i), .5)
            ey.put((.6, .1), 1.3, 9, 1.0)
            c = Vector(E.location)
            for q, o in zip((-1, 1), lg):
                if run > 0 or seg(u, r0 - .06, r0) > .5:
                    s_ = .10 * math.sin(24 * t + i + PI * (q > 0))
                    A.pts(o, [c + Vector((q * .05, 0, -.10)), c + Vector((q * .06 + s_ * .5, 0, -.17)), c + Vector((q * .06 + s_, -.02, -.23 + .04 * max(0, math.cos(24 * t + i + PI * (q > 0)))))])
                else:
                    A.pts(o, [(0, 0, -30), (0, 0, -30.1), (0, 0, -30.2)])
        ls = seg(u, .50, .70)
        bu(T, t, lt, b, -.95, 5.35, .30, z=.02, look=(.6, -.3 + 1.1 * math.sin(PI * seg(u, .12, .32))) if u < .5 else (lerp(.6, .95, ls), -.2), wide=1.0 + .5 * (u > .5), brow=.8 + .4 * (u > .5), tilt=.06 * math.sin(5 * t), arms=(1.7 + .3 * math.sin(6 * t) + .5 * math.sin(PI * seg(u, .08, .2)), 1.7), blink=lt - 1.7)
        LD.location, LD.rotation_euler = (-.42, 4.92, 1.06 + .06 * math.sin(6 * t)), (0, -1.2, 0)
        CT.put(t, (1.75, 5.3, 0), -.45, 1.10, (-.5, .3) if u < .55 else (0, -.7), 1.2, lt - 2.4, .8, 0, .9 * (u < .45), 0, 0)
        dolly(ease(u), (-.55, .75, 1.85), (.55, 1.05, 1.35), (-.25, 6, 1.18), (.35, 6, 1.02), lerp(23, 24, u), (-.04, .04))
        return {}
    return anim


def s_bounce(S, T):
    """Two pieces of cartilage jump on a trampoline like rubber, boing; two pieces of lung, pale sponges, breathe in till they are round as balloons and breathe out with a long whistle: Ziad's hat flies off, comes back."""
    P.air("labo53", 1.6)
    room(4, 8.2)
    cyl(INK(), None, (-1.15, 5.2, .34), .66, .015, n=80)
    TM = K.mesh("trm", np.zeros((40 * 10, 3)), OK.grid(40, 10), K.pbr("g_trm", (.055, .16, .12), .5, coat=.3), None)
    ring(BRAS(), None, (-1.15, 5.2, .42), .70, .035)
    for i in range(6):
        a = 2 * PI * i / 6 + .3
        cyl(BRAS(), None, (-1.15 + .70 * math.cos(a), 5.2 + .70 * math.sin(a), .21), .022, .42)
    cm = K.pbr("g_crl", (.74, .70, .50), .25, coat=.9, sss=.35)
    CA_ = []
    for i in range(2):
        E = K.empty("crl", (0, 0, 0))
        K.tube("crl", [(-.17, 0, -.05), (-.08, 0, .10), (.08, 0, .10), (.17, 0, -.05), (.06, 0, -.10)], .070, cm, E, [.8, 1, 1.1, .9, .6])
        CA_.append((E, Eyes(E, (0, -.075, .06), .50, .065)))
    lm = K.pbr("g_lng", (.40, .15, .070), .75, bump=1.6, bscale=16, col2=(.52, .24, .12), cscale=5)
    LU = []
    cyl(IVOR(), None, (.75, 5.2, .30), .62, .60, n=80, bevel=.03)
    for i in range(2):
        E = K.empty("lng", (.45 + .62 * i, 5.15, .62))
        L_ = K.empty("lnb", (0, 0, 0), E)
        for k, (x, y, z_, r_) in enumerate(((0, 0, .18, .19), (-.10, .02, .10, .13), (.11, .0, .11, .13), (.02, 0, .32, .11), (0, -.06, .12, .15))):
            ball(lm, L_, (x, y, z_), r_)
        K.tube("trc", [(0, 0, .36), (0, 0, .46), (0, -.03, .52)], .040, cm, L_, [1, 1, 1.2])
        LU.append((E, L_, Eyes(E, (0, -.20, .20), .52, .075)))
    z = ziad(hat=False)
    HT = K.empty("hat", (0, 0, 0))
    cap(HT)
    AI = [K.tube("wnd", [(0, 0, .1 * i) for i in range(6)], .010, K.pbr("g_bnd", (.62, .66, .42), .3, alpha=.7), None, [.1, 1, 1, 1, 1, .1]) for _ in range(6)]
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        a, v = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 10))
        dp = 0
        for i, (E, ey) in enumerate(CA_):
            ph = 1.15 * t + .5 * i
            q = ph % 1
            h = 4 * q * (1 - q)
            sq = max(0, 1 - h * 5)
            dp = max(dp, sq)
            E.location = (-1.38 + .46 * i, 5.15, .62 + 1.25 * h - .10 * sq)
            E.rotation_euler = (0, 2 * PI * q * (-1) ** (int(ph) + i), 0)
            E.scale = (1 + .35 * sq, 1, 1 - .35 * sq)
            ey.put((0, .3), 1.1, 9, .9)
        rr = .68 * v
        A.put(TM, np.stack([-1.15 + rr * np.cos(a), 5.2 + rr * np.sin(a), .43 - .14 * dp * (1 - v ** 2)], -1).reshape(-1, 3))
        br = ease(seg(u, .30, .58))
        ou = ease(seg(u, .62, .86))
        k = br * (1 - ou)
        for i, (E, L_, ey) in enumerate(LU):
            s = .85 + .85 * k + .04 * math.sin(4 * t + i)
            L_.scale = (s, s, s * (1 + .1 * k))
            ey.E.location = (0, -.20 * s - .02, .20 * s)
            ey.put((.5, .5) if ou > 0 else (0, .4), .9 + .5 * k, lt - 1.5 - i, .3 + .6 * k)
        z.location = (2.02, 5.5, .02)
        lean = math.sin(PI * seg(u, .62, .90))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35) if lean < .1 else (.22, -.26, 1.62, -1.2, .1), (-.36, -.32, 1.14, -.5, .2), 1, yaw=-.35, pitch=.05 - .15 * lean, lean=-.10 * lean, brows=.8 + .4 * lean, blink=lt - 2.1)
        hp = Vector((2.02, 5.46, 1.84))
        f_ = seg(u, .66, .96)
        HT.location = hp + Vector((1.1 * math.sin(PI * f_) * .8, 0, .7 * math.sin(PI * f_))) if f_ > 0 else hp
        HT.rotation_euler = (0, 2 * PI * f_, 0)
        for i, o in enumerate(AI):
            if .62 < u < .88:
                q = (2.2 * t + i / 6) % 1
                A.pts(o, [(.8 + 2.2 * q + .12 * j, 5.0, 1.40 + .14 * (i - 2) + .04 * math.sin(6 * q + j)) for j in range(6)])
            else:
                A.pts(o, [(0, 0, -30 - .1 * j) for j in range(6)])
        dolly(ease(u), (-.75, .65, 1.45), (.45, .95, 1.55), (-.45, 6, 1.20), (.35, 6, 1.18), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_dish(S, T):
    """Burghi serves the cat a dish of all seven pieces under a fly cover with a sprig of parsley; she looks; sniffs; one paw, very slowly, pushes the plate to the edge: it falls; then the glass; then the parsley, eye in eye with him."""
    P.air("kitc53", 1.6)
    room(4, 7.4)
    rtable((.25, 5.0, 0), .72, .62)
    b = burghi()
    CT = Cat()
    cyl(O.WOOD(1), None, (.42, 5.95, .28), .26, .56, n=50)
    PL = plate(None, 1.0)
    PC = [steak(3 if i % 3 else 0, PL, .42) for i in range(7)]
    for i, o in enumerate(PC):
        a = 2 * PI * i / 6
        o.location = (.13 * math.cos(a) * (i < 6), .11 * math.sin(a) * (i < 6), .06 + .045 * (i == 6))
        o.rotation_euler = (-PI / 2 + .25, .2, i)
    GL_ = glass(None, 1.0)
    PA = K.empty("prs", (0, 0, 0))
    K.tube("prs", [(0, 0, 0), (.0, 0, .10)], .008, GRASS(), PA)
    for i in range(6):
        ball(GRASS(), PA, (.040 * math.cos(i), .040 * math.sin(i), .12 + .02 * (i % 2)), .032)
    SH = [hb(IVOR(), None, (0, 0, -30), (.07, .05, .006), bevel=0) for _ in range(8)]
    keylight(1.4, (0, 1.5, 1.8))

    def anim(t, lt, u):
        dn = ease(seg(u, .02, .12))
        hz = .625
        def fall(p, a, side=-1):
            q = seg(u, a, a + .10)
            f_ = seg(u, a + .09, a + .19)
            v = Vector(p) + Vector((side * (.62 if side < 0 else .70) * ease(q), -.0, 0))
            v = v + Vector((side * .25 * f_, -.1 * f_, -1.2 * f_ * f_))
            return v, f_
        p, f1 = fall((.05, 4.82, hz + .45 * (1 - dn)), .36)
        PL.location, PL.rotation_euler = p if f1 < 1 else (0, 0, -30), (0, -1.6 * f1, 0)
        for i, o in enumerate(SH):
            q = seg(u, .55, .70)
            a = 2 * PI * i / 8
            o.location = (-.85 + .5 * math.cos(a) * q, 4.72 + .3 * math.sin(a) * q, .03 + .5 * q * (1 - q)) if q > 0 else (0, 0, -30)
            o.rotation_euler = (3 * q * i, 2 * q, a)
        p2, f2 = fall((.55, 4.85, hz), .62, 1)
        GL_.location, GL_.rotation_euler = p2 if f2 < 1 else (0, 0, -30), (0, 1.6 * f2, 0)
        p3, f3 = fall((.25, 4.66, hz), .80)
        PA.location, PA.rotation_euler = p3 if f3 < 1 else (-.75, 4.5, .04), (0, -1.2 * f3, 0)
        nd = math.sin(PI * seg(u, .16, .30))
        CT.put(t, (.42, 5.95, .56), -.05, 1.30, (-.2, -.7 * nd) if u < .34 else (-.75, .35), .85 if u < .34 else .55, lt - 1.0 if u < .34 else 9, .1 - .7 * (u > .34), .35 * nd, 0, .1, -.1 if u < .34 else -.35)
        sh = seg(u, .40, .50)
        bu(T, t, lt, b, -1.10, 5.45, .45, z=.02, look=(.7, -.1) if u < .45 else (.3, -.8) if u < .62 else (.8, .1), wide=1.0 + .6 * sh, brow=.6 + .5 * sh, tilt=.04 * math.sin(3 * t), arms=(1.6 + .8 * sh, 1.4 + .9 * sh), blink=lt - 2.0)
        dolly(ease(u), (-.45, .95, 1.75), (.35, 1.35, 1.45), (-.15, 6, 1.22), (-.05, 6, 1.18), lerp(24, 27, u), (.04, -.04))
        return {}
    return anim


def s_podium(S, T):
    """A stage with three trapdoors: the jelly, the frog, the chop; Ziad pulls the first lever: the jelly waves and drops, a happy splash; the second: the frog jumps down herself; a spotlight stays on the chop, which begins to sweat."""
    P.air("spac53", 1.7)
    room(0, 8.6, floor=True)
    hb(O.WOOD(1), None, (-.35, 5.9, .28), (1.85, .62, .28), bevel=.03)
    X = (-1.55, -.35, .85)
    TD = []
    for x in X:
        hb(INK(), None, (x, 5.85, .558), (.42, .40, .004), bevel=0)
        e = K.empty("tdr", (x - .40, 5.85, .568))
        hb(O.WOOD(2), e, (.40, 0, 0), (.40, .38, .010), bevel=.004)
        TD.append(e)
        cyl(glow("g_blb", (1, .80, .40), 1.6), None, (x, 5.26, .40), .06, .03, (PI / 2, 0, 0), n=30)
    cm = K.pbr("g_crt", (.42, .10, .028), .8, bump=.4, bscale=30)
    n, m = 120, 6
    v, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    K.mesh("crt", np.stack([-3.1 + 5.5 * v, 7.0 + .10 * np.sin(70 * v), .0 + 3.6 * a], -1).reshape(-1, 3), OK.grid(n, m), cm, None)
    J_ = Jelly(None, 1)
    F = frog(None, 1.3, 0)
    CP = K.empty("chp", (X[2], 5.8, .57))
    s = steak(0, CP, 1.5)
    s.location = (0, 0, .42)
    ce = Eyes(CP, (0, -.13, .50), .85, .12, brow=INK())
    SW = [ball(K.pbr("g_rdr", (.62, .74, .60), .05, coat=1., alpha=.45), CP, (0, 0, -30), .025) for _ in range(7)]
    LV = []
    for i in range(3):
        e = K.empty("lvr", (1.62 + .20 * i, 5.15, .72))
        cyl(BRAS(), e, (0, 0, .15), .016, .30)
        ball((GRASS(), OLIV(), RED())[i], e, (0, 0, .33), .048)
        LV.append(e)
    hb(PETR(), None, (1.82, 5.18, .36), (.36, .13, .36), bevel=.03)
    LI = K.light("SPOT", (.85, 4.7, 4.2), 0, (1, .82, .50), .12)
    LI.data.spot_size, LI.data.spot_blend = .42, .4
    LI.rotation_euler = (.28, 0, 0)
    DR = [ball(K.pbr("g_jlf", (.20, .30, .040), .3, coat=.6), None, (0, 0, -30), .05) for _ in range(9)]
    z = ziad()
    keylight(1.3, (0, 1.6, 2.0))

    def anim(t, lt, u):
        a = (.38, .66)
        for i, e in enumerate(TD):
            o_ = ease(seg(u, a[i], a[i] + .04)) * (1 - ease(seg(u, a[i] + .16, a[i] + .22))) if i < 2 else 0
            e.rotation_euler = (0, 1.5 * o_, 0)
        for i, e in enumerate(LV):
            e.rotation_euler = (-.5 + 1.0 * (ease(seg(u, a[i] - .06, a[i])) if i < 2 else 0), 0, 0)
        f1 = seg(u, a[0] + .02, a[0] + .13)
        J_.put(t, (X[0], 5.75, .575 - 1.5 * f1 * f1), .95 if f1 < 1 else 1e-3, 1., (0, 0) if u < .34 else (.3, .8), .9 + .4 * (f1 > 0), lt - 1.3, .8, .6 + f1, 1.0)
        for i, o in enumerate(DR):
            q = seg(u, a[0] + .11, a[0] + .24)
            an = PI * (i + .5) / 9
            o.location = (X[0] + .55 * math.cos(an) * q, 5.6, .60 + 1.1 * math.sin(an) * q - 1.7 * q * q) if 0 < q < 1 else (0, 0, -30)
        f2 = seg(u, a[1] + .0, a[1] + .14)
        F[0].location = (X[1], 5.75, .57 + 1.6 * f2 - 3.4 * f2 * f2) if f2 < 1 else (0, 0, -30)
        F[1].put((-.7, -.2) if .40 < u < .56 else (.6, .2), 1.1, lt - 2.2, .4)
        _v = .5 + .5 * math.sin(6 * t)
        F[2].scale = (.02 + .08 * _v,) * 3
        sp = ease(seg(u, .80, .86))
        LI.data.energy = 330 * sp
        CP.rotation_euler = (0, .03 * math.sin(28 * t) * sp, 0)
        ce.put((-.8, 0) if u < .80 else (.4 * math.sin(6 * t), .3), .9 + .5 * sp, lt - 3.3 if u < .8 else 9, .2 + .9 * sp)
        for i, o in enumerate(SW):
            q = (1.4 * t + i / 7) % 1
            o.location = ((-1) ** i * (.22 + .20 * q), -.12, .75 + .25 * q - .7 * q * q) if sp > .3 else (0, 0, -30)
        z.location = (1.95, 5.62, .02)
        k = 0 if u < .52 else 1
        pu = ease(seg(u, a[k] - .06, a[k])) if u < .74 else 0
        h = Vector((1.62 + .20 * k, 5.15 - .30 * (pu - .5) * 1, 1.02)) - Vector(z.location)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h.x, h.y, h.z + .02, -.2, .1), 1, yaw=-.45, pitch=.08, brows=.7, blink=lt - 1.9)
        dolly(ease(u), (-.55, .55, 1.75), (.35, .95, 1.45), (-.15, 6, 1.22), (.35, 6, 1.15), lerp(22, 24, ease(seg(u, .6, 1))), (-.04, .04))
        return {}
    return anim


def s_mark(S, T):
    """A cork wall in the kitchen; Burghi throws the seven pieces like darts, each lands with a pin: six make a bow, the seventh a dot below: a question mark of meat; he takes a step back, tilts his head; the cat takes the dot."""
    P.air("labo53", 1.6)
    room(3, 7.4)
    hb(O.WOOD(1), None, (.55, 7.0, 1.72), (1.30, .05, 1.22), bevel=.03)
    hb(K.pbr("g_crk", (.52, .34, .15), .9, bump=1.2, bscale=40), None, (.55, 6.94, 1.72), (1.20, .02, 1.12), bevel=0)
    pts = [(.42, .52), (.16, .86), (-.24, .78), (-.36, .40), (-.12, .08), (.0, -.28), (.0, -.78)]
    SK = [steak((0, 3, 1, 3, 0, 3, 3)[i], None, (.72, .85, .62, .85, .70, .85, .80)[i]) for i in range(7)]
    PI_ = [ball(BRAS(), None, (0, 0, -30), .040) for _ in range(7)]
    b = burghi()
    CT = Cat()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        n = 0
        for i, o in enumerate(SK):
            q = seg(u, .05 + .085 * i, .11 + .085 * i)
            d = Vector((.55 + pts[i][0], 6.86, 1.72 + pts[i][1]))
            s0 = Vector((-.50, 5.15, 1.45))
            o.location = s0.lerp(d, q) + Vector((0, 0, .25 * math.sin(PI * q))) if q > 0 else (0, 0, -30)
            w = math.sin(40 * (u - (.11 + .085 * i)) * 6) * math.exp(-40 * max(0, u - (.11 + .085 * i))) if q >= 1 else 0
            o.rotation_euler = (0, (1 - q) * 9 + .25 * w + .25 * math.sin(2 * i), 0)
            PI_[i].location = d + Vector((0, -.09, .05)) if q >= 1 else (0, 0, -30)
            n += q >= 1
        tk = ease(seg(u, .84, .94))
        jp = math.sin(PI * seg(u, .78, .90))
        cx, cz = 1.05 + .0 * tk, .0 + .55 * jp
        if u > .82:
            SK[6].location = Vector((.55, 6.86, .94)).lerp(Vector((1.02, 5.72, .95)), tk)
            PI_[6].location = (.55, 6.77, .99 - .0) if u < .84 else (0, 0, -30)
        CT.put(t, (lerp(1.65, 1.05, seg(u, .74, .84)), lerp(5.6, 6.1, seg(u, .74, .84)), cz), .2 if u > .9 else 2.6 if u > .74 else -.5, 1.15, (-.4, .6) if u < .74 else (0, .1), 1.1, lt - 2.2, .7, -.1, .8 * (u > .92), 0, 0)
        st = ease(seg(u, .66, .74))
        th = math.sin(PI * ((u - .02) / .085 % 1)) * (u < .64)
        bu(T, t, lt, b, -.85 - .15 * st, 5.35 - .1 * st, .75 * (1 - st) + .6 * st, z=.02, look=(.7, .3), wide=1.0 + .3 * st, brow=.2 + .9 * st, tilt=.10 * st + .22 * st * math.sin(1.8 * t), arms=(1.6 + .8 * th, 1.4), blink=lt - 1.8)
        dolly(ease(u), (-.65, 1.15, 1.55), (.35, .75, 1.65), (.0, 6, 1.35), (.10, 6, 1.40), lerp(25, 24, u), (.04, -.04))
        return {}
    return anim


def s_feather(S, T):
    """Evening before the farmhouse; Ziad, Burghi and the cat look at each other in turn: who eats everything? they all look at Burghi; then a big shadow glides over the meadow and all three; a dark feather comes down, turns, and lands on his nose."""
    P.air("dusk53", 1.7)
    yard(99, (4.4, 13.5), -.3, ((-5.4, 13.0, 1.5, 1),), ((-9, 1, 11.6),))
    z, b = ziad(), burghi()
    CT = Cat()
    FL_ = Flyer(None, "shd", face=False)
    FT = K.empty("fea", (0, 0, 0))
    K.tube("fsh", [(0, 0, -.26), (.02, 0, 0), (0, 0, .24)], .008, IVOR(), FT)
    n, m = 24, 7
    a, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m))
    w = .085 * np.sin(PI * np.clip(a * .92 + .05, 0, 1)) ** .6
    K.mesh("fea", np.stack([v * w + .02 * np.sin(PI * a), .02 * v ** 2, -.18 + .44 * a - .05 * np.abs(v)], -1).reshape(-1, 3), OK.grid(n, m), FEA(1), FT).modifiers.new("s", "SOLIDIFY").thickness = .004
    keylight(1.2, (0, 1.5, 1.7))

    def anim(t, lt, u):
        k = 0 if u < .22 else 1 if u < .40 else 2
        zl = (-.55, .35, -.55)[k]
        up = ease(seg(u, .56, .64))
        z.location = (1.15, 5.2, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.26, -.30, 1.42, -1.1, .2) if up < .5 else (-.30, -.24, 1.74, -1.2, .1), 1, yaw=zl * (1 - up), pitch=.10 * (1 - up) - .22 * up, brows=.6 + .5 * up, blink=lt - 1.6)
        fl = seg(u, .66, .92)
        bu(T, t, lt, b, -.85, 5.2, .25, z=.02, look=((.7, .1), (.5, -.5), (.0, .1))[k] if up < .5 else (.0, .9 - .8 * fl), wide=1.0 + .5 * (k == 2), brow=.4 + .7 * (k == 2), tilt=.05 * math.sin(3 * t), nod=-.15 * up * (1 - fl), arms=(1.4 + .4 * (k == 2) * (1 - up), 1.4 + .4 * (k == 2) * (1 - up)), blink=lt - 2.5)
        CT.put(t, (.15, 4.75, 0), 0, 1.20, ((.6, .6), (-.6, .6), (-.7, .7))[k] if up < .5 else (0, .95), 1.0 + .3 * up, lt - 2.0, .3 + .5 * up, -.2 * up, 0, .2, ((.3), (-.3), (-.3))[k] * (1 - up))
        q = seg(u, .46, .72)
        FL_.put(t, (lerp(-5.5, 5.0, q), 4.4, 4.7) if 0 < q < 1 else (0, 0, -40), (0, 0, PI / 2), 1.7, .12, 0)
        s = 1 - fl
        x = -.86 + .75 * s * math.sin(7 * fl)
        FT.location = (x, 4.72 - .0, lerp(3.4, 1.60, fl)) if fl > 0 else (0, 0, -30)
        FT.rotation_euler = (.3, 1.2 * math.cos(7 * fl) * s + 1.45 * fl, .2) if fl < 1 else (.3, 1.45 + .05 * math.sin(5 * t), .2)
        dolly(ease(u), (-.35, 1.05, .75), (.25, 1.35, 1.35), (.05, 6, 1.28), (-.05, 6, 1.12), lerp(23, 26, u), (-.04, .04))
        return {}
    return anim
