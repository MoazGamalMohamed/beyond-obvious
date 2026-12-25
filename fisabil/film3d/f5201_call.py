"""FILM 52, scene 1: somebody calls the fire brigade.

Lines: 0 B Ziad! the telephone! a big fire! | 1 Z come on! we are firemen! where? | 2 B in the desert of Turkmenistan! very far! | 3 Z and when did it begin? an hour ago? | 4 B no, chief... about fifty years ago! | 5 Z what?! a fire for fifty years?! | 6 B and nobody has called us before today! | 7 Z bring the bucket and the ladder! we put it out before supper! | 8 B one bucket is enough! it cannot be a big fire!"""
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
    from firehole import Blaze, Camel, Engine, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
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
SOURCES = [(2, 2, "National Geographic"), (4, 4, "Popular Science")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ring)), dict(t0=w(1) - .3, f=live(s_slide)), dict(t0=w(2) - .3, f=live(s_map)), dict(t0=w(3) - .3, f=live(s_watch)),
            dict(t0=w(4) - .3, f=live(s_leaves)), dict(t0=w(5) - .3, f=live(s_what)), dict(t0=w(6) - .3, f=live(s_web)), dict(t0=w(7) - .3, f=live(s_ladder)),
            dict(t0=w(8) - .3, f=live(s_drive))]


def s_ring(S, T):
    """The red telephone rings so hard that the table hops across the tiles; cups fly; Burghi wakes in a hammock hung between two hooks, falls out, rolls and catches the receiver in the air."""
    P.air("stat52", 1.45)
    station(pole=(3.2, 6.6))
    TB = K.empty("tbl", (0, 0, 0))
    hb(O.WOOD(1), TB, (0, 0, .72), (.55, .36, .03), bevel=.01)
    for x in (-.46, .46):
        for y in (-.28, .28):
            cyl(O.WOOD(1), TB, (x, y, .36), .03, .70, n=16)
    E, R_ = phone(TB, (0, 0, .755), 1.5)
    CP = [cyl(c, None, (0, 0, -9), .055, .10, n=30) for c in (IVOR(), MUST(), PETR())]
    X, Y = np.meshgrid(np.linspace(-1, 1, 30), np.linspace(-1, 1, 10))
    HM = K.mesh("hmk", np.zeros((300, 3)), OK.grid(30, 10), K.pbr("f_hmk", (.55, .36, .10), .95, bump=.8, bscale=50, col2=(.13, .22, .13), cscale=6), None)
    RP_ = [K.tube("hrp", [(q * 1.25 - 1.95, 6.6, 1.62), (q * 1.75 - 1.95, 7.5, 2.0)], .012, LEATHER(), None) for q in (-1, 1)]
    del RP_
    b = burghi()
    keylight(1.45, (0, 2.0, 1.7))

    def anim(t, lt, u):
        r = 1 if u > .12 else 0
        hp = abs(math.sin(11 * t)) * r * (1 - ease(seg(u, .60, .66)))
        tx = lerp(1.75, .72, seg(u, .12, .60))
        TB.location, TB.rotation_euler = (tx, 5.6, .13 * hp), (0, .07 * math.sin(11 * t) * r * (u < .6), .05 * math.sin(7 * t) * r * (u < .6))
        dn = seg(u, .60, .70)
        R_.location = (0, 0, .20 + .14 * hp) if u < .70 else (0, 0, -30)
        R_.rotation_euler = (0, .3 * math.sin(23 * t) * r, 0)
        for i, o in enumerate(CP):
            e = seg(u, .18 + .13 * i, .42 + .13 * i)
            o.location = (tx - .35 + .2 * i - .7 * e, 5.45 - .4 * e, .81 + 1.1 * e - 2.0 * e * e) if e < 1 else (0, 0, -9)
            o.rotation_euler = (9 * e, 7 * e * (i - 1), 0)
        wk = seg(u, .20, .34)                                      # he wakes, the hammock swings, he falls out and rolls
        fl = seg(u, .40, .52)
        ro = ease(seg(u, .52, .66))
        sw = .10 * math.sin(3 * t) + .25 * math.sin(13 * t) * (0 < wk < 1)
        sg = .55 if fl == 0 else .30 + .3 * math.sin(20 * t) * math.exp(-9 * fl) * .3
        A.put(HM, np.stack([-1.95 + 1.25 * X, 6.6 + .30 * Y * (1 - .5 * X * X) + sw * (1 - X * X), 1.62 - sg * (1 - X * X) + .12 * Y * Y], -1).reshape(-1, 3))
        if fl == 0:
            p, rt = (-1.95, 6.5 + sw, .95), 1.45
        else:
            p, rt = (lerp(-1.75, -.30, ro), lerp(6.4, 5.3, max(fl, ro)), lerp(.95, .30, fl ** 2) * (1 - ro) + .02 * ro + .30 * math.sin(PI * ro)), lerp(1.45, 2 * PI, ro)
        bu(T, t, lt, b, p[0], p[1], .35 * ro, z=p[2], look=(.7, .3), wide=.3 + 1.2 * wk, brow=1.0, arms=(1.7 + .6 * dn, 1.6 + .8 * (0 < fl < 1)), blink=.05 if wk < .5 else 9)
        b.rotation_euler = (0, rt if ro < 1 else 0, .35 * ro)
        dolly(ease(u), (-.65, .75, 1.55), (.20, 1.35, 1.45), (-.45, 6, 1.10), (.12, 6, 1.18), lerp(26, 31, u), (-.05, .04))
        return {}
    return anim


def s_slide(S, T):
    """The hole in the ceiling from below: Ziad comes down the pole turning, one boot falls first, then the helmet lands on the head with a little hop."""
    P.air("stat52", 1.4)
    station(pole=(.35, 5.6))
    z = B0.ziad()
    BT = [K.empty("bot", (0, 0, 0)) for _ in range(2)]
    for E in BT:
        V.lathe("bot", [(.10, .02), (.105, .10), (.085, .20), (.10, .36), (.09, .36), (.075, .22)], K.pbr("f_blk", (.030, .028, .020), .6), E, n=40)
        ball(K.pbr("f_blk", (.030, .028, .020), .6), E, (0, -.10, .065), (.085, .14, .065))
        ring(MUST(), E, (0, 0, .355), .095, .014)
    b = burghi()
    CR = [cyl(LEATHER(), None, (0, 0, -9), .05, .02, n=20) for _ in range(1)]
    del CR
    DS = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -9), .05), 2 * PI * i / 12) for i in range(12)]
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        q = seg(u, .10, .46)
        ld = max(0, u - .46) * 8
        sq = .10 * math.exp(-3 * ld) * math.sin(9 * ld) * (u > .46)
        a = lerp(-2 * PI, 0, ease(seg(u, .10, .50)))
        zz = lerp(3.5, .02, q ** 1.3)
        st = ease(seg(u, .56, .68))
        z.location = (.35 + .20 * math.sin(a) - .42 * st, 5.6 - .24 * math.cos(a) - .25 * st, zz - abs(sq) * .3)
        z.rotation_euler = (0, 0, a)
        if u < .5:
            zi(T, t, z, (.16, -.26, 1.62, -1.2, .2), (-.14, -.26, 1.38, -1.1, .2), 1, brows=1.1, blink=9)
        else:
            zi(T, t, z, (lerp(.16, .30, st), lerp(-.26, -.34, st), lerp(1.62, 1.35, st) + .05 * math.sin(5 * t), lerp(-1.2, -.5, st), .4), (lerp(-.14, -.30, st), -.19, lerp(1.38, .98, st), lerp(-1.1, 1.05, st), .3), 1, yaw=.12 * math.sin(2 * t), brows=1.0, lean=.03, blink=lt - 2.4)
        for i, E in enumerate(BT):
            e = seg(u, .02 + .10 * i, .15 + .10 * i)
            bn = seg(u, .15 + .10 * i, .24 + .10 * i)
            E.location = (-.55 + .42 * i, 5.0, lerp(3.6, .0, e ** 2) + .25 * math.sin(PI * bn))
            E.rotation_euler = (0, (1 - e) * 2.4 * (-1) ** i, .3 - .6 * i)
        for o, k in DS:
            e = seg(u, .46, .62)
            o.location = (.35 + (.2 + .9 * e) * math.cos(k), 5.35 + (.2 + .6 * e) * math.sin(k), .08 + .15 * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.05 + .09 * e * (1 - e) * 2,) * 3
        c = abs(math.sin(8 * t))
        bu(T, t, lt, b, -1.85, 5.7, .45, z=.02 + .06 * c, look=(.6, .9 - 1.0 * q), wide=1.3, brow=1.0, tilt=.08 * math.sin(8 * t), arms=(2.3, 1.9), blink=lt - 1.6)
        k = ease(seg(u, .0, .55))
        cam((lerp(.9, -.35, k), lerp(1.6, .9, k), lerp(.45, 1.45, k)), (lerp(.2, -.35, k), 5.8, lerp(2.7, 1.22, k)), lerp(20, 25, k), roll=lerp(.10, -.03, k))
        return {}
    return anim


def s_map(S, T):
    """Burghi lets go of a rolled map: it rolls over the table, over the floor, out of the door and over the dunes to a little flame at the very end; the camera chases the roll."""
    P.air("dawn52", 1.5)
    h = dunes(.0, 11, (3.5, 40), (-16, 16), .10)
    pm = K.pbr("f_map", (.70, .58, .34), .9, bump=.3, bscale=40, col2=(.60, .46, .22), cscale=1.4)
    n, m = 90, 8
    X, V_ = np.meshgrid(np.linspace(-.80, .80, m), np.linspace(0, 1, n))
    MP = K.mesh("map", np.zeros((n * m, 3)), OK.grid(m, n), pm, None)
    RL_ = K.empty("rol", (0, 0, 0))
    cyl(pm, RL_, (0, 0, 0), .20, 1.62, (0, PI / 2, 0), n=50)
    for q in (-1, 1):
        cyl(O.WOOD(2), RL_, (q * .90, 0, 0), .06, .22, (0, PI / 2, 0), n=30)
    DT = [hb(S0.TOM(), None, (0, 0, -9), (.055, .13, .006), bevel=0) for _ in range(26)]
    PL_ = [palm(None, (x, y, 0), 1.6, .1, i) for i, (x, y) in enumerate(((-2.6, 10), (2.9, 13), (-3.2, 18)))]
    del PL_
    C1 = Camel()
    FL = Flames([(0, 30, .2, 2.4), (-.7, 30.1, .2, 1.5), (.7, 30.1, .2, 1.6)], 2)
    LG = K.light("POINT", (0, 26.5, 1.6), 300, (1, .5, .15), .5)
    b = burghi()
    keylight(1.3, (0, 1.9, 1.8))

    def yy(q):
        return 4.3 + 24.5 * q ** 1.25

    def anim(t, lt, u):
        q = max(.004, ease(seg(u, .10, .86)))
        Y = yy(q * V_)
        A.put(MP, np.stack([X * (1 + .01 * np.sin(9 * V_)), Y, h(X * 0, Y) + .10 + .02 * np.sin(3 * Y)], -1).reshape(-1, 3))
        ye = yy(q)
        r = lerp(1.0, .45, q)
        RL_.location, RL_.rotation_euler, RL_.scale = (0, ye, float(h(0, ye)) + .10 + .20 * r + .10 * abs(math.sin(7 * t)) * (q < 1)), (-ye / (.2 * r), 0, 0), (1, r, r)
        for i, o in enumerate(DT):
            yk = 4.9 + .92 * i
            o.location = (.22 * math.sin(.55 * i), yk, float(h(0, yk)) + .125 + .02 * math.sin(3 * yk)) if yk < ye - .2 else (0, 0, -9)
            o.rotation_euler = (0, 0, -.16 * math.cos(.55 * i))
        FL.put(t)
        LG.data.energy = 300 * (1 + .2 * math.sin(12 * t))
        k = ease(seg(u, .10, .55))
        C1.put(t, (lerp(2.2, 1.55, k), 8.2, float(h(1.8, 8.2))), PI, .95, 5 * t if k < 1 else None, -.8 * (k > .9), (-.4, -.7), lt - 2.0, .6, .9)
        bu(T, t, lt, b, -1.55, 4.7, .75, z=float(h(-1.5, 4.7)) + .02 + .05 * abs(math.sin(9 * t)), look=(.8, .3), wide=1.4, brow=1.1, tilt=.06 * math.sin(4 * t), arms=(lerp(2.4, 1.75, seg(u, .1, .25)), 2.0), blink=lt - 1.4)
        e = ease(u)
        cam((lerp(-.55, .15, e), lerp(.5, 2.6, e), lerp(1.3, 2.7, e)), (lerp(-.35, 0, e), lerp(6, 14, e), lerp(1.0, .75, e)), lerp(23, 30, e), roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_watch(S, T):
    """Close: Ziad at the wheel of the little engine with a pocket watch as big as a plate, its hand runs like mad and the glass jumps off; Burghi looks round the corner of the windscreen upside down."""
    P.air("stat52", 1.4)
    station(pole=(-3.4, 6.8))
    z = B0.ziad()
    WT = K.empty("wat", (0, 0, 0))
    cyl(BRAS(), WT, (0, .03, 0), .30, .09, (PI / 2, 0, 0), n=80, bevel=.02)
    cyl(IVOR(), WT, (0, -.022, 0), .26, .02, (PI / 2, 0, 0), n=80)
    for i in range(12):
        a = PI * i / 6
        hb(INK(), WT, (.21 * math.sin(a), -.036, .21 * math.cos(a)), (.008, .003, .026 if i % 3 else .040), (0, a, 0), bevel=0)
    cyl(BRAS(), WT, (0, .02, .35), .045, .09, n=30)
    ring(BRAS(), WT, (0, .02, .43), .065, .014, (PI / 2, 0, 0))
    HD = [K.empty("whd", (0, -.044 - .006 * i, 0), WT) for i in range(2)]
    hb(INK(), HD[0], (0, 0, .085), (.011, .003, .095), bevel=0)
    hb(RED(), HD[1], (0, 0, .06), (.018, .003, .070), bevel=0)
    SPR = K.tube("spr", [(0, 0, 0)] * 14, .008, STEEL(), None)
    b = burghi()
    EN = Engine(1.)
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        EN.put((2.3, 7.0, 0), PI, t, 0, 0, (0, 0), 1, .5)
        k = ease(seg(u, .05, .22))
        w = 9 * max(0, u - .35) ** 2 * 6
        WT.location = (.42, 4.72, lerp(.95, 1.30, k) + .015 * math.sin(30 * t) * (u > .4))
        WT.rotation_euler = (.0, .06 * math.sin(3 * t), -.18)
        HD[0].rotation_euler, HD[1].rotation_euler = (0, 2 * PI * (.1 + w), 0), (0, 2 * PI * (.7 + w / 12), 0)
        g = seg(u, .80, .90)
        A.pts(SPR, [(.42 + (.05 + .02 * i * g) * math.cos(1.8 * i), 4.60 - .02 * i * g, 1.32 + .055 * i * g + (.05 + .02 * i * g) * math.sin(1.8 * i) * .4) for i in range(14)] if g > 0 else [(0, 0, -9 - .1 * i) for i in range(14)])
        z.location = (-.12, 5.1, .02)
        zi(T, t, z, (.42, -.38, lerp(1.0, 1.13, k), -.4, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.32 - .5 * seg(u, .55, .7), pitch=-.10 + .12 * seg(u, .55, .7), tilt=.04, lean=.02, brows=1.0, blink=lt - 1.9)
        c = ease(seg(u, .30, .48))
        bu(T, t, lt, b, lerp(-3.4, -1.35, c), 5.4, .6, z=.02 + .06 * abs(math.sin(9 * t)) * (c < 1), look=(.8, .1), wide=1.3, brow=.9, tilt=-.10 * c, arms=(1.65, 1.65), blink=lt - 2.4)
        dolly(ease(u), (.45, 1.0, 1.55), (-.25, 1.55, 1.42), (.10, 6, 1.32), (.02, 6, 1.28), lerp(25, 29, u), (.05, -.05))
        return {}
    return anim


def s_leaves(S, T):
    """A tear-off calendar on the wall: a wind takes the leaves, hundreds, a storm of paper; the heap grows to Burghi's helmet; he looks out of it like out of snow."""
    P.air("stat52", 1.4)
    station(pole=(3.3, 6.9))
    b = burghi()
    CL = K.empty("cal", (1.15, 6.9, 1.95))
    hb(LEATHER(), CL, (0, .05, .62), (.62, .06, .09), bevel=.02)
    hb(IVOR(), CL, (0, .05, .0), (.56, .05, .56), bevel=0)
    for i in range(7):
        hb(S0.TOM() if i == 3 else INK(), CL, (-.38 + .127 * i, -.010, .38), (.040, .004, .012), bevel=0)
    ringer = FM(1)
    q0 = K.mesh("cfl", np.array([(x * .62, 0, z_ * .62 - .34) for x, z_ in B0._T]), [tuple(range(16))], ringer, CL, smooth=False)
    q0.location.y = -.012
    pm = [K.pbr("f_lf%d" % i, c, .9) for i, c in enumerate(((.78, .68, .46), (.70, .56, .32), (.62, .44, .18)))]
    r = random.Random(4)
    LF = [(hb(pm[i % 3], None, (0, 0, -9), (.13, .003, .13), bevel=0), i / 170, r.uniform(0, 6.28), r.random()) for i in range(170)]
    n, m = 46, 26
    X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m))
    HP = [(hb(pm[i % 3], None, (0, 0, -9), (.13, .004, .13), bevel=0), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 6.28), r.random()) for i in range(230)]
    keylight(1.45, (0, 2.0, 1.7))

    def heap(x, y, u):
        return max(0., .98 * ease(seg(u, .15, .85)) * math.exp(-(x / 1.0) ** 2 - (y / .8) ** 2) - .02)

    def anim(t, lt, u):
        for o, p, f, c in LF:
            s0 = .10 + .72 * p
            e = seg(u, s0, s0 + .20)
            if 0 < e < 1:
                a = f + 7 * e
                st = Vector((1.15, 6.7, 2.1))
                en = Vector((-.55 + 1.6 * (c - .5), 5.5, .5))
                o.location = st.lerp(en, e) + Vector((1.3 * math.sin(PI * e) * math.cos(a), -1.0 * math.sin(PI * e) * (.4 + c), .9 * math.sin(PI * e) * math.sin(a) + .4 * math.sin(PI * e)))
                o.rotation_euler = (9 * e + f, 6 * e, 8 * e)
            else:
                o.location = (0, 0, -9)
        for o, x, y, f, c in HP:
            X_, Y_ = 1.35 * x, .95 * y
            zz = heap(X_, Y_, u)
            on = zz > .03 and seg(u, .12, .85) > c * .7
            o.location = (-.55 + X_, 5.55 + Y_, zz) if on else (0, 0, -9)
            o.rotation_euler = (1.35 + .5 * math.sin(f), .5 * math.cos(f), f)
        pk = ease(seg(u, .84, .90))
        bu(T, t, lt, b, -.55, 5.55, .10 + .25 * math.sin(2 * t), z=.02 + .04 * abs(math.sin(9 * t)), look=(.5 * math.sin(2.4 * t), .3), wide=1.5, brow=1.2, tilt=.06 * math.sin(5 * t), arms=(2.5 + .2 * math.sin(9 * t), 2.5 - .2 * math.sin(9 * t)), blink=lt - 2.0)
        dolly(ease(u), (.55, .35, 1.75), (-.45, .75, 1.50), (.35, 6, 1.45), (-.15, 6, 1.15), lerp(24, 26 + pk, u), (-.05, .05))
        return {}
    return anim


def s_what(S, T):
    """Ziad shouts: his helmet shoots up, the hanging lamp swings, the cups on the shelf lie down like dominoes; the camera is blown backwards."""
    P.air("stat52", 1.4)
    station(pole=(3.4, 6.8))
    z = B0.ziad(helmet=False)
    H_ = B0._helm(None, .66, sy=1.12)
    hb(O.WOOD(1), None, (-1.9, 7.45, 1.95), (1.35, .14, .03), bevel=.01)
    CU = [cyl((IVOR(), MUST(), PETR(), RED())[i % 4], None, (0, 0, 0), .07, .26, n=30) for i in range(9)]
    LP = K.empty("lmp", (.55, 5.6, 3.9))
    K.tube("lmp", [(0, 0, 0), (0, 0, -.95)], .010, INK(), LP)
    V.lathe("lmp", [(.30, 0), (.21, .10), (.06, .17), (0, .18)], PETR(), LP, n=50).location = (0, 0, -1.12)
    ball(glow("f_blb", (1, .78, .42), 1.8), LP, (0, 0, -1.10), .075)
    b = burghi()
    keylight(1.45, (0, 2.0, 1.7))

    def anim(t, lt, u):
        c = ease(seg(u, .06, .14))
        amp = T.amp(t, "Z")
        z.location = (-.05, 5.2, .02)
        zi(T, t, z, (lerp(.30, .42, c), lerp(-.19, -.30, c), lerp(.98, 1.40, c), lerp(1.05, -1.0, c), .3), (lerp(-.30, -.42, c), lerp(-.19, -.30, c), lerp(.98, 1.40, c), lerp(1.05, -1.0, c), .3), 1, yaw=.03 * math.sin(30 * t) * amp, pitch=.10 * c, lean=-.05 * c, brows=1.4, blink=9)
        e = seg(u, .08, .74)
        fl = 4 * e * (1 - e)
        H_.location = (-.05 + .10 * math.sin(2 * PI * e), 5.21, 1.745 + 1.35 * fl)
        H_.rotation_euler = (2 * PI * e * 2, 0, 5 * e)
        LP.rotation_euler = (.25 * math.sin(5 * t), .5 * math.exp(-1.5 * max(0, u - .3)) * math.sin(6 * t) * (u > .28), 0)
        for i, o in enumerate(CU):
            q = ease(seg(u, .14 + .05 * i, .21 + .05 * i))
            a = -1.18 * q * (i < 8) - (1.5 * q if i == 8 else 0)
            o.location = (-.85 - .25 * i + .13 * math.sin(a), 7.45, 2.11 - .13 * (1 - math.cos(a)) * .55)
            o.rotation_euler = (0, a, 0)
        bl = ease(seg(u, .08, .30))
        bu(T, t, lt, b, lerp(1.35, 2.0, bl), 5.6, -.5, z=.02, look=(-.8, .2), wide=1.6, brow=1.2, tilt=.45 * bl + .04 * math.sin(20 * t) * amp, arms=(2.2, 2.2), blink=9)
        k = seg(u, .06, .30) ** .5
        s = .012 * math.sin(41 * t) * amp
        cam((lerp(-.10, .35, k) + s, lerp(3.35, .55, k), lerp(1.62, 1.55, k) + s), (lerp(-.05, .1, k), 6, lerp(1.62, 1.60, k)), lerp(30, 24, k), roll=lerp(-.02, .08, u) + s)
        return {}
    return anim


def s_web(S, T):
    """The telephone alone under a net of dust: a tiny spider has built it a scarf; Burghi blows: a grey cloud covers everything; when it is gone the spider stands there with a suitcase and leaves, offended."""
    P.air("stat52", 1.35)
    station(pole=(-3.3, 6.8))
    table(0, 5.4, 1.5, .62, .8, O.WOOD(1))
    E, R_ = phone(None, (.55, 5.35, .83), 2.0)
    wm = K.pbr("f_web", (.72, .66, .48), .9, alpha=.55)
    C_ = Vector((.55, 5.02, 1.12))
    WB = []
    for i in range(12):
        a = 2 * PI * i / 12
        WB.append(K.tube("web", [C_, C_ + Vector((.62 * math.cos(a), .10, .46 * math.sin(a)))], .0035, wm, None))
    for k in range(6):
        r = .09 + .09 * k
        WB.append(K.tube("web", [C_ + Vector((r * math.cos(2 * PI * i / 12), .16 * r, .74 * r * math.sin(2 * PI * i / 12))) for i in range(13)], .003, wm, None))
    SP_ = K.empty("spi", (0, 0, 0))
    ball(LEATHER(), SP_, (0, 0, .10), (.085, .07, .075))
    sy = Eyes(SP_, (0, -.065, .13), .55, .078)
    LGS = [(q, i, K.tube("spl", [(0, 0, 0)] * 3, .0085, INK(), SP_)) for q in (-1, 1) for i in range(4)]
    CS = K.empty("cas", (0, 0, 0))
    hb(S0.TOM(), CS, (0, 0, .05), (.060, .022, .042), bevel=.01)
    K.tube("cas", [(-.025, 0, .09), (0, 0, .115), (.025, 0, .09)], .006, BRAS(), CS)
    r = random.Random(3)
    DU = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -9), .05), r.gauss(0, 1), r.gauss(0, 1), r.random()) for _ in range(46)]
    b = burghi()
    keylight(1.4, (0, 2.0, 1.7))

    def anim(t, lt, u):
        bw = seg(u, .24, .40)
        for i, o in enumerate(WB):
            e = seg(u, .27 + .006 * i, .52)
            o.location = (1.8 * e * e, -.6 * e, .5 * e) if e < 1 else (0, 0, -9)
            o.rotation_euler = (0, .4 * e, 0)
        for o, a, c, p in DU:
            e = seg(u, .25 + .10 * p, .60 + .25 * p)
            o.location = (.4 + (.25 + 1.0 * e) * a * .6 + .8 * e, 5.0 - .3 * p, 1.15 + (.15 + .5 * e) * c * .6 + .35 * e) if 0 < e < 1 else (0, 0, -9)
            o.scale = (.04 + .22 * math.sin(PI * e) * (.3 + .7 * p) * .75,) * 3
        g = seg(u, .62, 1.0)
        x = lerp(.35, -1.1, g)
        SP_.location = (x, 4.92, .835 + (0 if u > .4 else .25)) if not .40 < u < .60 else (.35, 4.92, .835)
        SP_.rotation_euler = (0, 0, -.9 * ease(seg(u, .60, .66)))
        sy.put((-.2, .8) if u < .6 else (.1, 0), 1.3, lt - 2.2, -.3 if u < .6 else -1.3)
        for q, i, o in LGS:
            w = .03 * math.sin(26 * t + 1.6 * i + q) * (g > 0)
            A.pts(o, [(q * .06, .02 * i - .03, .09), (q * (.13 + .012 * i), (.05 * i - .08), .17), (q * (.17 + .01 * i), (.09 * i - .14) + w, .005 + max(0, w))])
        CS.location = (x + .20, 4.86, .85 + .02 * abs(math.sin(13 * t))) if u > .58 else (0, 0, -9)
        nd = ease(seg(u, .16, .24)) * (1 - ease(seg(u, .40, .48)))
        bu(T, t, lt, b, -.95 - .12 * nd, 5.75, .60, z=.38, look=(.7, -.35 if u > .6 else -.1), wide=1.2 + .3 * nd, brow=1.0, tilt=.10 * nd - .22 * seg(u, .24, .30) * (1 - seg(u, .42, .5)), nod=.05, arms=(1.75, 1.6), blink=.05 if .26 < u < .36 else lt - 1.7)
        dolly(ease(u), (.65, 1.55, 1.45), (-.05, 1.15, 1.35), (.30, 6, 1.12), (-.15, 6, 1.18), lerp(28, 26, u), (.04, -.05))
        return {}
    return anim


def s_ladder(S, T):
    """Ziad commands: Burghi pulls at the ladder of the engine: it shoots out, through the lamp, through the roof; tiles rain; Ziad catches the flying bucket with a finger."""
    P.air("stat52", 1.4)
    station(pole=(-3.5, 6.9))
    EN = Engine(1.25, bkt=False)
    BK, _ = bucket(None, .62, False)
    z = B0.ziad()
    b = burghi()
    r = random.Random(6)
    TL = [(hb((RED(), O.WOOD(1))[i % 2], None, (0, 0, -9), (.11, .07, .015), bevel=.006), r.uniform(-.7, .7), r.random(), r.uniform(0, 6)) for i in range(26)]
    LI = K.light("SPOT", (-1.05, 6.3, 5.6), 0, (1, .84, .52), .2, (-.6, 6.1, 0), None, 40, .5)
    keylight(1.45, (0, 2.0, 1.7))

    def anim(t, lt, u):
        q = seg(u, .22, .40)
        EN.put((1.05, 6.3, .0 - .05 * math.exp(-6 * max(0, u - .22) * 4) * (u > .22)), 0, t, 0, .06 * math.sin(20 * t) * math.exp(-10 * max(0, u - .30)) * (u > .30), (lerp(.05, 1.10, q ** .6), ease(q)), 1, 1)
        LI.data.energy = 900 * seg(u, .36, .40)
        for o, x, p, f in TL:
            e = seg(u, .36 + .22 * p, .60 + .24 * p)
            o.location = (-.55 + x, 5.9 - .8 * p, lerp(4.4, .03, e ** 2)) if e > 0 else (0, 0, -9)
            o.rotation_euler = (f + 9 * e * (e < 1), 6 * e * (e < 1), f) if e < 1 else (0, 0, f)
        s = seg(u, .24, .40)
        hang = u > .24
        bx, bz = (-1.15, .02) if not hang else (lerp(-1.15, -.75, s), .02 + 1.1 * math.sin(PI * seg(u, .24, .56)))
        bu(T, t, lt, b, bx, 5.7, .55, z=bz, look=(.4, .8 * (.3 < u < .8)), wide=1.4 + .3 * hang, brow=1.2, tilt=.25 * math.sin(PI * seg(u, .24, .56)), arms=(1.9 if not hang else 2.6, 1.8 if u < .56 else 1.5), blink=lt - 2.9)
        e = seg(u, .30, .66)
        k = ease(seg(u, .60, .70))
        hz = 1.62
        sp = 9 * t
        BK.location = (lerp(-2.6, -1.98, e), 5.0, lerp(1.2, hz, e) + 1.5 * e * (1 - e)) if e < 1 else (-1.98, 5.0, hz + .01 * math.sin(20 * t))
        BK.rotation_euler = (0 if e == 1 else 9 * e, .10 * math.sin(7 * t) * (e == 1), sp)
        z.location = (-2.45, 5.3, .02)
        zi(T, t, z, (.46, -.30, lerp(1.10, 1.56, k), -1.2, .2), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45 - .25 * k, pitch=.10 * k, lean=.02, brows=1.0, blink=lt - 2.2)
        dolly(ease(u), (-.55, .15, 1.35), (.0, .25, 1.35), (-.45, 6, 1.35), (-.35, 6, 1.45), lerp(21, 21, u), (-.05, .05))
        return {}
    return anim


def s_drive(S, T):
    """Night: the tiny engine climbs over a dune with its bell and its one swinging bucket; they sing; behind the next dune the whole sky glows; a camel turns its head after them."""
    P.air("nite52", 1.6)
    stars(260, 21, (24, 44))
    n, m = 170, 90
    X, Y = np.meshgrid(np.linspace(-14, 14, n), np.linspace(1.0, 34, m))

    def h(x, y):
        return .85 * np.exp(-((x - .3 - .10 * (y - 7)) / 2.7) ** 2) * np.exp(-((y - 7) / 3.4) ** 2) + .10 * np.sin(.6 * x + .4 * y) * np.clip((y - 3) / 5, 0, 1) + .008 * np.sin(9 * y + 2 * np.sin(1.3 * x))
    K.mesh("dun", np.stack([X, Y, h(X, Y)], -1).reshape(-1, 3), OK.grid(n, m), SANDN(), None)
    gl = K.pbr("f_glw", (.10, .03, .0), 1, emit=(1, .36, .04), es=.55, alpha=.085)
    GL_ = [ball(gl, None, (3.4, 30 + .5 * i, -.4), (8.5 - .9 * i, .3, 5.4 - .62 * i)) for i in range(8)]
    LI = K.light("POINT", (3.4, 24, 2.5), 5200, (1, .46, .12), 2.)
    EN = Engine(.95)
    z = B0.ziad()
    b = burghi()
    C1 = Camel()
    HL = K.light("SPOT", (0, 0, 0), 420, (1, .82, .5), .06, (1, 0, 0), EN.B, 50, .5)
    HL.location, HL.rotation_euler = (1.2, 0, .52), (0, -PI / 2 + .12, 0)
    PF = Puffs(14, (.42, .28, .12), .4)
    keylight(.95, (0, 1.6, 2.2))

    def anim(t, lt, u):
        x = lerp(-2.7, 1.35, u)
        zz = float(h(x, 6.8))
        sl = float(h(x + .4, 6.8) - h(x - .4, 6.8)) / .8
        EN.put((x, 6.8, zz), .0, t, 3.2 * u, -math.atan(sl), (0, 0), 1, 2)
        EN.E.rotation_euler = (0, -math.atan(sl), 0)
        EN.B.rotation_euler = (0, .02 * math.sin(17 * t), 0)
        LI.data.energy = 5200 * (1 + .10 * math.sin(9 * t) + .07 * math.sin(17 * t))
        for i, o in enumerate(GL_):
            o.scale = ((8.5 - .9 * i) * (1 + .03 * math.sin(5 * t + i)), .3, (5.4 - .62 * i) * (1 + .05 * math.sin(7 * t + 2 * i)))
        bpy.context.view_layer.update()
        M_ = EN.E.matrix_basis
        bu(T, t, lt, b, 0, 0, .75, look=(.5, .1), wide=1.4, brow=1.0, tilt=.10 * math.sin(6 * t), arms=(2.5 + .2 * math.sin(6 * t), 1.6), blink=lt - 1.7)
        b.scale = (.80,) * 3
        b.location = M_ @ Vector((-.62, -.05, .62 + .03 * abs(math.sin(9 * t))))
        z.scale = (.72,) * 3
        z.location = M_ @ Vector((.02, .02, .10))
        z.rotation_euler = (0, 0, .55)
        zi(T, t, z, (.36, -.36, 1.22, -.3, .3), (-.30, -.22, 1.02, .9, .3), 1, yaw=.15, tilt=.05 * math.sin(6 * t), brows=.9, blink=lt - 2.4)
        PF.put(t, (x - 1.2, 6.7, zz + .15), (-.8, 0, .1), .16)
        C1.put(t, (-3.75, 10.6, float(h(-3.75, 10.6))), .0, 1.1, None, .5 * ease(seg(u, .3, .5)), (.7, .1), lt - 2.0, 1, 1.1)
        dolly(ease(u), (-1.15, .55, 1.35), (.55, .15, 1.75), (-.85, 6.5, 1.25), (.75, 6.5, 1.55), lerp(24, 22, u), (.05, -.06))
        return {}
    return anim
