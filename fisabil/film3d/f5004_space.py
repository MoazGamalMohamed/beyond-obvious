"""FILM 50, scene 4: a witness from space.

Lines: 0 B I have a witness who does not lie! the satellite! | 1 Z and what did this witness see? | 2 B it saw a dark spot, exactly in the place of my island! | 3 Z but the spot is not a picture! | 4 B what is it then? the shadow of a fish? | 5 Z a program read the map, and cut out the place of the island! | 6 B you mean the witness read the answer from the paper of the accused?! | 7 Z exactly! it was no witness, it was a copier! | 8 B this is cheating! cheating in space!"""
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
    import milky as Y0
    import roost as N0
    from atlas import CHRT, PAP, PUM, SND, WAT, Chair, Chart, Crab, Hull, Land, Raft, Sea, Whale, deed, isle, mapsky, owner, palm, pum, rose, seller, swell, ziad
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_oath)), dict(t0=w(1) - .3, f=live(s_ask)), dict(t0=w(2) - .3, f=live(s_spot)), dict(t0=w(3) - .3, f=live(s_nophoto)),
            dict(t0=w(4) - .3, f=live(s_shadow)), dict(t0=w(5) - .3, f=live(s_scissors)), dict(t0=w(6) - .3, f=live(s_exam)), dict(t0=w(7) - .3, f=live(s_stamp)),
            dict(t0=w(8) - .3, f=live(s_cheat))]


class Sat:
    """The satellite as a person: a brass body, one big glass eye with lids, two olive wings, two thin arms. put(t, loc, rot, s, look, sweat, arms=(screen right, left) hand points in its own space)."""

    def __init__(self):
        self.E = E = K.empty("sat", (0, 0, 0))
        hb(BRAS(), E, (0, 0, 0), (.30, .26, .34), bevel=.05)
        hb(S0.TOM(), E, (0, 0, -.36), (.24, .20, .04), bevel=.02)
        cyl(INK(), E, (0, -.27, .05), .22, .10, (PI / 2, 0, 0), n=60)
        ring(BRAS(), E, (0, -.33, .05), .215, .025, (PI / 2, 0, 0))
        ball(IVOR(), E, (0, -.24, .05), (.185, .12, .185))
        self.p = ball(PETR(), E, (0, -.33, .05), (.085, .05, .085))
        self.q = ball(INK(), E, (0, -.36, .05), (.045, .03, .045))
        self.l = ball(BRAS(), E, (0, -.25, .20), (.20, .135, .09))
        for q in (-1, 1):
            cyl(STEEL(), E, (q * .44, 0, .0), .022, .30, (0, PI / 2, 0))
            for k in range(3):
                hb(OLIV(), E, (q * (.74 + .33 * k), 0, 0), (.150, .012, .26), bevel=.008)
                for j in range(3):
                    hb(MUST(), E, (q * (.74 + .33 * k), -.014, -.17 + .17 * j), (.15, .003, .004), bevel=0)
        cyl(STEEL(), E, (.12, 0, .45), .010, .24)
        ball(S0.TOM(), E, (.12, 0, .58), .035)
        V.lathe("dsh", [(0, 0), (.10, .02), (.17, .08), (.18, .09), (.10, .035), (0, .015)], IVOR(), E, n=40).location = (-.12, 0, .36)
        self.a = [K.tube("sar", [(0, 0, k * .1) for k in range(7)], .022, STEEL(), E) for _ in range(2)]
        self.h = [ball(IVOR(), E, (0, 0, 0), (.055, .035, .06)) for _ in range(2)]
        self.d = [ball(K.pbr("a_drp", (.50, .72, .56), .08, coat=1.), E, (0, 0, -9), .03) for _ in range(3)]

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), lid=.2, sweat=0., arms=((.5, -.2, -.5), (-.5, -.2, -.5)), tilt=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, tilt, rot), (s,) * 3
        self.p.location = (.075 * look[0], -.325, .05 + .075 * look[1])
        self.q.location = (.088 * look[0], -.362, .05 + .088 * look[1])
        self.l.location.z = .05 + .20 - .16 * lid
        for i, q in enumerate((1, -1)):
            p0, p1 = Vector((q * .28, -.12, -.16)), Vector(arms[i])
            A.pts(self.a[i], [tuple(p0.lerp(p1, k / 6) + Vector((q * .06, 0, -.10)) * math.sin(PI * k / 6)) for k in range(7)])
            self.h[i].location = p1
        for i, o in enumerate(self.d):
            e = (.9 * t + i / 3) % 1
            o.location = ((-.24, .25, -.20)[i], -.28, .30 - .55 * e) if sweat > .1 else (0, 0, -9)
            o.scale = (.022, .022, .034)


def s_oath(S, T):
    """A courtroom among the stars: from the black sky the satellite descends on a brass pulpit, raises one thin hand for the oath; Burghi points at it like a lawyer; below them turns the paper Earth."""
    P.air("nite50", 1.25)
    Et = Earth(1.7, (3.4, 15, 3.6))
    stars(240, 5, (16, 30))
    CO_ = K.empty("pul", (-.05, 6.4, 0))
    V.lathe("pul", [(0, -.6), (.55, -.6), (.42, -.3), (.36, .2), (.62, .75), (.70, .80), (.70, .86), (0, .86)], O.WOOD(1), CO_, n=60)
    ring(BRAS(), CO_, (0, 0, .83), .70, .03)
    s_ = Sat()
    b = owner()
    FL = hb(O.WOOD(0), None, (0, 5.6, -.05), (2.6, 1.7, .05), bevel=.03)
    ring(BRAS(), None, (0, 5.6, -.02), 2.0, .02)
    L_ = K.light("SPOT", (0, 4.4, 5.2), 420, (1, .84, .54), .3)
    L_.rotation_euler = (.42, 0, 0)
    keylight(1.0, (0, 2.6, 1.6))
    assert FL and L_

    def anim(t, lt, u):
        Et.E.rotation_euler = (0, 0, .15 * t)
        dn = ease(seg(u, .02, .32))
        oa = ease(seg(u, .40, .55))
        s_.put(t, (-.05, 6.1, lerp(4.2, 1.62, dn) + .03 * math.sin(2 * t)), .12 * math.sin(1.2 * t), 1.05, (.5 * math.sin(1.3 * t), -.2), .25, 0, ((.52, -.30, lerp(-.4, .52, oa)), (-.30, -.42, -.30)), .10 * math.sin(1.7 * t) * (1 - dn))
        bu(T, t, lt, b, lerp(2.3, 1.45, ease(seg(u, .1, .3))), 4.9, -.45, z=.07 * abs(math.sin(5 * t)), look=(-.7, .8), wide=1.2, brow=1.1, tilt=.08 * math.sin(3 * t), arms=(1.3, 2.5 + .2 * math.sin(7 * t)), blink=lt - 1.4)
        dolly(u, (.95, .0, .85), (-.65, .35, 1.35), (.15, 5.8, 1.55), (.2, 5.8, 1.42), lerp(22, 25, u), (-.05, .04))
        return {}
    return anim


def s_ask(S, T):
    """Ziad climbs the pulpit's steps and looks straight into the glass eye, which is as large as a window: he stands in it upside down; the eye blinks, two drops of sweat."""
    P.air("nite50", 1.35)
    stars(240, 9, (16, 30))
    s_ = Sat()
    ST = [hb(O.WOOD(1), None, (-1.35 + .35 * i, 5.2, -.10 + .16 * i), (.19, .7, .10 + .16 * i), bevel=.02) for i in range(3)]
    z = ziad((0, 0, 0))
    L_ = K.light("POINT", (-.4, 3.8, 2.2), 45, (1, .82, .50), .2)
    keylight(1.1, (0, 2.6, 1.6))
    assert ST and L_

    def anim(t, lt, u):
        i = min(2.0, 3.2 * seg(u, .0, .28))
        z.location = (lerp(-2.0, -.85, seg(u, 0, .28)), 5.0, .18 * i)
        zi(T, t, z, (.40, -.30, 1.30 + .04 * math.sin(3 * t), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.85, pitch=-.05, lean=.14 * seg(u, .3, .45), brows=.6 + .5 * u, blink=lt - 1.4)
        s_.put(t, (.95, 5.7, 1.55 + .03 * math.sin(2 * t)), -.62, 1.9, (-.8 + .5 * (math.sin(3 * t) > .3) * (u > .5), .1), .15 + .75 * (t % 1.7 < .12), 1. * (u > .35), ((.55, -.2, -.45), (-.32, -.42, -.30 + .03 * math.sin(20 * t))))
        dolly(u, (-.95, .7, 1.7), (.45, .75, 1.35), (.10, 5.3, 1.40), (.15, 5.3, 1.45), lerp(24, 26, u), (.05, -.04))
        return {}
    return anim


def s_spot(S, T):
    """From orbit: the sea turns below like a petrol-green plate with cream waves; the satellite flies over it, its beam runs across the water and stops: in the light a dark spot in the shape of the island; Burghi rides on one of the wings and cheers."""
    P.air("nite50", 1.35)
    stars(200, 12, (22, 34))
    SE = ball(K.pbr("a_see", (.045, .22, .17), .35, bump=.5, bscale=14, coat=.3), None, (0, 14, -9.0), 10.0)
    SE.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0
    a, r = M0.coast(0, 60)

    def on(x, y, k=10.03):
        return (x, y, -9.0 + math.sqrt(max(0, k * k - x * x - (y - 14) ** 2)))
    c = (.9, 9.6)
    p = [(c[0] + 1.75 * r[i] * math.cos(a[i]), c[1] + 1.35 * r[i] * math.sin(a[i])) for i in range(60)]
    SP_ = K.mesh("spt", np.array([on(*q) for q in p]), [tuple(range(60))], K.pbr("a_spk", (.010, .020, .014), .9), None, smooth=False)
    for k in range(12):
        y0 = 8.2 + .55 * k
        for j in range(9):
            x0 = -4.6 + 1.1 * j + .4 * (k % 2)
            if (x0 - c[0]) ** 2 / 1.2 + (y0 - c[1]) ** 2 / .7 > 1:
                K.tube("wav", [on(x0 + d, y0 + .05 * (i % 2), 10.04) for i, d in enumerate((-.14, -.07, 0, .07, .14))], .012, IVOR(), None)
    s_ = Sat()
    b = owner()
    BM = K.prim("cone", "bem", K.pbr("a_bem", (1, .84, .42), 1., alpha=.10, emit=(1, .78, .36), es=.5), None, loc=(0, 0, 0), radius1=.85, radius2=.10, depth=1., vertices=60)
    keylight(1.1, (0, 2.6, 2.4))

    def anim(t, lt, u):
        x = lerp(-3.0, .9, ease(seg(u, 0, .45)))
        P0 = Vector((x, 7.2, 2.95 + .05 * math.sin(2 * t)))
        s_.put(t, tuple(P0), .1, 1.05, (0, -.9), .1, 0, ((.55, -.25, .1), (-.55, -.25, .1)), .05 * math.sin(1.6 * t))
        g = Vector(on(x, 9.4))
        q = Vector((x, 7.2, 2.5))
        BM.location = (g + q) / 2
        BM.rotation_euler = (q - g).to_track_quat("Z", "Y").to_euler()
        BM.scale = (1, 1, (q - g).length)
        k = ease(seg(u, .30, .46))
        SP_.location.z = -.10 * (1 - k)
        bu(T, t, lt, b, x + 1.12, 7.05, -.3, z=3.22 + .08 * abs(math.sin(6 * t)) + .05 * math.sin(2 * t), look=(-.3, -.8), wide=1.3, brow=1.2, tilt=.1 * math.sin(4 * t), arms=(2.6 + .3 * math.sin(8 * t), 2.6 - .3 * math.sin(8 * t)), blink=lt - 1.7)
        dolly(u, (-1.0, .2, 3.9), (.9, .6, 3.3), (-.4, 7.6, 2.55), (.9, 7.8, 2.45), lerp(23, 24, u), (.06, -.05))
        return {}
    return anim


def s_nophoto(S, T):
    """The witness must show its photo album: Ziad turns the big page; under the glued spot there is no photograph at all but a piece of cut-out paper, hanging by one corner; the satellite covers its eye with both hands."""
    P.air("nite50", 1.5)
    room(4, 8.2, 13)
    hb(O.WOOD(1), None, (0, 5.4, .74), (2.0, .75, .05), bevel=.02)
    for x in (-1.8, 1.8):
        hb(O.WOOD(1), None, (x, 5.4, .36), (.06, .6, .36), bevel=.01)
    AL = K.empty("alb", (0, 5.35, .84))
    AL.rotation_euler = (.42, 0, 0)
    hb(LEATHER(), AL, (0, 0, -.03), (1.05, .62, .025), bevel=.02)
    for q in (-1, 1):
        hb(IVOR(), AL, (q * .52, 0, .01), (.49, .57, .015), bevel=.01)
    PG = K.empty("pag", (0, 0, .032), AL)
    hb(IVOR(), PG, (.50, 0, 0), (.48, .56, .005), bevel=.003)
    hb(PETR(), PG, (.50, 0, .008), (.38, .42, .003), bevel=0)
    hb(PETR(), AL, (.52, 0, .030), (.40, .44, .003), bevel=0)
    hb(PETR(), AL, (-.52, 0, .030), (.40, .44, .003), bevel=0)
    a, r = M0.coast(0, 50)
    FP = K.empty("fpp", (.35, .10, .045), AL)
    K.mesh("fpp", np.stack([.17 + .60 * r * np.cos(a), -.08 + .36 * r * np.sin(a), 0 * a], -1), [tuple(range(50))], K.pbr("a_blk", (.022, .030, .022), .9), FP, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
    hb(MUST(), AL, (.35, .12, .062), (.05, .02, .003), (0, 0, .6), bevel=0)
    hb(IVOR(), AL, (.52, 0, .034), (.28, .17, .001), bevel=0)
    s_ = Sat()
    z = ziad((0, 0, 0))
    L_ = K.light("SPOT", (0, 4.6, 4.2), 300, (1, .84, .54), .2)
    L_.rotation_euler = (.20, 0, 0)
    keylight(1.0, (0, 2.6, 1.8))
    assert L_

    def anim(t, lt, u):
        tu = ease(seg(u, .06, .26))
        PG.rotation_euler = (0, -PI * .985 * tu, 0)
        dr = ease(seg(u, .40, .62))
        FP.rotation_euler = (.25 * dr, -.75 * dr * (1 + .1 * math.sin(6 * t)), -1.25 * dr)
        z.location = (-.95, 6.35, 0)
        zi(T, t, z, (lerp(.80, .95, tu) - .35 * tu, -.46, 1.10 + .10 * math.sin(PI * tu), .1, .2), (-.32, -.34, 1.12, -.1, .3), 1, yaw=.35, pitch=.30 - .2 * seg(u, .7, .8), lean=.12, brows=.7, blink=lt - 1.2)
        cv = ease(seg(u, .55, .72))
        s_.put(t, (1.55, 6.5, 1.72 + .03 * math.sin(2 * t)), -.35, 1.0, (-.5, -.6), .2 + .3 * cv, 1. * (u > .3), ((lerp(.5, .14, cv), lerp(-.25, -.46, cv), lerp(-.3, .10, cv)), (lerp(-.5, -.13, cv), lerp(-.25, -.46, cv), lerp(-.3, .02, cv))))
        dolly(u, (-.65, 1.25, 2.35), (.45, 1.55, 1.85), (.1, 5.6, 1.12), (.25, 5.6, 1.10), lerp(23, 26, u), (-.04, .05))
        return {}
    return anim


def s_shadow(S, T):
    """What Burghi would like: a gigantic flat fish hangs under the sun and throws its shadow on the sea: the shadow has the shape of the island if it holds its fins in; a sweating assistant with a pole pushes it into position."""
    P.air("sea50", 1.2)
    SK = mapsky(24., 29)
    Se = Sea(.45, (1.5, 20), (-12, 12))
    F_ = Y0.Fish(MUST(), S0.TOM(), False)
    a, r = M0.coast(0, 60)
    SH = K.mesh("shw", np.zeros((60, 3)), [tuple(range(60))], K.pbr("a_shw", (.012, .060, .046), .9), None, smooth=False)
    b = owner()
    B_ = Y0.Boat(False, False)
    PL = K.tube("pol", [(0, 0, k * .2) for k in range(4)], .030, O.WOOD(1), None)
    RP = [K.tube("rop", [(0, 0, k * .2) for k in range(5)], .012, LEATHER(), None) for _ in range(2)]
    BA = [ball(S0.TOM(), None, (0, 0, 0), (.42, .42, .50)), ball(IVOR(), None, (0, 0, 0), (.42, .42, .50))]
    keylight(1.2, (0, 2.6, 2.4))

    def anim(t, lt, u):
        SK(t)
        Se.put(t)
        fx, fz = .75 + .25 * math.sin(1.2 * t), 2.15 + .10 * math.sin(1.6 * t)
        F_.put(t, (fx, 6.2, fz), (0, .06 * math.sin(2 * t), .10), 2.5, .25 + .2 * math.sin(5 * t), (0, -.8))
        for i, q in enumerate((-.55, .55)):
            BA[i].location = (fx + 1.2 * q, 6.4, fz + 1.75 + .08 * math.sin(2 * t + i))
            A.pts(RP[i], [(fx + q * (1 + .2 * k / 4), 6.3, fz + .62 + (.66) * k / 4) for k in range(5)])
        g = 1.0 + .12 * math.sin(2 * t)
        x, y = fx - .10 + g * 2.3 * r * np.cos(a), 5.9 + .95 * r * np.sin(a)
        A.put(SH, np.stack([x, y, Se.h(x, y, t) + .035], -1))
        h = float(Se.h(-1.3, 5.0, t))
        B_.put(t, (-1.55, 5.0, h + .02), .12, 1, 0, .05)
        ps = math.sin(4 * t)
        bu(T, t, lt, b, -1.15, 4.9, -.55, z=h + .15 + .05 * abs(ps), look=(.7, .8), wide=1.2, brow=.8, tilt=.12 * ps, arms=(2.2 + .2 * ps, 1.7), blink=lt - 1.2)
        A.pts(PL, [tuple(Vector((-.72, 4.85, h + 1.05)).lerp(Vector((fx - .75, 6.0, fz - .35 + .05 * ps)), k / 3)) for k in range(4)])
        dolly(u, (.85, .1, 1.0), (-.55, -.1, 1.75), (.0, 6.0, 1.75), (.05, 6.0, 1.6), lerp(22, 21, u), (.05, -.04))
        return {}
    return anim


def s_scissors(S, T):
    """Inside the witness: a tiny brass workshop; a mechanical reader runs along the chart on rails, stops at the island, a pair of tomato scissors cuts along its coast, the piece drops into a drawer; through the hole you see black."""
    P.air("room50", 1.15)
    room(3, 7.6, 15)
    C_ = Chart(3.3, 2.1, 1, 6)
    C_.put((0, 6.5, 1.65), (0, 0, 0), 1.)
    a, r = M0.coast(0, 90)
    CX, CZ = .55, 1.80
    X, Z_ = CX + 1.15 * r * np.cos(a), CZ + .62 * r * np.sin(a)
    HO = K.mesh("hol", np.stack([X, 0 * a + 6.47, Z_], -1), [tuple(range(90))], K.pbr("a_blk2", (.008, .010, .008), 1.), None, smooth=False)
    IS = K.empty("pic", (CX, 6.44, CZ))
    K.mesh("pic", np.stack([X - CX, 0 * a, Z_ - CZ], -1), [tuple(range(90))], SND(), IS, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.tube("pic", [(X[i % 90] - CX, -.01, Z_[i % 90] - CZ) for i in range(91)], .014, S0.TOM(), IS)
    for z_ in (.52, 2.86):
        cyl(BRAS(), None, (0, 6.32, z_), .030, 4.0, (0, PI / 2, 0))
    RD = K.empty("rdr", (0, 6.30, 0))
    cyl(BRAS(), RD, (0, 0, 1.69), .025, 2.4)
    for z_ in (.52, 2.86):
        cyl(PETR(), RD, (0, 0, z_), .085, .14, (PI / 2, 0, 0))
    HD = K.empty("rhd", (0, -.06, 1.8), RD)
    cyl(BRAS(), HD, (0, 0, 0), .15, .20, (PI / 2, 0, 0), n=50)
    ball(IVOR(), HD, (0, -.09, 0), (.115, .07, .115))
    PU = ball(INK(), HD, (0, -.15, 0), (.045, .03, .045))
    SC = K.empty("sci", (0, 0, 0))
    AR = []
    for q in (-1, 1):
        G_ = K.empty("scg", (0, 0, 0), SC)
        K.mesh("scb", np.array([(0, 0, -.04), (.46, 0, 0), (0, 0, .045)]), [(0, 1, 2)], STEEL(), G_, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .02
        K.tube("sch", [(0, 0, 0), (-.16, 0, -q * .05)], .022, S0.TOM(), G_)
        ring(S0.TOM(), G_, (-.27, 0, -q * .09), .10, .026, (PI / 2, 0, 0))
        AR.append((G_, q))
    ball(BRAS(), SC, (0, -.02, 0), .035)
    DW = K.empty("dwr", (CX, 6.1, .28))
    hb(O.WOOD(1), DW, (0, 0, 0), (.62, .26, .16), bevel=.02)
    hb(INK(), DW, (0, 0, .15), (.55, .20, .02), bevel=0)
    ball(BRAS(), DW, (0, -.28, 0), .04)
    PT = [(hb((CHRT(), SND())[i % 2], None, (0, 0, -9), (.03, .003, .02), bevel=0), i) for i in range(16)]
    keylight(1.05, (0, 2.6, 1.6))

    def anim(t, lt, u):
        rd = seg(u, .02, .30)
        RD.location.x = lerp(-1.6, CX, ease(rd)) + (1.35 * ease(seg(u, .30, .40)))
        HD.location.z = 1.8 + .55 * math.sin(9 * rd * PI) * (rd < 1)
        PU.location = (.04 * math.sin(6 * t), -.15, .03 * math.cos(5 * t))
        c = seg(u, .36, .74)
        i = int(c * 89.99)
        j = (i + 1) % 90
        dx, dz = X[j] - X[i], Z_[j] - Z_[i]
        SC.location = (X[i], 6.36, Z_[i]) if u > .33 else (2.6, 6.3, 3.4)
        SC.rotation_euler = (0, -math.atan2(dz, dx), 0)
        o = .30 + .26 * math.sin(16 * t)
        for G_, q in AR:
            G_.rotation_euler = (0, q * o * (c < 1), 0)
        fa = seg(u, .76, .90)
        IS.location = (CX, lerp(6.44, 6.12, min(1, 3 * fa)), CZ - 1.42 * fa * fa)
        IS.rotation_euler = (1.35 * fa, .25 * math.sin(9 * fa), 0)
        DW.location.z = .28 - .05 * math.sin(PI * seg(u, .90, .96))
        for o_, k in PT:
            e = (1.3 * t + k / 16) % 1
            o_.location = (X[i] + .25 * math.sin(5 * k) * e, 6.25, Z_[i] - .9 * e * e) if 0 < c < 1 else (0, 0, -9)
            o_.rotation_euler = (5 * e + k, 4 * e, 0)
        dolly(u, (-.95, 1.1, 1.35), (.95, 1.75, 1.75), (-.10, 6.3, 1.62), (.42, 6.3, 1.45), lerp(23, 27, u), (-.05, .05))
        HO.location = (0, 0, 0)
        return {}
    return anim


def s_exam(S, T):
    """A school class: the satellite sits at a tiny desk with its wings folded up and copies from the chart at the next desk, one eye squeezed; the chart covers its paper too late; Burghi, the teacher, stands up behind them like a thunder cloud."""
    P.air("room50", 1.3)
    room(0, 8.2, 17)
    s_ = Sat()
    C_ = Chart(1.0, .95, 0, 5)
    E_ = Eyes(C_.B, (0, -.05, .17), 1.05, .12)
    for q in (-1, 1):
        for w in (0,):
            hb(O.WOOD(1), None, (q * 1.02, 4.9, .62), (.72, .36, .035), bevel=.02)
            for x in (-.6, .6):
                hb(O.WOOD(1), None, (q * 1.02 + x, 4.95, .30), (.035, .28, .30), bevel=.01)
        hb(IVOR(), None, (q * 1.02 + .1, 4.78, .665), (.24, .18, .006), (0, 0, .1 * q), bevel=0)
    AN = K.empty("ans", (1.12, 4.78, .675))
    Land(AN, (0, 0, 0), .40, .24, 0, lines=0)
    CP = K.empty("cop", (-.92, 4.78, .675))
    Land(CP, (0, 0, 0), .40, .24, 0, lines=0)
    PC = K.tube("pcl", [(0, 0, 0), (.03, 0, .22)], .016, MUST(), None)
    b = owner()
    AP = ball(S0.TOM(), None, (-1.55, 4.75, .72), .065)
    keylight(1.2, (0, 2.6, 1.6))
    assert AP

    def anim(t, lt, u):
        w = ease(seg(u, .04, .55))
        CP.scale = (max(.01, w),) * 3
        cov = ease(seg(u, .60, .72))
        s_.put(t, (-.98, 5.45, 1.28 + .02 * math.sin(3 * t)), .28 * (1 - seg(u, .74, .8)), .92, (.95 * (1 - cov) - .5 * cov, -.45 + 1.2 * cov), .35 - .3 * cov, 1. * (cov > .5), ((.30 + .04 * math.sin(12 * t) * (1 - cov), -.62, -.52), (-.42, -.45, -.52)), .16 * (1 - cov))
        PC.location = (-.98 + .28 + .04 * math.sin(12 * t) * (1 - cov), 4.85, .70)
        C_.put((1.05 - .10 * cov, 5.35, 1.30), (0, .10 * cov, -.18), 1., 0)
        E_.put((-.9 * cov, -.5 * (1 - cov)), .7 + .6 * cov, lt - 1.2, -.7 * cov)
        up = ease(seg(u, .30, .48))
        bu(T, t, lt, b, .02, 6.35, .0, z=lerp(-1.1, .42, up) + .03 * math.sin(6 * t), look=(.5 * math.sin(3 * t), -.8), wide=1.3, brow=-1.1, tilt=.08 * math.sin(7 * t), arms=(2.3 + .15 * math.sin(9 * t), 2.3 - .15 * math.sin(9 * t)), blink=lt - 1.5)
        dolly(u, (.75, .5, 1.45), (-.45, .75, 1.6), (.0, 5.4, 1.12), (0, 5.4, 1.28), lerp(23, 25, u), (.05, -.04))
        return {}
    return anim


def s_stamp(S, T):
    """The verdict: the witness's cap and robe are taken away; behind them it is only a copying press: with every push of its lever a wet copy of the same island slides out; Ziad catches them, one, two, five, twelve."""
    P.air("nite50", 1.5)
    stars(200, 21, (16, 28))
    hb(O.WOOD(0), None, (0, 5.4, -.05), (3.6, 1.9, .05), bevel=.03)
    s_ = Sat()
    PR = K.empty("prs", (.85, 5.7, 0))
    hb(PETR(), PR, (0, 0, .34), (.62, .42, .34), bevel=.05)
    hb(BRAS(), PR, (-.66, -.05, .34), (.06, .32, .04), bevel=.01)
    LV = K.empty("lvr", (.66, 0, .5), PR)
    cyl(BRAS(), LV, (0, 0, .32), .03, .62)
    ball(S0.TOM(), LV, (0, 0, .66), .08)
    z = ziad((0, 0, 0))
    SH_ = []
    for i in range(12):
        E = K.empty("shp", (0, 0, -9))
        hb(IVOR(), E, (0, 0, 0), (.30, .22, .004), bevel=0)
        Land(E, (0, 0, .006), .50, .28, 0, lines=1)
        SH_.append(E)
    keylight(1.1, (0, 2.6, 1.6))

    def anim(t, lt, u):
        n = 12 * seg(u, .16, .92)
        k = n % 1
        LV.rotation_euler = (0, .7 * math.sin(PI * k), 0)
        s_.put(t, (.85, 5.75, 1.24 - .05 * math.sin(PI * k)), -.1, 1.0, (-.7, -.5), .45, .0, ((.62 + .30 * math.sin(PI * k), -.18, -.12 - .20 * math.sin(PI * k)), (-.40, -.40, -.40)))
        for i, E in enumerate(SH_):
            q = n - i
            if q <= 0:
                E.location = (0, 0, -9)
            elif q < 1:
                E.location = (lerp(.15, -.72, q), 5.45 - .35 * q, .36 + .75 * math.sin(PI * .62 * q) - .1 * q)
                E.rotation_euler = (.3 * math.sin(4 * q), -.5 + .5 * q, .2 * q)
            else:
                E.location = (-.72 + .02 * math.sin(3 * i), 5.02, .98 + .022 * i + .01 * math.sin(3 * t))
                E.rotation_euler = (.35, 0, .12 * math.sin(5 * i))
        z.location = (-1.10, 5.2, 0)
        zi(T, t, z, (.62, -.34, .98 + .01 * math.sin(3 * t), .1, .1), (.12, -.44, .96 + .01 * math.sin(3 * t), -.1, .1), 1, yaw=.42 - .4 * seg(u, .5, .6), pitch=.16 - .16 * seg(u, .5, .6), lean=.05, brows=.9, blink=lt - 1.5)
        dolly(u, (.85, .45, 1.65), (-.55, .75, 1.35), (-.05, 5.4, 1.08), (-.10, 5.4, 1.12), lerp(23, 26, u), (-.05, .04))
        return {}
    return anim


def s_cheat(S, T):
    """Burghi chases the satellite round the paper Earth with the folding chair over his head; every round the satellite drops a copy of the island, the copies stick to the globe one after another."""
    P.air("nite50", 1.35)
    stars(260, 25, (16, 32))
    G_ = K.empty("glo", (0, 9.6, 1.9))
    ball(CHRT(), G_, (0, 0, 0), 1.75)
    for k in range(6):
        ring(BRAS(), G_, (0, 0, 0), 1.76, .012, (PI / 2, 0, PI * k / 6))
    for h in (-.9, 0, .9):
        ring(BRAS(), G_, (0, 0, h), math.sqrt(1.76 ** 2 - h * h), .012)
    r = random.Random(6)
    a, rr = M0.coast(0, 40)
    for i in range(7):
        b0, c0 = r.uniform(0, 2 * PI), r.uniform(-.8, .8)
        w, v = r.uniform(.4, .7), r.uniform(.4, .8)
        p = [(1.77 * math.cos(b0 + w * rr[j] * 1.6 * math.cos(a[j])) * math.cos(c0 + v * rr[j] * math.sin(a[j])), 1.77 * math.sin(b0 + w * rr[j] * 1.6 * math.cos(a[j])) * math.cos(c0 + v * rr[j] * math.sin(a[j])), 1.77 * math.sin(c0 + v * rr[j] * math.sin(a[j]))) for j in range(40)]
        K.mesh("lnd", np.array(p), [tuple(range(40))], OLIV(), G_, smooth=False)
    CPY = []
    for i in range(10):
        E = K.empty("cpy", (0, 0, 0), G_)
        b0, c0 = 2 * PI * i / 10 * 3.7, (-.5, .3, .8, -.2, .5)[i % 5]
        n_ = Vector((math.cos(b0) * math.cos(c0), math.sin(b0) * math.cos(c0), math.sin(c0)))
        E.location = n_ * 1.80
        E.rotation_euler = n_.to_track_quat("Z", "Y").to_euler()
        Land(E, (0, 0, 0), .75, .42, 0, lines=0)
        CPY.append(E)
    s_ = Sat()
    b = owner()
    CH = Chair()
    keylight(1.1, (0, 2.6, 2.))

    def anim(t, lt, u):
        G_.rotation_euler = (.25, 0, .35 * t)
        for i, E in enumerate(CPY):
            g = seg(u, .06 + .085 * i, .11 + .085 * i)
            E.scale = (max(.001, g * (1 + .5 * math.sin(PI * g))),) * 3
        w = 2.3 * t - 1.2
        sx, sy = 2.55 * math.cos(w), 9.6 + 2.75 * math.sin(w)
        s_.put(t, (sx, sy, 2.25 + .45 * math.sin(w + .6)), .4 * math.sin(3 * t), .80, (.8 * math.sin(4 * t), .2), 0, 1., ((.50, -.25, .40 + .1 * math.sin(12 * t)), (-.50, -.25, .40 - .1 * math.sin(12 * t))), .25 * math.sin(5 * t))
        v = w - .95
        bx, by, bz = 2.55 * math.cos(v), 9.6 + 2.75 * math.sin(v), 1.25 + .45 * math.sin(v + .6)
        bu(T, t, lt, b, bx, by, -.5 * math.cos(v), z=bz, look=(-.7 * math.sin(v), .3), wide=1.2, brow=-1.1, tilt=.18 * math.sin(6 * t), arms=(2.75, 2.75), blink=lt - 1.3)
        CH.put((bx, by, bz + 1.55 + .05 * math.sin(12 * t)), .5 * math.sin(6 * t), .95, .1, (.2, .25 * math.sin(6 * t)))
        dolly(u, (-.95, -.2, 2.9), (.85, -.7, 1.7), (0, 9.2, 1.95), (0, 9.2, 1.95), lerp(33, 31, u), (.07, -.07))
        return {}
    return anim
