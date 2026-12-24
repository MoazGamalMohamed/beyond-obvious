"""FILM 24, scene 9: the kitchen without a sun. The cooks burn the stinking gas and make food out of it."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Discover Magazine"), (5, 5, "BBC Wildlife"), (6, 6, "Discover Magazine"), (8, 8, "Discover Magazine")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .48
    m3 = w(3) + (e(3) - w(3)) * .70
    m4 = w(4) + (e(4) - w(4)) * .46
    m5 = w(5) + (e(5) - w(5)) * .44
    m6 = w(6) + (e(6) - w(6)) * .55
    m8 = w(8) + (e(8) - w(8)) * .50
    return [dict(t0=0, f=live(s_flight)), dict(t0=w(0) - .3, f=live(s_rest)), dict(t0=m0, f=live(s_where)), dict(t0=w(1) - .3, f=live(s_secret)), dict(t0=w(2) - .3, f=live(s_peg)), dict(t0=w(3) - .3, f=live(s_fuel)), dict(t0=m3, f=live(s_nosun)),
            dict(t0=w(4) - .3, f=live(s_smell)), dict(t0=m4, f=live(s_danger)), dict(t0=w(5) - .3, f=live(s_us)), dict(t0=m5, f=live(s_breakfast)), dict(t0=w(6) - .3, f=live(s_mix)), dict(t0=m6, f=live(s_magic)), dict(t0=e(6) + .15, f=live(s_ding)),
            dict(t0=w(7) - .3, f=live(s_want)), dict(t0=w(8) - .3, f=live(s_medal)), dict(t0=m8, f=live(s_world)), dict(t0=w(9) - .3, f=live(s_bill)), dict(t0=w(10) - .3, f=live(s_earth))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


class Wisp:
    """The smell: a green-gold ribbon that curls upwards. set(t, foot, height, k)."""

    def __init__(self, seed=0, r=.030):
        self.p, self.n = seed * 1.7, 9
        self.o = K.tube("wsp", [(0, 0, i * .1) for i in range(self.n)], r, X.PUFF(.35, (.62, .70, .16)), None, [.3, .7, 1.1, 1.4, 1.6, 1.6, 1.3, .8, .1])
        X.thin(self.o)

    def set(self, t, c, h=.8, k=1.):
        A.pts(self.o, [(c[0] + k * .10 * (i / 8) ** .7 * math.sin(2.1 * i / 2 - 2.6 * t + self.p), c[1] + k * .05 * (i / 8) * math.cos(1.6 * i / 2 - 2. * t + self.p), c[2] + h * i / 8) for i in range(self.n)])
        self.o.hide_render = k < .03


def pals(k=.62, mask=True, lamp=False):
    """The two of them, now as small as the cooks."""
    z, b = U.ziad(mask=mask), U.burghi(lamp=lamp)
    return z, b


def gas(par=None, r=.045):
    """A little parcel of the stinking gas: a green-gold bead with two small ears."""
    e = K.empty("gas", (0, 0, 0), par)
    K.prim("uv_sphere", "gs", K.pbr("u_gs3", (.62, .66, .06), .2, coat=1., emit=(.8, .85, .06), es=.35), e, radius=r, segments=24, ring_count=16)
    for q in (-1, 1):
        K.prim("uv_sphere", "gs", U.CREAM(), e, loc=(q * r * .85, 0, r * .75), radius=r * .48, segments=16, ring_count=10)
        K.prim("uv_sphere", "gs", U.INK(), e, loc=(q * r * .33, -r * .92, r * .15), radius=r * .15, segments=10, ring_count=8)
    return e


def s_flight(S, T):
    """A kitchen at full steam. The lens flies in over pots and ladles, under a copper rail, between running cooks: everybody stirs, tastes, shouts; steam; bells."""
    h, ST = U.galley(131)
    CR = U.Crew(U.CREW, h)
    RN_ = [U.Cook((0, 0, 0), 0, .9, i) for i in range(3)]
    TR = []
    for c in RN_:
        e = K.empty("try", (0, 0, 0))
        K.prim("cylinder", "ty", U.BRASS(), e, radius=.17, depth=.012, vertices=50)
        for j in range(3):
            K.prim("uv_sphere", "ty", U.CREM(), e, loc=(.07 * math.cos(2.1 * j), .07 * math.sin(2.1 * j), .045), scale=(.055, .055, .045), segments=20, ring_count=12)
        TR.append(e)

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        for i, (c, e) in enumerate(zip(RN_, TR)):
            f = (u * 1.25 + i * .33) % 1
            x, y = lerp(-2.4, 2.4, f) * (-1) ** i, .75 + .42 * i
            c.E.location.x, c.E.location.y = x, y
            c.E.rotation_euler.z = .9 * (-1) ** i
            c.set(t + i, talk=.6, L=(.10, -.10, .50), R=(-.10, -.10, .50), hop=abs(math.sin(11 * t + i)))
            c.E.location.x = x
            e.location = (x, y - .06, h(x, y) + .68 + .09 * abs(math.sin(11 * t + i)))
        k = ease(u)
        cam((lerp(-1.3, .25, k), lerp(-2.3, -.35, k), lerp(1.95, .85, k)), (lerp(.2, 0, k), 2.0, lerp(.7, .75, k)), 18, roll=lerp(-.14, .06, u))
        return {}
    return anim


def s_rest(S, T):
    """A whole restaurant! Burghi, as small as a cook, a napkin round his neck, turns with open arms in the middle of the traffic."""
    h, ST = U.galley(132)
    CR = U.Crew(U.CREW, h, 2)
    z, b = pals()
    U.key(.5, (0, .3, 1.))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        z.location, z.rotation_euler = (-.72, .75, h(-.7, .7)), (0, 0, .45)
        zi(T, t, z, None, None, 1, yaw=.3, pitch=.02, brows=.8, blink=lt - .8)
        bu(T, t, lt, b, .15, .40, lerp(-.7, .5, ease(u)), z=h(.1, .4), look=(lerp(-.7, .7, u), .1), wide=1.1, brow=1, tilt=.09 * math.sin(4 * lt), arms=(2.0, 2.0), blink=lt - 1.1)
        cam((lerp(-.55, .35, ease(u)), lerp(-1.95, -1.7, u), 1.35), (0, .8, lerp(.98, 1.05, u)), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """But where is the fire? He opens the little door of a cold stove: no wood, no coal; only a cook who sleeps in there and covers his eyes."""
    h, ST = U.galley(133, .95, stoves=((-1.7, 2.5, .9), (1.75, 2.4, .95)))
    CR = U.Crew(U.CREW[4:], h, 3)
    b = U.burghi()
    E = K.empty("sto", (-.42, .30, h(-.4, .3)))
    cp, ir = U.COPPER(), U.IRON()
    for a, c, sx, sz in ((0, .02, .36, .03), (0, .86, .38, .04), (-.34, .44, .03, .42), (.34, .44, .03, .42)):
        K.prim("cube", "so", cp, E, loc=(a, .1, c), scale=(sx, .28, sz), size=2, bevel=.012)
    K.prim("cube", "so", K.pbr("u_cin", (.10, .055, .020), .9), E, loc=(0, .36, .44), scale=(.34, .02, .42), size=2)
    DR = K.empty("sod", (-.36, -.20, .44), E)
    K.prim("cube", "so", ir, DR, loc=(.33, 0, 0), scale=(.33, .02, .38), size=2, bevel=.012)
    K.prim("cylinder", "so", U.BRASS(), DR, loc=(.58, -.045, 0), radius=.014, depth=.20, vertices=20)
    CK = U.Cook((0, .08, .05), .1, 1.05, 0, par=E)
    PW = K.prim("uv_sphere", "so", U.CREAM(), E, loc=(.12, .12, .10), scale=(.16, .11, .06), segments=30, ring_count=18)
    LI = K.light("POINT", (-.42, .02, .55), 5, (1, .78, .42), .08)
    U.key(.5, (0, .3, 1.))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        o = ease(seg(u, .08, .35))
        DR.rotation_euler.z = -2.0 * o
        LI.data.energy = 6 * o
        g = seg(u, .45, .55)
        CK.set(t, talk=.7 * g, look=(.3, .5), L=(lerp(.17, .05, g), -.17, lerp(.12, .30, g)), R=(-.18, -.14, .12), lean=.15 * (1 - g))
        bu(T, t, lt, b, .52, .28, -.75, z=h(.5, .3), look=(-.6, -.6), wide=.8 + .4 * g, brow=1, tilt=-.14, nod=.16, arms=(lerp(1.7, 1.4, o), 1.4), blink=lt - 1.)
        cam((lerp(.35, -.20, ease(u)), lerp(-1.75, -1.45, u), lerp(1.10, .92, u)), (lerp(.05, -.06, u), .3, lerp(.82, .72, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def pipe(P, r=.045):
    """A copper pipe with brass rings along P."""
    K.tube("ppe", P, r, U.COPPER(), None)
    for a, c in zip(P[1:-1], P[2:]):
        d = Vector(c) - Vector(a)
        K.prim("torus", "ppe", U.BRASS(), None, loc=a, rot=tuple(d.to_track_quat("Z", "Y").to_euler()), major_radius=r * 1.15, minor_radius=r * .32, major_segments=30)


def s_secret(S, T):
    """Here is the secret. Do you remember the smell of the eggs? Ziad lifts a pot lid with two fingers: green-gold curls rise under it and wrap round his mask."""
    h, ST = U.galley(134, .95)
    CR = U.Crew(U.CREW[4:], h, 4)
    z = U.ziad(mask=True)
    SV = U.Stove((.30, .12, h(.3, .1)), 0, 1.35, light=12)
    LD = K.empty("lid", (0, 0, 0))
    V.lathe("ld", [(.30, 0), (.305, .015), (.22, .06), (.08, .085), (.03, .09), (.03, .11), (.045, .13), (0, .145)], U.COPPER(), LD, n=60)
    WS = [Wisp(i, .028) for i in range(4)]
    U.key(.55, (0, .3, 1.2))

    def anim(t, lt, u):
        for s in ST + [SV]:
            s.set(t)
        CR.set(t)
        k = ease(seg(u, .22, .5))
        z.location, z.rotation_euler = (-.38, .52, h(-.4, .5)), (0, 0, .60)
        L_ = Vector((.30 + .06 * k, .12, h(.3, .1) + 1.35 * .79 + .34 * k))
        LD.location, LD.rotation_euler = L_, (.0, .35 * k, 0)
        zi(T, t, z, A.grip(z, L_ + Vector((-.02, 0, .22)), -.5, .7), None, 1, yaw=.35, pitch=lerp(.15, .02, k), brows=.7, blink=lt - .7)
        for i, w in enumerate(WS):
            w.set(t, (.18 + .08 * i, .10, h(.3, .1) + 1.05), (.35 + .10 * i) * (.2 + 1.2 * k), .2 + 1.1 * k)
        cam((lerp(.40, -.20, ease(u)), lerp(-1.65, -1.40, u), 1.38), (lerp(.0, -.05, u), .3, 1.20), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_peg(S, T):
    """I shall never forget it. Burghi has a clothes peg where other people have a nose; his eyes water; he speaks through it with dignity."""
    h, ST = U.galley(135, .95)
    CR = U.Crew(U.CREW[4:], h, 5)
    b = U.burghi()
    HD = bpy.data.objects["b_head"]
    PG = K.empty("peg", (0, -.335, .205), HD)
    for q in (-1, 1):
        K.prim("cube", "pg", mat("u_plk", (.26, .12, .04), .7, bump=.7, bscale=9, col2=(.16, .07, .02), cscale=3), PG, loc=(q * .017, 0, -.01), rot=(0, q * .10, 0), scale=(.010, .016, .085), size=2, bevel=.004)
    K.prim("torus", "pg", U.STEEL(), PG, loc=(0, -.004, .0), rot=(PI / 2, 0, 0), major_radius=.020, minor_radius=.005, major_segments=26)
    TR = [K.prim("uv_sphere", "ter", K.pbr("u_drq", (.10, .46, .30), .03, coat=1., emit=(.20, .55, .20), es=.15), HD, segments=16, ring_count=12) for _ in range(4)]
    U.key(.62, (0, .3, 1.3))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        bu(T, t, lt, b, 0, .42, .0, z=h(0, .4), look=(.1, .5), wide=.5, brow=.6, tilt=-.07, arms=(1.3, 1.3), blink=lt - .7)
        for i, o in enumerate(TR):
            f = (lt * .8 + i / 4) % 1
            q = (-1) ** i
            o.location = (q * (.20 + .06 * f), -.27 - .02 * f, .20 - .16 * f)
            o.scale = (.012, .010, .018)
        cam((lerp(.28, -.16, ease(u)), lerp(-1.10, -.88, u), 1.42), (0, .3, 1.32), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_fuel(S, T):
    """This is their fuel. A glass pipe: small green-gold parcels of gas with round ears come rolling along like marbles, one after the other they drop into the stove; each time the flames jump and a cook cheers."""
    h, ST = U.galley(136, .9)
    CR = U.Crew(U.CREW[4:], h, 6)
    SV = U.Stove((.55, .55, h(.5, .5)), -.1, 1.5, light=16)
    P = [(-2.2, .75, 1.55), (-1.5, .60, 1.45), (-.95, .52, 1.12), (-.55, .50, .72), (-.15, .52, .42), (.12, .55, .34)]
    gl = X.thin(K.tube("gpp", P, .085, K.pbr("u_len2", (.80, .95, .72), .02, coat=1., alpha=.16), None))
    for a, c in zip(P[:-1], P[1:]):
        d = Vector(c) - Vector(a)
        K.prim("torus", "gpp", U.COPPER(), None, loc=a, rot=tuple(d.to_track_quat("Z", "Y").to_euler()), major_radius=.092, minor_radius=.018, major_segments=36)
    G_ = [gas(None, .052) for _ in range(9)]
    Pv = [Vector(p) for p in P]

    def at(s):
        i = min(len(Pv) - 2, int(s))
        return Pv[i].lerp(Pv[i + 1], s - i)
    C_ = [U.Cook((-.42, .10, h(-.4, .1)), .4, 1.05, 0), U.Cook((1.25, .30, h(1.2, .3)), -.5, 1.05, 2)]
    U.key(.55, (0, .5, .9))

    def anim(t, lt, u):
        q = 1.15 * lt
        jump = math.exp(-5 * (q % 1))
        for s in ST:
            s.set(t)
        SV.set(t, .75 + .75 * jump)
        SV.l.data.energy = 14 * (.8 + .9 * jump)
        CR.set(t)
        for i, e in enumerate(G_):
            s = ((q + i) % 9) / 9 * 5 * 1.0
            e.location = at(min(s, 4.999))
            e.rotation_euler = (0, 6 * s, 0)
        for i, c in enumerate(C_):
            c.set(t + i, talk=jump, look=(.6 if i == 0 else -.6, .4), L=(.20, -.08, .22 + .20 * jump), R=(-.20, -.08, .22 + .20 * jump), hop=jump)
        cam((lerp(-1.05, .55, ease(u)), lerp(-1.75, -1.45, u), lerp(1.35, 1.02, u)), (lerp(-.65, .38, ease(u)), .5, lerp(.95, .78, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_nosun(S, T):
    """Not from the sun. On the wall of the kitchen hangs a small picture: 'the sun', a yellow ball; the cooks do not know what it is; one uses it as a dartboard for olives."""
    h, ST = U.galley(137, .9)
    F_ = K.empty("frm", (.05, 1.15, 1.25))
    for a, c, sx, sz in ((0, .46, .56, .05), (0, -.46, .56, .05), (-.52, 0, .05, .46), (.52, 0, .05, .46)):
        K.prim("cube", "fr", U.WALN(), F_, loc=(a, 0, c), scale=(sx, .04, sz), size=2, bevel=.015)
    K.prim("cube", "fr", K.pbr("u_pc1", (.16, .40, .34), .8), F_, loc=(0, .02, 0), scale=(.50, .01, .44), size=2)
    K.prim("cylinder", "fr", K.pbr("u_pc2", (.86, .54, .06), .7), F_, loc=(0, .004, 0), rot=(PI / 2, 0, 0), radius=.22, depth=.01, vertices=60)
    for i in range(12):
        a = PI * i / 6
        K.prim("cone", "fr", K.pbr("u_pc2", (.86, .54, .06), .7), F_, loc=(.31 * math.cos(a), .004, .31 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.045, radius2=.0, depth=.12, vertices=4)
    ol = K.pbr("u_oli", (.26, .30, .04), .3, coat=.8)
    OL = [K.prim("uv_sphere", "olv", ol, None, scale=(.035, .035, .045), segments=20, ring_count=14) for _ in range(5)]
    C_ = [U.Cook((-.62, .15, h(-.6, .1)), 2.5, 1.2, 1), U.Cook((.0, .02, h(0, 0)), 2.9, 1.2, 0), U.Cook((.62, .15, h(.6, .1)), -2.5, 1.2, 2)]
    HK = [(-.14, .10), (.10, -.08), (.03, .16), (-.07, -.14), (.17, .10)]
    U.key(.55, (0, .8, 1.1))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        for i, c in enumerate(C_):
            thr = (i == 1) * max(0, math.sin(2 * PI * (1.4 * lt - .1)))
            c.set(t + i, talk=.5 * abs(math.sin(5 * t + i)), L=(.20, -.10, .2), R=(-.18, -.16, .22 + .30 * thr), hop=.5 * thr)
        for i, o in enumerate(OL):
            f = seg(1.4 * lt - i, 0, .5)
            a, c = Vector((.20, .0, h(0, 0) + .62)), Vector((.05 + HK[i][0], 1.10, 1.25 + HK[i][1]))
            o.location = a.lerp(c, f) + Vector((0, 0, .5 * f * (1 - f)))
            o.hide_render = f <= 0
        F_.rotation_euler.y = .03 * math.sin(9 * lt)
        cam((lerp(.75, -.35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.05, 1.25, u)), (.02, .6, lerp(.92, 1.02, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_smell(S, T):
    """They cook... with the smell?! Burghi's eyes over the rim of a pot; the green curls wind round his hat brim."""
    h, ST = U.galley(138, .95)
    CR = U.Crew(U.CREW[4:], h, 7)
    b = U.burghi()
    SV = U.Stove((0, -.02, h(0, 0)), 0, 1.25, light=12)
    WS = [Wisp(i, .026) for i in range(5)]
    U.key(.58, (0, .3, 1.2))

    def anim(t, lt, u):
        for s in ST + [SV]:
            s.set(t)
        CR.set(t)
        k = ease(seg(u, .1, .4))
        bu(T, t, lt, b, .0, .60, .0, z=h(0, .6) + .06, look=(0, -.5 + .6 * seg(u, .55, .65)), wide=lerp(.6, 1.2, seg(u, .5, .6)), brow=1, tilt=.07 * math.sin(3 * lt), nod=.14 * k, arms=(1.8, 1.8), blink=lt - .9)
        for i, w in enumerate(WS):
            w.set(t, (-.24 + .12 * i, -.02 + .03 * (i % 2), h(0, 0) + .92), .55 + .12 * (i % 3), 1.1)
        cam((lerp(-.45, .22, ease(u)), lerp(-1.55, -1.25, u), lerp(1.45, 1.35, u)), (0, .3, lerp(1.10, 1.16, u)), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_danger(S, T):
    """And is this gas dangerous? One of the little parcels has jumped out of the pipe on to his finger; it bares two tiny teeth; he holds it as far away as his arm goes."""
    h, ST = U.galley(139, .95)
    CR = U.Crew(U.CREW[4:], h, 8)
    b = U.burghi()
    G_ = gas(None, .085)
    for q in (-1, 1):
        K.prim("cone", "gt", U.CREAM(), G_, loc=(q * .020, -.080, -.035), rot=(PI, 0, 0), radius1=.011, radius2=.001, depth=.030, vertices=12)
    K.prim("uv_sphere", "gt", U.INK(), G_, loc=(0, -.079, -.022), scale=(.040, .012, .014), segments=20, ring_count=10)
    U.key(.60, (0, .3, 1.2))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        bu(T, t, lt, b, .22, .45, -.25, z=h(.2, .4), look=(-.75, .0), wide=1.2, brow=1, tilt=.12, arms=(1.75, 1.3), blink=lt - 1.1)
        bpy.context.view_layer.update()
        G_.location = claw(-1) + Vector((-.03, -.06, .14 + .05 * abs(math.sin(8 * lt))))
        G_.rotation_euler = (0, .15 * math.sin(8 * lt), .15)
        cam((lerp(-.55, -.05, ease(u)), lerp(-1.45, -1.20, u), lerp(1.05, 1.18, u)), (lerp(-.06, .0, u), .2, 1.05), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_us(S, T):
    """For us, yes. Ziad knocks on the glass of his mask; behind him a curl presses its nose against it from outside."""
    h, ST = U.galley(140, .95)
    CR = U.Crew(U.CREW[4:], h, 9)
    z = U.ziad(mask=True)
    G_ = gas(None, .07)
    U.key(.60, (0, .3, 1.4))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        kn = .025 * abs(math.sin(12 * lt)) * (u < .6)
        z.location, z.rotation_euler = (.0, .45, h(0, .4)), (0, 0, .08)
        zi(T, t, z, None, (-.17, -.24 - kn, 1.52, .5, 1.3), 1, yaw=lerp(-.1, .25, ease(seg(u, .5, .7))), pitch=.02, brows=.7, blink=lt - .5)
        G_.location = (.36 - .13 * ease(seg(u, .2, .5)), .16, h(0, .4) + 1.58 + .03 * math.sin(6 * lt))
        G_.rotation_euler = (0, .1 * math.sin(6 * lt), -.6)
        cam((lerp(.28, -.12, ease(u)), lerp(-1.05, -.85, u), 1.52), (.02, .3, 1.47), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_breakfast(S, T):
    """But for them it is breakfast! A cook sits up in a bed of cream in his nightcap, a tray on his knees, sips the green-gold gas through a straw from a cup, and burps a small flame."""
    h, ST = U.galley(141, .9)
    BD = K.empty("bed", (0, .55, h(0, .5)))
    K.prim("cube", "bd", U.WALN(), BD, loc=(0, .52, .50), scale=(.62, .04, .42), size=2, bevel=.03)
    K.prim("cube", "bd", U.CREM(), BD, loc=(0, .0, .22), scale=(.58, .50, .14), size=2, bevel=.09)
    for i in range(3):
        K.prim("uv_sphere", "bd", K.pbr("u_blk%d" % (i % 2), ((.12, .34, .18), (.70, .46, .12))[i % 2], .8, bump=.4, bscale=16, sss=.1), BD, loc=(0, -.36 + .22 * i, .36), scale=(.56, .17, .085), segments=44, ring_count=22)
    K.prim("uv_sphere", "bd", U.CREAM(), BD, loc=(0, .36, .46), scale=(.30, .13, .17), segments=40, ring_count=22)
    CK = U.Cook((0, .18, .36), 0, 1.35, 0, hat=False, par=BD)
    NC = K.tube("ncp", [(0, 0, .37), (.02, 0, .47), (.10, 0, .54), (.20, 0, .47)], .110, K.pbr("u_blk0", (.12, .34, .18), .8, bump=.4, bscale=16, sss=.1), CK.B, [1.05, .8, .5, .15])
    K.prim("uv_sphere", "ncp", U.CREAM(), CK.B, loc=(.21, 0, .44), radius=.035, segments=20, ring_count=12)
    TY = K.empty("tray", (0, -.06, .52), BD)
    K.prim("cube", "ty", U.BRASS(), TY, scale=(.34, .17, .012), size=2, bevel=.008)
    V.lathe("ty", [(0, .02), (.05, .02), (.065, .05), (.070, .12), (.064, .12), (.058, .05), (0, .035)], U.CREAM(), TY, n=40)
    K.prim("cylinder", "ty", K.pbr("u_gs3", (.62, .66, .06), .2, coat=1., emit=(.8, .85, .06), es=.35), TY, loc=(0, 0, .108), radius=.060, depth=.008, vertices=36)
    K.tube("ty", [(.01, 0, .06), (.02, .03, .18), (.0, .08, .26)], .008, U.RUST(), TY)
    WS = Wisp(1, .014)
    U.key(.60, (0, .5, .8))
    fe = K.empty("brp", (0, 0, 0))
    fl = U.flame(fe, .9, True)

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        b_ = seg(u, .66, .72) * (1 - seg(u, .84, .92))
        CK.set(t, talk=.25 + .7 * b_, look=(.0, lerp(-.8, .6, seg(u, .5, .6))), L=(.20, -.18, .16), R=(-.20, -.18, .16), hop=0)
        WS.set(t, (0, .49, h(0, .5) + .64), .30, .6)
        fe.location = (0, .43, h(0, .5) + .36 + 1.35 * .20)
        fe.rotation_euler = (1.2, 0, 0)
        fl(max(.001, b_), t)
        cam((lerp(-.65, .25, ease(u)), lerp(-1.35, -1.05, u), lerp(1.35, 1.12, u)), (0, .5, lerp(.70, .74, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_mix(S, T):
    """And out of air and water they make food. Two cooks at a table: one pumps air into a bowl with a bellows, the other lets one drop fall into it, a third stirs so fast that he spins with the spoon."""
    h, ST = U.galley(142, .95)
    TB = K.prim("cylinder", "tbl", U.WALN(), None, loc=(0, .55, .34), radius=.72, depth=.06, vertices=70, bevel=.02)
    K.prim("cylinder", "tbl", U.WALN(), None, loc=(0, .55, .16), radius=.12, depth=.34, vertices=40)
    BW = K.empty("bwl", (0, .42, .37))
    V.lathe("bw", [(0, 0), (.13, 0), (.22, .09), (.27, .21), (.29, .23), (.25, .22), (.20, .10), (0, .03)], U.COPPER(), BW, n=70)
    MX = K.prim("uv_sphere", "bw", U.CREM(), BW, loc=(0, 0, .16), scale=(.235, .235, .07), segments=50, ring_count=26)
    C_ = [U.Cook((-.74, .36, h(-.7, .3) + .10), .75, 1.15, 0), U.Cook((.74, .36, h(.7, .3) + .10), -.75, 1.15, 1), U.Cook((0, .98, h(0, 1) + .30), 0, 1.15, 2)]
    BL = K.empty("blw", (-.42, .22, .66))
    BG_ = K.prim("uv_sphere", "bl", mat("u_lea", (.36, .15, .05), .7, bump=.5, bscale=20), BL, scale=(.12, .08, .10), segments=30, ring_count=18)
    for q in (-1, 1):
        K.prim("cube", "bl", U.WALN(), BL, loc=(-.02, 0, q * .075), rot=(0, q * .25, 0), scale=(.16, .075, .010), size=2, bevel=.006)
    K.tube("bl", [(.10, 0, 0), (.20, .03, -.02), (.27, .06, -.03)], .014, U.BRASS(), BL)
    PF = [K.prim("uv_sphere", "pf", X.PUFF(.35, (.84, .84, .66)), None, segments=22, ring_count=14) for _ in range(8)]
    X.thin(*PF)
    DP = K.empty("dpp", (0, 0, 0))
    V.lathe("dw", [(0, -.050), (.032, -.038), (.046, -.008), (.036, .03), (.015, .065), (0, .095)], K.pbr("u_drq", (.10, .46, .30), .03, coat=1., emit=(.20, .55, .20), es=.15), DP, n=30)
    SN = K.empty("spo", (0, 0, 0))
    K.tube("so", [(0, 0, 0), (0, 0, .55)], .014, U.WALN(), SN)
    U.key(.58, (0, .5, .8))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        p = .5 + .5 * math.sin(7 * lt)
        BG_.scale = (.12, .08, .045 + .06 * p)
        for i, o in enumerate(PF):
            f = (lt * 1.1 + i / 8) % 1
            o.location = Vector((-.15, .28, .63)).lerp(Vector((0, .42, .60)), f) + Vector((0, 0, .05 * math.sin(3 * i)))
            o.scale = (.018 + .05 * f * (1 - f ** 3),) * 3
        g = (lt * .75) % 1
        DP.location = (.10, .40, lerp(1.12, .56, seg(g, .2, .8) ** 1.8))
        for o in DP.children:
            o.hide_render = g > .8
        a = 8 * lt
        SN.location, SN.rotation_euler = (.09 * math.cos(a), .42 + .09 * math.sin(a), .50), (-.35 * math.sin(a) - .3, .35 * math.cos(a), 0)
        MX.rotation_euler.z = a
        MX.scale = (.235, .235, .07 + .015 * math.sin(2 * a))
        C_[0].set(t, talk=.3, look=(.7, 0), L=(.20, -.24, .22 + .08 * p), R=(-.10, -.26, .16), hop=.3 * p)
        C_[1].set(t, talk=.5 * (g < .3), look=(-.6, .5), L=(.18, -.08, .2), R=(-.18, -.26, .52), hop=.2)
        C_[2].set(t, talk=.6, look=(0, -.8), L=(.13 + .06 * math.cos(a), -.32, .24), R=(-.13 + .06 * math.cos(a), -.32, .24), hop=.3 * abs(math.sin(a / 2)), lean=.15 * math.cos(a))
        cam((lerp(-.75, .45, ease(u)), lerp(-1.40, -1.15, u), lerp(1.45, 1.25, u)), (0, .5, lerp(.66, .70, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_magic(S, T):
    """Out of nearly nothing! A cook shows us his empty hands, front and back, like a magician; claps; a golden loaf stands between them, larger than he."""
    h, ST = U.galley(143, .95)
    CR = U.Crew(U.CREW[4:], h, 10)
    CK = U.Cook((0, .45, h(0, .4)), 0, 1.9, 0)
    LF = K.empty("lof", (0, .10, h(0, .1)))
    K.prim("uv_sphere", "lf", K.pbr("u_brd3", (.66, .34, .07), .45, coat=.5, bump=.5, bscale=7, col2=(.80, .52, .16), cscale=3), LF, loc=(0, 0, .30), scale=(.50, .30, .30), segments=70, ring_count=40)
    for i in range(3):
        K.tube("lf", [(-.26 + .24 * i, -.20, .40), (-.20 + .24 * i, -.06, .58), (-.12 + .24 * i, .10, .58)], .030, U.CREM(), LF, [.3, 1, .4])
    SPK = [K.prim("ico_sphere", "spk", K.pbr("u_spk", (1, .80, .30), .4, emit=(1, .72, .22), es=2.), None, subdivisions=1, radius=1) for _ in range(26)]
    q = np.random.default_rng(3).random((26, 3))
    U.key(.60, (0, .4, .8))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        c = seg(u, .40, .47)
        k = ease(seg(u, .47, .62))
        o = .5 + .5 * math.sin(7 * lt)
        L_ = (lerp(.26, .03, c) + .24 * k, -.12, lerp(.30 + .04 * o, .26, c) + .16 * k)
        CK.set(t, talk=lerp(.2, 1., k), look=(0, -.2 + .5 * k), L=L_, R=(-L_[0], L_[1], L_[2]), hop=.5 * math.sin(PI * seg(u, .47, .65)))
        LF.scale = (max(.001, k * (1 + .12 * math.sin(16 * k) * (1 - k))),) * 3
        g = max(0, u - .47) * 2.2
        for i, s in enumerate(SPK):
            a = 2 * PI * q[i, 0]
            s.location = ((.3 + 1.3 * g) * math.cos(a) * (.5 + q[i, 1]), .05, h(0, .1) + .40 + (.2 + 1.2 * g) * math.sin(a) * (.5 + q[i, 1]) - .8 * g * g)
            s.scale = (max(.0001, .022 * (1 - seg(g, .2, .9)) * (.5 + q[i, 2])) if g > 0 else .0001,) * 3
        cam((lerp(-.40, .25, ease(u)), lerp(-1.75, -1.35, u), lerp(.95, .85, u)), (0, .4, lerp(.58, .62, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_ding(S, T):
    """A golden plate rises through a round hole in the bar; the bell: ding! The heads of all cooks turn at the same moment."""
    h, ST = U.galley(144, .95)
    K.prim("cube", "bar", U.WALN(), None, loc=(0, .15, .34), scale=(1.9, .30, .06), size=2, bevel=.02)
    K.prim("cube", "bar", mat("u_plk", (.26, .12, .04), .7, bump=.7, bscale=9, col2=(.16, .07, .02), cscale=3), None, loc=(0, .20, .15), scale=(1.8, .22, .18), size=2)
    K.prim("torus", "bar", U.BRASS(), None, loc=(0, .10, .405), major_radius=.29, minor_radius=.014, major_segments=70)
    PL = K.empty("gpl", (0, .10, .2))
    V.lathe("gp", [(0, 0), (.14, 0), (.15, .01), (.26, .045), (.262, .052), (.15, .02), (0, .014)], U.BRASS(), PL, n=70)
    q = random.Random(4)
    for i in range(14):
        a, r = 2.4 * i, .045 * math.sqrt(i)
        K.prim("uv_sphere", "gp", U.CREM(), PL, loc=(r * math.cos(a), r * math.sin(a), .05 + .11 * (1 - r / .17)), scale=(.062, .062, .05), segments=20, ring_count=14)
    CH = K.prim("uv_sphere", "gp", U.RUST(), PL, loc=(0, 0, .225), radius=.034, segments=20, ring_count=14)
    BL = K.empty("bll", (.62, .10, .40))
    V.lathe("bl", [(0, .11), (.05, .10), (.085, .055), (.10, .01), (.11, .0), (0, 0)], U.BRASS(), BL, n=50)
    CR = U.Crew([(-1.35, .75, .5, 1.1, 0), (-.80, .82, .3, 1.1, 1), (-.27, .86, .1, 1.1, 2), (.28, .86, -.1, 1.1, 3), (.80, .82, -.3, 1.1, 0), (1.35, .75, -.5, 1.1, 1)], h, 11)
    U.key(.60, (0, .4, .7))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        k = ease(seg(u, .05, .40))
        on = u > .42
        CR.set(t, .3 if on else 1., look=(0, -.5) if on else None, cheer=1. * ease(seg(u, .55, .7)))
        PL.location.z = lerp(.10, .46, k)
        PL.rotation_euler.z = 1.5 * lt
        BL.rotation_euler = (0, .12 * math.sin(50 * lt) * math.exp(-5 * max(0, u - .42)) * on, 0)
        cam((lerp(-.70, .20, ease(u)), lerp(-1.25, -1.05, u), lerp(1.15, .92, u)), (.05, .25, .56), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_want(S, T):
    """I want them in my restaurant. All of them. Now! Burghi has seven cooks in his arms, on his hat, on his shoulders; they go on stirring."""
    h, ST = U.galley(145, .95)
    b = U.burghi()
    B_ = bpy.data.objects["b_body"]
    HD = bpy.data.objects["b_head"]
    CS = [U.Cook((0, 0, 0), .2 * (i - 3), .62, i) for i in range(7)]
    U.key(.62, (0, .3, 1.1))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        hp = .05 * abs(math.sin(6 * lt))
        bu(T, t, lt, b, 0, .45, .05 * math.sin(3 * lt), z=h(0, .4) + hp, look=(.3 * math.sin(3 * lt), .1), wide=1., brow=1, tilt=.07 * math.sin(6 * lt), arms=(1.9, 1.9), blink=lt - 1.2)
        bpy.context.view_layer.update()
        M4, H4 = B_.matrix_world, HD.matrix_world
        Q_ = [M4 @ Vector((-.40, -.18, .22)), M4 @ Vector((.40, -.18, .22)), M4 @ Vector((-.24, -.12, .40)), M4 @ Vector((.24, -.12, .40)), H4 @ Vector((-.24, -.04, .46)), H4 @ Vector((.02, -.02, .56)), H4 @ Vector((.26, -.04, .46))]
        for i, (c, p) in enumerate(zip(CS, Q_)):
            c.E.location = p
            c.set(t + i, talk=max(0, math.sin(7 * t + 2 * i)), look=(.5 * math.sin(2 * t + i), .2), L=(.20, -.10 - .04 * math.sin(8 * t + i), .24), R=(-.20, -.10 + .04 * math.sin(8 * t + i), .24))
            c.E.location = p + Vector((0, 0, .02 * abs(math.sin(8 * t + i))))
        cam((lerp(-.45, .30, ease(u)), lerp(-1.75, -1.45, u), 1.25), (0, .4, lerp(1.10, 1.16, u)), 21, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_medal(S, T):
    """This was the first world on land... On a winner's step of cream stand three cooks; Ziad hangs a brass medal round the neck of the middle one; it is heavier than he, he tips forward."""
    h, ST = U.galley(146, .95)
    z = U.ziad(mask=False)
    for x, hh in ((0, .52), (-.46, .36), (.46, .26)):
        K.prim("cylinder", "pod", U.CREM(), None, loc=(x + .30, .20, hh / 2), radius=.25, depth=hh, vertices=60, bevel=.03)
    CS = [U.Cook((x + .30, .20, hh), 0, .95, i) for i, (x, hh) in enumerate(((0, .52), (-.46, .36), (.46, .26)))]
    MD = K.empty("mdl", (0, 0, 0))
    K.prim("cylinder", "md", U.BRASS(), MD, rot=(PI / 2, 0, 0), radius=.085, depth=.018, vertices=60, bevel=.005)
    K.prim("torus", "md", U.COPPER(), MD, loc=(0, -.010, 0), rot=(PI / 2, 0, 0), major_radius=.062, minor_radius=.006, major_segments=50)
    RB = K.tube("mdr", [(0, 0, 0)] * 5, .012, K.pbr("u_blk0", (.12, .34, .18), .8, bump=.4, bscale=16, sss=.1), None)
    q = random.Random(4)
    CF = [(K.prim("cube", "cnf", K.pbr("u_cf%d" % (i % 3), ((.80, .55, .12), (.12, .40, .20), (.80, .72, .44))[i % 3], .6), None, scale=(.016, .003, .024), size=2), q.uniform(-1.2, 1.6), q.uniform(-.3, 1.2), q.random(), q.uniform(0, 6)) for i in range(60)]
    U.key(.60, (0, .3, 1.))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        k = ease(seg(u, .10, .42))
        tip = ease(seg(u, .48, .60)) * (1 - ease(seg(u, .72, .85)))
        z.location, z.rotation_euler = (-.58, .62, h(-.6, .6)), (0, 0, .75)
        top = Vector((.30, .10, .52 + .95 * .30))
        M_ = Vector((.30, .06 - .12 * tip, lerp(1.32, .52 + .95 * .16, k) - .05 * tip))
        MD.location = M_
        n_ = Vector((.30, .20, lerp(1.62, .52 + .95 * .22, k)))
        A.pts(RB, [tuple(M_ + Vector((0, 0, .08))), tuple(n_ + Vector((-.13, -.10, .02))), tuple(n_ + Vector((0, .14, .05))), tuple(n_ + Vector((.13, -.10, .02))), tuple(M_ + Vector((0, 0, .08)))])
        zi(T, t, z, A.grip(z, n_ + Vector((-.10, -.02, .14 * (1 - k) + .12)), -.4, .6), None, 1, yaw=.40, pitch=.14, brows=.7, blink=lt - 1.)
        for i, c in enumerate(CS):
            c.set(t + i, talk=.6 * abs(math.sin(6 * t + i)), look=((0, .6), (.8, .2), (-.8, .3))[i], L=(.20, -.06, .22 + (.16 if i else 0)), R=(-.20, -.06, .22 + (.16 if i else 0)), hop=.4 * abs(math.sin(6 * t + i)) * (i > 0))
        CS[0].B.rotation_euler.x = .45 * tip
        for o, x, y, p, a in CF:
            f = (lt * .28 + p) % 1
            o.location = (x + .1 * math.sin(4 * f + a), y, 2.3 * (1 - f))
            o.rotation_euler = (5 * lt + a, 3 * lt + a, a)
        cam((lerp(.65, -.10, ease(u)), lerp(-1.65, -1.45, u), 1.22), (lerp(.05, .02, u), .3, lerp(.96, .92, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_world(S, T):
    """...of which we know that it lives without the sun. The hill at night, cut open: above it a sun with its eyes shut and a sleeping cap; deep below in the black rock one small window of gold, full of life."""
    K.world((.012, .014, .010), 1)
    n, m = 180, 110
    v, c = [], []
    for j in range(m):
        z = lerp(.0, -5.2, j / (m - 1))
        for i in range(n):
            x = lerp(-6, 6, i / (n - 1))
            f = K.fbm(x * .7, z * .8, 27, 4)
            d = math.hypot(x / 1.55, (z + 3.1) / .95) + .12 * f
            k = 1 - ease(seg(d, .84, 1.03))
            v.append((x, .13 * f + 1.7 * k * math.sqrt(max(0, 1 - .5 * min(d, 1) ** 2)), z + (.10 * K.fbm(x, 0, 3, 3) if j == 0 else 0)))
            c.append(U.strata(max(0, -z * 3.4 + 1.2 * f)) * (1 + .3 * f) * lerp(.6, 1., k))
    o = K.mesh("cut", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .75, 1.2, 7), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    H_.gradient((0, 30, -19), (110, 50), [(0, (.10, .13, .09)), (.42, (.10, .13, .09)), (.6, (.03, .07, .06)), (1, (.008, .022, .025))], 1.)
    K.mesh("cug", [(-7, 0, .0), (7, 0, .0), (30, 28, .3), (-30, 28, .3)], [(0, 1, 2, 3)], mat("u_gr", (.40, .26, .075), .95, bump=1.4, bscale=10, col2=(.25, .16, .05), cscale=1.4), None, smooth=False)
    ST_ = W.Dots(160, (1, .92, .68), 2.2, "u_str")
    r_ = np.random.default_rng(7).random((160, 4))
    ST_.set(np.column_stack([-22 + 44 * r_[:, 0], 24 + 0 * r_[:, 1], .8 + 15 * r_[:, 2]]), .02 + .035 * r_[:, 3])
    SU = H_.Sun((1.1, 2.2, 1.55), .62, hat=False, es=.28)
    K.tube("ncp", [(0, 0, .86), (.10, 0, 1.18), (.42, 0, 1.36), (.72, 0, 1.12)], .52, K.pbr("u_blk0", (.12, .34, .18), .8, bump=.4, bscale=16, sss=.1), SU.R, [1.0, .75, .45, .12])
    K.prim("uv_sphere", "ncp", U.CREAM(), SU.R, loc=(.76, 0, 1.04), radius=.12, segments=24, ring_count=16)
    GL = K.light("POINT", (0, .45, -2.55), 60, (1, .70, .28), .25)
    CR = [U.Cook((-.85 + .42 * i, .70 + .12 * (i % 2), -3.92), .1 * (2 - i), .66, i) for i in range(5)]
    SV = U.Stove((-.45, 1.05, -3.92), 0, .8, light=10)
    SP = U.Spider((1.0, .75, -3.90), -.3, .55)
    K.light("AREA", (-3, -5, 2.5), 60, (.70, .95, .75), 2., (0, 0, -1)).visible_glossy = False

    def anim(t, lt, u):
        SU.set(t, blink=.05, mouth=.15 + .15 * math.sin(2.2 * lt), spin=.1, tilt=.10 * math.sin(1.1 * lt))
        GL.data.energy = 60 * (1 + .06 * math.sin(9 * lt))
        SV.set(t)
        SP.set(t, feel=1.)
        for i, k in enumerate(CR):
            k.set(t + i, talk=.6 * abs(math.sin(5 * t + i)), L=(.20, -.08, .22 + .10 * math.sin(6 * t + i)), R=(-.20, -.08, .22 - .10 * math.sin(6 * t + i)), hop=.5 * abs(math.sin(5 * t + i)))
        k = ease(u)
        cam((lerp(.9, .0, k), lerp(-5.6, -3.4, k), lerp(-.3, -2.6, k)), (lerp(.4, 0, k), .3, lerp(-.8, -3.15, k)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bill(S, T):
    """So who paid the electricity bill? Burghi with a letter; a small flash of lightning is printed on it; he looks for the last zero."""
    h, ST = U.galley(147, .95)
    CR = U.Crew(U.CREW[4:], h, 12)
    b = U.burghi()
    PL = K.empty("bil", (0, 0, 0))
    K.prim("cube", "bi", K.pbr("u_pap", (.74, .64, .40), .85, bump=.2, bscale=20, sss=.15), PL, scale=(.17, .004, .24), size=2)
    K.mesh("bi", [(.02, -.006, .19), (-.055, -.006, .085), (-.005, -.006, .085), (-.03, -.006, .0), (.055, -.006, .115), (.005, -.006, .115), (.045, -.006, .19)], [(0, 1, 2, 5, 6), (2, 3, 4, 5)], K.pbr("u_bol", (.78, .44, .03), .6), PL, smooth=False)
    for i in range(5):
        K.tube("bi", [(-.12 + .24 * j / 9, -.006, -.04 - .036 * i + .006 * math.sin(2.4 * j + i)) for j in range(10 - 3 * (i == 4))], .003, U.INK(), PL)
    U.key(.62, (0, .3, 1.1))

    def anim(t, lt, u):
        for s in ST:
            s.set(t)
        CR.set(t)
        bu(T, t, lt, b, .06, .45, .0, z=h(0, .4), look=(-.25, lerp(-.5, .2, seg(u, .5, .6))), wide=.9, brow=1, tilt=.06, arms=(2.05, 1.6 + .4 * seg(u, .5, .6)), blink=lt - .8)
        bpy.context.view_layer.update()
        PL.location = claw(-1) + Vector((.02, -.05, .16))
        PL.rotation_euler = (-.08, .05 * math.sin(4 * lt), .12)
        cam((lerp(.38, -.18, ease(u)), lerp(-1.45, -1.18, u), 1.20), (lerp(.0, -.05, u), .3, lerp(1.08, 1.14, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_earth(S, T):
    """The Earth itself pays it. A coin meter of brass in the rock wall; below it a crack that breathes warm light; a golden bubble comes out of it, climbs, drops itself like a coin into the slot; the needle jumps; all lamps of the kitchen grow brighter."""
    h, ST = U.galley(148, .75)
    RK = K.prim("uv_sphere", "rck", U.HONEY(0), None, loc=(0, 1.2, .8), scale=(1.5, .75, 1.5), segments=90, ring_count=54)
    MT = K.empty("mtr", (.12, .36, 1.18))
    K.prim("cube", "mt", U.COPPER(), MT, scale=(.26, .12, .34), size=2, bevel=.04)
    K.prim("cylinder", "mt", U.CREAM(), MT, loc=(0, -.125, .10), rot=(PI / 2, 0, 0), radius=.17, depth=.02, vertices=60)
    K.prim("torus", "mt", U.BRASS(), MT, loc=(0, -.135, .10), rot=(PI / 2, 0, 0), major_radius=.172, minor_radius=.014, major_segments=60)
    for i in range(7):
        a = lerp(-1.1, 1.1, i / 6)
        K.prim("cube", "mt", U.INK(), MT, loc=(.135 * math.sin(a), -.138, .10 + .135 * math.cos(a)), rot=(0, a, 0), scale=(.004, .002, .016), size=2)
    ND = K.empty("ndl", (0, -.142, .06), MT)
    K.prim("cube", "mt", U.RUST(), ND, loc=(0, 0, .07), scale=(.006, .003, .075), size=2)
    K.prim("cube", "mt", U.INK(), MT, loc=(0, -.122, -.16), scale=(.012, .004, .065), size=2)
    K.prim("torus", "mt", U.BRASS(), MT, loc=(0, -.124, -.16), rot=(PI / 2, 0, 0), scale=(.5, 1.3, 1), major_radius=.066, minor_radius=.010, major_segments=50)
    CKL = K.tube("crk", [(-.55, .52, -.02), (-.42, .46, .18), (-.50, .46, .34), (-.36, .46, .52)], .040, K.pbr("u_crk", (1, .45, .06), .5, emit=(1, .40, .04), es=2.4), None, [1.4, 1, .8, .1])
    GP = K.light("POINT", (-.48, .20, .30), 14, (1, .52, .12), .15)
    CO = [K.empty("coi", (0, 0, 0)) for _ in range(3)]
    for e in CO:
        K.prim("cylinder", "co", U.BRASS(), e, rot=(0, PI / 2, 0), radius=.060, depth=.014, vertices=50, bevel=.004)
        X.thin(K.prim("uv_sphere", "co", K.pbr("u_bbl", (.75, .95, .70), .02, coat=1., alpha=.22), e, radius=.085, segments=36, ring_count=22))
    CS = [U.Cook((.78, .10, h(.7, .1)), -.4, 1.1, 0), U.Cook((-1.05, .22, h(-1, .2)), .5, 1.1, 1)]
    KL = K.light("AREA", (-.8, -1.6, 2.1), 30, (1, .82, .48), .6, (0, .4, .9))
    KL.visible_glossy = False

    def anim(t, lt, u):
        q = lt / 1.35
        J = 0.
        for i, e in enumerate(CO):
            f = seg(q - .75 * i, 0, 1)
            a, c, d = Vector((-.45, .32, .34)), Vector((-.20, .02, 1.30)), Vector((.12, .235, 1.02))
            e.location = (a * (1 - f) ** 2 + c * 2 * f * (1 - f) + d * f * f)
            e.rotation_euler.z = 6 * (1 - f) * f
            s = 1. if 0 < f < 1 else .001
            e.scale = (s, s, s)
            if q - .75 * i > 1:
                J = max(J, i + math.exp(-3 * (q - .75 * i - 1)) * .5 + .5)
        ND.rotation_euler.y = lerp(-1.0, 1.0, min(1, J / 3)) + .05 * math.sin(20 * lt)
        for s in ST:
            s.set(t, .5 + .25 * J)
            s.l.data.energy = 8 + 9 * J
        KL.data.energy = 26 + 16 * J
        GP.data.energy = 14 * (1 + .3 * math.sin(5 * lt))
        for i, c in enumerate(CS):
            c.set(t + i, talk=.5, look=((-.8, .7), (.8, .7))[i], L=(.20, -.08, .24 + .05 * J), R=(-.20, -.08, .24 + .05 * J), hop=.3 * J * abs(math.sin(7 * t + i)))
        cam((lerp(-.80, .30, ease(u)), lerp(-1.65, -1.35, u), lerp(.85, 1.12, u)), (lerp(-.22, .05, ease(u)), .3, lerp(.72, .98, ease(u))), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim
