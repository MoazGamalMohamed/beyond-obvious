"""FILM 47, scene 15: the lamp on the stairs.

Lines: 0 B and so... we did not find the owner of the shoe! | 1 Z do not say that... say we have not found her yet! | 2 B I shall leave the shoe on the stairs... and the lamp lit! | 3 Z every night... many dishes listen to the sky! | 4 B and if somebody sings there... once more? | 5 Z we shall take the red pen... and write one word! | 6 B we write... wow! then we cry for joy! | 7 Z did you hear? somebody is knocking at the palace door! | 8 Z follow us. for in the next film, an animal of the sea... each time it grows old, turns back into a child!"""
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
    import ballkit as B0
    from ballkit import BigEar, CAPE, Cloud, Comet, GILD, Guests, HERS, Lady, MARB, Oven, Pulsar, Sat, Scrap, Shoe, coach, column, crown, cushion, floor47, foot, palace, prince, printout, six, stairs
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sweep)), dict(t0=w(1) - .3, f=live(s_yet)), dict(t0=w(2) - .3, f=live(s_stairs)), dict(t0=w(3) - .3, f=live(s_listen)),
            dict(t0=w(4) - .3, f=live(s_dream)), dict(t0=w(5) - .3, f=live(s_write)), dict(t0=w(6) - .3, f=live(s_joy)), dict(t0=w(7) - .3, f=live(s_knock)),
            dict(t0=w(8) - .3, f=live(s_next))]


def s_sweep(S, T):
    """Morning after the ball: paper stars, feathers, one sock; Burghi sweeps the hall with a broom, his crown hangs over one ear, sighs dust; the shoe on its cushion travels on his cape's hem behind him like on a sledge; last guests sleep on the stairs."""
    palace(.95, True, look="dawn47")
    gs = Guests(10, 111)
    b = prince()
    sh, cu = Shoe(), cushion()
    BR_ = K.empty("brm", (0, 0, 0))
    cyl(O.WOOD(1), BR_, (0, 0, .62), .018, 1.1)
    for i in range(26):
        a = 2.4 * i
        q = (i / 26) ** .5
        K.tube("brs", [(.05 * q * math.cos(a), .04 * q * math.sin(a), .12), (.17 * q * math.cos(a), .07 * q * math.sin(a), 0)], .010, MUST(), BR_)
    r = random.Random(5)
    LI = [(hb((MUST(), S0.TOM(), CREAM(), PETR())[i % 4], None, (0, 0, -9), (.045, .032, .003), bevel=0), r.uniform(-.9, 1.9), r.uniform(3.0, 4.2), r.random() * 6) for i in range(60)]
    foot(None, (1.25, 3.2, .03), 1, 1.1).rotation_euler = (1.4, 0, .7)
    PF = Puffs(7, (.60, .48, .30), .07)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .05, look=(0, -.5), wide=.15)
        w = math.sin(4.2 * t)
        x = lerp(-1.05, .15, u)
        bu(T, t, lt, b, x, 3.65, .65, look=(.5, -.5), wide=.75, brow=.9, tilt=.12 + .04 * w, nod=.10, arms=(1.75 + .12 * w, 1.85 + .12 * w), blink=lt - 1.7)
        BR_.location, BR_.rotation_euler = (x + .62 + .16 * w, 3.32, .03), (.18, -.42 - .16 * w, 0)
        for o, x0, y, q in LI:
            d = max(0, x + .75 + .16 * w - x0)
            o.location, o.rotation_euler = (x0 + d, y - .10 * min(1, d), .035 + .06 * abs(math.sin(9 * t + q)) * (0 < d < .3) + .015 * (q % 2)), (.4 * math.sin(q + 4 * d), .4 * math.cos(q + 3 * d), q + 2 * d)
        cu.location, cu.scale = (x - .72, 3.95, .06), (.85,) * 3
        sh.put((x - .72, 3.95, .15), (0, 0, -.6), 1.0, (1.4 * t) % 7)
        PF.put(t, (x + .85, 3.2, .06), (.3, 0, .15), .20)
        dolly(u, (-.45, .10, 1.05), (.25, -.15, 1.35), (.0, 4.0, .92), (.05, 4.0, .90), 27, (-.05, .05))
        return {}
    return anim


def s_yet(S, T):
    """A golden full stop as big as a football lies at the end of a sentence of blocks; Ziad rolls it aside with his foot, sets two more beside it: three dots; they hop one after another and grow wings: the sentence goes on out of the picture."""
    P.air("dawn47", 1.2)
    floor47()
    r = random.Random(3)
    BK = []
    for i in range(9):
        E = K.empty("blk", (-2.6 + .36 * i, 4.6, 0))
        hb((S0.TOM(), PETR(), CREAM())[i % 3], E, (0, 0, .28), (.155, .14, r.choice((.28, .20, .24))), bevel=.03)
        BK.append((E, Eyes(E, (0, -.155, .30), .42), i))
    DT = [ball(GILD(), None, (0, 0, -9), .17) for _ in range(3)]
    z = B0.ziad()
    WG = []
    for i in range(3):
        for q in (-1, 1):
            E = K.empty("wng", (0, 0, -9))
            for j in range(3):
                ball(CREAM(), E, (q * (.10 + .05 * j), 0, .02 * j), (.10, .03, .035), (0, -q * (.3 + .35 * j), 0))
            WG.append((E, i, q))
    SP = [(K.empty("spk", (0, 0, -9)), i) for i in range(10)]
    for E, i in SP:
        ball(glow("b_spk", (1, .76, .36), 2.2), E, (0, 0, 0), .022)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for E, ey, i in BK:
            E.location.z = .05 * abs(math.sin(4 * t - .6 * i)) * (u > .5)
            ey.put(look=(.7, 0), wide=lerp(.6, 1.2, seg(u, .3, .4)), blink=t + i)
        k = [1., seg(u, .30, .40), seg(u, .44, .54)]
        fly = ease(seg(u, .68, 1.))
        XS = (.62, 1.05, 1.48)
        ps = []
        for i, (o, q) in enumerate(zip(DT, k)):
            h = .22 * max(0, math.sin(7 * t - .9 * i)) * (u > .54)
            x0 = lerp(.62, XS[i], ease(seg(u, .06, .20))) if i == 0 else XS[i]
            p = Vector((x0 + .5 * fly, 4.55, .17 + h + (1.3 + .3 * i) * fly + (1 - q) * .9)) if q > 0 else Vector((0, 0, -9))
            o.location = p
            ps.append(p)
        for E, i, q in WG:
            e = seg(u, .60, .68)
            E.location, E.scale = ps[i] + Vector((q * .14, 0, .05)), (max(.01, e),) * 3
            E.rotation_euler = (0, -q * .6 * math.sin(19 * t + i), 0)
        for E, i in SP:
            f = (1.2 * t + i / 10) % 1
            p = ps[i % 3]
            E.location, E.scale = (p.x + .2 * math.sin(3 * i), p.y, p.z - .2 - .4 * f) if fly > 0 else (0, 0, -9), (1 - f,) * 3
        ln = max(seg(u, .26, .32) * (1 - seg(u, .38, .42)), seg(u, .42, .47) * (1 - seg(u, .54, .58)))
        z.location = (lerp(-.45, -.10, seg(u, .22, .32)), 3.80, 0)
        zi(T, t, z, (lerp(.30, .55, ln), lerp(-.28, -.02, ln), lerp(1.02 + .3 * fly, .95, ln), .1, .3), (-.28, -.24, 1.0, -.1, .3), 1, yaw=.60, pitch=.08 * (1 - fly) - .08 * fly, brows=.9, lean=.08 * ln, blink=lt - 1.6)
        dolly(u, (-.45, .05, 1.05), (.25, -.25, 1.35), (.05, 4.4, .82), (.22, 4.4, 1.10), 27, (.05, -.05))
        return {}
    return anim


def s_stairs(S, T):
    """Night, the great stairs quite empty; Burghi climbs with the shoe, sets it down in the middle of a step, straightens it, blows off the dust, hangs a lantern at the rail, goes, comes back, turns it by one finger's width; the light falls on six pipes."""
    palace(.70, True)
    b = prince()
    sh = Shoe()
    LA = K.empty("lan", (0, 0, 0))
    for zz in (0, .34):
        cyl(GILD(), LA, (0, 0, zz), .12, .03, n=6)
    cyl(glow("b_lmp", (1, .72, .30), 1.5), LA, (0, 0, .15), .055, .20)
    for i in range(6):
        a = PI * i / 3
        cyl(GILD(), LA, (.105 * math.cos(a), .105 * math.sin(a), .17), .008, .33)
    ring(GILD(), LA, (0, 0, .42), .06, .010, (PI / 2, 0, 0))
    PO = K.empty("pst", (1.30, 4.55, 0))
    K.tube("pst", [(0, 0, 0), (0, 0, 1.35), (-.08, 0, 1.55), (-.26, 0, 1.55), (-.30, 0, 1.48)], .026, GILD(), PO)
    ll = K.light("POINT", (0, 0, 0), 0, (1, .70, .32), .12)
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        p0 = seg(u, .06, .20)
        hg = ease(seg(u, .30, .42))
        gone = ease(seg(u, .50, .62)) * (1 - ease(seg(u, .68, .78)))
        tr = seg(u, .80, .90)
        stp = Vector((.45, 4.93, .165))
        sh.put(Vector((-.05, 3.55, 1.02)).lerp(stp, ease(p0)) + Vector((0, 0, .12 * math.sin(PI * p0))), (0, 0, lerp(.9, .25, tr)), 1.25, (1.6 * t) % 7 if u > .4 else -1)
        x = lerp(lerp(-.42, -.18, p0), -1.75, gone)
        bu(T, t, lt, b, x, lerp(3.75, 4.10, p0), lerp(.80, -.75, gone) if gone < 1 else .8, look=(.5, -.45), wide=1.0, brow=.8, tilt=.10 * math.sin(PI * p0) + .06 * tr, nod=.08, arms=(1.8, lerp(lerp(2.0, 1.7, p0), 2.5, math.sin(PI * hg)) - .25 * tr), blink=lt - 2.)
        LA.location = Vector((.05, 3.75, .95)).lerp(Vector((1.0, 4.55, 1.05)), hg) if u > .24 else (-.62, 3.45, .03)
        LA.rotation_euler = (0, .16 * math.sin(4 * t) * math.exp(-3 * seg(u, .42, 1.)) * hg, 0)
        ll.location, ll.data.energy = Vector(LA.location) + Vector((0, -.18, .16)), 30 * (.4 + .6 * hg)
        dolly(u, (-.35, .35, .95), (.25, 1.05, .95), (.05, 4.4, .72), (.35, 4.6, .55), 27, (.05, -.04))
        return {}
    return anim


def s_listen(S, T):
    """The whole Earth by night from far: on its rim dishes grow like flowers, large, small, hundreds, all open towards the stars, sway as in a wind; Ziad sits among them on the pole, legs crossed, eyes shut, a dish of leaves behind his ear."""
    P.air("nite47", 1.15)
    stars(620, 301)
    PL = K.empty("pla", (.25, 6.2, -2.35))
    ball(K.pbr("b_npe", (.045, .115, .095), .7, col2=(.10, .15, .045), cscale=1.6, bump=.3, bscale=6), PL, (0, 0, 0), 3.0)
    r = random.Random(11)
    DS = []
    for i in range(120):
        a, e = r.uniform(-1.35, 1.35), r.uniform(-.75, .9)
        if abs(a - .0) < .16 and abs(e + .1) < .30:
            continue
        d = Vector((math.sin(a) * math.cos(e), math.sin(e) * .9 - .05, math.cos(a) * math.cos(e))).normalized()
        E = K.empty("dsf", d * 2.98, PL)
        E.rotation_mode = "QUATERNION"
        E.rotation_quaternion = d.to_track_quat("Z", "Y")
        s = r.uniform(.16, .42)
        E.scale = (s,) * 3
        cyl(IRON(), E, (0, 0, .28), .05, .60, n=20)
        H_ = K.empty("dsh", (0, 0, .58), E)
        V.lathe("dsf", [(0, .04), (.30, .09), (.62, .27), (.64, .27), (.30, .06), (0, 0)], (CREAM(), CREAM(), MUST(), S0.TOM())[i % 4], H_, n=40)
        ball(glow("b_lmp", (1, .72, .30), 1.5), H_, (0, 0, .40), .06)
        cyl(IRON(), H_, (0, 0, .22), .018, .36, n=12)
        DS.append((H_, r.random() * 6, a, r.random()))
    z = B0.ziad((-.35, 5.15, .52))
    LF = K.empty("lef", (0, 0, 0))
    ball(GREEN(2), LF, (0, 0, 0), (.15, .02, .17))
    WV = [ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .010, (PI / 2 - .5, 0, 0)) for _ in range(5)]
    keylight(1.15, (0, 2.8, 1.4))

    def anim(t, lt, u):
        for H_, p, a, q in DS:
            k = ease(seg(u, .05 + .35 * q, .20 + .35 * q))
            w = .16 * math.sin(1.5 * t + 2 * a + .3 * p)
            H_.rotation_euler, H_.scale = (.18 + w, .5 * w, 0), (max(.02, k),) * 3
        g = seg(u, .20, .30)
        zi(T, t, z, (lerp(.32, .26, g), lerp(-.28, -.10, g), lerp(1.0, 1.52, g), .1, .4), (-.28, -.24, 1.0, -.1, .3), 1, yaw=.30, tilt=-.10 * g, pitch=-.05 * g, brows=.7, blink=.05 if u > .34 else lt - .8)
        LF.location, LF.rotation_euler = Vector(z.location) + Vector((.27, -.02, 1.60 - .2 * (1 - g))), (0, .3, 0)
        LF.scale = (max(.01, g),) * 3
        for i, o in enumerate(WV):
            f = (.4 * t + i / 5) % 1
            o.location = Vector((2.4, 9, 4.2)).lerp(Vector((.0, 5.2, 2.1)), f)
            o.scale = (.12 + .25 * f,) * 3
        dolly(u, (-.35, .55, 1.65), (.25, -.95, 1.95), (.0, 5.8, 1.45), (.12, 5.8, 1.35), 26, (.06, -.06))
        return {}
    return anim


def s_dream(S, T):
    """Burghi in bed under the arch window, moon; what he thinks comes out of the shoe as a bubble: inside it a tiny ball: the lady, the guests, the stairs, all in a glass globe; he peeps in, his breath mists it; it lifts off, pops: six sparks fall."""
    palace(.80, True, stars_=True, garland=False)
    b = prince(False)
    hb(O.WOOD(0), None, (-.55, 3.9, .20), (.85, .46, .13), bevel=.03)
    hb(CREAM(), None, (-.55, 3.9, .37), (.82, .43, .08), bevel=.05)
    hb(CAPE(), None, (-.55, 3.80, .50), (.70, .42, .05), bevel=.045)
    for x in (-1.38, .28):
        cyl(GILD(), None, (x, 3.9, .42), .035, .84)
        ball(GILD(), None, (x, 3.9, .88), .065)
    sh = Shoe()
    cyl(MARB(1), None, (.78, 3.75, .24), .20, .48, n=60)
    GB = K.empty("glb", (0, 0, 0))
    ball(GLASS(.07), GB, (0, 0, 0), .36)
    IN = K.empty("inn", (0, 0, -.16), GB)
    cyl(MARB(0), IN, (0, 0, -.02), .29, .02, n=60)
    for i in range(6):
        hb(MARB(1), IN, (0, .20 - .035 * i, .012 + .022 * (5 - i)), (.12, .02, .011 + .022 * (5 - i) * .5), bevel=.002)
    for i in range(7):
        a = PI * .1 + PI * .8 * i / 6
        ball(glow("b_st%d" % (i % 3), ((1, .78, .36), (1, .60, .22), (.92, .84, .58))[i % 3], .55), IN, (.23 * math.cos(a), -.10 * math.sin(a) - .05, .035), .028)
    ld = Lady(14)
    ld.E.parent = IN
    SP = [ball(glow("b_nt%d" % i, (1, .70, .24), 2.2), None, (0, 0, -9), .035) for i in range(6)]
    gl = K.light("POINT", (0, 0, 0), 0, (1, .74, .36), .1)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .30))
        fl = ease(seg(u, .66, .86))
        pop = u > .86
        c = Vector((.72, 3.70, .78)).lerp(Vector((.52, 3.45, 1.28)), k) + Vector((0, 0, .55 * fl + .02 * math.sin(3 * t)))
        GB.location, GB.scale = c, (max(.02, k) if not pop else .001,) * 3
        IN.rotation_euler = (0, 0, .5 * math.sin(.8 * t))
        ld.put(t, (0, -.02, .0), .24, 1., turn=2 * t, arms=.8)
        gl.location, gl.data.energy = c + Vector((0, -.45, .1)), 8 * k * (not pop)
        sh.put((.78, 3.75, .48), (0, 0, -.5), .95, (2 * t) % 7 if u < .3 else -1)
        bu(T, t, lt, b, -.45, 3.85, lerp(.30, .75, k), z=.16 + .05 * math.sin(2 * t), look=(.6, lerp(-.2, .6, fl)), wide=lerp(.8, 1.6, k) if not pop else .9, brow=lerp(.2, 1.2, k), tilt=lerp(.02, .18, k) - .16 * fl, arms=(1.8, lerp(1.7, 2.1, k) + .4 * fl), blink=lt - 1.3 if not pop else (u - .86) * 20)
        f = seg(u, .86, 1.)
        for i, o in enumerate(SP):
            a = 2 * PI * i / 6
            o.location = (c.x + .7 * f * math.cos(a), 3.4, c.z + .5 * f * math.sin(a) - 1.2 * f * f) if pop else (0, 0, -9)
        dolly(u, (-.25, .25, 1.15), (.20, .45, 1.45), (.05, 4.0, .92), (.12, 4.0, 1.12), 28, (-.05, .05))
        return {}
    return anim


def s_write(S, T):
    """A sheet as high as a house front, still blank; Ziad at the side with the great red pen on his shoulder like an oar, ready; at his feet a whole row of helpers: birds, comet, oven, satellite, junk, each with a red pen of its own size, pens up!"""
    P.air("dawn47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    hb(K.pbr("b_pap", (.80, .70, .48), .9, bump=.05), None, (.35, 7.0, 1.6), (2.3, .04, 1.65), bevel=.01)
    for i in range(15):
        for q in (-1, 1):
            cyl(INK(), None, (.35 + q * 2.2, 6.95, .10 + .22 * i), .045, .02, (PI / 2, 0, 0), n=20)
    ov, pu, cm, sa, sc = Oven(), Pulsar(), Comet(), Sat(), Scrap()
    red = K.pbr("b_red", (.62, .030, .012), .5, emit=(1, .06, .02), es=.10)
    PN = []
    for i in range(6):
        E = K.empty("pen", (0, 0, 0))
        cyl(red, E, (0, 0, .34), .030, .50, n=30)
        cyl(CREAM(), E, (0, 0, .07), .029, .05, n=30)
        K.prim("cone", "pen", INK(), E, loc=(0, 0, .02), rot=(PI, 0, 0), radius1=.026, radius2=.003, depth=.06, vertices=24)
        PN.append(E)
    z = B0.ziad((-1.05, 3.55, 0))
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        XS, YS = (-.15, .55, 1.25, 1.95, -.95), (4.9, 4.7, 4.9, 4.7, 5.4)
        for i, (o, s) in enumerate(((ov, .90), (pu, .85), (cm, .85), (sa, .72), (sc, .90))):
            k = ease(seg(u, .06 + .08 * i, .20 + .08 * i))
            up = seg(u, .56, .64)
            p = (XS[i], YS[i], .28 * math.sin(PI * k) + .12 * abs(math.sin(8 * t + i)) * up)
            o.put(t, (p[0], p[1], p[2] if k > 0 else -9), 0, s=s, look=(-.4, lerp(-.1, .7, up)), wide=1.1 + .3 * up, blink=t + i)
            h = lerp(.55, .95, ease(up))
            PN[i].location, PN[i].rotation_euler, PN[i].scale = (p[0] + .36, p[1] - .22, (p[2] + h - .3) if k > 0 else -9), (PI * 0 + .1, lerp(.25, .0, up) + .06 * math.sin(7 * t + i), 0), (.75,) * 3
        g = ease(seg(u, .56, .64))
        w = .03 * math.sin(7 * t)
        zi(T, t, z, (lerp(.34, .42, g), lerp(-.26, -.14, g), lerp(1.12, 1.52, g) + w, .1, .3), (-.26, -.28, 1.0, -.1, .3), 1, yaw=.55, pitch=-.06 * g, brows=lerp(.7, 1.1, g), blink=lt - 1.9)
        PN[5].scale = (1.9,) * 3
        PN[5].location, PN[5].rotation_euler = Vector(z.location) + Vector((lerp(.30, .44, g), lerp(-.30, -.18, g), lerp(.62, .92, g) + w)), (.1, lerp(-.55, .05, g), 0)
        dolly(u, (-.55, .05, .85), (.35, -.55, 1.35), (-.05, 5.0, 1.05), (.12, 5.0, 1.18), 26, (.05, -.05))
        return {}
    return anim


def s_joy(S, T):
    """The word itself: three letters of red ink as high as houses, W o w, wet, dripping; Burghi slides through the W like on a slide, loops the o, up, off the last w, tears of oil fly from him in two fountains, two small birds bring a bucket."""
    P.air("home47", 1.25)
    ground((.36, .18, .065), (.30, .15, .05))
    red = K.pbr("b_rdi", (.60, .045, .012), .08, coat=1., emit=(1, .08, .02), es=.05)
    pw = []
    for (x0, s) in ((-2.05, 1.15), (.0, .0), (.95, .85)):
        if s == 0:
            continue
        z0 = .16
        q = [(x0, 1.45 * s), (x0 + .32 * s, 0), (x0 + .68 * s, .95 * s), (x0 + 1.04 * s, 0), (x0 + 1.36 * s, 1.45 * s)]
        P_ = []
        for (a, b_), (c, d) in zip(q[:-1], q[1:]):
            P_ += [(lerp(a, c, f), 5.2, z0 + lerp(b_, d, f)) for f in (0, .06, .3, .7, .94)]
        P_.append((q[-1][0], 5.2, z0 + q[-1][1]))
        K.tube("wow", P_, .13, red, None)
        pw.append(P_)
    ring(red, None, (.26, 5.2, .66), .44, .13, (PI / 2, 0, 0))
    for x, h in ((-1.95, .5), (.26, .2), (1.4, .16)):
        K.tube("drp", [(x, 5.08, h + .1), (x, 5.06, h - .05)], .04, red, None)
    b = prince()
    TR = [(ball(K.pbr("b_oil", (.62, .28, .03), .08, coat=1.), None, (0, 0, -9), (.030, .030, .040)), i) for i in range(44)]
    BU = K.empty("bkt", (0, 0, 0))
    V.lathe("bkt", [(0, 0), (.13, 0), (.18, .24), (.17, .24), (.12, .02), (0, .02)], IRON(), BU, n=50)
    K.tube("bkh", [(-.17, 0, .23), (-.10, 0, .40), (.10, 0, .40), (.17, 0, .23)], .010, IRON(), BU)
    BD = []
    for q in (-1, 1):
        E = K.empty("brd", (0, 0, 0))
        ball(MUST() if q < 0 else S0.TOM(), E, (0, 0, 0), (.10, .085, .085))
        ball(INK(), E, (-.07, -.068, .03), .013)
        W_ = []
        for s in (-1, 1):
            w = K.empty("bwg", (.01, s * .06, .02), E)
            ball(PETR(), w, (.02, s * .07, 0), (.055, .085, .010))
            W_.append((w, s))
        BD.append((E, W_, q))
    keylight(1.3, (0, 2.8, 1.3))
    PT = pw[0] + [(.26 + .44 * math.cos(a), 5.2, .66 + .44 * math.sin(a)) for a in np.linspace(PI * .9, PI * .9 + 2 * PI, 24)] + pw[1]
    PT = [Vector(p) for p in PT]

    def anim(t, lt, u):
        k = seg(u, .02, .66) * (len(PT) - 1.001)
        i, f = int(k), k % 1
        p = PT[i].lerp(PT[i + 1], f)
        e = seg(u, .66, .78)
        if e == 0:
            x, y, zz = p.x, 4.72, max(0, p.z - .10)
        else:
            x, y, zz = lerp(PT[-1].x, .45, e), lerp(4.72, 3.75, e), lerp(PT[-1].z - .1, 0, e) + 1.0 * math.sin(PI * e) * .5
        ty = seg(u, .56, .74)
        bu(T, t, lt, b, x, y, .20, z=zz, look=(.2, .3), wide=1.6 - .8 * ty, brow=1.4, tilt=.25 * math.sin(3 * k) * (e == 0) + .05 * math.sin(9 * t), nod=-.08 * ty, arms=(2.5 + .2 * math.sin(9 * t), 2.5 - .2 * math.sin(9 * t)), blink=lt - 1.1)
        for o, j in TR:
            q = -1 if j % 2 else 1
            g = (1.3 * t + j / 44) % 1
            o.location = (x + q * (.16 + .75 * g), y - .28 - .15 * g, zz + 1.36 + .9 * g - 2.1 * g * g) if ty > .1 and zz + 1.36 + .9 * g - 2.1 * g * g > .03 else (0, 0, -9)
        bk = ease(seg(u, .70, .84))
        c = Vector((lerp(2.6, 1.22, bk), 3.55, lerp(2.0, .34, bk) + .03 * math.sin(7 * t)))
        BU.location, BU.rotation_euler = c, (0, .1 * math.sin(5 * t), 0)
        for E, W_, q in BD:
            E.location = c + Vector((q * .13, 0, .52))
            for w, s in W_:
                w.rotation_euler = (s * (.2 + .8 * math.sin(27 * t + q)), 0, 0)
        dolly(u, (.25, -.65, 1.15), (.0, -.25, 1.45), (.0, 4.8, .95), (.10, 4.5, .98), 26, (-.05, .05))
        return {}
    return anim


def s_knock(S, T):
    """Three knocks: the shoe on the stairs jumps at each, the lamp shakes; both turn their heads to the gate; under it a crack of light, and water creeps in, blue-green, with a small light bobbing in it; Ziad goes slowly nearer; the handle turns by itself."""
    P.air("nite47", 1.0)
    floor47()
    hb(CAPE(), None, (-1.95, 5.9, 2), (1.5, .12, 2.2), bevel=0)
    hb(CAPE(), None, (3.15, 5.9, 2), (1.5, .12, 2.2), bevel=0)
    hb(CAPE(), None, (.6, 5.9, 3.45), (1.1, .12, .9), bevel=0)
    K.tube("arc", [(.6 + 1.05 * math.cos(a), 5.78, 2.5 + 1.05 * math.sin(a)) for a in np.linspace(0, PI, 40)], .06, GILD(), None)
    hb(glow("b_sea", (.40, .80, .42), .9), None, (.6, 6.6, 1.3), (1.3, .02, 1.4), bevel=0)
    DR = K.empty("dor", (.6, 5.82, 0))
    for q in (-1, 1):
        hb(O.WOOD(0), DR, (q * .52, 0, 1.27), (.515, .05, 1.24), bevel=.02)
        for j in range(3):
            hb(GILD(), DR, (q * .52, -.055, .48 + .78 * j), (.40, .012, .28), bevel=.02)
            hb(O.WOOD(1), DR, (q * .52, -.062, .48 + .78 * j), (.36, .012, .24), bevel=.02)
    HD = K.empty("hdl", (.72, 5.72, 1.12))
    cyl(GILD(), HD, (0, 0, 0), .035, .07, (PI / 2, 0, 0))
    hb(GILD(), HD, (.10, -.05, 0), (.12, .018, .022), bevel=.008)
    WT = K.mesh("wat", np.zeros((30 * 40, 3)), OK.grid(40, 30), K.pbr("b_wat", (.035, .16, .12), .06, coat=1.), None)
    BL_ = K.empty("bob", (0, 0, 0))
    ball(glow("b_nt1", (1, .70, .24), 2.2), BL_, (0, 0, .05), .045)
    bl = K.light("POINT", (0, 0, 0), 0, (1, .72, .34), .08)
    sh = Shoe()
    cyl(MARB(1), None, (1.75, 4.5, .30), .22, .60, n=60)
    b = prince()
    z = B0.ziad()
    dl = K.light("POINT", (.6, 5.5, .15), 0, (.55, .95, .55), .2)
    keylight(.95, (0, 2.8, 1.3))
    F_, A_ = np.meshgrid(np.linspace(0, 1, 30), np.linspace(-1, 1, 40), indexing="ij")

    def anim(t, lt, u):
        kn = sum(math.exp(-16 * max(0, (u - q)) * 3) * (u >= q) for q in (.04, .11, .18))
        DR.location.y = 5.82 + .05 * kn * math.sin(60 * t)
        sh.put((1.75, 4.5, .60 + .16 * kn), (0, .2 * kn, -.6), 1.05, (2 * t) % 7 if u < .3 else -1)
        w = ease(seg(u, .28, .90))
        L_ = 1.9 * w + .01
        A.put(WT, np.stack([.6 + A_ * (.85 + .55 * F_ * w), 5.72 - L_ * F_ * (1 - .25 * A_ ** 2 + .08 * np.sin(5 * A_ + 2 * t)), .012 + .022 * (1 - F_ ** 3) + .006 * np.sin(9 * F_ - 5 * t + 4 * A_)], -1).reshape(-1, 3))
        BL_.location = (.6 + .15 * math.sin(1.5 * t), 5.72 - .72 * L_, .03 + .02 * math.sin(4 * t))
        bl.location, bl.data.energy = Vector(BL_.location) + Vector((0, -.1, .25)), 7 * (w > .1)
        dl.data.energy = 30 * seg(u, .22, .34)
        HD.rotation_euler = (0, .75 * ease(seg(u, .76, .90)), 0)
        k = ease(seg(u, .42, .72))
        z.location = (lerp(-.75, -.32, k), lerp(3.55, 4.35, k), 0)
        g = seg(u, .06, .14)
        zi(T, t, z, (lerp(.30, .50, k), lerp(-.28, .10, k), lerp(1.0, 1.10, k), .1, .3), (lerp(-.28, -.34, g), -.24, lerp(1.0, 1.35, g) - .25 * k, -.1, .3), 1, yaw=lerp(.2, .95, g), brows=lerp(.5, 1.3, g), lean=.06 * k, blink=lt - 2.2)
        bu(T, t, lt, b, lerp(1.05, 1.32, seg(u, .3, .5)), 3.6, lerp(-.5, -.15, g) + .3 * g, look=(-.3, .1), wide=1.3 + .4 * g, brow=lerp(.4, 1.3, g), tilt=.04 * math.sin(16 * t) * g, arms=(1.8 + .6 * g, 1.8 + .6 * g), blink=lt - 1.9)
        dolly(u, (-.05, -.55, 1.15), (.15, .35, 1.35), (.35, 5.0, 1.02), (.42, 5.0, .92), 26, (.05, -.05))
        return {}
    return anim


def s_next(S, T):
    """The next film: the door is open, behind it the sea by night; in the water light a round glass bell with many threads, old, wrinkled, with a walking stick and spectacles; it curls up into a ball... and out comes a baby one with a dummy; both heroes gape; the shoe sings once."""
    P.air("nite47", 1.15)
    stars(260, 311)
    Se = Sea()
    hb(GILD(), None, (-1.95, 4.9, 1.4), (.09, .10, 1.5), bevel=.02)
    hb(GILD(), None, (2.25, 4.9, 1.4), (.09, .10, 1.5), bevel=.02)
    ring(GILD(), None, (.15, 4.9, 2.55), 2.1, .07, (PI / 2, 0, 0))
    hb(MARB(1), None, (.1, 2.6, -.06), (4, 1.1, .10), bevel=.02)
    J_ = K.empty("jel", (0, 0, 0))
    gm = K.pbr("b_jly", (.30, .66, .42), .1, alpha=.30, coat=.6, emit=(.55, .95, .45), es=.10)
    im = K.pbr("b_jli", (.80, .20, .06), .5, emit=(1, .36, .10), es=.30)
    BL = V.lathe("jbl", [(0, .52), (.20, .49), (.36, .38), (.45, .18), (.46, .0), (.42, -.04), (.38, .12), (.28, .30), (0, .40)], gm, J_, n=90)
    ball(im, J_, (0, 0, .22), (.13, .13, .15))
    n = 22
    TH = [(K.tube("jth", [(0, 0, 0)] * 14, .010, CREAM(), J_, [1, .8, .5, .2]), 2 * PI * i / n) for i in range(n)]
    WR = [ring(gm, J_, (0, 0, .12 + .09 * i), .455 - .035 * i * i * .5, .012) for i in range(3)]
    ey = Eyes(J_, (0, -.43, .20), .95)
    GL = K.empty("gls", (0, -.50, .20), J_)
    for q in (-1, 1):
        ring(GILD(), GL, (q * .10, 0, 0), .095, .010, (PI / 2, 0, 0))
    ST = K.empty("stk", (.60, -.25, 0), J_)
    K.tube("stk", [(0, 0, -.55), (0, 0, .10), (-.05, 0, .20), (-.14, 0, .18)], .022, O.WOOD(0), ST)
    DM = K.empty("dum", (0, -.48, .06), J_)
    ring(S0.TOM(), DM, (0, -.03, 0), .045, .012, (PI / 2, 0, 0))
    ball(MUST(), DM, (0, 0, 0), (.055, .02, .045))
    jl = K.light("POINT", (0, 0, 0), 22, (.62, 1., .50), .2)
    SP = [(ball(glow("b_spk", (1, .76, .36), 2.2), None, (0, 0, -9), .018), i) for i in range(26)]
    b = prince()
    z = B0.ziad((-1.05, 3.45, .04))
    keylight(1.15, (0, 2.8, 1.3))
    assert BL and WR

    def anim(t, lt, u):
        Se.put(t, [])
        cu = ease(seg(u, .50, .60))
        ba = ease(seg(u, .64, .74))
        s = lerp(lerp(1.15, .42, cu), .72, ba)
        rise = ease(seg(u, .05, .26))
        c = Vector((.30, 5.0, lerp(-.8, 1.20, rise) + .06 * math.sin(2 * t)))
        J_.location, J_.rotation_euler = c, (4 * PI * cu * (cu < 1), 0, .15 * math.sin(1.4 * t))
        p = .07 * math.sin(4.2 * t)
        J_.scale = (s * (1 + p), s * (1 + p), s * (1 - p))
        for o in WR + [GL, ST]:
            o.scale = (max(.001, 1 - cu),) * 3
        DM.scale = (max(.001, ba) * 1.4,) * 3
        ey.put(look=(-.3, -.1), wide=lerp(.45, 1.5, ba), blink=lt - 1.6 if ba == 0 else lt - 6.5, brow=lerp(-.5, 1.1, ba))
        for o, a in TH:
            L_ = lerp(.85, .30, cu) + .10 * ba
            A.pts(o, [((.40 - .08 * q) * math.cos(a) + .06 * q * math.sin(3 * t + 5 * q + a), (.40 - .08 * q) * math.sin(a), -.03 - L_ * q + .02 * math.cos(3 * t + 6 * q + 2 * a)) for q in np.linspace(0, 1, 14)])
        jl.location = c + Vector((0, -.7, .2))
        f = seg(u, .62, .84)
        for o, i in SP:
            a = 2 * PI * i / 26
            o.location = c + Vector((1.2 * f * math.cos(a), -.5, 1.0 * f * math.sin(a))) if 0 < f < 1 else (0, 0, -9)
        g = seg(u, .60, .70)
        zi(T, t, z, (lerp(.46, .34, g), -.16, lerp(1.25, 1.42, g), .1, .4), (-.30, -.24, lerp(1.0, 1.35, g), -.1, .4), 1, yaw=.50, brows=lerp(.7, 1.4, g), blink=lt - 2.6)
        bu(T, t, lt, b, 1.40, 3.45, -.45, z=.04, look=(-.5, .2), wide=lerp(1.2, 1.7, g), brow=lerp(.6, 1.4, g), tilt=.04 * math.sin(3 * t), arms=(1.8 + .7 * g, 1.8 + .7 * g), blink=lt - 1.8)
        dolly(u, (-.25, -.65, 1.15), (.20, -.35, 1.45), (.15, 4.6, 1.15), (.15, 4.6, 1.22), 26, (-.05, .05))
        return {}
    return anim
