"""FILM 47, scene 8: the queue of liars.

Lines: 0 B what a queue! everybody wants the shoe! | 1 Z this is a comet... he says it is his daughter's shoe! | 2 B where were you on that night, mister comet? | 3 Z he was not in front of the big ear! and comets do not sing with such power! | 4 B liar! and you, satellite? | 5 Z they calculated his path in the sky, and it did not match Wow's path! | 6 B and this flying scrap? | 7 Z they said perhaps it reflected a sound from Earth... then they found that this is very hard! | 8 B it fits nobody! and me too... I have a wheel!"""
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "arXiv"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_queue)), dict(t0=w(1) - .3, f=live(s_comet)), dict(t0=w(2) - .3, f=live(s_lamp)), dict(t0=w(3) - .3, f=live(s_scale)),
            dict(t0=w(4) - .3, f=live(s_sat)), dict(t0=w(5) - .3, f=live(s_paths)), dict(t0=w(6) - .3, f=live(s_scrap)), dict(t0=w(7) - .3, f=live(s_golf)),
            dict(t0=w(8) - .3, f=live(s_wheel))]


def s_queue(S, T):
    """The camera flies along a queue between golden ropes that winds over a small round planet and round its back: an oven, a star, a comet, a satellite, junk, a moon with a hat, a boot, a kettle, each with a number and one sock forward."""
    P.air("nite47", 1.15)
    stars(420, 101)
    PL = K.empty("pla", (0, 6.6, -2.6))
    ball(MARB(1), PL, (0, 0, 0), 3.0)
    WH = K.empty("whe", (0, 0, 0), PL)
    ov, pu, cm, sa, sc = Oven(), Pulsar(), Comet(), Sat(), Scrap()
    SL = []
    n = 18
    for i in range(n):
        S_ = K.empty("slt", (0, 0, 0), WH)
        S_.rotation_euler = (0, 2 * PI * i / n, 0)
        A_ = K.empty("sla", (0, 0, 3.0), S_)
        SL.append(A_)
        cyl(GILD(), A_, (.52, -.42, .22), .016, .44)
        ball(GILD(), A_, (.52, -.42, .45), .035)
    K.tube("rop", [((3.36 + .05 * math.cos(n * a)) * math.sin(a), -.42, (3.36 + .05 * math.cos(n * a)) * math.cos(a)) for a in np.linspace(0, 2 * PI, 240)], .018, S0.TOM(), WH)
    for k, (o, s) in enumerate(((ov, 1.1), (pu, .95), (cm, .95), (sa, 1.0), (sc, 1.05))):
        for j in range(1):
            o.E.parent = SL[k * 1]
    EX = []
    for i in range(5, n):
        E = K.empty("ext", (0, 0, 0), SL[i])
        q = i % 4
        foot(E, (.0, 0, 0), i % 3, 1.3)
        if q == 0:
            ball(CREAM(), E, (0, 0, .52), .24)
            h = K.empty("tph", (0, 0, .73), E)
            tophat(h, .7)
        elif q == 1:
            V.lathe("ket", [(.0, 0), (.20, .0), (.23, .12), (.14, .30), (.05, .33), (.03, .40), (0, .41)], S0.TOM(), E, n=60).location = (0, 0, .28)
        elif q == 2:
            hb(PETR(), E, (0, 0, .52), (.20, .16, .22), bevel=.05)
        else:
            ball(MUST(), E, (0, 0, .52), (.21, .21, .25))
            ring(GILD(), E, (0, 0, .52), .34, .03, (.35, .2, 0))
        EX.append((E, Eyes(E, (0, -.235 if q != 2 else -.175, .55), .62), i))
    keylight(1.15, (0, 2.8, 1.6))

    def anim(t, lt, u):
        WH.rotation_euler = (0, -.20 - 2.3 * u, 0)
        ov.put(t, (0, 0, 0), 0, .1, hop=.5, look=(-.6, 0), wide=1.1, s=1.05, lift=.6 * abs(math.sin(3 * t)))
        pu.put(t, (0, 0, 0), 0, .90, look=(-.6, 0), wide=.9)
        cm.put(t, (0, 0, 0), .2, .95, look=(-.6, .1), tail=.7)
        sa.put(t, (0, 0, 0), .5, .80, look=(-.6, .2), tilt=.05 * math.sin(4 * t))
        sc.put(t, (0, 0, 0), 0, .95, look=(-.6, 0), rattle=1.)
        for E, ey, i in EX:
            E.location, E.rotation_euler = (0, 0, .05 * abs(math.sin(5 * t + i))), (0, .06 * math.sin(4 * t + i), 0)
            ey.put(look=(-.6, 0), wide=1. + .2 * math.sin(i), blink=t + i, brow=.4)
        dolly(u, (-.35, .45, 1.15), (.35, .15, 1.35), (.0, 6.4, .70), (.05, 6.4, .62), 27, (.06, -.06))
        return {}
    return anim


def s_comet(S, T):
    """The comet enters like a diva: his tail knocks over the guests, a fan, a fur of ice; holds a photo of a baby comet with a giant shoe; sneezes: a cloud of ice; Ziad wipes snow off his shoulder and looks at the photo from very near."""
    palace(.95, True)
    gs = Guests(14, 55)
    cm = Comet()
    z = B0.ziad((-.85, 3.35, 0))
    PH = K.empty("pho", (0, 0, 0))
    hb(GILD(), PH, (0, 0, 0), (.19, .015, .23), bevel=.012)
    hb(CAPE(), PH, (0, -.017, 0), (.155, .003, .195), bevel=.001)
    ball(K.pbr("b_cic", (.62, .66, .48), .35, coat=.6, sss=.3), PH, (0, -.03, .05), (.075, .02, .07))
    Eyes(PH, (0, -.055, .065), .28)
    sh = Shoe(PH, False)
    sh.put((.02, -.05, -.12), (0, 0, .2), .34)
    IC = [(ball(K.pbr("b_cic2", (.62, .66, .48), .35, coat=.6), None, (0, 0, -9), .03), i) for i in range(26)]
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .24))
        s = seg(u, .66, .72)
        hu = seg(u, .56, .66) * (1 - s)
        gs.put(t, .3 + 1.2 * (u > .1) * (u < .35), look=(.1, 0), wide=1.5)
        x = lerp(2.9, .75, k)
        cm.put(t, (x, 4.15, .06 * abs(math.sin(5 * t)) * (1 - k)), lerp(.5, .15, k) , 1.25, look=(-.5, lerp(-.1, .8, hu)), wide=lerp(.7, 1.3, hu) if s == 0 else .4, brow=lerp(.4, 1.2, hu), talk=max(hu, 1 - seg(u, .72, .85) if s > 0 else 0), blink=9. if hu + s > 0 and u < .8 else lt - 1.2)
        cm.E.rotation_euler = (.12 * hu - .30 * math.sin(PI * seg(u, .66, .78)), 0, .15)
        PH.location, PH.rotation_euler = (x - .62, 3.72, 1.02), (-.08, .05 * math.sin(3 * t), .05)
        PH.scale = (1.15,) * 3
        f = seg(u, .67, .86)
        for o, i in IC:
            a = i * 2.4
            p0 = Vector((x - .05, 3.75, .72))
            o.location = p0 + Vector((-1.4 * f * (.5 + .5 * ((i * .37) % 1)) + .2 * math.cos(a) * f, -.6 * f * ((i * .61) % 1), .45 * math.sin(a) * f + .5 * f - 1.1 * f * f)) if 0 < f < 1 else (0, 0, -9)
        g = seg(u, .74, .84)
        zi(T, t, z, (lerp(.26, .16, g), -.30, lerp(1.0, 1.35, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, lean=.10 * seg(u, .30, .40) * (1 - s), brows=lerp(.5, 1.1, s), blink=.05 if 0 < f < .4 else lt - 1.6)
        dolly(u, (-.55, -.35, 1.05), (.10, .0, 1.35), (.10, 4.0, .95), (.02, 3.9, 1.05), 27, (.05, -.05))
        return {}
    return anim


def s_lamp(S, T):
    """A questioning like in an old film: one hanging lamp, a small table, smoke from the ice; Burghi in a hat with a notebook turns the lamp into the comet's face; the comet sweats, that is, melts, a puddle grows, a duck swims in it."""
    P.air("nite47", .8)
    hb(K.pbr("b_dfl", (.12, .085, .05), .35, coat=.5, bump=.2, bscale=9), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    for i in range(14):
        hb(K.pbr("b_bld", (.30, .20, .08), .7), None, (-2.4 + .37 * i, 6.2, 1.5), (.16, .02, 1.3), (0, 0, .35), bevel=.005)
    cm = Comet()
    b = prince(False)
    LA = K.empty("lmp", (.25, 3.9, 2.9))
    cyl(INK(), LA, (0, 0, -.45), .008, .9)
    V.lathe("lsh", [(.04, .16), (.08, .14), (.30, 0), (.29, 0), (.07, .12)], S0.TOM(), LA, n=70).location = (0, 0, -1.08)
    ball(glow("b_lmp", (1, .72, .30), 1.8), LA, (0, 0, -1.02), .07)
    pl = K.light("POINT", (0, 0, 0), 75, (1, .74, .40), .06)
    hb(O.WOOD(0), None, (-.02, 3.75, .50), (.42, .28, .025), bevel=.01)
    for x in (-.36, .32):
        cyl(O.WOOD(0), None, (x, 3.75, .25), .022, .5)
    PU = cyl(K.pbr("b_pud", (.16, .24, .17), .05, coat=1.), None, (.85, 3.75, .006), 1., .012, n=100)
    DK = K.empty("duk", (0, 0, 0))
    ball(MUST(), DK, (0, 0, .05), (.10, .07, .06))
    ball(MUST(), DK, (-.07, 0, .14), .05)
    ball(S0.TOM(), DK, (-.12, 0, .13), (.03, .02, .012))
    ball(INK(), DK, (-.09, -.045, .155), .009)
    DR = [(ball(K.pbr("b_dro", (.30, .40, .28), .05, coat=1.), None, (0, 0, -9), (.020, .020, .032)), i) for i in range(9)]
    PF = Puffs(7, (.40, .42, .30), .09)
    keylight(.60, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .40))
        LA.rotation_euler = (0, lerp(.05 * math.sin(2 * t), -.42, k), 0)
        p = Vector((.25, 3.9, 2.9)) + Vector((-1.10 * math.sin(LA.rotation_euler[1]), 0, -1.10 * math.cos(LA.rotation_euler[1])))
        pl.location = p + Vector((0, -.12, -.12))
        m = seg(u, .30, 1.)
        cm.put(t, (.88, 4.15, 0), -.20, 1.15 * (1 - .14 * m), look=(-.6 * math.cos(5 * t * (u > .4)), .2), wide=lerp(.9, 1.6, k), brow=lerp(.2, 1.3, k), talk=.3 * k, tail=.35, blink=lt - .9)
        PU.scale = (.35 + .50 * m, .22 + .32 * m, 1)
        for o, i in DR:
            f = (1.1 * t + i / 9) % 1
            o.location = (.88 + .32 * math.sin(2.4 * i), 3.78, .95 - .9 * f * f) if u > .35 else (0, 0, -9)
        a = 1.4 * t
        DK.location, DK.rotation_euler = (.72 + .22 * math.cos(a), 3.42 + .06 * math.sin(a), .0 if u > .52 else -9), (0, .1 * math.sin(5 * t), .2 * math.sin(a))
        PF.put(.5 * t, (1.1, 4.4, .9), (0, 0, .4), .20)
        bu(T, t, lt, b, lerp(-.78, -.68, k), 3.55, .80, look=(.6, 0), wide=lerp(.6, .9, k), brow=-.8, tilt=lerp(0, .10, k), nod=.06, arms=(1.8, lerp(2.5, 2.1, k)), blink=lt - 1.8)
        dolly(u, (-.35, .25, .75), (.15, .35, 1.25), (.05, 3.9, .95), (.12, 3.9, .88), 27, (-.10, .06))
        return {}
    return anim


def s_scale(S, T):
    """A big fairground 'test your voice' tower: the comet sings with all his ice: the ball climbs to the ankle; he blows up, turns, tries again, nothing; then Ziad holds up the shoe, six notes: the ball flies up through the bell into the night."""
    P.air("nite47", 1.2)
    stars(300, 113)
    ground((.36, .18, .065), (.30, .15, .05))
    TW = K.empty("twr", (.05, 4.9, 0))
    hb(S0.TOM(), TW, (0, 0, 1.45), (.24, .07, 1.45), bevel=.03)
    hb(CREAM(), TW, (0, -.075, 1.45), (.10, .012, 1.36), bevel=.01)
    for i in range(13):
        hb(INK(), TW, (.0, -.090, .18 + .205 * i), (.05 if i % 3 else .085, .004, .008), bevel=0)
    for i in range(16):
        for q in (-1, 1):
            ball(glow("b_lmp", (1, .72, .30), 1.5), TW, (q * .19, -.09, .12 + .18 * i), .026)
    BL = K.empty("bel", (0, -.10, 3.0), TW)
    V.lathe("bll", [(.0, .32), (.10, .30), (.16, .12), (.26, 0), (.24, 0), (.12, .14), (0, .28)], GILD(), BL, n=70)
    BA = ball(MUST(), None, (0, 0, 0), .085)
    cm = Comet()
    sh = Shoe()
    z = B0.ziad((-1.05, 3.6, 0))
    ST = [(ball(glow("b_spk", (1, .76, .36), 2.2), None, (0, 0, -9), .02), i) for i in range(40)]
    keylight(1.1, (0, 2.8, 1.3))

    def anim(t, lt, u):
        s1, s2 = math.sin(PI * seg(u, .06, .26)), math.sin(PI * seg(u, .30, .52))
        g = seg(u, .60, .70)
        k = seg(u, .74, .82)
        h = .16 + .30 * s1 + .42 * s2 + 2.95 * ease(k) + 1.6 * seg(u, .82, .90)
        BA.location = (.05, 4.76, h)
        BL.rotation_euler = (0, .55 * math.sin(26 * t) * math.exp(-5 * max(0, u - .82) * 3) * (u > .815), 0)
        si = max(s1, s2)
        cm.put(t, (1.12, 4.05, 0), -.15, 1.05 * (1 + .10 * si), look=(-.4, lerp(.1, .9, k)), wide=lerp(1.0, .5, si) if k == 0 else 1.7, brow=lerp(.3, 1.2, max(si, k)), talk=si if k == 0 else .8, tail=.5, blink=9. if si > .3 else lt - 1.7)
        cm.E.rotation_euler = (.12 * si * math.sin(24 * t), .10 * si * math.sin(20 * t), -.15)
        zi(T, t, z, (lerp(.30, .40, g), lerp(-.30, -.20, g), lerp(1.0, 1.48, g), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.7, .5, g), pitch=-.12 * k, brows=lerp(.4, 1.1, g), blink=lt - 2.2)
        sh.put((-1.05 + lerp(.34, .46, g), 3.6 - lerp(.34, .24, g), lerp(1.03, 1.56, g)), (0, 0, -.5), .85, 6.9 * seg(u, .70, .82) if u > .70 else -1)
        f = seg(u, .82, .98)
        for o, i in ST:
            a = 2.4 * i
            r = (.2 + .8 * ((i * .61) % 1)) * f * 1.1
            o.location = (.05 + r * math.cos(a), 4.7, 3.05 + r * math.sin(a) - .5 * f * f) if 0 < f < 1 else (0, 0, -9)
        dolly(u, (-.35, .05, 1.0), (.15, -.95, 1.45), (.0, 4.6, 1.05), (.0, 4.6, 1.62), 26, (.05, -.05))
        return {}
    return anim


def s_sat(S, T):
    """Burghi stamps the comet's forehead with a stamp: next!; the satellite steps forward, combs his foil in Burghi's mirror eyes, does a pirouette on one sock, knocks with a wing against everything: a vase, a guest, Burghi's crown."""
    palace(.95, True, garland=False)
    gs = Guests(14, 57)
    sa, cm = Sat(), Comet()
    b = prince()
    VS = K.empty("vas", (1.55, 4.7, .62))
    V.lathe("vas", [(0, 0), (.10, 0), (.17, .16), (.09, .32), (.11, .38), (.09, .38), (.07, .32), (0, .1)], PETR(), VS, n=60)
    for i in range(5):
        K.tube("flw", [(0, 0, .3), (.06 * math.cos(1.3 * i), .06 * math.sin(1.3 * i), .52)], .008, GREEN(i), VS)
        ball(MUST() if i % 2 else S0.TOM(), VS, (.08 * math.cos(1.3 * i), .08 * math.sin(1.3 * i), .55), .045)
    cyl(MARB(1), None, (1.55, 4.7, .31), .17, .62, n=60)
    SM = K.empty("stm", (0, 0, 0))
    cyl(O.WOOD(0), SM, (0, 0, .10), .025, .16)
    ball(O.WOOD(0), SM, (0, 0, .20), .045)
    cyl(S0.TOM(), SM, (0, 0, 0), .07, .04)
    CR = crown(None, 1.)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, .4, look=(0, 0), wide=1.4)
        st = math.sin(PI * seg(u, .02, .14))
        go = ease(seg(u, .16, .36))
        cm.put(t, (lerp(.42, -3.2, go), lerp(3.9, 5.2, go), .05 * abs(math.sin(8 * t)) * (0 < go < 1)), lerp(0, 1.2, go), .85 * (1 - .10 * st), look=(-.3, .8 * (1 - go)), wide=1.0, brow=1.1, tail=.4)
        k = ease(seg(u, .26, .46))
        spn = seg(u, .54, .92)
        sa.put(t, (lerp(3.0, .72, k), 4.0, .05 * abs(math.sin(6 * t)) * (1 - k)), .25 + 4 * PI * ease(spn), 1.12, look=(-.3, .2), wide=.8, brow=.7, tilt=.08 * math.sin(4 * t) * (1 - spn), lift=.8 * (spn > 0) * (spn < 1), blink=lt - 1.9)
        hv = seg(u, .66, .86)
        VS.location, VS.rotation_euler = (1.55 + .7 * hv, 4.7, .62 + .35 * math.sin(PI * hv) - .55 * hv * hv), (0, 2.4 * hv, 0)
        hc = seg(u, .74, .96)
        bu(T, t, lt, b, -.68, 3.55, .65, look=(.6, .6 * hc), wide=1.1 + .4 * hc, brow=lerp(-.4, 1.1, seg(u, .7, .8)), tilt=.05 * math.sin(3 * t) - .18 * math.sin(PI * seg(u, .72, .86)), arms=(1.8, lerp(2.3, 1.9, st)), blink=lt - 1.3)
        SM.location, SM.rotation_euler = (lerp(-.22, .30, st), 3.35, lerp(1.18, 1.16, st)), (.2, 1.1 * st, 0)
        dolly(u, (-.45, .15, 1.15), (.20, -.45, 1.35), (-.05, 3.9, .95), (.10, 3.9, .95), 27, (-.05, .05))
        return {}
    return anim


def s_paths(S, T):
    """Ziad in a dark dome with the globe in his arms' reach: two threads across the sky: a coral one with the satellite on it like a bead, a gold one with the lady; they cross, run apart; he pulls a tape measure between the two: far too far."""
    P.air("nite47", 1.0)
    stars(420, 131)
    floor47()
    EA = earth((.35, 4.7, .75), .55)
    cyl(GILD(), None, (.35, 4.7, .07), .30, .14, n=60)
    def pth(q, a0, a1, tl, R_):
        a = lerp(a0, a1, q)
        return Vector((.35 + R_ * math.cos(a), 4.5 + .3 * math.sin(tl) * math.cos(a) - .55, .75 + R_ * math.sin(a) * math.cos(tl)))
    n = 60
    t1, t2 = K.tube("pt1", [(0, 0, 0)] * n, .012, S0.TOM(), None), K.tube("pt2", [(0, 0, 0)] * n, .014, GILD(), None)
    sa, ld = Sat(), Lady(36)
    TM = K.tube("tpm", [(0, 0, 0)] * 12, .016, MUST(), None)
    z = B0.ziad((-1.15, 3.45, 0))
    keylight(1.1, (0, 2.8, 1.3))

    def f1(q):
        return Vector((lerp(-.85, 1.75, q), 4.2, 1.35 + .75 * math.sin(PI * q) - .55 * q))

    def f2(q):
        return Vector((lerp(-.75, 1.65, q), 4.35, 1.55 + .45 * math.sin(PI * q) + .62 * q))

    def anim(t, lt, u):
        EA.rotation_euler = (0, 0, .3 * t)
        k1, k2 = ease(seg(u, .08, .42)), ease(seg(u, .28, .60))
        A.pts(t1, [tuple(f1(k1 * i / (n - 1))) for i in range(n)])
        A.pts(t2, [tuple(f2(k2 * i / (n - 1))) for i in range(n)])
        sa.put(t, tuple(f1(k1) - Vector((0, 0, .20))), .3, .34, look=(-.4, .2), wide=1.1, brow=lerp(.3, 1.2, seg(u, .7, .8)), blink=t)
        ld.put(t, tuple(f2(k2) + Vector((0, 0, .0))), .30, 1., turn=1.5 * t, arms=.8)
        g = seg(u, .66, .84)
        a, c = f1(1.) + Vector((.0, -.1, .06)), f2(1.) + Vector((0, -.1, .10))
        A.pts(TM, [tuple(a.lerp(a.lerp(c, ease(g)), i / 11)) for i in range(12)] if g > 0 else [(0, 0, -9)] * 12)
        zi(T, t, z, (lerp(.34, .44, k1), -.10, lerp(1.1, 1.50, k1) - .2 * g, .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, pitch=-.06, brows=lerp(.4, 1.0, g), blink=lt - 2.)
        dolly(u, (-.35, .15, 1.0), (.25, -.35, 1.45), (.05, 4.3, 1.10), (.15, 4.3, 1.30), 27, (.05, -.05))
        return {}
    return anim


def s_scrap(S, T):
    """A rattle in the dark hall: the heap of junk hides behind a column, only its eyes and one sock show; Burghi lures it with a cookie of iron on a string; it comes out step by step, loses a screw with each, blushes, hides behind its own bent plate."""
    palace(.9, True)
    sc = Scrap()
    b = prince()
    CO_ = K.empty("coo", (0, 0, 0))
    cyl(IRON(), CO_, (0, 0, 0), .10, .035, (PI / 2, 0, 0), n=6)
    cyl(INK(), CO_, (0, -.012, 0), .045, .035, (PI / 2, 0, 0), n=30)
    ST = K.tube("str", [(0, 0, 0)] * 8, .006, CREAM(), None)
    SW = [(cyl(O.BRASS(), None, (0, 0, -9), .022, .05, n=6), i) for i in range(6)]
    column((1.55, 4.75, 0), h=4.6, r=.30)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .78))
        st = abs(math.sin(5 * t)) * (0 < k < 1)
        x, y = lerp(1.72, .55, k), lerp(5.15, 3.95, k)
        sc.put(t, (x, y, .04 * st), -.15, 1.15, look=(-.6, -.1), wide=lerp(1.3, 1.0, k), brow=-.7, rattle=1. if u < .2 else .8 * st, lift=.7 * st, blink=lt - 1.)
        for o, i in SW:
            q0 = .30 + .08 * i
            f = seg(u, q0, q0 + .10)
            kk = ease(seg(q0, .22, .78))
            o.location = (lerp(1.72, .55, kk) + .15 * f, lerp(5.15, 3.95, kk) - .1 * f, max(.03, .5 - .5 * f * f)) if f > 0 else (0, 0, -9)
            o.rotation_euler = (7 * f, 3 * f + i, 0)
        c = lerp(-.05, -.20, k)
        bu(T, t, lt, b, lerp(-.55, -.78, k), 3.45, .85, look=(.6, -.2), wide=1.1, brow=lerp(-.2, .8, k), tilt=.10 + .03 * math.sin(3 * t), nod=.08, arms=(1.7, 2.15), blink=lt - 1.6)
        h = Vector((lerp(-.55, -.78, k) + .50, 3.25, 1.12))
        CO_.location = h + Vector((.10 + .05 * math.sin(3 * t), 0, -.52))
        A.pts(ST, [tuple(h.lerp(Vector(CO_.location), q)) for q in np.linspace(0, 1, 8)])
        assert c < 1
        dolly(u, (-.35, .15, .75), (.15, .35, 1.15), (.20, 4.2, .85), (.02, 3.9, .80), 27, (-.05, .05))
        return {}
    return anim


def s_golf(S, T):
    """An experiment on a green lawn: Ziad speaks into a horn on the ground, golden rings fly up to a tumbling heap of junk in the sky, scatter to all sides, one to a cow, one to a church bell, one into a hole; hardly one comes back to the ear."""
    P.air("day47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    sc = Scrap()
    V.lathe("hrn", [(.04, 0), (.06, .25), (.13, .50), (.30, .72), (.32, .73), (.28, .70), (.05, .3)], O.BRASS(), None, n=70).location = (-.62, 3.35, .12)
    BE = BigEar((1.15, 9.5, 0), .16)
    for i, (x, y) in enumerate(((-2.6, 8.8), (3.4, 9.6), (-3.8, 10.5))):
        house((x, y, 0), .9, i)
    CW = K.empty("cow", (1.65, 5.6, 0))
    ball(CREAM(), CW, (0, 0, .42), (.36, .17, .19))
    for p_, s_ in (((-.12, -.12, .48), (.13, .06, .10)), ((.18, -.12, .40), (.10, .06, .09))):
        ball(LEATHER(), CW, p_, s_)
    CH = K.empty("cwh", (-.42, -.03, .60), CW)
    ball(CREAM(), CH, (0, 0, 0), (.13, .10, .11))
    ball(K.pbr("b_msl", (.60, .36, .20), .6), CH, (-.09, -.03, -.045), (.08, .075, .055))
    ce = Eyes(CH, (-.02, -.10, .04), .42, rot=(0, 0, -.3))
    for x in (-.22, .22):
        for y in (-.09, .09):
            cyl(CREAM(), CW, (x, y, .14), .035, .28)
    r = random.Random(12)
    RG = []
    for i in range(18):
        a = r.uniform(-1.2, 1.2)
        RG.append((ring(glow("b_rng", (1, .66, .24), 1.6), None, (0, 0, -9), 1., .035, (0, 0, 0)), i, Vector((2.6 * math.sin(a * 2.2), r.uniform(-1.0, 1.4), r.uniform(-1.9, .6)))))
    z = B0.ziad((-1.05, 3.65, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        BE.put(.5)
        p1 = Vector((.42, 6.2, 2.55))
        sc.put(t, tuple(p1 - Vector((0, 0, .5))), .9 * math.sin(.8 * t), 1.05, look=(-.3, -.6), wide=1.4, brow=.2, rattle=.8, blink=t)
        sc.E.rotation_euler = (.4 * math.sin(.7 * t), .5 * math.sin(.9 * t), .5 * math.sin(.5 * t))
        p0 = Vector((-.62, 3.30, .95))
        for o, i, d in RG:
            f = (.42 * t + i / 18) % 1
            if f < .5:
                e = 2 * f
                p, s = p0.lerp(p1, e), .10 + .16 * e
                rot = (.85, .35, 0)
                o.hide_render = i % 3 != 0
            else:
                e = 2 * f - 1
                p, s = p1 + d * e, .26 * (1 - e) + .03
                rot = (d.y, d.x, 0)
                o.hide_render = False
            o.location, o.scale, o.rotation_euler = p, (s,) * 3, rot
        q = seg(u, .45, .52)
        CH.rotation_euler = (0, .25 * q + .05 * math.sin(3 * t), 0)
        ce.put(look=(-.3, .8 * q), wide=1 + .6 * q, blink=t)
        g = seg(u, .52, .66)
        zi(T, t, z, (lerp(.24, .42, g), lerp(-.32, -.14, g), lerp(1.20, 1.45, g), .1, .2), (lerp(-.12, -.42, g), lerp(-.34, -.14, g), lerp(1.20, 1.30, g), -.1, .3), 1, yaw=.45, lean=.10 * (1 - g), pitch=lerp(.05, -.12, g), brows=lerp(.6, 1.1, g), blink=lt - 2.1)
        dolly(u, (-.45, .05, .90), (.25, -.45, 1.45), (-.10, 4.8, 1.20), (.05, 4.8, 1.42), 26, (.05, -.05))
        return {}
    return anim


def s_wheel(S, T):
    """After the ball: tired feet, a heap of single socks, lights go out one by one; Burghi alone in the spotlight looks left, right, tries the shoe himself on his wheel: it turns once round with him, throws him flat; the shoe lands upright beside him."""
    palace(.75, True)
    b = prince()
    sh = Shoe()
    r = random.Random(8)
    for i in range(16):
        E = K.empty("sck", (1.25 + r.uniform(-.38, .38), 4.7 + r.uniform(-.25, .25), .06 + .055 * (i % 5)))
        E.rotation_euler = (r.uniform(-1.6, 1.6), r.uniform(-1, 1), r.uniform(0, 6))
        foot(E, (0, 0, 0), i % 3, 1.0)
    spot(None, (-.20, 3.8, 0), .75, .028)
    PF = Puffs(8, (.70, .55, .32), .08)
    keylight(1.0, (0, 2.8, 1.3))

    def anim(t, lt, u):
        lk = math.sin(5 * t) * (u < .30)
        k = seg(u, .30, .42)
        sp = seg(u, .50, .78)
        a = 4 * PI * sp ** 1.6
        fa = ease(seg(u, .78, .86))
        x, y = -.20, 3.8
        bu(T, t, lt, b, x + .25 * fa, y - .1 * fa, .20 + a * (sp < 1), z=.06 * math.sin(PI * k) + .10 * (k >= 1) * (1 - fa) + .42 * fa, look=(.8 * lk, -.5 * k * (1 - sp)), wide=lerp(1.0, 1.7, sp), brow=lerp(.1, 1.2, sp), tilt=.05 * math.sin(3 * t) + .15 * math.sin(11 * t) * sp * (1 - fa) + 1.40 * fa, arms=(lerp(1.8, 2.7, sp), lerp(1.9, 2.7, sp)), blink=lt - 1.2)
        if k < 1:
            p, rot = Vector((lerp(.42, x, ease(k)), lerp(3.35, y - .05, ease(k)), lerp(.02, .03, k) + .5 * math.sin(PI * k))), (0, 0, .5)
        elif fa <= 0:
            p, rot = Vector((x, y, .03)), (0, 0, .5 + a)
        else:
            f = seg(u, .78, .92)
            p, rot = Vector((lerp(x, -.95, f), lerp(y, 3.45, f), .02 + 1.1 * 4 * f * (1 - f) * .8)), (2 * PI * f, 0, .4)
        sh.put(p, rot, 1.05, (3 * t) % 7 if u > .92 else -1)
        PF.put(t, (x + .5, y - .1, .1), (0, 0, .3), .35 * math.sin(PI * seg(u, .84, .97)))
        dolly(u, (.25, .15, .85), (-.10, -.05, 1.10), (.12, 4.0, .78), (.05, 3.9, .62), 27, (-.05, .05))
        return {}
    return anim
