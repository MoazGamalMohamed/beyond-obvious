"""FILM 51, scene 5: a kangaroo with a sail.

Lines: 0 B and what did he imagine? show me the drawing! | 1 Z he drew him standing on two legs... like the kangaroo! | 2 B a kangaroo with a sail?! come on, jump, sir! | 3 Z and he gave him a head that is not his! | 4 B another head is lost! a new report! | 5 Z do not laugh! do you draw a whole cat from one tooth? | 6 B I do! but it will look like the potato! | 7 Z then the bones were hung on a wall... in the museum of Munich! | 8 B so he is in the museum! then why did he come to us?"""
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
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, clerk, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman, ziad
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
SOURCES = [(1, 1, "Scientific American"), (3, 3, "Scientific American"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_easel)), dict(t0=w(1) - .3, f=live(s_stand)), dict(t0=w(2) - .3, f=live(s_jump)), dict(t0=w(3) - .3, f=live(s_head)),
            dict(t0=w(4) - .3, f=live(s_heads)), dict(t0=w(5) - .3, f=live(s_tooth)), dict(t0=w(6) - .3, f=live(s_potato)), dict(t0=w(7) - .3, f=live(s_wall)),
            dict(t0=w(8) - .3, f=live(s_guard))]


def s_easel(S, T):
    """The studio of the past: an easel as tall as a tree, its cloth is pulled away in a whirl by Burghi, who gets wrapped up in it; on the canvas an animal upright like a gentleman; the customer peeps round the edge and compares his own feet."""
    P.air("inkp51", 1.35)
    hb(O.WOOD(0), None, (0, 6, -.06), (12, 7, .05), bevel=0)
    for i in range(5):
        hb(K.pbr("b_fr%d" % i, ((.17, .10, .035), (.040, .12, .10), (.42, .16, .05), (.12, .13, .05), (.24, .13, .05))[i], .6, coat=.2), None, (-5.2 + 2.6 * i, 11, 1.2 + .3 * (i % 2)), (.9, .05, 1.1), (0, .06 * (i - 2), 0), bevel=.02)
        hb(IVOR(), None, (-5.2 + 2.6 * i, 10.94, 1.2 + .3 * (i % 2)), (.76, .01, .95), (0, .06 * (i - 2), 0), bevel=0)
    for x0, x1 in ((-.85, -.35), (1.65, 1.15)):
        K.tube("eas", [(x0, 6.7, 0), (x1, 7.0, 3.7)], .055, O.WOOD(1), None)
    K.tube("eas", [(.4, 8.4, 0), (.4, 7.1, 3.7)], .055, O.WOOD(1), None)
    hb(O.WOOD(2), None, (.4, 6.70, .62), (1.40, .12, .05), bevel=.01)
    hb(IVOR(), None, (.4, 6.86, 2.05), (1.30, .035, 1.38), bevel=.004)
    AN = Spino("box", "long", "thin")
    n, k = 44, 30
    X, Z_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, k))
    CL = K.mesh("clo", np.zeros((n * k, 3)), OK.grid(n, k), S0.TOM(), None)
    b = clerk()
    Sp = Spino("croc", "short", "thin")
    keylight(1.35, (0, 2.0, 1.9))

    def anim(t, lt, u):
        AN.put(t, (-.10, 6.80, .80), 0, .82, .95, (.42, .30, .10), .15 * abs(math.sin(4 * t)), (-.3, .1), 1.0, lt - 2.2, .4, .02, 0, None, ((.24, -.10), (.28, -.16)))
        q = ease(seg(u, .20, .46))
        # over the canvas first; then dragged off to the left and wound round the robot
        hang = np.stack([.4 + 1.45 * X, 6.70 - .10 * np.abs(np.sin(5 * X)) * Z_ - .03, 3.52 - 2.95 * Z_ + .02 * np.sin(8 * X)], -1)
        c = np.array([-1.85, 5.1, 0])
        an = 3.4 * PI * (X + 1) / 2 + 5 * t * (u < .6)
        rr = .40 + .10 * (X + 1) / 2 + .06 * np.sin(5 * an) * Z_
        wrap = np.stack([c[0] + rr * np.cos(an), c[1] + rr * np.sin(an) * .9, 1.32 - 1.20 * Z_], -1)
        f = np.clip(q * 1.8 - .8 * (X + 1) / 2, 0, 1)[..., None]
        f = f * f * (3 - 2 * f)
        P_ = hang * (1 - f) + wrap * f + np.sin(PI * f) * np.array([0, -.7, .5])
        A.put(CL, P_.reshape(-1, 3))
        bu(T, t, lt, b, -1.85, 5.1, .35 + 6.283 * ease(seg(u, .26, .54)), z=0, look=(.7, .5), wide=1.2, brow=.9, tilt=.10 * math.sin(6 * t) * (.3 < u < .7), arms=(1.6, 1.8), blink=lt - 1.0)
        pk = ease(seg(u, .56, .76))
        Sp.put(t, (lerp(6.6, 4.35, pk), 6.0, 0), PI, 1.40, .05, (.60, .44, -.10 - .45 * seg(u, .80, .9)), 0, (-.4, lerp(.5, -.7, seg(u, .8, .9))), 1.3, lt - 3.2, 1.2, .06)
        dolly(ease(u), (-.5, .55, 1.25), (.55, .1, 1.75), (-.10, 6.4, 1.75), (.45, 6.4, 1.60), lerp(25, 22, u), (-.05, .05))
        return {}
    return anim


def s_stand(S, T):
    """A plain of paper; a real kangaroo of brass-brown hops in and stands up; beside it the ink animal copies the pose: chest out, belly in, tail as a third foot; Ziad with a pointer draws a line along both backs: the same line."""
    P.air("sand51", 1.35)
    dunes(0, 13, (1.5, 26), (-14, 14), .10, K.pbr("b_par", (.52, .37, .185), .95, bump=.25, bscale=24, col2=(.44, .30, .14), cscale=1.6))
    AN = Spino("box", "long", "thin")
    KG = K.empty("kan", (0, 0, 0))
    m, m2 = K.pbr("b_kan", (.40, .19, .060), .8, bump=.7, bscale=34), K.pbr("b_ka2", (.66, .44, .19), .8, bump=.7, bscale=34)
    K.tube("kan", [(-.10, 0, .52), (.02, 0, .80), (.16, 0, 1.18), (.22, 0, 1.46), (.24, 0, 1.62)], .27, m, KG, [1.2, 1.25, .82, .55, .50])
    K.tube("kan", [(.06, 0, .60), (.17, 0, .85), (.27, 0, 1.15)], .20, m2, KG, [1.0, 1.05, .7])
    TK = K.tube("kan", [(-.16, 0, .46), (-.55, 0, .20), (-1.0, 0, .08), (-1.5, 0, .06)], .15, m, KG, [1.25, .95, .7, .3])
    HK = K.empty("kah", (.26, 0, 1.74), KG)
    ball(m, HK, (.02, 0, .0), (.16, .125, .135))
    ball(m2, HK, (.17, 0, -.045), (.13, .085, .075))
    ball(INK(), HK, (.29, 0, -.02), (.035, .05, .032))
    for q in (-1, 1):
        ball(m, HK, (-.05, q * .08, .22), (.045, .035, .15), (q * -.2, -.15, 0))
        ball(m2, HK, (-.03, q * .08 - .03, .22), (.026, .012, .10), (q * -.2, -.15, 0))
    ke = Eyes(HK, (.07, -.115, .05), .52, .09, lid=m, rot=(0, 0, .3))
    for q in (-1, 1):
        ball(m, KG, (.02, q * .20, .46), (.24, .12, .27), (0, .5, 0))
        K.tube("kan", [(.12, q * .22, .34), (-.06, q * .22, .12), (.02, q * .22, .05)], .065, m, KG)
        ball(m, KG, (.18, q * .22, .05), (.26, .07, .05))
        K.tube("kan", [(.24, q * .15, 1.26), (.36, q * .19, 1.05), (.50, q * .17, 1.12)], .048, m, KG, [1.2, .9, .8])
    del TK
    z = ziad((0, 0, 0))
    LN = [K.tube("lne", [(0, 0, .1 * i) for i in range(9)], .024, S0.TOM(), None) for _ in range(2)]
    PT = K.tube("ptr", [(0, 0, 0), (0, 0, 1)], .015, O.WOOD(2), None)
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g = seg(u, .0, .34)
        j = 3 * g
        KG.location = (lerp(-6.5, -.95, g), 6.4, .75 * abs(math.sin(PI * j)) + .03)
        KG.rotation_euler, KG.scale = (0, .28 * math.cos(PI * j) * (g < 1), 0), (1.42,) * 3
        ke.put((.5, .2), 1.1, lt - 2.3, .5)
        up = ease(seg(u, .36, .56))
        AN.put(t, (2.10, 6.5, .03), 0, 1.10, lerp(.05, .98, up), (.40, .30, .12), 0, (-.7, -.1), 1.1, lt - 1.8, .7, .02, 0, None, ((.24, -.10), (.28, -.16)))
        s = ease(seg(u, .62, .86))
        a0, a1 = (Vector((-1.25, 6.0, .75)), Vector((-.62, 6.0, 2.35))), (Vector((1.80, 6.0, 1.05)), Vector((2.65, 6.0, 2.35)))
        for o, (p, q) in zip(LN, (a0, a1)):
            A.pts(o, [p.lerp(q, s * i / 8) + Vector((-.10 * math.sin(PI * s * i / 8), 0, 0)) for i in range(9)] if s > 0 else [(0, 0, -9 - .1 * i) for i in range(9)])
        z.location = (.62, 4.9, .02)
        h = (.40, -.40, 1.30 + .10 * math.sin(3 * t))
        zi(T, t, z, h + (.1, .2), (-.42, -.28, 1.12, -.1, .3), 1, yaw=.30 * math.sin(1.3 * t), pitch=-.10, lean=0, brows=1., blink=lt - 1.2)
        p0 = Vector(z.location) + Vector(h)
        A.pts(PT, [p0 - Vector((.05, 0, .1)), p0 + Vector((.35, .25, .70))])
        dolly(ease(u), (-1.2, -.6, 1.25), (.5, -.9, 1.55), (-.2, 6.4, 1.35), (.50, 6.4, 1.40), lerp(23, 22, u), (.05, -.04))
        return {}
    return anim


def s_jump(S, T):
    """In the office the customer really tries: he gets up on his toes, squats, jumps: shelves shake, umbrellas rain; he lands on his nose; Burghi holds up a card with a number like a judge: a small one."""
    P.air("offi51", 1.35)
    SH = shelves(8.4, -6, 6, seed=71)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    TR = K.empty("trp", (.95, 6.0, 0))
    ring(BRAS(), TR, (0, 0, .34), 1.12, .05)
    cl = cyl(PETR(), TR, (0, 0, .34), 1.08, .02, n=70)
    for i in range(8):
        a = i * PI / 4
        cyl(BRAS(), TR, (1.1 * math.cos(a), 1.1 * math.sin(a), .17), .025, .34, n=12)
    Sp = Spino("box", "long", "thin")
    b = clerk()
    CD = K.empty("crd", (0, 0, 0))
    hb(IVOR(), CD, (0, 0, .24), (.20, .008, .24), bevel=.01)
    K.tube("crd", [(-.07, -.014, .34), (.0, -.014, .40), (.07, -.014, .33), (-.06, -.014, .12), (.08, -.014, .12)], .020, S0.TOM(), CD)
    K.tube("crd", [(0, 0, 0), (0, 0, -.25)], .014, O.WOOD(2), CD)
    r = random.Random(4)
    IT = []
    for i in range(18):
        E = K.empty("itf", (0, 0, 0))
        m = (S0.TOM(), PETR(), MUST(), OLIV())[i % 4]
        if i % 2:
            K.prim("cone", "umb", m, E, loc=(0, 0, .0), rot=(PI, 0, 0), radius1=.075, radius2=.012, depth=.42, vertices=16)
            K.tube("umb", [(0, 0, .20), (0, 0, .28), (.04, 0, .32), (.08, 0, .28)], .012, O.WOOD(2), E)
        else:
            V.lathe("hat", [(.19, .0), (.19, .012), (.115, .02), (.105, .14), (0, .15)], m, E, n=30)
        IT.append((E, r.uniform(-3.6, 3.8), r.uniform(5.0, 7.4), r.random(), r.uniform(-4, 4)))
    keylight(1.35, (0, 2.0, 1.8))

    def anim(t, lt, u):
        js = seg(u, .10, .74)
        n = 3 * js
        k = int(min(2.999, n))
        f = n - k
        H = (.5, .85, 1.35)[k] * 4 * f * (1 - f) if 0 < js < 1 else 0
        sq = math.sin(PI * min(1, f / .12)) * .10 if (js > 0 and f < .12) else 0
        cl.location.z = .34 - .16 * max(0, .16 - H) / .16 * (js < 1)
        fall = ease(seg(u, .74, .84))
        Sp.put(t, (lerp(.55, 1.5, fall), 6.0, .36 - sq - .30 * fall + H), 0, 1.02, lerp(.92 + .12 * math.sin(6.283 * f) * (js < 1), -.45, fall), (.40, lerp(.32, -.05, fall), lerp(.1, -.6, fall)), .5 * (H > .2), (lerp(.2, -.2, fall), .1), 1.35, 9, 1.2, .10, 0, None, ((.30, .10 + .3 * (H > .2)), (.34, .0)))
        sh = max(0, math.sin(PI * f)) if 0 < js < 1 else 0
        SH.location = (.02 * math.sin(41 * t) * (1 - sh), 0, .012 * math.sin(37 * t) * (1 - sh)) if 0 < js < 1 else (0, 0, 0)
        for E, x, y, p, w in IT:
            e = seg(u, .28 + .45 * p, .44 + .45 * p)
            E.location = (x, y, lerp(3.9, .16, e * e)) if e > 0 else (0, 0, -9)
            E.rotation_euler = (1.2 * e * w * .3, w * e, w)
        cd = ease(seg(u, .84, .90))
        bu(T, t, lt, b, -1.95, 4.9, -.25, z=.12 * abs(math.sin(9 * t)) * (js < 1) * (js > 0), look=(.7, lerp(.4, .0, fall)), wide=1.3, brow=1.0, tilt=.06 * math.sin(5 * t), arms=(lerp(1.9 + .4 * math.sin(9 * t), 1.5, cd), lerp(1.9 - .4 * math.sin(9 * t), 2.4, cd)), blink=lt - 1.6)
        CD.location = (-1.32, 4.72, lerp(-.6, 1.62, cd))
        dolly(u, (-.55, .15, 1.55), (.35, .45, 1.45), (-.15, 6, 1.75), (.05, 6, 1.45), lerp(22, 24, u), (.05, -.06))
        return {}
    return anim


def s_head(S, T):
    """A milliner's shop for heads: on wooden stands a row of heads instead of hats; the past's hand takes the wrong one, big and boxy, and screws it on his neck, squeak, squeak; the mirror shows a stranger."""
    P.air("rain51", 1.35)
    room(2, 8.4, 7)
    hb(O.WOOD(1), None, (0, 7.2, .84), (3.6, .30, .03), bevel=.01)
    hb(O.WOOD(0), None, (0, 7.2, .42), (3.5, .26, .40), bevel=.01)
    ms = (LEATHER(), S0.TOM(), OLIV(), MUST())
    for i in range(6):
        x = -3.0 + 1.0 * i
        V.lathe("std", [(0, .87), (.16, .87), (.15, .90), (.03, .94), (.03, 1.16), (.06, 1.18), (0, 1.19)], BRAS(), None, n=30).location = (x, 7.2, 0)
        m = ms[i % 4]
        if i % 3 == 0:                                               # round, with ears
            ball(m, None, (x, 7.2, 1.38), (.21, .16, .20))
            for q in (-1, 1):
                ball(m, None, (x + q * .16, 7.2, 1.56), (.07, .03, .08))
            ball(IVOR(), None, (x, 7.06, 1.32), (.10, .06, .07))
        elif i % 3 == 1:                                             # a beak
            ball(m, None, (x, 7.2, 1.38), (.18, .15, .20))
            K.prim("cone", "bek", MUST(), None, loc=(x - .26, 7.15, 1.35), rot=(0, -PI / 2, 0), radius1=.07, radius2=.005, depth=.26, vertices=20)
        else:                                                        # horns
            ball(m, None, (x, 7.2, 1.36), (.19, .16, .19))
            for q in (-1, 1):
                K.tube("hrn", [(x + q * .13, 7.2, 1.48), (x + q * .26, 7.2, 1.58), (x + q * .24, 7.2, 1.76)], .035, IVOR(), None, [1.2, .8, .1])
        Eyes(None, (x, 7.02, 1.42), .45, .10)
    Sp = Spino("box", "long", "thin")
    MR = K.empty("mir", (3.3, 6.3, 1.55))
    MR.rotation_euler = (0, 0, -.65)
    ball(BRAS(), MR, (0, .02, 0), (.62, .03, .86))
    ball(K.pbr("b_mir", (.62, .66, .52), .04, metal=1.), MR, (0, -.012, 0), (.55, .02, .78))
    z = ziad((0, 0, 0))
    keylight(1.3, (0, 2.0, 1.8))

    def anim(t, lt, u):
        dn = ease(seg(u, .10, .34))
        tw = seg(u, .34, .72)
        H_ = Sp.put(t, (.10, 5.9, 0), 0, 1.05, .82, (.42, .34, .10), .5 * abs(math.sin(4 * t)) * (u > .78), (lerp(.1, .9, seg(u, .76, .84)), 0), lerp(.5, 1.4, seg(u, .7, .8)), lt - 4.6, 1.2, .05, 0, None, ((.26, -.02), (.32, -.12)))
        Sp.H.location = H_ + Vector((0, 0, 1.6 * (1 - dn) + .10 * (1 - tw)))
        Sp.H.rotation_euler = (0, -.10, 0)
        Sp.H.rotation_euler.rotate_axis("Z", 4 * PI * ease(tw) + (0 if dn > .99 else .3 * math.sin(4 * t)))
        MR.rotation_euler = (0, .02 * math.sin(2 * t), -.65)
        z.location = (-1.85, 4.9, 0)
        s = math.sin(4 * PI * tw * 2)
        zi(T, t, z, (.52, -.26, 1.34 + .10 * s, .1, .2), (.10 - .4, -.30, 1.10 - .06 * s, -.1, .3), 1, yaw=.45, pitch=-.12, lean=.03, brows=lerp(.6, 1.2, tw), blink=lt - 1.5)
        dolly(ease(u), (-.7, .1, 1.35), (.55, .55, 1.95), (-.05, 6, 1.55), (.55, 6, 1.75), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_heads(S, T):
    """Burghi at the counter files a new report with great speed: forms fly like playing cards into a hundred pigeonholes; in one pigeonhole sits a real pigeon and stamps one herself."""
    P.air("offi51", 1.35)
    hb(K.pbr("b_wal", (.13, .080, .032), .85, bump=.3, bscale=6), None, (0, 8.6, 2.6), (9, .05, 2.9), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    r = random.Random(8)
    HO = []
    for j in range(7):
        for i in range(13):
            x, zz = -3.9 + .62 * i, .55 + .46 * j
            hb(INK(), None, (x, 8.2, zz), (.27, .02, .19), bevel=0)
            hb(O.WOOD(1), None, (x, 8.05, zz - .215), (.31, .16, .018), bevel=0)
            hb(O.WOOD(1), None, (x - .30, 8.05, zz), (.012, .16, .22), bevel=0)
            if r.random() < .45:
                hb(IVOR(), None, (x, 8.0, zz - .17), (.20, .12, .025 + .03 * r.random()), (0, 0, r.uniform(-.2, .2)), bevel=0)
            HO.append((x, zz))
    counter(5.6, 2.2, .70, -.2)
    # a pigeon
    PG = K.empty("pig", (2.30, 7.86, 1.76))
    pm = K.pbr("b_pig", (.17, .22, .17), .7, coat=.2, bump=.4, bscale=20)
    ball(pm, PG, (0, 0, .13), (.17, .12, .13))
    HP = K.empty("pih", (-.10, 0, .27), PG)
    ball(PETR(), HP, (0, 0, 0), (.075, .07, .075))
    K.prim("cone", "pig", MUST(), HP, loc=(-.10, 0, -.01), rot=(0, -PI / 2, 0), radius1=.022, radius2=.003, depth=.07, vertices=14)
    pe = Eyes(HP, (-.03, -.065, .02), .28, .09)
    K.mesh("pig", np.array([(.12, 0, .16), (.34, -.05, .14), (.34, .05, .10)]), [(0, 1, 2)], pm, PG, smooth=False)
    CP = ball(S0.TOM(), HP, (.01, 0, .07), (.055, .055, .022))
    del CP
    SP_ = stamp(None, .8)
    CD = []
    for i in range(26):
        E = K.empty("crd", (0, 0, 0))
        hb(IVOR(), E, (0, 0, 0), (.19, .13, .003), bevel=0)
        hb(S0.TOM() if i % 3 == 0 else PETR(), E, (0, .08, .005), (.15, .02, .001), bevel=0)
        for a in range(2):
            hb(INK(), E, (0, .02 - .05 * a, .005), (.13, .007, .001), bevel=0)
        CD.append((E, HO[r.randrange(len(HO))], .02 + .84 * i / 26, r.uniform(-1, 1)))
    b = clerk()
    keylight(1.35, (0, 2.2, 1.8))

    def anim(t, lt, u):
        for E, (x, zz), a, q in CD:
            e = seg(u, a, a + .13)
            p0 = Vector((-.55 + .3 * q, 4.7, 1.25))
            E.location = p0.lerp(Vector((x, 7.95, zz)), e) + Vector((0, 0, .75 * math.sin(PI * e))) if e > 0 else (0, 0, -9)
            E.rotation_euler = (lerp(1.2, 0, e), .5 * q * (1 - e), 22 * e * (1 if q > 0 else -1))
        s = math.sin(24 * t)
        bu(T, t, lt, b, -.45, 4.85, .25 * math.sin(2.3 * t), z=.10, look=(.5 * math.sin(3 * t), -.2), wide=1.35, brow=.6, tilt=.06 * s, arms=(1.7 + .5 * s, 1.7 - .5 * s), blink=lt - 1.9)
        pk = max(0, math.sin(5 * t)) ** 4 * seg(u, .45, .5)
        HP.rotation_euler = (0, -.5 * pk, 0)
        HP.location.z = .27 - .05 * pk
        pe.put((-.3, .0), .9, lt - 2.4, -.2)
        SP_.location, SP_.rotation_euler = (2.02, 7.72, 1.77 + .20 * (1 - pk)), (0, .2 * (1 - pk), 0)
        dolly(ease(u), (-.65, .55, 1.35), (.85, 1.6, 1.85), (-.15, 6, 1.55), (.95, 7, 1.70), lerp(22, 25, ease(u)), (-.05, .05))
        return {}
    return anim


def s_tooth(S, T):
    """A huge white tooth on a velvet cushion under a glass bell; out of its shadow on the wall grows, line by line, a cat with question marks for whiskers; Ziad moves the lamp and the shadow becomes a different beast."""
    P.air("nite51", 1.5)
    hb(K.pbr("b_wl5", (.62, .42, .18), .95, bump=.15, bscale=20), None, (0, 8.4, 2.4), (9, .05, 2.8), bevel=0)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    V.lathe("ped", [(0, 0), (.42, 0), (.40, .06), (.28, .12), (.26, .62), (.40, .70), (.40, .76), (0, .76)], O.WOOD(1), None, n=50).location = (.35, 5.6, 0)
    ball(S0.TOM(), None, (.35, 5.6, .82), (.34, .30, .10))
    TO = K.tube("too", [(0, 0, 0), (.02, 0, .18), (.07, 0, .38), (.16, 0, .56)], .095, IVOR(), None, [1.0, 1.1, .75, .06])
    TO.location = (.32, 5.6, .88)
    V.lathe("gls", [(.36, .78), (.36, 1.30), (.30, 1.50), (.14, 1.62), (0, 1.65)], K.pbr("b_gls", (.60, .74, .56), .05, alpha=.06, coat=1.), None, n=60).location = (.35, 5.6, 0)
    ball(BRAS(), None, (.35, 5.6, 1.69), .045)
    # shadows: ink figures close to the wall, drawn from the tooth upwards
    CT = K.empty("cat", (.45, 8.30, 1.75))
    sm = K.pbr("b_shd", (.060, .040, .018), .95)
    ball(sm, CT, (.10, 0, -.25), (.62, .006, .62))
    ball(sm, CT, (-.05, 0, .62), (.46, .006, .40))
    for q in (-1, 1):
        K.mesh("cat", np.array([(-.05 + q * .42, 0, .72), (-.05 + q * .12, 0, .98), (-.05 + q * .40, 0, 1.28)]), [(0, 1, 2)], sm, CT, smooth=False)
    TL = K.tube("cat", [(.6, 0, -.7), (1.15, 0, -.6), (1.30, 0, -.05), (1.10, 0, .30)], .085, sm, CT, [1.1, 1, .9, .6])
    WH = []
    for q in (-1, 1):
        for i in range(2):
            o = K.tube("cat", [(q * .10, -.02, 0), (q * .28, -.02, .08), (q * .42, -.02, -.02), (q * .36, -.02, -.10), (q * .30, -.02, -.05)], .012, MUST(), CT)
            o.location = (-.05 + q * .15, 0, .52 - .15 * i)
            WH.append((o, q, i))
    ce = Eyes(CT, (-.05, -.03, .70), 1.15, .10)
    MO = K.empty("mon", (.35, 8.30, 1.75))
    ball(sm, MO, (0, 0, .0), (.85, .006, .78))
    for i in range(7):
        a = .35 + i * .40
        K.mesh("mon", np.array([(.75 * math.cos(a - .12), 0, .70 * math.sin(a - .12)), (.75 * math.cos(a + .12), 0, .70 * math.sin(a + .12)), (1.15 * math.cos(a), 0, 1.08 * math.sin(a))]), [(0, 1, 2)], sm, MO, smooth=False)
    me = Eyes(MO, (0, -.03, .20), 1.4, .11)
    z = ziad((0, 0, 0))
    LP = K.empty("lap", (0, 0, 0))
    cyl(BRAS(), LP, (0, 0, 0), .10, .05, n=30)
    cyl(glow("b_lat", (1, .72, .30), 1.3), LP, (0, 0, .13), .075, .18, n=30)
    V.lathe("lap", [(.10, .22), (.05, .30), (0, .31)], BRAS(), LP, n=30)
    ring(BRAS(), LP, (0, 0, .38), .07, .010, (PI / 2, 0, 0))
    LI = K.light("POINT", (-1.0, 4.6, 1.3), 190, (1, .74, .40), .08)
    keylight(1.0, (0, 2.0, 1.8))

    def anim(t, lt, u):
        a = ease(seg(u, .06, .36))
        sw = ease(seg(u, .58, .70))
        CT.scale = (1, 1, 1) if a >= 1 else (max(.02, a), 1, max(.02, a))
        CT.location = (.45 + .10 * math.sin(1.1 * t), 8.30, lerp(.9, 1.75, a)) if sw < .5 else (0, 0, -9)
        CT.rotation_euler = (0, .03 * math.sin(1.5 * t), 0)
        if .3 < sw < .5:
            CT.scale = (1 + 2 * (sw - .3), 1, 1 - 2 * (sw - .3))
        TL.rotation_euler = (0, .10 * math.sin(3 * t), 0)
        for o, q, i in WH:
            o.rotation_euler = (0, .10 * math.sin(4 * t + i), 0)
        ce.put((-.6, -.3), 1.1, lt - 2.2, .4)
        k = ease(seg(sw, .5, 1))
        MO.location = (.35, 8.30, 1.75) if sw >= .5 else (0, 0, -9)
        MO.scale = (1 + .3 * math.sin(PI * k) + .03 * math.sin(9 * t), 1, lerp(.5, 1, k))
        me.put((-.5, -.4), 1.4, lt - 4.4, -1.2)
        z.location = (-1.75, 4.9, 0)
        P1 = (lerp(.50, .66, sw), -.36, lerp(1.10, 1.44, sw))
        zi(T, t, z, P1 + (.1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, pitch=-.03, lean=.04, brows=.8, blink=lt - 1.3)
        p = Vector(z.location) + Vector(P1)
        LP.location = p + Vector((.02, -.04, -.42))
        LP.rotation_euler = (0, .10 * math.sin(3 * t), 0)
        LI.location = p + Vector((.02, -.10, -.25))
        dolly(ease(u), (-.45, .55, 1.35), (.45, .35, 1.65), (-.15, 6.4, 1.45), (.05, 6.4, 1.60), lerp(24, 23, u), (.04, -.05))
        return {}
    return anim


def s_potato(S, T):
    """Burghi's cat, in clay on a turntable: a potato with whiskers, one ear, three legs; it says miaow and rolls off the table; Burghi strokes it proudly; Ziad covers his eyes."""
    P.air("rain51", 1.35)
    room(1, 8.4, 9)
    table(.2, 5.6, 1.8, .60, .66)
    TT = cyl(BRAS(), None, (.55, 5.5, .72), .42, .05, n=60)
    PT = K.empty("pot", (.55, 5.5, .75))
    o = K.prim("uv_sphere", "pot", K.pbr("b_pot", (.50, .33, .135), .9, bump=.7, bscale=16), PT, loc=(0, 0, .34), scale=(.40, .30, .31), segments=36, ring_count=20)
    v = np.array([q.co[:] for q in o.data.vertices])
    A.put(o, v * (1 + .10 * np.sin(3.1 * v[:, :1] + 1) * np.cos(2.7 * v[:, 2:3]) + .06 * np.sin(5 * v[:, 1:2] + 2 * v[:, :1])))
    K.prim("cone", "pot", K.pbr("b_pot", (.50, .33, .135), .9, bump=.7, bscale=16), PT, loc=(-.20, 0, .66), rot=(0, -.35, 0), radius1=.09, radius2=.01, depth=.18, vertices=16)
    for q in (-1, 1):
        for i in range(3):
            K.tube("whk", [(q * .10, -.29, .30 - .03 * i), (q * .34, -.36, .33 - .06 * i), (q * .52, -.34, .30 - .09 * i)], .007, INK(), PT)
    ball(S0.TOM(), PT, (0, -.315, .33), (.035, .025, .025))
    for x, y in ((-.18, -.10), (.18, -.08), (.05, .15)):
        cyl(K.pbr("b_pot", (.50, .33, .135), .9, bump=.7, bscale=16), PT, (x, y, .05), .045, .12, n=16)
    K.tube("ptl", [(.34, .05, .28), (.56, .05, .40), (.52, .05, .62), (.62, .05, .70)], .045, K.pbr("b_pot", (.50, .33, .135), .9, bump=.7, bscale=16), PT, [1.1, .9, .8, .4])
    pe = Eyes(PT, (0, -.27, .46), .70, .11)
    z = ziad((0, 0, 0))
    b = clerk()
    SC = [(ball(MUST(), None, (0, 0, -9), .02), random.Random(i).uniform(-1, 1), random.Random(i + 9).uniform(.5, 1.2)) for i in range(20)]
    keylight(1.4, (0, 2.2, 1.7))

    def anim(t, lt, u):
        sp = 2.2 * PI * (1 - ease(seg(u, .0, .42)))
        rl = seg(u, .74, .98)
        x = .55 + 2.3 * ease(rl)
        ed_ = max(0, (x - 1.95) / .9)
        PT.location = (x, 5.4, .75 + .12 * abs(math.sin(5 * PI * rl)) * (1 - rl) - 1.3 * ed_ ** 1.6)
        PT.rotation_euler = (0, 5.2 * ease(rl), sp if rl <= 0 else 0)
        TT.rotation_euler = (0, 0, sp)
        PT.scale = (1.35 + .05 * math.sin(7 * t) * (.46 < u < .7),) * 2 + (1.35 - .06 * math.sin(7 * t) * (.46 < u < .7),)
        pe.put((-.3, .3), 1.2, lt - 2.4, .8)
        st = math.sin(5 * t)
        bu(T, t, lt, b, -.85, 4.75, lerp(.35, .5, rl), z=.12, look=(.7, lerp(.0, -.5, rl)), wide=1.1 + .4 * (rl > .3), brow=lerp(.6, 1.3, rl), tilt=.05 * math.sin(3 * t), arms=(1.5, 1.95 + .12 * st * (rl <= 0)), blink=lt - 1.4)
        z.location = (2.75, 6.35, 0)
        c = ease(seg(u, .44, .60))
        pk = seg(u, .80, .86)
        zi(T, t, z, (lerp(.34, .10, c), lerp(-.28, -.26, c), lerp(1.05, 1.56, c), .1, .3), (lerp(-.34, -.13, c) - .20 * pk, lerp(-.28, -.27, c), lerp(1.05, 1.55, c), -.1, .3), 1, yaw=-.30, pitch=.10 * c, lean=0, brows=.6, blink=lt - .9)
        for o_, q, v_ in SC:
            e = seg(u, .02, .5)
            f = (3 * e + v_) % 1
            o_.location = (.55 + .7 * q * f, 5.3, 1.0 + 1.2 * v_ * f - 1.8 * f * f) if 0 < e < 1 else (0, 0, -9)
        dolly(ease(u), (-.75, .95, 1.45), (.65, .75, 1.55), (.15, 5.6, 1.15), (.55, 5.6, 1.12), lerp(26, 24, u), (.05, -.05))
        return {}
    return anim


def s_wall(S, T):
    """A museum hall, tall windows, red ropes; the bones hang on a high wall in a row, piece by piece, held by brass hooks: spines, a jaw, teeth; people small as chess pieces look up; Stromer straightens one last bone on a ladder."""
    P.air("rain51", 1.45)
    hb(K.pbr("b_mwl", (.12, .165, .095), .9, bump=.12, bscale=20), None, (0, 8.6, 3.0), (10, .05, 3.4), bevel=0)
    hb(IVOR(), None, (0, 8.52, .35), (10, .05, .06), bevel=0)
    hb(IVOR(), None, (0, 8.52, 5.4), (10, .08, .10), bevel=0)
    fl = K.pbr("b_mfl", (.30, .20, .095), .18, coat=.8)
    f2 = K.pbr("b_mf2", (.085, .060, .032), .18, coat=.8)
    for i in range(14):
        for j in range(8):
            hb(fl if (i + j) % 2 else f2, None, (-6.5 + i, 1.4 + j, -.03), (.498, .498, .03), bevel=0)
    for x in (-5.0, 5.4):
        hb(glow("b_mwi", (.95, .72, .34), .85), None, (x, 8.52, 3.1), (.62, .02, 1.6), bevel=0)
        for i in range(4):
            hb(O.WOOD(0), None, (x, 8.48, 1.6 + 1.0 * i), (.64, .02, .025), bevel=0)
        hb(O.WOOD(0), None, (x, 8.48, 3.1), (.025, .02, 1.6), bevel=0)
    SPS = []
    for i in range(8):
        h = .95 + .75 * math.sin(PI * (i + .8) / 9)
        E = spine(None, (-3.0 + .52 * i, 8.42, 2.55), h)
        SPS.append((E, i))
        ball(BRAS(), None, (-3.0 + .52 * i, 8.38, 2.72 + .5 * h), .025)
    JW = K.empty("jaw", (2.75, 8.40, 2.55))
    K.tube("jaw", [(-.72, 0, .05), (-.2, 0, -.04), (.25, 0, -.03), (.62, 0, .03), (.74, 0, .08)], .11, BONE(), JW, [1.3, 1.0, .72, .85, .5])
    for i in range(9):
        K.prim("cone", "jaw", IVOR(), JW, loc=(-.18 + .10 * i, -.03, .10), radius1=.026, radius2=.004, depth=.14, vertices=14)
    for i in range(5):
        K.tube("rib", [(1.95 + .32 * i, 8.42, 4.2), (2.08 + .32 * i, 8.36, 3.85), (2.0 + .32 * i, 8.42, 3.45)], .030, BONE(), None, [1.2, 1, .5])
    hb(BRAS(), None, (-.2, 8.46, 2.05), (1.0, .015, .16), bevel=.01)
    for i in range(3):
        hb(INK(), None, (-.2, 8.44, 2.13 - .08 * i), (.80 - .15 * i, .003, .015), bevel=0)
    for i in range(6):
        x = -4.2 + 1.65 * i
        cyl(BRAS(), None, (x, 7.1, .45), .03, .9, n=20)
        ball(BRAS(), None, (x, 7.1, .94), .055)
        cyl(BRAS(), None, (x, 7.1, .02), .14, .04, n=30)
        if i < 5:
            K.tube("rop", [(x, 7.1, .84), (x + .82, 7.05, .58), (x + 1.65, 7.1, .84)], .030, S0.TOM(), None)
    FO = []
    for i, (k, x, y, s, q) in enumerate((("lady", -2.2, 6.0, .80, .1), ("clerk2", -1.35, 5.8, .60, -.1), ("captain", .55, 6.2, .85, -.2), ("clerk1", 1.5, 5.9, .80, .1))):
        f = folk(k, (x, y, 0), PI + q, s)
        FO.append((f, i))
    LD = K.empty("lad", (1.15, 0, 0))
    for q in (-1, 1):
        K.tube("lad", [(q * .24, 7.4, .02), (q * .22, 8.36, 3.0)], .032, O.WOOD(2), LD)
    for i in range(8):
        cyl(O.WOOD(1), LD, (0, 7.45 + .105 * i, .30 + .325 * i), .020, .46, (0, PI / 2, 0))
    f = stromer(.95)
    b = clerk()
    LB = spine(None, (0, 0, -9), 1.15)
    keylight(1.35, (0, 1.6, 2.4))

    def anim(t, lt, u):
        for E, i in SPS:
            a = ease(seg(u, .02 + .04 * i, .14 + .04 * i))
            E.location.z = lerp(5.8, 2.55, a)
            E.rotation_euler = (0, .10 * math.sin(6 * t + i) * (1 - seg(u, .14 + .04 * i, .30 + .04 * i)), 0)
        f.R.location, f.R.rotation_euler.z = (1.15, 7.72, 1.32), PI
        q = ease(seg(u, .45, .75))
        f.pose(t, (0, .5), .3, .4, .1, -.12, 0, 0, 0, 9, a=(.20, -.44, 1.05 + .06 * math.sin(4 * t)), b=(-.28, -.44, 1.05))
        LB.location = (1.28, 8.30, lerp(2.45, 2.75, q))
        LB.rotation_euler = (0, .35 * (1 - q) + .05 * math.sin(5 * t) * (1 - q), 0)
        for g, i in FO:
            hd = seg(u, .3 + .1 * i, .4 + .1 * i)
            g.pose(t + i, (0, .6), .5, .6, .15 * math.sin(.9 * t + i), -.16, 0, 0, 0, 9, a=(.40, -.35, 1.15) if i in (1, 2) and hd > .5 else None, b=None)
        bu(T, t, lt, b, -3.35, 4.9, .5, z=0, look=(.6, .8), wide=1.15, brow=.8, tilt=.05 * math.sin(2 * t), arms=(1.5, 1.7), blink=lt - 1.9)
        dolly(ease(u), (-1.3, -1.7, 1.05), (.55, -1.35, 2.15), (-.6, 8, 2.45), (.15, 8, 2.35), lerp(23, 22, u), (.05, -.05))
        return {}
    return anim


def s_guard(S, T):
    """Back at the counter: Burghi leans over so far that he hangs by his wheel, nose to nose with the paper customer, the lamp between them; the customer slowly turns his head away; a small flame is mirrored in his eye; the rain grows louder."""
    P.air("nite51", 1.4)
    shelves(8.4, -6, 6, seed=73)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    counter(5.5, 1.35, .74, -1.5, bell=False)
    LP = K.empty("lmp", (-.45, 5.3, .80))
    V.lathe("lmp", [(.14, 0), (.13, .03), (.03, .06), (.025, .38), (0, .38)], BRAS(), LP, n=30)
    V.lathe("lmp", [(.27, .36), (.12, .58), (.05, .60)], S0.SHADE(), LP, n=50)
    ball(glow("b_blb", (1, .78, .40), 2.6), LP, (0, 0, .42), .06)
    K.light("POINT", (-.45, 5.0, 1.15), 130, (1, .74, .40), .12)
    Sp = Spino("croc", "short", "thin")
    b = clerk()
    FL = [K.mesh("fla", np.zeros((3, 3)), [(0, 1, 2)], glow("b_fl%d" % i, ((1, .30, .040), (1, .55, .10))[i], 1.2), None, smooth=False) for i in range(2)]
    keylight(1.0, (0, 2.0, 1.6))

    def anim(t, lt, u):
        ln = ease(seg(u, .10, .34))
        aw = ease(seg(u, .52, .72))
        bu(T, t, lt, b, lerp(-1.9, -1.35, ln), 5.35, .55, z=lerp(.40, .72, ln), look=(.9, .1), wide=1.2, brow=lerp(.6, 1.1, ln), tilt=.30 * ln, arms=(1.6 + .1 * math.sin(4 * t), 1.95 + .15 * math.sin(4 * t)), blink=lt - 1.6)
        H_ = Sp.put(t, (2.55, 5.8, 0), PI, 1.55, .05 + .04 * aw, (lerp(.70, .52, aw), lerp(.44, .56, aw), lerp(-.05, -.35, aw)), 0, (lerp(-.7, .5, aw), lerp(0, -.6, aw)), lerp(1.1, .8, aw), lt - 1.1, 1.45, .05, 0, None, ((.20, -.26), (.28, -.28)))
        w = Sp.E.matrix_basis @ (H_ + Vector((.09, -.24, .16 + .02)))
        k = ease(seg(u, .72, .84))
        for i, o in enumerate(FL):
            h = k * (.11 + .03 * math.sin(11 * t + 2 * i)) * (1 - .35 * i)
            A.put(o, np.array([(w.x - .035 + .01 * i, w.y - .02 - .01 * i, w.z - .03), (w.x + .035 - .01 * i, w.y - .02 - .01 * i, w.z - .03), (w.x + .012 * math.sin(9 * t + i), w.y - .02 - .01 * i, w.z - .03 + max(.001, h))]) if k > 0 else np.array([(0, 0, -9), (.01, 0, -9), (0, 0, -8.99)]))
        dolly(ease(u), (-.35, .75, 1.45), (.75, 2.65, 1.72), (.05, 5.8, 1.38), (.85, 5.8, 1.60), lerp(24, 28, ease(u)), (.05, -.04))
        return {}
    return anim
