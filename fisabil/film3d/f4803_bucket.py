"""FILM 48, scene 3: a bucket of light.

Lines: 0 B give me a bucket! I shall take a proof to the company! | 1 Z that is what they did! they let a bucket down into the sea! | 2 B and what did they find in it? a lamp? | 3 Z small points of light... steady, they do not blink! | 4 B I shall stir it with my spoon... where did the light go?! | 5 Z when they stirred it... the light faded! and that is the strange thing! | 6 B and where is the strange thing? I too go out if somebody shakes me! | 7 Z the light of the sea that we know... does exactly the opposite! | 8 B a culprit that is afraid of a spoon! I shall write that down!"""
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
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from circus import Lens, spot, moss, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    import milky as Y0
    from milky import BRAS, Bac, Bill, Boat, Bucket, Crow, Eye, Fish, IVOR, LUM, Meter, Milk, Noct, OLIV, STEEL, Yacht, insp, room, specks, spoon, swim
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "PNAS"), (3, 3, "PNAS"), (5, 5, "PNAS"), (7, 7, "PNAS")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_give)), dict(t0=w(1) - .3, f=live(s_rope)), dict(t0=w(2) - .3, f=live(s_look)), dict(t0=w(3) - .3, f=live(s_points)),
            dict(t0=w(4) - .3, f=live(s_stir)), dict(t0=w(5) - .3, f=live(s_fade)), dict(t0=w(6) - .3, f=live(s_shake)), dict(t0=w(7) - .3, f=live(s_other)),
            dict(t0=w(8) - .3, f=live(s_afraid))]


def s_give(S, T):
    """The boat's locker: Burghi throws out what he does not need: an umbrella, a boot, a lamp, a second Burghi mask; at last the bucket, puts it on over his cap by mistake, knocks: dong."""
    P.air("nite48", .80)
    stars(340, 31)
    Se = Milk()
    bt = Boat(meter=False, lamp=False)
    b = insp()
    bk = Bucket(0)
    BX = K.empty("box", (.0, 3.95, 0))
    hb(O.WOOD(0), BX, (0, 0, .16), (.36, .22, .18), bevel=.02)
    LD = K.empty("lid", (0, .22, .34), BX)
    hb(O.WOOD(1), LD, (0, -.22, .02), (.38, .24, .025), bevel=.015)
    FL = []
    for i in range(7):
        E = K.empty("fly", (0, 0, -9))
        if i % 3 == 0:
            ball(S0.TOM(), E, (-.08, 0, 0), (.13, .055, .055))
            cyl(S0.TOM(), E, (.02, 0, .10), .055, .20)
        elif i % 3 == 1:
            K.prim("cone", "umb", MUST(), E, loc=(0, 0, .12), radius1=.07, radius2=.01, depth=.45, vertices=24)
            K.tube("umb", [(0, 0, -.10), (0, 0, -.22), (.05, 0, -.26), (.08, 0, -.20)], .012, O.WOOD(0), E)
        else:
            cyl(BRAS(), E, (0, 0, 0), .06, .03)
            cyl(CREAM(), E, (0, 0, .08), .045, .12)
        FL.append((E, i))
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(1.0, (0, 2.8, 1.3))
    assert ll

    def anim(t, lt, u):
        Se.put(t)
        z0 = Se.at(0, 3.8) + .06
        bt.put(t, (.15, 3.85, z0), .0, roll=.05)
        dg = 1 - seg(u, .56, .62)
        BX.location = (.62, 3.86, z0 + .10)
        LD.rotation_euler = (-1.5 + .1 * math.sin(9 * t), 0, 0)
        w = math.sin(12 * t) * dg
        kn = seg(u, .66, .76)
        bu(T, t, lt, b, .0, 3.76, lerp(.75, .0, 1 - dg), z=z0 + .10, look=(.4 * dg, -.6 * dg), wide=1.2, brow=.5, tilt=(.18 + .05 * w) * dg + .05 * math.sin(9 * t) * (kn > 0), nod=.12 * dg, arms=(1.8 + .2 * w, lerp(2.5, 1.9 - .3 * w, dg)), blink=lt - 2.5)
        for E, i in FL:
            f = (u - .06 - .075 * i) / .16
            E.location = Vector((.62, 3.8, z0 + .4)).lerp(Vector((-2.6 + .5 * (i % 3), 3.4 + .5 * (i % 2), .0)), f) + Vector((0, 0, 1.5 * math.sin(PI * f))) if 0 < f < 1 else (0, 0, -9)
            E.rotation_euler = (7 * f, 5 * f, i)
        j = .02 * math.sin(50 * t) * (.76 < u < .84)
        if kn > 0:
            bk.put(t, (.0 + j, 3.77, z0 + lerp(2.75, 2.06, ease(kn))), 0, (PI, .10, 0))
        else:
            bk.put(t, (0, 0, -9))
        dolly(u, (.45, -.45, 1.15), (-.10, -.25, 1.45), (.10, 3.9, .95), (.0, 3.9, 1.18), 27, (-.05, .05))
        return {}
    return anim


def s_rope(S, T):
    """On the yacht: seven heads over the rim, a bucket goes down on a rope, rocks, dips; where it dips the light parts and closes again without a ripple of its own; it comes up full; Ziad has the rope's end round his hand."""
    P.air("nite48", .80)
    stars(420, 32)
    Se = Milk(amp=.6)
    Y_ = Yacht()
    bk = Bucket(26)
    RO = K.tube("rop", [(0, 0, 0)] * 10, .014, LEATHER(), None)
    z = Y0.ziad()
    ro = hb(O.WOOD(1), None, (-1.55, 3.25, .42), (.62, .40, .05), bevel=.02)
    for x in (-2.0, -1.1):
        cyl(O.WOOD(0), None, (x, 3.05, .0), .05, .9)
    ll = K.light("AREA", (.0, 2.4, -.2), 45, (.75, 1., .50), 3.5, tgt=(0, 4, 1.4))
    keylight(1.0, (0, 2.8, 1.3))
    assert ll and ro

    def anim(t, lt, u):
        d = ease(seg(u, .10, .38)) * (1 - ease(seg(u, .56, .88)))
        dip = seg(u, .34, .40) * (1 - seg(u, .54, .62))
        Se.put(t, [(-.45, 3.35, .25 + .7 * dip, -.05 * dip, .14)])
        Y_.put(t, (1.05, 5.6, Se.at(1.05, 5.6) + .06), .05, 1.05, look=.8)
        z.location = (-1.50, 3.28, .47)
        w = .05 * math.sin(9 * t) * (0 < d < 1)
        hd = (.62, -.18, 1.12 + w)
        zi(T, t, z, (*hd, .1, .3), (.30, -.32, 1.02 - w, -.1, .3), 1, yaw=.55, pitch=.22, lean=.10, brows=.8, blink=lt - 2.6)
        top = Vector(z.location) + Vector(hd)
        zz = lerp(.72, -.22, d)
        bk.put(t, (-.48 + .03 * math.sin(3 * t), 3.35, zz), 0, (.10 * math.sin(2.6 * t) * (1 - dip), .12 * math.sin(2.1 * t) * (1 - dip), 0))
        A.pts(RO, [tuple(top.lerp(Vector((-.48, 3.35, zz + .60)), q)) for q in np.linspace(0, 1, 10)])
        for o, *_ in bk.S:
            o.hide_render = u < .46
        dolly(u, (.25, -.75, 1.25), (-.25, -.95, 1.55), (-.10, 4.4, .82), (-.05, 4.4, .92), 26, (.05, -.05))
        return {}
    return anim


def s_look(S, T):
    """From inside the bucket: the round rim, over it Burghi's huge face with a torch, his cap falls in; he fishes with his claw: no lamp, no switch, no battery; he looks under the bucket."""
    P.air("nite48", 1.0)
    stars(420, 33)
    b = insp(cap=False)
    r = random.Random(3)
    ring(STEEL(), None, (0, 2.02, 1.32), .60, .05, (PI / 2, 0, 0))
    V.lathe("tun", [(.60, 0), (.50, 1.1)], K.pbr("w_tin", (.10, .13, .10), .35, metal=.6, bump=.3, bscale=9), None, n=90).rotation_euler = (PI / 2, 0, 0)
    TN = [o for o in bpy.data.objects if o.name.startswith("tun")][-1]
    TN.location = (0, 2.02, 1.32)
    SP = [(ball(LUM(1.8), None, (0, 0, -9), .012 * r.uniform(.6, 1.4)), r.random() * 6.28, r.random() ** .5, r.random()) for _ in range(60)]
    CP = K.empty("cp2", (0, 0, 0))
    V.lathe("cp2", [(.225, 0), (.232, .075), (.262, .135), (.250, .165), (.12, .195), (0, .198)], PETR(), CP, n=70)
    ring(MUST(), CP, (0, 0, .045), .231, .013)
    TC = K.empty("tor", (0, 0, 0))
    cyl(S0.TOM(), TC, (0, 0, 0), .035, .22, (PI / 2, 0, 0))
    cyl(BRAS(), TC, (0, -.13, 0), .055, .06, (PI / 2, 0, 0))
    ball(glow("w_bl", (1, .70, .28), 1.6), TC, (0, -.16, 0), (.045, .015, .045))
    ll = K.light("AREA", (.0, 1.4, .4), 16, (.75, 1., .50), 1.0, tgt=(0, 3.4, 1.4))
    keylight(1.05, (0, 2.6, 1.6))
    assert ll

    def anim(t, lt, u):
        for o, a, q, h in SP:
            o.location = (.52 * q * math.cos(a + .1 * t), 1.25 + .7 * h, 1.32 + .52 * q * math.sin(a + .1 * t))
        k = ease(seg(u, .0, .22))
        w = math.sin(5 * t)
        bu(T, t, lt, b, .06 * w * seg(u, .4, .5), lerp(4.0, 3.02, k), .05 * w, z=-.10, look=(.5 * w, -.3), wide=1.5, brow=-.3 + .8 * seg(u, .6, .7), tilt=.10 * w, nod=.05, arms=(2.3, 2.3 + .2 * w), blink=lt - 1.9)
        f = seg(u, .28, .48)
        CP.location = (.10 + .1 * f, lerp(2.9, 1.7, f), lerp(1.72, .98, f * f)) if u > .24 else (.05, lerp(3.98, 3.0, k), 1.60)
        CP.rotation_euler = (1.2 * f, .5 * f, .3)
        TC.location, TC.rotation_euler = (-.33, 2.42, 1.60 + .02 * w), (.35, 0, -.35 + .10 * w)
        cam((.04 * math.sin(.9 * t), -.35 + .25 * u, 1.32 + .03 * math.cos(1.1 * t)), (0, 3, 1.33), 30, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_points(S, T):
    """Night on the deck, the bucket on a crate: in it small points, still, like stars that somebody has forgotten to teach to twinkle; Ziad kneels, his face lit from below; one point after another is mirrored in the sky over him."""
    P.air("nite48", .70)
    stars(560, 34)
    Se = Milk(amp=.5)
    hb(O.WOOD(1), None, (0, 3.6, .02), (3.4, .95, .08), bevel=.02)
    for i in range(10):
        hb(O.WOOD(0), None, (0, 2.75 + .19 * i, .102), (3.4, .006, .002), bevel=0)
    hb(O.WOOD(0), None, (.62, 3.55, .30), (.34, .30, .20), bevel=.02)
    bk = Bucket(44, seed=5)
    bk.E.scale = (1.35,) * 3
    z = Y0.ziad((-.38, 3.75, .10))
    pl = K.light("POINT", (.62, 3.45, .75), 9, (.75, 1., .5), .15)
    keylight(.85, (0, 2.8, 1.3))
    assert pl

    def anim(t, lt, u):
        Se.put(t)
        bk.put(t, (.62, 3.55, .50), 0, turn=.10 * t)
        k = ease(seg(u, .10, .40))
        zi(T, t, z, (lerp(.40, .62, k), lerp(-.28, -.30, k), lerp(1.02, 1.10, k), .1, .3), (lerp(-.28, .30, k), -.34, lerp(1.0, .98, k), -.1, .3), 1, yaw=.50, pitch=.30, lean=.16 * k, brows=.8, blink=lt - 3.)
        dolly(u, (-.35, .15, 1.35), (.15, 1.25, 1.42), (.05, 3.7, 1.0), (.42, 3.6, .92), lerp(27, 30, u), (.05, -.04))
        return {}
    return anim


def s_stir(S, T):
    """Burghi with a big spoon stirs like a cook, tastes in the air, stirs faster: the points go out from the middle to the rim; dark; he looks in, looks at the spoon, looks behind the bucket, behind himself."""
    P.air("nite48", .85)
    stars(340, 35)
    Se = Milk(amp=.5)
    hb(O.WOOD(1), None, (0, 3.6, .02), (3.4, .95, .08), bevel=.02)
    hb(O.WOOD(0), None, (.46, 3.42, .30), (.34, .30, .20), bevel=.02)
    bk = Bucket(44, seed=6)
    bk.E.scale = (1.35,) * 3
    b = insp()
    sp = spoon(1.25)
    pl = K.light("POINT", (.46, 3.3, .85), 9, (.75, 1., .5), .15)
    WR = [ring(CREAM(), None, (0, 0, -9), .1, .006, (0, 0, 0)) for _ in range(2)]
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        Se.put(t)
        st = seg(u, .10, .16) * (1 - seg(u, .52, .58))
        out = ease(seg(u, .26, .50))
        a = 9 * t * st
        bk.put(t, (.46, 3.42, .50), out, turn=4 * t * st)
        pl.data.energy = 9 * (1 - out) + .2
        lk = seg(u, .62, .70)
        q = math.sin(3.4 * (u - .62) / .38 * PI) if lk > 0 else 0
        bu(T, t, lt, b, -.42, 3.72, .50 - .9 * lk * q, z=.10, look=(.5 * (1 - lk) + .7 * q, -.7 * (1 - lk)), wide=lerp(1.0, 1.7, out), brow=lerp(.5, 1.4, out), tilt=.06 * math.sin(9 * t) * st, nod=.14 * (1 - lk), arms=(1.8, lerp(2.0 + .10 * math.cos(a), 2.35, lk)), blink=lt - 9)
        if lk > 0:
            sp.location, sp.rotation_euler = (.16, 3.30, lerp(.9, 1.28, lk)), (.1, .3 + .2 * math.sin(4 * t), 0)
        else:
            sp.location, sp.rotation_euler = (.46 + .10 * math.cos(a), 3.42 + .10 * math.sin(a), .72), (.20 * math.sin(a), -.45 + .15 * math.cos(a), 0)
        for i, o in enumerate(WR):
            f = (1.4 * t + .5 * i) % 1
            o.location, o.scale = (.46, 3.42, .985) if st > 0 else (0, 0, -9), (.5 + 1.6 * f,) * 3
        dolly(u, (.35, -.10, 1.65), (-.15, .15, 1.45), (.05, 3.6, .92), (.0, 3.6, 1.02), 27, (-.05, .05))
        return {}
    return anim


def s_fade(S, T):
    """Two buckets side by side on a rail like a balance: one left in peace shines, one with a mechanical whisk in it is dark; Ziad stops the whisk with a finger: slowly, shyly, light comes back; he puts the finger to his lips."""
    P.air("nite48", .85)
    stars(360, 36)
    floor = K.pbr("w_dck", (.16, .09, .035), .5, bump=.2, bscale=6)
    hb(floor, None, (0, 6, -.05), (12, 6, .05), bevel=0)
    hb(PETR(), None, (.65, 4.3, .35), (1.35, .40, .06), bevel=.03)
    for q in (-1, 1):
        cyl(BRAS(), None, (.65 + q * 1.05, 4.3, .15), .05, .32)
    A1, A2 = Bucket(46, seed=7), Bucket(46, seed=8)
    for o in (A1, A2):
        o.E.scale = (1.5,) * 3
    WK = K.empty("wsk", (1.35, 4.3, 0))
    for i in range(4):
        a = PI * i / 4
        K.tube("wsk", [(.13 * math.sin(q) * math.cos(a), .13 * math.sin(q) * math.sin(a), .55 + .22 * math.cos(q)) for q in np.linspace(-2.9, 2.9, 24)], .007, BRAS(), WK)
    cyl(BRAS(), WK, (0, 0, 1.05), .014, .60)
    CR = K.empty("crk", (1.35, 4.3, 1.42))
    hb(S0.TOM(), CR, (0, 0, 0), (.16, .10, .10), bevel=.03)
    ke = Eyes(CR, (0, -.10, .02), .55)
    pl = [K.light("POINT", (x, 4.1, .95), 9, (.75, 1., .5), .15) for x in (-.05, 1.35)]
    z = Y0.ziad((-.95, 3.75, 0))
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sp = 1 - ease(seg(u, .40, .50))
        bk = ease(seg(u, .55, .92))
        WK.rotation_euler = (0, 0, 13 * lt * sp + 6 * (1 - sp))
        A1.put(t, (-.05, 4.3, .41), 0, turn=.08 * t)
        A2.put(t, (1.35, 4.3, .41), 1 - bk, turn=2.2 * lt * sp)
        pl[1].data.energy = .2 + 8.8 * bk
        CR.location.x = 1.35 + .012 * math.sin(60 * t) * sp
        ke.put((-.4, -.2 - .4 * bk), lerp(1.2, .7, bk), blink=lt - 2.4, brow=lerp(-.6, .8, bk))
        g = seg(u, .28, .40) * (1 - seg(u, .54, .62))
        s_ = seg(u, .64, .74)
        zi(T, t, z, (lerp(lerp(.34, .72, g), .06, s_), lerp(lerp(-.26, -.02, g), -.30, s_), lerp(lerp(1.05, 1.38, g), 1.44, s_), .1, .3), (-.28, -.24, 1.0, -.1, .4), 1, yaw=lerp(.70, .30, s_), pitch=.06, brows=.8 + .4 * s_, blink=lt - 2.9)
        dolly(u, (.25, -.10, 1.25), (-.25, -.25, 1.35), (.15, 4.3, .92), (.20, 4.3, .92), 27, (.04, -.05))
        return {}
    return anim


def s_shake(S, T):
    """Burghi proves it on himself: his lamp of a belly glows green gold; a big hand shaker machine for paint cans shakes him: he goes blurred, his eyes roll, the lamp goes out; he falls out as limp as a towel; ping, it comes on again."""
    P.air("room48", 1.15)
    room(1)
    MC = K.empty("mch", (0, 4.4, 0))
    hb(S0.TOM(), MC, (0, 0, .14), (1.0, .55, .14), bevel=.05)
    for q in (-1, 1):
        cyl(STEEL(), MC, (q * .85, 0, 1.0), .06, 1.6)
        for i in range(9):
            ring(BRAS(), MC, (q * .85, 0, .45 + .12 * i), .10, .018, (.2, 0, 0))
    hb(S0.TOM(), MC, (0, 0, 1.92), (1.0, .22, .09), bevel=.04)
    bl_ = ball(glow("w_bl", (1, .70, .28), 1.6), MC, (0, 0, 2.08), .08)
    PT = K.empty("plt", (0, 0, 0))
    hb(PETR(), PT, (0, 0, 0), (.62, .34, .04), bevel=.02)
    b = insp()
    LB = ball(LUM(1.4), bpy.data.objects["b_body"], (0, -.245, .02), (.085, .03, .085))
    li = [nd.inputs["Emission Strength"] for nd in LB.active_material.node_tree.nodes if "Emission Strength" in nd.inputs]
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sh = seg(u, .16, .22) * (1 - seg(u, .52, .58))
        fr = ease(seg(u, .62, .74))
        x, zz = .10 * math.sin(41 * t) * sh, .07 * math.sin(53 * t) * sh
        PT.location = (x, 4.4, .36 + zz)
        on = (1 - seg(u, .24, .34)) + seg(u, .86, .88)
        for i in li:
            i.default_value = 1.4 * on
        bl_.scale = (.08 * (1 + .3 * sh * (math.sin(30 * t) > 0)),) * 3
        bu(T, t, lt, b, x + .0, lerp(4.35, 3.55, fr), .10 + .5 * fr * (1 - seg(u, .86, .9)), z=lerp(.40 + zz, 0, fr), look=(.9 * math.cos(17 * t), .9 * math.sin(17 * t)) if .2 < u < .84 else (0, 0), wide=1.3 + .4 * sh, brow=.9, tilt=.25 * math.sin(37 * t) * sh + .55 * fr * (1 - seg(u, .84, .88)), nod=.25 * fr * (1 - seg(u, .84, .88)), arms=(lerp(2.4 + .3 * math.sin(47 * t) * sh, .35, fr * (1 - seg(u, .84, .88))), lerp(2.4 - .3 * math.sin(47 * t) * sh, .35, fr * (1 - seg(u, .84, .88)))), blink=9)
        dolly(u, (.25, -.35, 1.15), (-.15, -.05, 1.35), (.0, 4.2, 1.08), (.0, 4.0, 1.0), 27, (.05, -.05))
        return {}
    return anim


def s_other(S, T):
    """The usual sea light on a dark beach: Ziad draws his hand through a dark tide pool: a train of sparks wherever he touches, gone behind his fingers; he claps on the water: a flash crown; beside it the still bucket shines and shines."""
    P.air("nite48", .80)
    stars(380, 38)
    ground((.20, .14, .065), (.15, .11, .050), amp=.05)
    WT = K.mesh("poo", np.zeros((60 * 24, 3)), OK.grid(60, 24), K.pbr("w_poo", (.010, .040, .036), .08, coat=.8), None)
    a, f = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 24))
    r = random.Random(4)
    SP = [(ball(LUM(2.2), None, (0, 0, -9), .015), r.random(), r.random() * 6.28, r.random()) for _ in range(110)]
    for i in range(16):
        q = 2 * PI * i / 16
        ball(STONE_(i), None, (.55 + 1.50 * math.cos(q), 3.95 + .82 * math.sin(q), .02), (.22 + .05 * (i % 3), .17, .11))
    bk = Bucket(40, seed=9)
    pl = K.light("POINT", (1.75, 2.95, .55), 5, (.75, 1., .5), .15)
    z = Y0.ziad((-.72, 3.85, 0))
    keylight(.95, (0, 2.8, 1.3))
    assert pl

    def anim(t, lt, u):
        def hand(v):
            return Vector((.10 + .60 * math.sin(2.6 * v), 3.62 + .16 * math.cos(3.4 * v), .08))
        A.put(WT, np.stack([.55 + 1.42 * f * np.cos(a), 3.95 + .76 * f * np.sin(a), .045 + .008 * np.sin(14 * f - 6 * t)], -1).reshape(-1, 3))
        cl = u > .70
        h = hand(t) if not cl else Vector((.45, 3.60, .08 + .5 * max(0, math.sin(PI * (1 - seg(u, .70, .78))))))
        lc = h - Vector(z.location)
        zi(T, t, z, (lc.x, lc.y, max(.62, lc.z + .55), .1, .2), (-.24, -.30, .98, -.1, .4), 1, yaw=.50, pitch=.30, lean=.30, brows=.9, blink=lt - 2.6)
        for o, p, q, g in SP:
            if not cl:
                e = (1.1 * t + p) % 1
                c = hand(t - .75 * e) + Vector((.10 * math.cos(q), .06 * math.sin(q), -.02 + .03 * g))
                s = .016 * (1 - e) ** 1.5
            else:
                e = min(1, max(0, (u - .78) / .16))
                c = Vector((.45 + (.25 + .75 * e) * math.cos(q) * (.4 + .6 * g), 3.65 + .5 * (.25 + .75 * e) * math.sin(q), .07 + .45 * g * math.sin(PI * e)))
                s = .020 * (e > 0) * (1 - e) ** .8
            o.location, o.scale = c, (s + .0001,) * 3
        bk.put(t, (1.75, 3.05, .03), 0)
        dolly(u, (.35, -.15, 1.45), (-.10, .25, 1.30), (.25, 3.9, .62), (.30, 3.8, .58), 27, (-.05, .05))
        return {}
    return anim


def s_afraid(S, T):
    """A wanted poster: Burghi pastes it on the mast: the outline of a spoon in a red ring; in the bucket beside him the lights huddle together when the spoon's shadow falls on them; he tips his cap to them, puts the spoon behind his back, whistles."""
    P.air("nite48", .85)
    stars(360, 39)
    Se = Milk(amp=.5)
    hb(O.WOOD(1), None, (0, 3.6, .02), (3.4, .95, .08), bevel=.02)
    cyl(O.WOOD(0), None, (.35, 4.15, 1.8), .16, 3.6)
    PO = K.empty("pos", (.35, 3.96, 1.42))
    hb(IVOR(), PO, (0, 0, 0), (.34, .006, .44), bevel=0)
    ball(PETR(), PO, (0, -.010, -.12), (.10, .006, .14))
    cyl(PETR(), PO, (0, -.010, .14), .022, .34)
    ring(S0.TOM(), PO, (0, -.014, 0), .30, .022, (PI / 2, 0, 0))
    hb(S0.TOM(), PO, (0, -.018, 0), (.30, .004, .022), (0, .78, 0), bevel=0)
    hb(O.WOOD(0), None, (1.15, 3.45, .28), (.32, .28, .18), bevel=.02)
    bk = Bucket(40, seed=10)
    bk.E.scale = (1.35,) * 3
    pl = K.light("POINT", (1.15, 3.3, .85), 8, (.75, 1., .5), .15)
    b = insp()
    sp = spoon(1.25)
    keylight(1.05, (0, 2.8, 1.3))
    assert pl

    def anim(t, lt, u):
        Se.put(t)
        h = seg(u, .42, .52) * (1 - seg(u, .62, .70))
        bk.put(t, (1.15, 3.45, .46), .35 * h, turn=.1 * t)
        for o, a, r, zz in bk.S:
            o.location = Vector(o.location).lerp(Vector((.09, .02, .06 + .10 * r)), .8 * h)
        pa = seg(u, .02, .20)
        PO.scale = (1, 1, 1) if pa > .3 else (.001,) * 3
        PO.rotation_euler = (0, .06 * (1 - pa), 0)
        hd = ease(seg(u, .64, .74))
        x = lerp(-.42, -.38, u)
        bu(T, t, lt, b, x, 3.55, lerp(.5, .15, hd), z=.10, look=(.6, lerp(.2, -.5, h)) if hd < .5 else (-.4, .5), wide=1.1 + .3 * h, brow=.3 + .8 * h, tilt=.10 * hd * math.sin(3 * t), arms=(lerp(1.8, 1.2, hd), lerp(lerp(2.3 + .2 * math.sin(12 * t) * (pa < 1), 2.1, h), 1.3, hd)), blink=lt - 2.8)
        if hd < .5:
            sp.location, sp.rotation_euler = (lerp(.20, .55, h), 3.20, lerp(.98, 1.18, h)), (.1, .6 + .3 * h, 0)
        else:
            sp.location, sp.rotation_euler = (x + .30, 3.95, .75), (0, .25, 0)
        dolly(u, (.45, -.35, 1.15), (-.25, -.15, 1.35), (.20, 3.8, 1.02), (.25, 3.8, 1.02), 27, (.05, -.05))
        return {}
    return anim


def STONE_(i):
    return K.pbr("w_sto%d" % (i % 3), ((.19, .17, .12), (.13, .14, .10), (.24, .19, .12))[i % 3], .8, bump=.5, bscale=7)
