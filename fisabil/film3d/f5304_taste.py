"""FILM 53, scene 4: who tasted it?

Lines: 0 Z and now a strange question: who tasted this meat? | 1 B nobody! who eats something that fell on the ground? | 2 Z two men tasted it! they said: lamb... or deer! | 3 B just like that?! without salt or bread? | 4 Z and a hunter said: no! this is bear meat! | 5 B lamb... deer... bear! this is a zoo! | 6 Z as for the cat... she ate and did not ask! | 7 B she had been waiting for this day all her life! | 8 Z do not do as they did! we do not eat what we do not know!"""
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
SOURCES = [(2, 2, "Scientific American"), (4, 4, "Mental Floss"), (6, 6, "Atlas Obscura")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_dome)), dict(t0=w(1) - .3, f=live(s_worm)), dict(t0=w(2) - .3, f=live(s_two)), dict(t0=w(3) - .3, f=live(s_salt)),
            dict(t0=w(4) - .3, f=live(s_bear)), dict(t0=w(5) - .3, f=live(s_carousel)), dict(t0=w(6) - .3, f=live(s_belt)), dict(t0=w(7) - .3, f=live(s_wait)),
            dict(t0=w(8) - .3, f=live(s_bin))]


def s_dome(S, T):
    """A silver dome on a barrel in the evening sun; Ziad lifts it with two fingers: light on all faces; a small flake with a blade of grass and a beetle; Burghi, Mrs. Crouch and the boy bend over it, bend back."""
    P.air("porc53", 1.75)
    yard(41, (4.6, 14), -.3, ((-5.6, 13.5, 1.4, 1),), ((-9, 2, 11.5),))
    V.lathe("brl", [(0, 0), (.36, 0), (.42, .36), (.36, .74), (0, .74)], O.WOOD(1), None, n=70).location = (0, 4.75, 0)
    for z_ in (.12, .62):
        ring(BRAS(), None, (0, 4.75, z_), .392, .014)
    PL = plate(None, 1.15)
    PL.location = (0, 4.75, .745)
    DM = K.empty("dom", (0, 0, 0))
    V.lathe("dom", [(.31, 0), (.30, .02), (.285, .10), (.22, .21), (.10, .27), (0, .28)], STEEL(), DM, n=80)
    ball(BRAS(), DM, (0, 0, .315), .040)
    SK = steak(3, None, .75)
    SK.location, SK.rotation_euler = (0, 4.75, .80), (-1.35, 0, .2)
    K.tube("gbl", [(.05, 4.70, .82), (.08, 4.69, .92), (.16, 4.68, .97)], .008, K.pbr("g_gb0", (.13, .24, .045), .8), None, [1, 1, .3])
    BT = K.empty("btl", (0, 0, 0))
    ball(K.pbr("g_btl", (.045, .17, .10), .2, coat=1.), BT, (0, 0, .018), (.024, .034, .018))
    LI = K.light("POINT", (0, 4.6, 1.0), 0, (1, .80, .44), .2)
    z, b, f, g = ziad(), burghi(), crouch(1.0), grandson(.84)
    keylight(1.2, (0, 1.6, 1.9))

    def anim(t, lt, u):
        o = ease(seg(u, .22, .38))
        DM.location, DM.rotation_euler = Vector((0, 4.75, .75)).lerp(Vector((.12, 4.80, 1.50)), o), (0, -.25 * o, 0)
        LI.data.energy = 42 * o * (1 - .5 * seg(u, .5, .7))
        bd, bk = ease(seg(u, .40, .52)), ease(seg(u, .64, .72))
        z.location = (.85, 5.45, .02)
        h2 = Vector(DM.location) + Vector((.02, -.05, .34)) - Vector(z.location)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h2.x, h2.y, h2.z, -.8, .2), 1, yaw=-.35, pitch=.10 + .1 * bd, lean=.10 * bd - .10 * bk, brows=.9, blink=lt - 2.2)
        bu(T, t, lt, b, -.95, 5.10, .5, z=.02, look=(.5, -.6), wide=1.2 + .4 * bd, brow=1.0, tilt=.04 * math.sin(3 * t), nod=.18 * bd - .26 * bk, arms=(1.5, 1.4), blink=lt - 2.7)
        f.R.location, f.R.rotation_euler = (-1.85, 5.9, 0), (.12 * bd - .16 * bk, 0, .3)
        f.pose(t, look=(.6, -.5), wide=1 + .4 * bk, brow=.8, blink=lt - 1.7)
        g.R.location, g.R.rotation_euler = (1.95, 5.2, 0), (.12 * bd - .16 * bk, 0, -.4)
        g.pose(t, look=(-.7, -.1), wide=1 + .4 * bk, brow=.8, blink=lt - 3.1)
        w = seg(u, .54, 1.0)
        BT.location, BT.rotation_euler = (lerp(.05, .29, w), 4.66 - .04 * w, .825 - .02 * w), (0, .2 * math.sin(30 * t), 0)
        dolly(ease(u), (-.35, 1.15, 1.65), (.25, 1.75, 1.45), (.0, 6, 1.0), (.0, 6, .98), lerp(23, 27, u), (-.04, .04))
        return {}
    return anim


def s_worm(S, T):
    """Nobody! says Burghi with folded arms; behind him out of a hole comes a worm with a napkin, takes a flake, tastes, thinks, waves to the kitchen: three more holes open, three worms; when Burghi turns round there is nothing but holes."""
    P.air("noon53", 1.6)
    h = yard(42, None, 0, ((-5.4, 12.5, 1.4, 2), (6.2, 14, 1.5, 1), (2.6, 18, 1.7, 2)), ((-4, 5, 13),))
    b = burghi()
    wm = K.pbr("g_wrm", (.50, .235, .10), .45, coat=.5, bump=.4, bscale=30)
    so = K.pbr("g_soi", (.16, .090, .040), .95, bump=1.2, bscale=20)
    WM = []
    r = random.Random(2)
    for i, x in enumerate((-.95, .95, 1.75, -1.75)):
        y = 3.9 + .28 * (i % 2)
        for j in range(12):
            a = 2 * PI * j / 12
            ball(so, None, (x + .15 * math.cos(a), y + .13 * math.sin(a), .045), r.uniform(.045, .07))
        cyl(INK(), None, (x, y, .045), .12, .012, n=30)
        tb = K.tube("wrm", [(0, 0, .1 * k) for k in range(6)], .062, wm, None, [1.1, 1.1, 1.05, 1.0, 1.05, .9])
        E = K.empty("wmh", (0, 0, 0))
        ball(wm, E, (0, 0, 0), (.075, .075, .085))
        e = Eyes(E, (0, -.060, .035), .42, .10)
        nk = K.mesh("nap", [(-.075, -.066, -.045), (.075, -.066, -.045), (0, -.085, -.20)], [(0, 1, 2)], IVOR(), E, smooth=False)
        nk.modifiers.new("s", "SOLIDIFY").thickness = .008
        SK = steak(3, None, .62)
        WM.append((x, y, tb, E, e, SK, i))
    keylight(1.4, (0, 1.4, 1.6))

    def anim(t, lt, u):
        tr = ease(seg(u, .80, .88))
        bu(T, t, lt, b, .05, 5.0, .05 + .0 * tr, z=.02, look=(.1 * math.sin(2 * t), .1) if u < .8 else (0, -.9), wide=1.0 + .6 * tr, brow=-.5 if u < .8 else 1.2, tilt=.04 * math.sin(3 * t), nod=.10 * tr, arms=(1.15, 1.15) if u < .8 else (2.1, 2.1), blink=lt - 1.7)
        for x, y, tb, E, e, SK, i in WM:
            a0 = .06 if i == 0 else .42 + .05 * i
            up = ease(seg(u, a0, a0 + .10)) * (1 - ease(seg(u, .72, .79)))
            H_ = .62 * up
            px = Vector((x + (.30 if x < 0 else -.30), y - .14, .09))
            bd = ease(seg(u, a0 + .10, a0 + .17)) * (1 - ease(seg(u, a0 + .18, a0 + .26)))
            tip = Vector((x + .05 * math.sin(4 * t + i), y, .02 + H_)).lerp(px + Vector((0, .02, .10)), bd)
            A.pts(tb, [Vector((x, y, -.3)).lerp(tip, q) + Vector((.05 * math.sin(6 * q + 4 * t + i) * up, 0, .16 * bd * math.sin(PI * q))) for q in np.linspace(0, 1, 6)])
            E.location = tip if up > .02 else (0, 0, -30)
            E.rotation_euler = (.6 * bd, .15 * math.sin(4 * t + i), .5 * (0 if x > 0 else 1) * (.30 < u < .44))
            e.put((0, 0) if u < .5 else (-.6 if x > 0 else .6, .3), 1.0, lt - 1.2 - i, .4)
            tk = seg(u, a0 + .15, a0 + .17)
            SK.location = px if tk <= 0 else tip + Vector((0, -.10, -.02)) if up > .02 else (0, 0, -30)
            SK.rotation_euler = (-PI / 2, 0, i) if tk <= 0 else (0, .2 * math.sin(12 * t), 0)
        dolly(ease(u), (.45, .75, .75), (-.35, .95, 1.15), (.05, 5, .75), (0, 5, .80), lerp(23, 25, u), (.04, -.04))
        return {}
    return anim


def s_two(S, T):
    """Two gentlemen at one table, one knife each, one chew in time; over the round one rises a bubble with a lamb, over the long one a bubble with a deer; the bubbles push each other; the lamb bleats, the deer looks down its nose."""
    P.air("yard53", 1.6)
    yard(43, (-4.8, 14.5), .3, ((5.4, 13.5, 1.4, 2),), ((.4, 9, 12.5),))
    rtable((0, 4.9, 0), .74, .66)
    fs = [taster(0, .98), taster(1, .98)]
    PP = []
    for q in (-1, 1):
        p = plate(None, .85)
        p.location = (q * .36, 4.75, .665)
        s = steak(3, None, .62)
        s.location, s.rotation_euler = (q * .36, 4.75, .705), (-PI / 2, 0, q)
        PP.append(s)
    FK = [fork(None, .34) for _ in range(2)]
    BT = [steak(3, None, .22) for _ in range(2)]
    bm = K.pbr("g_thk", (.84, .76, .54), .9, emit=(.9, .78, .5), es=.10)
    BB = []
    for i, q in enumerate((-1, 1)):
        E = K.empty("tbb", (0, 0, 0))
        r = random.Random(i)
        for j in range(13):
            a = 2 * PI * j / 13
            ball(bm, E, (.60 * math.cos(a), .20, .46 * math.sin(a)), (.24, .10, .22))
        ball(bm, E, (0, .22, 0), (.66, .09, .52))
        PF = [ball(bm, None, (0, 0, -30), .06 + .035 * k) for k in range(2)]
        if i == 0:
            A_, ey = sheep(E, .62)
        else:
            A_, _, ey = deer(E, .60)
        A_.location = (0, -.06, -.42 if i == 0 else -.46)
        BB.append((E, PF, A_, ey, q))
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        ch = .5 + .5 * math.sin(9 * t)
        for i, f in enumerate(fs):
            q = -1 if i == 0 else 1
            f.R.location, f.R.rotation_euler = (q * .98, 5.15, .02), (0, 0, -q * .35)
            bt = math.sin(PI * seg(u, .02, .20))
            f.pose(t, look=(-q * .2, -.4) if u < .34 else (-q * .1, .8) if u < .62 else (-q * .9, .3), wide=.95, brow=.4 + .4 * (u > .3) - 1.0 * (u > .72), talk=.6 * ch * (.18 < u < .34), nod=.04 * math.sin(9 * t), blink=lt - 1.9 - i, a=(.30, -.36, .66 + .40 * bt) if i == 0 else (.34, -.20, .60), b=(-.30, -.36, .66 + .40 * bt) if i == 1 else (-.34, -.20, .60))
            hd = Vector(f.R.location) + .98 * (Matrix.Rotation(-q * .35, 3, "Z") @ Vector((.30 if i == 0 else -.30, -.40, .72 + .40 * bt)))
            FK[i].location, FK[i].rotation_euler = hd + Vector((0, 0, .10)), (0, -q * -.4, 0)
            BT[i].location = hd + Vector((-q * -.06, 0, .27)) if .03 < u < .16 else (0, 0, -30)
        for E, PF, A_, ey, q in BB:
            k = ease(seg(u, .30 if q < 0 else .46, .42 if q < 0 else .58))
            push = .10 * math.sin(11 * t) * seg(u, .70, .76)
            E.location, E.scale = (q * 1.02 + push, 5.5, 2.42 + .03 * math.sin(2 * t + q)), (max(1e-3, k),) * 3
            ey.put((-q * .8, 0) if u > .62 else (0, 0), .9, lt - 2.0 - q, .1 if q < 0 else -.7)
            for j, p in enumerate(PF):
                p.location = (q * (1.02 - .01 * j), 5.2, 1.68 + .12 * j) if k > .2 + .3 * j else (0, 0, -30)
        dolly(ease(u), (-.35, .75, 1.55), (.35, .65, 1.75), (0, 6, 1.35), (0, 6, 1.58), lerp(25, 22, u), (-.04, .04))
        return {}
    return anim


def s_salt(S, T):
    """Like that, raw?! Burghi races round the table: a salt mill as tall as he is, a loaf like a pillow, a candle, a flower, a pepper cloud; then he stands to attention with a napkin over his arm; the long gentleman sneezes, everything is on the floor."""
    P.air("yard53", 1.6)
    yard(44, (4.8, 14.5), -.3, ((-5.4, 13.5, 1.4, 1),), ((-9, .4, 12.5),))
    rtable((.25, 5.0, 0), .66, .66)
    f = taster(1, .98)
    b = burghi()
    PL = plate(None, .85)
    ML = K.empty("mil", (0, 0, 0))
    V.lathe("mil", [(0, 0), (.13, 0), (.14, .05), (.075, .22), (.095, .40), (.12, .46), (.12, .52), (.055, .58), (.085, .68), (.06, .76), (0, .78)], LEATHER(), ML, n=50)
    ball(BRAS(), ML, (0, 0, .80), .030)
    LF = K.empty("lof", (0, 0, 0))
    bd = K.pbr("g_brd2", (.70, .46, .18), .85, bump=.8, bscale=30)
    ball(bd, LF, (0, 0, .13), (.34, .16, .14))
    for i in range(4):
        K.tube("lof", [(-.21 + .13 * i, -.10, .20), (-.17 + .13 * i, .0, .275), (-.13 + .13 * i, .09, .23)], .018, FAT(), LF, [.4, 1, .4])
    CN = K.empty("cnd", (0, 0, 0))
    cyl(IVOR(), CN, (0, 0, .17), .035, .26)
    cyl(BRAS(), CN, (0, 0, .025), .09, .03, n=40)
    FL_ = Flames([(0, 0, .30, .10)], 3, CN)
    SK = steak(3, None, .62)
    PF = Puff(18, (.30, .24, .13), .55, 7)
    PF2 = Puff(16, (.62, .55, .36), .5, 8)
    keylight(1.4, (0, 1.6, 2.0))

    def anim(t, lt, u):
        FL_.put(t, 1 if u < .80 else 0)
        k = seg(u, .0, .56)
        a = -2.2 - 2 * PI * 1.5 * k
        x, y = .25 + 1.35 * math.cos(a), 5.05 + .85 * math.sin(a)
        run = k < 1
        sn = seg(u, .78, .82)
        bw = ease(sn)
        bu(T, t, lt, b, x, y, .3 * (1 - run) + (a + PI) * 0 + .5 * math.cos(a) * run, z=.02 + .05 * abs(math.sin(14 * t)) * run - .02, look=(-.7 * math.cos(a), -.1) if run else (.8, .3), wide=1.3 + .4 * bw, brow=1.0, tilt=-.15 * math.sin(a) * run - .15 * bw, arms=(1.9, 1.9 + .4 * math.sin(14 * t) * run), blink=lt - 2.8)
        f.R.location = (.95, 5.62, .02)
        pre = seg(u, .60, .78)
        f.pose(t, look=(-.4 * math.cos(a), -.2) if run else (0, .8 * pre), wide=1.0 + .4 * run, brow=.8, nod=-.25 * pre * (1 - bw) + .35 * bw * (1 - seg(u, .84, .92)), talk=.8 * bw, blink=.05 if .74 < u < .88 else 9, a=(.36, -.15, .62), b=(-.36, -.15, .62))
        IT = ((PL, (.25, 4.92, .665), 0), (SK, (.25, 4.92, .705), 0), (ML, (-.18, 5.15, .665), .12), (LF, (.55, 5.28, .665), .24), (CN, (.68, 4.90, .665), .36))
        for i, (o, p, a0) in enumerate(IT):
            q = 1 if a0 == 0 else ease(seg(u, a0, a0 + .07))
            v = Vector((x, y - .1, 1.1)).lerp(Vector(p), q) + Vector((0, 0, .3 * math.sin(PI * q))) if q > 0 else Vector((0, 0, -30))
            rz = (0, 0, 0)
            e = seg(u, .80, .98)
            if e > 0 and i:
                s = (-1.3, -1.8, -1.2, -2.1)[i - 1]
                v = v + Vector((s * e, -.6 * e - .1 * i, .9 * e - 2.6 * e * e))
                v.z = max(.08, v.z)
                rz = (2 * e, -4 * e * (1 + .2 * i), e)
            o.location, o.rotation_euler = v, rz if i != 1 or e > 0 else (-PI / 2, 0, 0)
        PF.put(seg(u, .44, .72), (.35, 4.9, 1.15), .9, 1.2)
        PF2.put(seg(u, .79, 1.02), (.0, 4.9, 1.2), 1.5, 1.0)
        dolly(ease(u), (-.55, .55, 1.85), (.25, .85, 1.50), (.10, 6, 1.0), (-.05, 6, 1.02), lerp(23, 24, u), (.05, -.05))
        return {}
    return anim


def s_bear(S, T):
    """The trapper chews and lifts a finger: bear! Behind him a shadow grows: a real bear, two heads taller, looks over his shoulder, smells the piece, is very much offended, takes it out of his hand, taps the finger down again."""
    P.air("dusk53", 1.85)
    h = meadow(-.03, 45)
    for i, x in enumerate((-6.5, -4.3, -2.9, 2.8, 4.4, 6.6)):
        tree((x, 9.5 + 2 * (i % 3), 0), 1.5 + .3 * (i % 2), i)
    f = trapper(.98)
    E, H, ey, J, R_ = bear(None, 1.18)
    SK = steak(0, None, .55)
    b = burghi()
    keylight(1.35, (0, 1.6, 1.9))

    def anim(t, lt, u):
        c = ease(seg(u, .20, .46))
        f.R.location = (-.10, 4.85, .02)
        see = ease(seg(u, .64, .70))
        fg = ease(seg(u, .08, .16)) * (1 - ease(seg(u, .84, .92)))
        f.pose(t, look=(0, .1) if u < .64 else (0, .95), wide=.9 + .7 * see, brow=.3 + .9 * see, nod=-.18 * see, talk=.4 * abs(math.sin(8 * t)) * (u < .2), blink=lt - 1.3, a=(.34 + .10 * fg, -.22, .62 + .72 * fg), b=(-.38, -.36, .88))
        E.location = (.05, lerp(8.2, 5.65, c), .02 + .05 * abs(math.sin(8 * t)) * (0 < c < 1))
        sm = seg(u, .48, .62)
        H.location, H.rotation_euler = (-.10 * see, -.05 - .22 * ease(sm), 1.50 - .05 * ease(sm)), (.30 * ease(sm), .08 * math.sin(16 * t) * (0 < sm < 1), .12)
        ey.put((-.3, -.7) if u < .74 else (-.2, -.5), .85 + .25 * (sm > 0), lt - 2.4, .2 if u < .62 else -1.0)
        J.scale = (.07, .035, .012 + .03 * see)
        tk = ease(seg(u, .68, .76))
        hb2 = (Vector(f.R.location) + .98 * Vector((-.38, -.40, .98)))
        up = ease(seg(u, .76, .84))
        pw = Vector((-.72, 5.20, 1.05)).lerp(hb2 + Vector((-.02, .10, .10)), tk).lerp(Vector((-.95, 5.15, 1.85)), up)
        tp = Vector((.75, 5.20, 1.0)).lerp(Vector((.36, 4.80, 1.62)), ease(seg(u, .80, .86)) * (1 - ease(seg(u, .92, .98))))
        inv = lambda p: tuple((p - Vector(E.location)) / 1.18)
        bear_arms(R_, inv(tp), inv(pw))
        SK.location = hb2 + Vector((0, -.04, .12)) if up <= 0 and tk < 1 else pw + Vector((0, -.18, .10))
        SK.rotation_euler = (0, .2, .1)
        bu(T, t, lt, b, -2.05, 5.6, .5, z=.02 - .0, look=(.6, .2 + .5 * c), wide=1.2 + .5 * (u > .4), brow=1.0, tilt=.05 * math.sin((3 if u < .4 else 24) * t) * (1 if u < .4 else .5), arms=(1.6, 1.5), blink=lt - 3)
        dolly(ease(u), (.45, .85, 1.35), (-.25, .55, 1.25), (0, 6, 1.10), (0, 6, 1.42), lerp(27, 23, u), (.03, -.04))
        return {}
    return anim


def s_carousel(S, T):
    """A merry-go-round: lamb, deer, bear on brass poles go up and down under a striped roof; Burghi sells the tickets; the cat rides the bear; the round gentleman wants to get off."""
    P.air("noon53", 1.7)
    meadow(-.03, 46)
    tree((-7, 14, 0), 1.6, 2)
    tree((7.4, 15, 0), 1.6, 1)
    C_ = K.empty("car", (.3, 7.2, 0))
    cyl(O.WOOD(1), C_, (0, 0, .14), 1.95, .16, n=90, bevel=.02)
    ring(BRAS(), C_, (0, 0, .15), 1.95, .035)
    cyl(PETR(), C_, (0, 0, 1.45), .26, 2.5, n=60)
    n, m = 96, 8
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n + 1), np.linspace(0, 1, m))
    rr, zz = 2.15 * v + .02, 3.45 - .85 * v ** .8
    o = K.mesh("rof", np.stack([rr * np.cos(a), rr * np.sin(a), zz], -1).reshape(-1, 3), OK.grid(n + 1, m), MUST(), C_)
    o.data.materials.append(K.pbr("g_rf2", (.045, .20, .165), .55, coat=.3))
    for p in o.data.polygons:
        p.material_index = int((p.index % n) / (n / 16)) % 2
    for i in range(16):
        q = 2 * PI * (i + .5) / 16
        ball(IVOR(), C_, (2.15 * math.cos(q), 2.15 * math.sin(q), 2.56), (.20, .20, .11))
        ball(glow("g_blb", (1, .80, .40), 1.6), C_, (2.10 * math.cos(q + .2), 2.10 * math.sin(q + .2), 2.68), .045)
    ball(BRAS(), C_, (0, 0, 3.52), .11)
    s_, _e1 = sheep(C_, .95)
    d_, _h, _e2 = deer(C_, .95)
    br, _h2, _e3, _j, R_ = bear(C_, .72)
    bear_arms(R_, (.62, -.25, .75), (-.62, -.25, .75))
    AN = [(s_, _e1, 0), (d_, _e2, 2 * PI / 3), (br, _e3, 4 * PI / 3)]
    PO = [cyl(BRAS(), C_, (0, 0, 1.4), .030, 2.4) for _ in AN]
    CT = Cat()
    f = taster(0, .74)
    f.R.parent = C_
    b = burghi()
    TK = [hb(MUST(), None, (0, 0, -30), (.075, .004, .045), bevel=.002) for _ in range(5)]
    keylight(1.5, (0, 1.6, 2.4))

    def anim(t, lt, u):
        w = .95 * t
        C_.rotation_euler.z = w
        for (E, ey, p), po in zip(AN, PO):
            c, s = math.cos(p), math.sin(p)
            E.location = (1.35 * c, 1.35 * s, .32 + .16 * math.sin(3 * t + p))
            E.rotation_euler = (0, 0, p + PI)
            po.location = (1.35 * c * 1.02, 1.35 * s * 1.02, 1.4)
            ey.put((.3 * math.sin(3 * t + p), .1), 1.0 + .3 * (p > 3), lt - 1.5 - p, .3)
        p = 4 * PI / 3
        B_ = C_.location + Matrix.Rotation(w, 3, "Z") @ Vector((1.35 * math.cos(p), 1.35 * math.sin(p), 0))
        CT.put(t, (B_.x, B_.y, 1.62 + .16 * math.sin(3 * t + p)), w + p + PI, .72, (0, .2), 1.1, lt - 2.4, .8, 0, 0, .3)
        f.R.location, f.R.rotation_euler = (1.55 * math.cos(PI / 3), 1.55 * math.sin(PI / 3), .24), (0, 0, PI / 3 + PI / 2)
        f.pose(t, look=(.5 * math.sin(4 * t), .2), wide=1.4, brow=1.2, talk=.5, a=(.40, -.1, 1.15 + .1 * math.sin(9 * t)), b=(-.40, -.1, 1.15 - .1 * math.sin(9 * t)))
        bu(T, t, lt, b, -1.95, 4.85, .3, z=.02, look=(.2, .1), wide=1.3, brow=1.0, tilt=.06 * math.sin(4 * t), arms=(1.6, 2.2 + .3 * math.sin(8 * t)), blink=lt - 2.0)
        for i, o in enumerate(TK):
            e = (1.1 * t + i / 5) % 1
            o.location, o.rotation_euler = (-1.55 + 1.1 * e, 4.55 - .2 * e, 1.15 + .75 * math.sin(PI * e) - .5 * e), (4 * e + i, 5 * e, i)
        dolly(ease(u), (-.75, -.15, 1.15), (.65, .25, 1.95), (.05, 7, 1.62), (.0, 7, 1.55), lerp(20, 21, u), (-.05, .05))
        return {}
    return anim


def s_belt(S, T):
    """The cat sits at a small table with a napkin; a plank comes from the left like a belt in a restaurant and brings piece after piece; chomp, chomp; her belly grows; she wipes her mouth; without looking she pulls the next one nearer with a paw."""
    P.air("yard53", 1.6)
    yard(47, (4.4, 13), -.3, ((-5.4, 13.5, 1.4, 1),), ((-9, 1.6, 10.8),))
    CT = Cat()
    NK = K.mesh("nap", [(-.13, 0, .06), (.13, 0, .06), (0, -.05, -.17)], [(0, 1, 2)], K.pbr("g_npk", (.60, .16, .045), .9), None, smooth=False)
    NK.modifiers.new("s", "SOLIDIFY").thickness = .012
    for q in (4.18, 4.62):
        hb(O.WOOD(1), None, (-1.3, q, .66), (2.6, .025, .05), bevel=.01)
    BL = hb(K.pbr("g_blt", (.10, .072, .040), .8, bump=.6, bscale=20), None, (-1.3, 4.4, .66), (2.55, .20, .014), bevel=.004)
    RO = [cyl(BRAS(), None, (-3.6 + .5 * i, 4.4, .60), .045, .42, (PI / 2, 0, 0), n=20) for i in range(10)]
    for x in (-3.0, -.9, 1.1):
        hb(O.WOOD(1), None, (x, 4.4, .30), (.05, .20, .30), bevel=.01)
    n = 9
    SK = [steak((3, 0, 3, 1, 3, 2)[i % 6], None, .70) for i in range(n)]
    CR = [ball(MEAT(), None, (0, 0, -30), .018) for _ in range(10)]
    cyl(O.WOOD(2), None, (.62, 5.15, .32), .30, .64, n=50)
    z, b = ziad(), burghi()
    keylight(1.4, (0, 1.4, 1.7))

    def anim(t, lt, u):
        k = 6.2 * u
        ph = k % 1
        bt = ease(seg(ph, .55, .72)) * (1 - ease(seg(ph, .80, .98)))
        CT.put(t, (.62, 5.12, .64), -.12, 1.35, (-.5, -.5) if bt < .5 else (0, -.6), 1.1, .05 if .72 < ph < .86 else 9, -.1, .30 * bt, .9 * (ph > .82), 1.15 * u, -.25)
        NK.location = (.60, 4.84, 1.13 - .16 * bt)
        for i, o in enumerate(SK):
            q = k - i + 2.2
            x = -3.4 + 1.25 * q if q > 0 else -30
            if x < .30:
                o.location, o.rotation_euler = (x, 4.4, .70), (-PI / 2, 0, i)
            else:
                e = min(1, (x - .30) / .30)
                o.location = Vector((.30, 4.4, .72)).lerp(Vector((.55, 4.68, 1.22)), e) if e < 1 else (0, 0, -30)
                o.rotation_euler = (-PI / 2 + 1.4 * e, 0, i)
        for i, o in enumerate(CR):
            e = seg(ph, .74, 1.0)
            a = 2 * PI * i / 10
            o.location = Vector((.58, 4.70, 1.20)) + Vector((.45 * math.cos(a) * e, -.15 * e, .25 * math.sin(a) * e + .2 * e - .9 * e * e)) if 0 < e < 1 else (0, 0, -30)
        for o in RO:
            o.rotation_euler = (PI / 2, 9 * t, 0)
        z.location = (2.15, 5.8, .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.16, -.36, 1.30, -.6, .1), 1, yaw=-.45, pitch=.10, brows=1.2, blink=lt - 2.0)
        bu(T, t, lt, b, -1.65, 5.9, .4, z=.02, look=(.8 * math.sin(2 * PI * k / 2), -.4), wide=1.4, brow=1.1, tilt=.05 * math.sin(3 * t), arms=(1.5, 1.4), blink=lt - 2.6)
        dolly(ease(u), (-.95, .85, 1.45), (.55, 1.05, 1.55), (-.35, 5.5, 1.05), (.35, 5.5, 1.10), lerp(23, 27, u), (-.04, .04))
        return {}
    return anim


def s_wait(S, T):
    """The story of a cat in five seconds: on the porch step with a plate before her she looks up at the sky; sun, moon, sun, moon run over; leaves fall, buttercups grow; she gets a small grey beard; then: one flake, slowly, onto the plate; a tear."""
    P.air("porc53", 1.7)
    h = meadow(-.03, 48)
    farmhouse((-3.2, 8.4, 0), 1.35, .18)
    hb(O.WOOD(1), None, (.10, 5.6, .12), (1.1, .55, .12), bevel=.02)
    CT = Cat()
    PL = plate(None, .80)
    PL.location = (.10, 4.95, .242)
    SK = steak(3, None, .72)
    BR = [K.tube("cbr", [(0, 0, 0), (0, -.01, -.06), (.01 * i, 0, -.14)], .014, K.pbr("g_grb", (.62, .58, .46), .95), CT.H, [1, .8, .2]) for i in (-2, -1, 0, 1, 2)]
    for i, o in enumerate(BR):
        o.location = (.022 * (i - 2), -.125, -.075)
    SU = ball(glow("g_sun", (1, .76, .28), 2.0), None, (0, 0, -30), .62)
    MO = ball(K.pbr("g_mon", (.80, .76, .56), .8, emit=(.9, .86, .62), es=.9), None, (0, 0, -30), .46)
    r = random.Random(3)
    LV = [(hb(K.pbr("g_lf%d" % (i % 3), ((.62, .26, .04), (.50, .38, .06), (.40, .12, .03))[i % 3], .8), None, (0, 0, -30), (.050, .004, .030), bevel=.002), r.uniform(-3.4, 3.4), r.uniform(4.2, 8), r.random(), r.uniform(0, 6)) for i in range(26)]
    FW = [(K.empty("flw", (r.uniform(-3, 3), r.uniform(3.6, 5.0), 0)), r.random()) for _ in range(18)]
    for E, _ in FW:
        K.tube("flw", [(0, 0, 0), (.01, 0, .16)], .008, K.pbr("g_gb0", (.13, .24, .045), .8), E)
        ball(MUST(), E, (.01, 0, .18), (.045, .045, .024))
    TR = ball(K.pbr("g_drw", (.70, .84, .70), .05, coat=1., alpha=.6), None, (0, 0, -30), .02)
    keylight(1.3, (0, 1.6, 1.7))

    def anim(t, lt, u):
        k = seg(u, .0, .60)
        d = 4.0 * k
        for o, f0 in ((SU, 0), (MO, .5)):
            q = (d + f0) % 1
            a = PI * (q * 1.3 - .15)
            o.location = (-6.4 * math.cos(a), 17, -.6 + 6.0 * math.sin(a)) if k < 1 or o is SU else (0, 0, -30)
        if k >= 1:
            SU.location = (3.9, 17, 3.8)
        age = seg(u, .30, .60)
        for o in BR:
            o.scale = (1, 1, max(1e-3, age))
        gt = seg(u, .66, .80)
        CT.put(t, (.10, 5.55, .24), .0, 1.35, (0, .95) if u < .68 else (0, .95 - 1.6 * gt), .9 + .7 * (u > .64), lt - 1.1 if u < .6 else 9, .3 + .7 * (u > .64), -.12 * (u < .66) + .25 * (gt >= 1), .0, 0, .06 * math.sin(2 * t))
        SK.location = (.10 + .30 * math.sin(6 * gt) * (1 - gt), 4.95, lerp(3.4, .28, gt)) if gt > 0 else (0, 0, -30)
        SK.rotation_euler = (-PI / 2 + .8 * math.sin(7 * gt) * (1 - gt), 0, 2 * gt)
        for o, x, y, p, w in LV:
            e = (seg(u, .16, .52) * 1.6 - p * .6)
            o.location = (x + .5 * math.sin(5 * e + w), y, lerp(3.6, .05, e)) if 0 < e < 1 else (0, 0, -30)
            o.rotation_euler = (5 * e + w, 3 * e, w)
        for E, p in FW:
            E.scale = (max(1e-3, ease(seg(u, .34 + .16 * p, .50 + .16 * p))),) * 3
        tr = seg(u, .84, 1.0)
        TR.location = (.215, 5.55 - .235, .24 + 1.35 * (.50 + .02) - .20 * tr) if tr > 0 else (0, 0, -30)
        TR.scale = (.022, .018, .030)
        dolly(ease(u), (.55, .55, .85), (.10, 1.75, 1.05), (-.10, 6, 1.45), (.10, 6, .98), lerp(21, 30, ease(seg(u, .4, 1))), (.03, -.03))
        return {}
    return anim


def s_bin(S, T):
    """Before a board with a picture (an open mouth, a question mark, a red slash) stands Ziad; Burghi has more and more behind his back: the flake, a toadstool, a shiny battery, a sock; Ziad holds out a bin without looking; clang, clang; at the end Burghi puts himself in."""
    P.air("noon53", 1.6)
    yard(49, None, 0, ((-5.6, 13, 1.4, 1), (5.8, 14, 1.5, 2)), ((-9, 9, 12),))
    BO = K.empty("bor", (.15, 6.1, 1.62))
    hb(O.WOOD(1), BO, (0, .02, 0), (.98, .03, .72), bevel=.02)
    hb(K.pbr("g_blb2", (.050, .115, .080), .85), BO, (0, -.014, 0), (.91, .012, .65), bevel=.01)
    for q in (-1, 1):
        hb(O.WOOD(1), BO, (q * .7, .05, -1.15), (.045, .03, .50), bevel=.01)
    ck = K.pbr("g_chk", (.80, .74, .54), .95)
    ring(ck, BO, (0, -.034, 0), .46, .022, (PI / 2, 0, 0))
    K.tube("bmo", [(-.20, -.036, -.10), (0, -.036, -.21), (.20, -.036, -.10), (.0, -.036, -.055), (-.20, -.036, -.10)], .014, ck, BO)
    s = steak(3, BO, .58)
    s.location = (.0, -.045, .17)
    K.tube("bsl", [(-.33, -.060, .33), (.33, -.060, -.33)], .030, RED(), BO)
    z, b = ziad(), burghi()
    BN = K.empty("bin", (0, 0, 0))
    V.lathe("bin", [(0, .0), (.24, .0), (.31, .56), (.33, .57), (.31, .585), (.29, .56), (.22, .02), (0, .02)], STEEL(), BN, n=70)
    for z_ in (.18, .36):
        ring(STEEL(), BN, (0, 0, z_), .245 + .13 * z_, .010)
    IT = [steak(0, None, .72)]
    M_ = K.empty("tds", (0, 0, 0))
    cyl(IVOR(), M_, (0, 0, .0), .055, .22)
    V.lathe("tds", [(.19, .08), (.17, .16), (.09, .23), (0, .25), (0, .09)], RED(), M_, n=50)
    for i in range(6):
        ball(IVOR(), M_, (.12 * math.cos(1.05 * i), .12 * math.sin(1.05 * i), .195), .022)
    IT.append(M_)
    BA = K.empty("bat", (0, 0, 0))
    cyl(BRAS(), BA, (0, 0, .02), .070, .22, n=40)
    cyl(INK(), BA, (0, 0, -.05), .0715, .10, n=40)
    cyl(STEEL(), BA, (0, 0, .145), .026, .03, n=30)
    IT.append(BA)
    SO = K.empty("soc", (0, 0, 0))
    K.tube("soc", [(0, 0, .18), (0, 0, .0), (.02, 0, -.10), (.14, 0, -.13)], .068, K.pbr("g_soc", (.50, .32, .07), .95, bump=1., bscale=40), SO, [1.1, 1, 1.1, .8])
    IT.append(SO)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        z.location = (1.45, 5.1, .02)
        n = [seg(u, .10 + .16 * i, .24 + .16 * i) for i in range(4)]
        pu = sum(math.sin(PI * q) for q in n)
        lp = seg(u, .80, .92)
        BN.location, BN.rotation_euler = (.72, 4.65, .02 + .02 * abs(math.sin(40 * t)) * any(.9 < q < 1 for q in n)), (0, .10 * math.sin(40 * u) * (lp >= 1) * math.exp(-20 * (u - .92)), 0)
        zi(T, t, z, (.34, -.30, 1.36 + .03 * math.sin(6 * t), -.4, .1), (-.52, -.36, .72, .1, .1), 1, yaw=-.05, pitch=.02, brows=.7, blink=lt - 1.9)
        xb = lerp(-.75, .72, ease(lp))
        bu(T, t, lt, b, xb, lerp(4.8, 4.66, lp), .35 * (1 - lp), z=.02 + 1.15 * math.sin(PI * lp) + .10 * (lp >= 1), look=(.6, .3) if pu < .3 else (.8, -.2), wide=1.2, brow=.9 if u < .78 else -.2, tilt=.05 * math.sin(3 * t), arms=(1.6 + .7 * min(1, pu), 1.3), blink=lt - 2.4)
        M0_ = b.matrix_basis
        for i, o in enumerate(IT):
            q = n[i]
            back = Vector((-1.25, 4.75, .95))
            if q <= 0:
                o.location = back + Vector((.10 * (i - 1.5), .25, .12 * i - .1)) if i > 0 or u < .1 else (0, 0, -30)
            elif q < 1:
                a = min(1, q / .45)
                c = seg(q, .45, 1)
                p1 = Vector((-.25, 4.35, 1.05))
                o.location = back.lerp(p1, ease(a)) if c <= 0 else p1.lerp(Vector((.72, 4.65, .45)), c) + Vector((0, 0, .75 * math.sin(PI * c)))
            else:
                o.location = (0, 0, -30)
            o.rotation_euler = (0, 6 * seg(q, .45, 1), .2)
        dolly(ease(u), (.45, .55, 1.65), (-.15, 1.05, 1.45), (.25, 6, 1.18), (.30, 6, 1.12), lerp(23, 26, u), (.04, -.04))
        return {}
    return anim
