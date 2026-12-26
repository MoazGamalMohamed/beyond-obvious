"""FILM 5, scene 4: the door.

Lines: 0 B is it a house of ghosts | 1 Z a house of poets | 2 B that is worse | 3 Z we are in Switzerland, at Lake Geneva | (the door opens) 4 B the door opened itself | 5 Z she opened it, say something kind |
6 B peace be upon you, do you have a summer | 7 Z this is Mary, she writes | 8 B she is small | 9 Z she is eighteen, and the whole world will know her | 10 B why does she look at me like that | 11 Z I don't know, she is writing something | 12 B I think she likes me
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import villa as V
    from f402_crowd import place
    from f404_charge import globe
    from f409_hit import vapour
    from f415_snow import snowcap
    from f503_spots import bolt, lakehouse, tempest
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_ghosts", "s_worse", "s_crush")
SOURCES = [(3, 3, "UCAR"), (7, 7, "NBC News"), (9, 9, "NBC News")]


def shots(T):
    w = T.w
    g = T.we(3) + .15
    return [dict(t0=0, f=live(s_ghosts)), dict(t0=w(1) - .3, f=live(s_poets)), dict(t0=w(2) - .3, f=live(s_worse)), dict(t0=w(3) - .3, f=live(s_lake)), dict(t0=g, f=live(s_knocker)), dict(t0=w(4) - .75, f=live(s_open)),
            dict(t0=w(6) - .3, f=live(s_hello)), dict(t0=w(7) - .3, f=live(s_mary)), dict(t0=w(8) - .3, f=live(s_small)), dict(t0=w(9) - .3, f=live(s_books)), dict(t0=w(10) - .3, f=live(s_stare)),
            dict(t0=w(11) - .3, f=live(s_sheet)), dict(t0=w(12) - .3, f=live(s_crush))]


def lion(par, loc, s=1.):
    """A brass lion with a ring in his teeth and a very cold nose. Returns the ring."""
    E = K.empty("lio", loc, par)
    E.scale = (s,) * 3
    br = K.pbr("lbr", (.55, .30, .08), .28, 1., bump=.25, bscale=12)
    dk = K.pbr("ldk", (.05, .025, .01), .5, .6)
    K.prim("cylinder", "l0", br, E, rot=(PI / 2, 0, 0), radius=.20, depth=.03, vertices=64, bevel=.01)
    for i in range(22):
        a = 2 * PI * i / 22
        o = V.lathe("l1", [(0, -.10), (.030, -.06), (.040, 0), (.022, .06), (0, .11)], br, E, n=16)
        o.location, o.rotation_euler = (.165 * math.cos(a), -.03, .165 * math.sin(a)), (0, -a + PI / 2, 0)
    K.prim("ico_sphere", "l2", br, E, loc=(0, -.06, 0), scale=(.135, .10, .14), subdivisions=5)
    for q in (-1, 1):
        K.prim("ico_sphere", "l3", br, E, loc=(q * .045, -.150, -.045), scale=(.055, .045, .040), subdivisions=4)
        K.prim("ico_sphere", "l4", br, E, loc=(q * .115, -.07, .115), scale=(.035, .02, .035), subdivisions=4)
        K.prim("uv_sphere", "l5", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), E, loc=(q * .052, -.128, .045), scale=(.026, .018, .022))
        K.prim("uv_sphere", "l6", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(q * .048, -.145, .040), scale=(.010, .006, .011))
        K.tube("l7", [(q * .022, -.155, .075), (q * .055, -.155, .088), (q * .092, -.13, .066)], .011, br, E)
    K.prim("ico_sphere", "l8", dk, E, loc=(0, -.190, -.018), scale=(.028, .020, .020), subdivisions=4)
    K.prim("ico_sphere", "l9", dk, E, loc=(0, -.150, -.088), scale=(.040, .03, .020), subdivisions=4)
    ic = K.pbr("ici", (.80, .92, 1), .05, alpha=.75, coat=1.)
    for x, l in ((-.012, .09), (.012, .13), (.0, .06)):
        V.lathe("la", [(0, -l), (.004, -l * .8), (.009, -.01), (0, 0)], ic, E, n=12).location = (x, -.195, -.030)
    P = K.empty("rng", (0, -.165, -.090), E)
    K.prim("torus", "lb", br, P, loc=(0, 0, -.115), rot=(PI / 2, 0, 0), major_radius=.112, minor_radius=.014, major_segments=60)
    return P


class Porch:
    """The front door from outside (or from inside): wall, steps, two leaves, a lantern, the warm hall behind."""

    def __init__(self, seed=41):
        self.mv = tempest(seed, -.05)
        wl = K.pbr("pwl", (.20, .22, .28), .85, bump=.6, bscale=5, col2=(.13, .15, .20), cscale=1.5)
        st = K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2)
        sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
        wd = K.pbr("pdo", (.12, .022, .012), .38, coat=.6, bump=.5, bscale=5)
        for x0, x1, z0, z1 in ((-5, -.74, 0, 5), (.74, 5, 0, 5), (-.74, .74, 2.42, 5)):
            K.prim("cube", "p0", wl, None, loc=((x0 + x1) / 2, .12, (z0 + z1) / 2), scale=((x1 - x0) / 2, .12, (z1 - z0) / 2), size=2)
        for x in (-.86, .86):
            K.prim("cube", "p1", st, None, loc=(x, -.05, 1.20), scale=(.11, .10, 1.22), bevel=.02, size=2)
        K.prim("cube", "p2", st, None, loc=(0, -.09, 2.52), scale=(1.10, .17, .12), bevel=.02, size=2)
        snowcap(None, (0, -.12, 2.66), (1.10, .16, .07), 3)
        for j in range(3):
            K.prim("cube", "p3", st, None, loc=(0, -.55 - .32 * j, -.06 - .13 * j), scale=(1.3 + .25 * j, .55, .065), bevel=.02, size=2)
        self.L = []
        for q in (-1, 1):
            H = K.empty("hin", (q * .73, .02, 0))
            K.prim("cube", "p4", wd, H, loc=(-q * .365, 0, 1.20), scale=(.360, .035, 1.19), bevel=.01, size=2)
            for z, h in ((.50, .34), (1.36, .38), (2.06, .20)):
                K.prim("cube", "p5", wd, H, loc=(-q * .365, -.045, z), scale=(.26, .018, h), bevel=.014, size=2)
            K.prim("uv_sphere", "p6", K.pbr("gol", (1, .66, .22), .22, 1.), H, loc=(-q * .66, -.08, 1.05), scale=(.035,) * 3)
            self.L.append((q, H))
        self.ring = lion(self.L[0][1], (.365, -.065, 1.40), .85)
        LN = K.empty("lan", (1.16, -.28, 2.0))
        bk = K.pbr("lbk", (.02, .02, .025), .4, .8)
        K.tube("p7", [(0, .30, .34), (0, .10, .42), (0, 0, .32)], .016, bk, LN)
        K.prim("cone", "p8", bk, LN, loc=(0, 0, .22), radius1=.13, radius2=.02, depth=.12, vertices=6)
        K.prim("cylinder", "p9", K.pbr("lgw", (1, .8, .5), .2, emit=(1, .50, .13), es=2.2), LN, radius=.075, depth=.28, vertices=6)
        for i in range(6):
            a = PI / 3 * i
            K.prim("cylinder", "pa", bk, LN, loc=(.095 * math.cos(a), .095 * math.sin(a), 0), radius=.008, depth=.32, vertices=8)
        self.lan = K.light("POINT", (0, -.18, 0), 30, (1, .56, .22), .08, parent=LN)
        self.LN = LN
        # inside
        fl = K.pbr("hfl", (.20, .085, .035), .28, coat=.6, bump=.25, bscale=4, col2=(.13, .05, .022), cscale=1.5)
        iw = K.pbr("hwl", (.035, .13, .115), .85, bump=.3, bscale=30, col2=(.05, .17, .14), cscale=5)
        K.prim("cube", "pb", fl, None, loc=(0, 2.6, -.03), scale=(3, 2.4, .03), size=2)
        K.prim("cube", "pc", iw, None, loc=(0, 5.0, 2.4), scale=(3, .05, 2.5), size=2)
        for x in (-2.4, 2.4):
            K.prim("cube", "pc", iw, None, loc=(x, 2.6, 2.4), scale=(.05, 2.4, 2.5), size=2)
        for i in range(9):
            K.prim("cube", "pd", fl, None, loc=(1.35, 2.6 + .24 * i, .09 + .17 * i), scale=(.62, .13, .085), bevel=.01, size=2)
        self.warm = K.light("AREA", (-.4, 3.8, 3.0), 0, (1, .60, .28), 1.4, (0, .2, .9))
        self.warm2 = K.light("POINT", (.0, 1.6, 2.2), 0, (1, .55, .22), .2)

    def move(self, t, lt, op=0., zaps=()):
        for q, H in self.L:
            H.rotation_euler.z = -q * 1.75 * op * (-1)
        self.warm.data.energy, self.warm2.data.energy = 330 * min(1, op * 3), 60 * min(1, op * 3)
        self.LN.rotation_euler.y = .10 * math.sin(lt * 4)
        self.lan.data.energy = 30 * (.85 + .3 * K.fbm(t * 6, 1, 2, 3))
        return self.mv(t, lt, zaps)


def s_ghosts(S, T):
    """The house looks back. When the lightning comes, its windows are eyes."""
    mv = tempest(41)
    E = lakehouse((.9, 7.4, .5), 1.25)
    lit = K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2)
    BL = [K.prim("cube", "sh", K.pbr("dkc", (.02, .02, .03), .9), E, loc=(x, -1.235, 2.45), scale=(.17, .012, .27), size=2) for x in (-.78, .78)]
    EY = [K.prim("cube", "ey", lit, E, loc=(x, -1.225, 2.45), scale=(.17, .012, .27), size=2) for x in (-.78, .78)]
    st = K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2)
    for q in (-1, 1):                                       # a gate that has seen better summers
        K.prim("cube", "g0", st, None, loc=(q * 1.75, 1.6, .85), scale=(.20, .20, .95), bevel=.03, size=2)
        snowcap(None, (q * 1.75, 1.6, 1.82), (.24, .24, .12), 5 + q)
        for i in range(6):
            K.tube("g1", [(q * (1.95 + .22 * i), 1.6, 0), (q * (1.95 + .22 * i), 1.6, 1.35 + .1 * math.sin(i))], .016, K.pbr("lbk", (.02, .02, .025), .4, .8))
    tr = K.pbr("tre", (.03, .022, .02), .9, bump=.8, bscale=9)
    r = random.Random(4)
    for x in (-3.4, 4.4):                                   # bare trees with fingers
        K.tube("t0", [(x, 4, 0), (x + .15, 4, 1.4), (x - .1, 4, 2.7), (x + .2, 4, 4.0)], .13, tr, None, taper=(1.3, 1, .7, .3))
        for i in range(9):
            z, q = 1.2 + .28 * i, (-1) ** i
            K.tube("t1", [(x, 4, z), (x + q * .6, 3.9, z + .35), (x + q * r.uniform(.9, 1.3), 3.8, z + .3), (x + q * r.uniform(1.2, 1.7), 3.8, z + .75)], .045, tr, None, taper=(1, .7, .5, .2))
    b = V.burghi()
    z, sc, A = V.ziad((.10, .35, 0), PI - .2)

    def anim(t, lt, u):
        mv(t, lt, (.35, 2.0))
        k = ease(seg(lt, .30, .36))
        bl = .02 if 1.25 < lt < 1.42 else 1
        for o in EY:
            o.scale.z = .27 * k * bl + 1e-4
        for o in BL:
            o.scale.z = .27 * (1 - k * bl) + 1e-4
            o.location.z = 2.45 + .27 * k * bl
        hands(z, HANG)
        K.face(z, brows=0, lids=0, jaw=0, yaw=.2, pitch=-.1, blink=9)
        sc.rotation_euler = (1.0 + .2 * math.sin(lt * 12), .3, 0)
        place(b, -.72, .20, 0, PI + .55)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.9, brow=-1., tilt=.05 * math.sin(lt * 40) * (lt > .3), arms=(.9, .9), blink=9)
        cam((lerp(-1.9, -.7, ease(u)), lerp(-3.0, -2.6, u), lerp(.5, 1.0, u)), (lerp(.2, .55, u), 4, lerp(1.9, 2.3, u)), 28, roll=lerp(-.11, .06, u))
        return {}
    return anim


def s_poets(S, T):
    """Up at the lit window: a cape, a book, a very large gesture. Seen from the wet balcony."""
    mv = tempest(42)
    wl = K.pbr("pwl", (.20, .22, .28), .85, bump=.6, bscale=5, col2=(.13, .15, .20), cscale=1.5)
    for x0, x1, z0, z1 in ((-5, -.78, -1, 5), (.78, 5, -1, 5), (-.78, .78, 2.60, 5), (-.78, .78, -1, .05)):
        K.prim("cube", "p0", wl, None, loc=((x0 + x1) / 2, .12, (z0 + z1) / 2), scale=((x1 - x0) / 2, .12, (z1 - z0) / 2), size=2)
    W = V.window(None, (0, .10, .05), 1.5, 2.6)
    W.rotation_euler.z = PI
    snowcap(None, (0, -.12, .10), (.95, .16, .08), 8)
    P = V.Guest("poet", (.08, 1.0, 0), .15)
    bo = K.pbr("bkc", (.40, .03, .03), .6, coat=.2)
    BK = K.empty("bok")
    for q in (-1, 1):
        K.prim("cube", "b0", bo, BK, loc=(q * .10, 0, 0), rot=(0, -q * .25, 0), scale=(.10, .14, .006), size=2)
        K.prim("cube", "b1", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), BK, loc=(q * .095, 0, .018), rot=(0, -q * .25, 0), scale=(.09, .13, .012), size=2)
    K.prim("cube", "iw", K.pbr("wrm", (.40, .16, .05), .9, col2=(.30, .10, .03), cscale=2), None, loc=(0, 3.2, 1.5), scale=(3, .05, 2.5), size=2)
    K.light("AREA", (-1.2, .6, 2.6), 120, (1, .62, .30), .8, (0, 1, 1))
    K.light("POINT", (1.0, 1.6, .8), 45, (1, .5, .2), .2)
    z, sc, A = V.ziad((1.45, -.75, .0), .75)
    K.prim("cube", "ba", K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2), None, loc=(0, -.9, -.05), scale=(5, 1.0, .05), size=2)
    K.light("AREA", (2.6, -2.8, 2.6), 170, (.62, .72, 1), 1.2, (1.3, -.7, 1.3))

    def anim(t, lt, u):
        mv(t, lt, (1.5,))
        s = math.sin(lt * 3)
        P.pose(t, look=(-.2, .7), brow=.7, mouth=.35 + .35 * math.sin(lt * 9), pitch=-.10, roll=.10 * s, lean=-.04, turn=.15 * s, hands=[(-.62 + .1 * s, -.22, 1.45 + .12 * s), (.18, -.34, .98)])
        BK.location, BK.rotation_euler = (.27, .62, 1.05), (.7, 0, .15)
        hands(z, HANG, ((.30, -.45, 1.42, .4, .3), (-.60, -.20, 1.40, .5, .1)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.3, lids=.1, jaw=T.amp(t, "Z"), yaw=-.55, pitch=.0, blink=lt - .7)
        sc.rotation_euler = (-.6 + .2 * math.sin(lt * 10), .7, 0)
        cam((lerp(-1.4, .1, ease(u)), lerp(-3.6, -4.1, u), lerp(1.0, 1.5, u)), (.50, 0, lerp(1.30, 1.45, u)), 30, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_worse(S, T):
    """Thunder answers him. He would have liked ghosts better."""
    mv = tempest(43)
    V.pines(18, 43, 6.)
    b = V.burghi()
    BO = bolt((1.5, 9, 7.5), (.9, 9, .4), 9, .055)

    def anim(t, lt, u):
        mv(t, lt, (.35,))
        for o in BO.children:
            o.hide_render = not .33 < lt < .68
        q = max(0, math.sin(min(1, max(0, (lt - .35) / .45)) * PI))
        place(b, 0, 0, .28 * q, .15 * math.sin(lt * 5))
        C.act(t, 1.2 * T.amp(t, "B"), look=(-.2, 0), wide=.95, brow=-1., tilt=.10 * math.sin(lt * 30) * q, arms=(2.6 * ease(seg(lt, .3, .45)), 2.6 * ease(seg(lt, .3, .45))), blink=9)
        cam((lerp(.8, -.1, ease(u)), lerp(-2.9, -1.9, u), lerp(1.0, 1.35, u)), (0, 0, 1.36), 29, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_lake(S, T):
    """The lake from a cloud: a long blue crescent between white mountains, and one lit window."""
    V.grey(.35)

    def lakef(x, y):                                       # distance to a bent, long shape (the croissant of Geneva)
        a = math.atan2(y + 3.6, x)
        rr = math.hypot(x, y + 3.6)
        w = .62 * max(0, 1 - ((a - PI / 2) / .92) ** 2) ** .6 if abs(a - PI / 2) < .92 else 0
        return abs(rr - 4.1) - w * (1.0 + .25 * math.tanh(x * 1.2))

    def h(x, y):
        d = lakef(x, y)
        k = ease(seg(d, .05, 1.3))
        up = max(0, y - .6) * .28 + max(0, -y - 1.2) * .10
        return -.12 * (d < 0) + .04 + k * (.10 + up * .5 + max(0, K.fbm(x * 1.1, y * 1.1, 3, 6) + .25) * (.35 + 1.0 * up)) + .02 * K.fbm(x * 6, y * 6, 1, 3)
    K.terrain("alp", K.pbr("snf", (.86, .91, .98), .75, sss=.2, bump=.35, bscale=10, col2=(.70, .78, .90), cscale=1.2), (18, 13), 300, h)
    K.prim("plane", "lkw", K.pbr("lkw", (.005, .07, .16), .30, coat=.15, bump=.4, bscale=10), None, loc=(0, 0, .0), size=16)
    gr = K.pbr("pin", (.02, .10, .06), .85, bump=.6, bscale=20)
    r = random.Random(6)
    for _ in range(170):
        x, y = r.uniform(-6, 6), r.uniform(-2.6, 2.4)
        if .10 < lakef(x, y) < .9:
            s = r.uniform(.05, .10)
            K.prim("cone", "pn", gr, None, loc=(x, y, h(x, y) + s), radius1=s * .55, radius2=0, depth=s * 2.4, vertices=9)
    E = lakehouse((-1.55, -.55, .10), .16)
    E.location.z = h(-1.55, -.55) - .02
    E.rotation_euler.z = .3
    BT = K.empty("bot")
    K.prim("uv_sphere", "b0", K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), BT, scale=(.16, .055, .045))
    K.mesh("b1", [(0, 0, .02), (0, 0, .42), (.17, 0, .08)], [(0, 1, 2)], K.pbr("shs", (.95, .92, .82), .8, sss=.25), BT)
    K.mesh("b1", [(-.02, 0, .08), (-.02, 0, .36), (-.12, 0, .08)], [(0, 1, 2)], K.pbr("shs", (.95, .92, .82), .8, sss=.25), BT)
    cl = vapour
    CL = [(K.prim("ico_sphere", "cl", cl("cld2", (.75, .80, .90), .30), None, subdivisions=4, radius=1.), r.uniform(-5, 5), r.uniform(-1.5, 2.5), r.uniform(.3, .7)) for _ in range(9)]
    K.light("AREA", (-5, -5, 6), 900, (1, .86, .70), 3, (0, 0, 0))
    K.light("AREA", (5, 5, 5), 700, (.45, .62, 1), 3, (0, 0, 0))
    F = V.Rain(((-3, 3), (-3.5, 0), (0, 4)), 160, 5, .10)

    def anim(t, lt, u):
        BT.location = (lerp(-.4, .6, u), .52 - .10 * u, .03 + .01 * math.sin(lt * 4))
        BT.rotation_euler = (.12 * math.sin(lt * 3), 0, -.1)
        for o, x, y, s in CL:
            o.location, o.scale = (x + .35 * lt, y, 1.75 + .4 * s), (1.1 * s, .7 * s, .28 * s)
        F.move(t, 3., 1.)
        cam((lerp(1.6, -1.2, ease(u)), lerp(-5.4, -3.2, ease(u)), lerp(4.4, 1.7, ease(u))), (lerp(.2, -1.0, ease(u)), .1, lerp(.0, .20, u)), 30, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_knocker(S, T):
    """The lion has an icicle on his nose. The door moves, and nobody pushed it."""
    P = Porch(44)
    K.light("AREA", (.9, -1.6, 2.2), 26, (1, .70, .42), .5, (-.35, 0, 1.4))

    def anim(t, lt, u):
        op = .42 * ease(seg(lt, .75, 2.4)) ** 1.5
        P.move(t, lt, op, (.15,))
        P.ring.rotation_euler.x = -.55 * abs(math.sin(lt * 5.5)) * math.exp(-1.2 * lt)
        cam((lerp(-.95, .10, ease(u)), lerp(-1.05, -1.75, ease(u)), lerp(1.25, 1.45, u)), (lerp(-.36, -.08, ease(u)), 0, lerp(1.38, 1.32, u)), 30, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_open(S, T):
    """Light falls on the snow, and in the light stands a girl with a candle and ink on her nose."""
    P = Porch(45)
    M = V.Guest("mary", (.0, .75, .0), 0.)
    cn = V.candle((0, 0, 0), .16, None, 16)
    z, sc, A = V.ziad((1.0, -1.15, -.12), PI - .75)
    b = V.burghi()

    def anim(t, lt, u):
        op = lerp(.42, 1, ease(seg(lt, 0, .8)))
        P.move(t, lt, op, (.1, 3.0))
        M.pose(t, look=(-.4, -.05), wide=.5, brow=.8, smile=.4, blink=lt - 1.6, hands=[(-.30, -.30, .98), (.24, -.24, .70)])
        cn[0].location = (-.36, .38, .97)
        V.flick(cn, t, 1, .15)
        k = ease(seg(lt, T.w(5) - T.w(4) + .75, T.w(5) - T.w(4) + 1.1))
        hands(z, HANG, ((.26, -.52, 1.22, .2, .8), (-.42, -.42, 1.25, .5, .3)), k)
        K.face(z, brows=.3, lids=0, jaw=T.amp(t, "Z"), yaw=.55 * k, pitch=0, blink=lt - 2.2)
        sc.rotation_euler = (.8 + .2 * math.sin(lt * 12), .3, 0)
        place(b, -.95, -1.05, -.12 + .25 * math.sin(min(1, lt / .45) * PI), lerp(2.0, PI - .85, ease(seg(lt, .1, .4))))
        C.act(t, T.amp(t, "B"), look=(.6, 0), wide=.9 * (1 - k) + .2, brow=-.8, arms=(2.0 * (1 - k) + .4, 1.4), blink=9)
        cam((lerp(-2.2, .15, ease(u)), lerp(-3.3, -4.5, u), lerp(1.0, 1.5, u)), (.03, 0, lerp(1.10, 1.22, u)), 29, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_hello(S, T):
    """Over her shoulder: the storm, and in it a robot with very good manners."""
    P = Porch(46)
    M = V.Guest("mary", (.42, .95, .0))
    z, sc, A = V.ziad((.62, -1.10, -.12), PI - .15)
    b = V.burghi()
    BO = bolt((-2.2, -11, 8.5), (-1.7, -11, .6), 5, .06)
    K.light("AREA", (-1.3, 1.6, 2.4), 45, (1, .72, .45), .8, (0, -1, 1.1))

    def anim(t, lt, u):
        P.move(t, lt, 1, (.9,))
        P.warm.data.energy *= .35
        for o in BO.children:
            o.hide_render = not .88 < lt < 1.2
        M.pose(t, look=(0, 0), hands=[(-.30, -.30, .98), None], yaw=.15)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((.30, -.55, 1.10, .2, .8), (-.36, -.28, 1.0, .2, .5)), 1)
        K.face(z, brows=.1, lids=.2, jaw=0, yaw=.30, pitch=.05, blink=lt - 1.4)
        sc.rotation_euler = (.8 + .2 * math.sin(lt * 12), .3, 0)
        place(b, -.38, -.62, .0, PI + .12)
        q = math.sin(PI * seg(lt, .15, 1.05))
        C.act(t, T.amp(t, "B"), look=(-.25, lerp(.0, .35, seg(lt, .9, 1.2))), wide=.3 + .4 * seg(lt, 1.0, 1.4), brow=-.4, nod=.35 * q, tilt=-.08, arms=(lerp(.4, 2.2, k), .9), blink=lt - .5)
        cam((lerp(-.55, .05, ease(u)), lerp(2.7, 2.45, u), lerp(1.55, 1.42, u)), (lerp(.0, -.05, u), -1, 1.18), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_mary(S, T):
    """Mary, eighteen, ink on her nose. The hall behind her is full of books and gold light."""
    H = V.Hall(5)
    M = V.Guest("mary", (0, .2, 0), .05)
    cn = V.candle((0, 0, 0), .16, None, 22)
    BL = V.candle((.95, .7, .72), .20, None, 26)
    V.desk((.95, .7, 0), -.2)
    K.light("AREA", (-1.6, -2.4, 2.4), 85, (1, .72, .46), 1., (0, .2, 1.1))
    PG = [K.prim("cube", "pg", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), None, scale=(.10, .13, .001), size=2) for _ in range(9)]

    def anim(t, lt, u):
        H.move(t, (1.2,))
        V.flick(cn, t)
        V.flick(BL, t + 3)
        s = math.sin(lt * 2.2)
        M.pose(t, look=(lerp(-.7, .15, ease(seg(lt, .5, .8))), .0), wide=.25, brow=.5, smile=.8, roll=.08 * s, blink=lt - .45, hands=[(-.22, -.36, 1.16 + .03 * s), (.30, -.30, .98)])
        cn[0].location = (.36, -.17, .95)
        for i, o in enumerate(PG):                             # her own pages fly round her
            a = lt * 1.1 + i * 2 * PI / 9
            o.location = (.95 * math.cos(a), .75 + .45 * math.sin(a), 1.25 + .45 * math.sin(i * 2.4 + lt * .8))
            o.rotation_euler = (1.2 + .5 * math.sin(a * 2), .4 * math.sin(lt * 2 + i), a + PI / 2)
        cam((lerp(.95, -.25, ease(u)), lerp(-2.0, -1.55, u), lerp(1.15, 1.32, u)), (.0, .2, 1.20), 30, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_small(S, T):
    """He measures her with a tape. She is taller on the inside."""
    H = V.Hall(6)
    M = V.Guest("mary", (.42, 0, 0), -.25)
    b = V.burghi()
    TP = K.empty("tap", (.0, -.05, 0))
    ye = K.pbr("tpy", (.95, .72, .06), .5, coat=.3)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    BA = K.prim("cube", "t0", ye, TP, loc=(0, 0, .5), scale=(.035, .004, .5), size=2)
    MK = [K.prim("cube", "t1", bk, TP, loc=(.013 if i % 5 else 0, -.006, .10 * i), scale=(.020 if i % 5 else .033, .002, .004), size=2) for i in range(1, 16)]
    K.light("AREA", (-1.6, -2.6, 2.5), 110, (1, .74, .50), 1., (0, 0, 1.1))
    K.light("AREA", (2., -2., 1.6), 30, (.6, .75, 1), 1., (0, 0, 1.1))

    def anim(t, lt, u):
        H.move(t, ())
        h = lerp(.15, 1.53, ease(seg(lt, .05, .55)))
        BA.scale.z, BA.location.z = h / 2, h / 2
        for i, o in enumerate(MK):
            o.hide_render = .10 * (i + 1) > h - .02
        M.pose(t, look=(-.8, .1), lids=.42, brow=-.1, smile=-.3, yaw=-.35, blink=lt - .9, hands=[(-.20, -.24, .74), (.20, -.24, .74)], mad=.3)
        place(b, -.52, -.05, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.8, -.3), wide=.4, brow=-.2, tilt=.12, arms=(.5, lerp(.8, 2.2, ease(seg(lt, .05, .55)))), blink=lt - .6)
        cam((lerp(-1.0, .3, ease(u)), lerp(-3.1, -2.8, u), lerp(.7, 1.15, u)), (-.02, 0, lerp(.95, 1.10, u)), 29, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_books(S, T):
    """Two hundred years from now, in one shot: a tower of her book goes up past the clouds and the Earth becomes the shelf."""
    K.world((.006, .010, .035), 1)
    r = random.Random(12)
    st = K.pbr("sta", (1, 1, 1), .5, emit=(.9, .95, 1), es=3.)
    for _ in range(150):
        K.prim("ico_sphere", "st", st, None, loc=(r.uniform(-14, 14), 16, r.uniform(-6, 12)), subdivisions=1, radius=r.uniform(.015, .045))
    G = globe(None, 2.2)
    G.location = (0, .6, -2.35)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    CO = ((.40, .03, .03), (.02, .16, .15), (.55, .36, .14), (.32, .025, .02), (.12, .07, .04))

    def book(i, par):
        c = CO[i % 5]
        m = K.pbr("tw%d" % (i % 5), c, .5, coat=.4, bump=.2, bscale=40)
        for z in (-.055, .055):
            K.prim("cube", "k0", m, par, loc=(0, 0, z), scale=(.36, .26, .012), bevel=.006, size=2)
        K.prim("cube", "k1", m, par, loc=(0, -.25, 0), scale=(.36, .014, .062), bevel=.01, size=2)
        K.prim("cube", "k2", pp, par, loc=(.01, .01, 0), scale=(.335, .24, .045), size=2)
        for x in (-.26, .26):
            K.prim("cube", "k3", go, par, loc=(x, -.266, 0), scale=(.012, .002, .058), size=2)
        B_ = K.tube("k4", [(-.05, 0, .035), (.0, 0, -.005), (-.02, 0, -.005), (.04, 0, -.040)], .007, go, par)     # a small lightning on the spine
        B_.location.y = -.268
    TW = []
    for i in range(11):
        E = K.empty("bk", (0, 0, 0))
        E.rotation_euler.z = r.uniform(-.28, .28)
        book(i, E)
        TW.append((E, i))
    OR = []
    for i in range(12):                                     # and one more for every country
        E = K.empty("bo", (0, 0, 0))
        E.scale = (.62,) * 3
        book(i + 2, E)
        OR.append((E, i))
    M = V.Guest("mary", (0, 0, 0), .0)
    K.light("AREA", (-3, -4, 4), 420, (1, .82, .60), 1.5, (0, 0, .8))
    K.light("AREA", (3.5, 2, 2), 350, (.35, .55, 1), 1.5, (0, 0, .6))

    def anim(t, lt, u):
        for E, i in TW:
            k = ease(seg(lt, .05 + .10 * i, .30 + .10 * i))
            E.location = (0, .1, -.08 + .134 * i + 2.4 * (1 - k) * (i > 0))
            E.scale = (1, 1, 1)
            E.hide_render = False
            for o in E.children:
                o.hide_render = k <= 0 and i > 0
        n = min(10, max(0, (lt - .22) / .10))
        zt = -.02 + .134 * n
        M.R.location = (0, .05, zt)
        M.pose(t, look=(.0, .5), wide=.2, brow=.7, smile=1, pitch=-.10, roll=.06 * math.sin(lt * 2.4), blink=lt - 1.2, hands=[(-.52, -.12, 1.28), (.22, -.24, .80)])
        G.rotation_euler.z = lt * .5
        for E, i in OR:
            a = i * 2 * PI / 12 + lt * .55
            E.location = (2.75 * math.cos(a), .6 + 2.3 * math.sin(a), .25 + .45 * math.sin(i * 1.9 + lt))
            E.rotation_euler = (.3 * math.sin(lt * 2 + i), .3, a)
        cam((lerp(1.6, -.8, ease(u)), lerp(-3.6, -5.4, ease(u)), lerp(.5, 2.3, ease(u))), (0, 0, lerp(.75, 1.75, ease(u))), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_stare(S, T):
    """What he sees: two very large interested eyes, and a pen."""
    H = V.Hall(7)
    M = V.Guest("mary", (0, .3, 0), 0)
    cn = V.candle((0, 0, 0), .16, None, 14)
    K.light("AREA", (-1.0, -1.8, 2.0), 40, (1, .74, .50), .7, (0, .1, 1.2))
    b = V.burghi()

    def anim(t, lt, u):
        H.move(t, (.8,))
        V.flick(cn, t)
        k = ease(seg(lt, .2, 1.1))
        M.pose(t, look=(lerp(-.4, .4, .5 + .5 * math.sin(lt * 2.4)), .1 * math.sin(lt * 3)), wide=.8, brow=1, lids=0, smile=.5, lean=.34 * k, pitch=-.28 * k, roll=.16 * math.sin(lt * 1.6), blink=lt - .7, hands=[(-.25, -.42, 1.22), (.36, -.34, 1.02)])
        bpy.context.view_layer.update()
        cn[0].location = M.B.matrix_world @ Vector((.36, -.34, 1.02)) + Vector((.05, -.05, .015))      # the light stays in her hand when she leans
        place(b, .86, -.65, 0, PI - .75)
        C.act(t, T.amp(t, "B"), look=(-.6, 0), wide=.5, brow=-.6, nod=-.10, tilt=-.10, arms=(.6, .6), blink=9)
        cam((lerp(-.45, .0, ease(u)), lerp(-2.0, -1.75, u), lerp(1.22, 1.38, u)), (.10, 0, 1.22), 29, roll=lerp(.05, -.09, u))
        return {}
    return anim


def s_sheet(S, T):
    """The page. A head like a box, two eyes, and in the forehead... a small screw."""
    K.world((.01, .008, .012), 1)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    K.prim("cube", "tb", wd, None, loc=(0, 0, -.05), scale=(3, 2, .05), size=2)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30)
    K.terrain("pa", pp, (1.5, 2.0), 60, lambda x, y: .012 + .010 * math.sin(x * 3 + 1) * math.cos(y * 2))
    ik = K.pbr("dik", (.01, .015, .05), .3)
    c = lambda x, y, r, n=14, a0=0., a1=2 * PI: [(x + r * math.cos(lerp(a0, a1, i / n)), y + r * math.sin(lerp(a0, a1, i / n))) for i in range(n + 1)]
    L = [[(-.30, .42), (-.33, .10), (-.31, -.24), (-.20, -.36), (.18, -.35), (.31, -.22), (.33, .12), (.30, .43), (.0, .47), (-.30, .42)],     # a flat head
         [(-.31, .38), (-.24, .27), (-.17, .36), (-.08, .26), (.0, .35), (.09, .26), (.17, .36), (.25, .27), (.31, .38)],                       # hair, badly cut
         c(-.13, .08, .075), c(.14, .08, .075), c(-.13, .07, .018, 8), c(.14, .07, .018, 8),
         [(-.22, .19), (-.06, .16)], [(.06, .16), (.23, .20)], [(0, .06), (-.03, -.06), (.03, -.07)],
         [(-.13, -.20), (-.04, -.17), (.05, -.20), (.14, -.18)],
         [(-.33, -.04), (-.44, -.04), (-.44, .03), (-.33, .03)], [(.33, -.04), (.44, -.04), (.44, .03), (.33, .03)],
         c(.02, .24, .045), [(-.012, .212), (.052, .268)],
         [(-.18, -.36), (-.20, -.50), (-.46, -.62), (-.52, -.85)], [(.17, -.35), (.20, -.50), (.46, -.62), (.52, -.85)]]
    ln = [sum(math.dist(p, q) for p, q in zip(l, l[1:])) for l in L]
    tot = sum(ln)
    SEG = []
    done = 0
    for l, n in zip(L, ln):
        for p, q in zip(l, l[1:]):
            d = math.dist(p, q)
            m = max(1, int(d / .02))
            for i in range(m):
                a, e = i / m, (i + 1) / m
                P0 = (lerp(p[0], q[0], a), lerp(p[1], q[1], a), .024)
                P1 = (lerp(p[0], q[0], e), lerp(p[1], q[1], e), .024)
                done += d / m
                o = K.prim("cube", "sk", ik, None, loc=[(x + y) / 2 for x, y in zip(P0, P1)], rot=(0, 0, math.atan2(P1[1] - P0[1], P1[0] - P0[0])), scale=(d / m / 2 + .004, .0055, .003), size=2)
                SEG.append((o, done / tot, P1))
    fe = K.pbr("gqf", (.97, .97, 1), .7, sss=.3)
    QU = K.empty("qui")
    K.tube("q0", [(0, 0, 0), (.06, .04, .12), (.14, .10, .30), (.26, .16, .50)], .006, fe, QU)
    v = []
    for p, w in (((.06, .04, .12), .004), ((.11, .08, .22), .045), ((.18, .12, .36), .050), ((.27, .165, .52), .004)):
        v += [(p[0] - w, p[1] + w, p[2]), (p[0], p[1], p[2] + .008), (p[0] + w, p[1] - w, p[2])]
    K.mesh("q1", v, [(3 * j + i, 3 * j + i + 1, 3 * j + i + 4, 3 * j + i + 3) for j in range(3) for i in range(2)], fe, QU)
    cn = V.candle((-.95, .70, 0), .20, None, 12)
    V.lathe("ink", [(0, 0), (.12, 0), (.14, .06), (.12, .13), (.06, .16), (.07, .21), (.05, .21), (.04, .16), (0, .16)], K.pbr("dik2", (.01, .02, .08), .08, coat=1.), None, n=40).location = (.98, .62, 0)
    r = random.Random(3)
    for _ in range(5):
        K.prim("cylinder", "bl", ik, None, loc=(r.uniform(.45, .70), r.uniform(-.8, .3), .020), radius=r.uniform(.008, .03), depth=.004, vertices=24)
    K.light("AREA", (1.4, -1.4, 2.0), 32, (.62, .76, 1), .8, (0, 0, 0))
    K.light("AREA", (-1.0, 1.2, 1.6), 30, (1, .66, .34), .5, (0, 0, 0))

    def anim(t, lt, u):
        V.flick(cn, t)
        k = lerp(.10, 1.0, seg(lt, .1, T.we(11) - T.w(11) + .4))
        tip = SEG[0][2]
        for o, e, P1 in SEG:
            o.hide_render = e > k
            if e <= k:
                tip = P1
        QU.location = Vector(tip) + Vector((0, 0, .004))
        QU.rotation_euler = (.08 * math.sin(lt * 17), .10 * math.sin(lt * 13), .1 * math.sin(lt * 5))
        cam((lerp(.75, -.15, ease(u)), lerp(-1.75, -1.35, u), lerp(1.05, 1.75, u)), (.02, lerp(-.10, -.10, u), 0), 30, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_crush(S, T):
    """He takes off his hat to tidy a hair that he does not have. The candles agree with him."""
    H = V.Hall(8)
    b = V.burghi()
    CN = [(V.candle((x, y, 0), h, None, 11), i) for i, (x, y, h) in enumerate(((-1.25, .9, .9), (-.85, 1.4, 1.2), (1.05, 1.3, 1.15), (1.4, .7, .8)))]
    hr = K.pbr("hrt", (.90, .02, .10), .15, coat=1., sss=.2)
    HT = []
    for i in range(14):
        E = K.empty("hea")
        v, f, n, m = [], [], 40, 7
        for j in range(m + 1):                              # a puffed heart
            q = j / m
            for a in range(n):
                p = 2 * PI * a / n
                x, y = 16 * math.sin(p) ** 3 / 17, (13 * math.cos(p) - 5 * math.cos(2 * p) - 2 * math.cos(3 * p) - math.cos(4 * p)) / 17
                v.append((x * math.sin(q * PI / 2), -.45 * math.cos(q * PI / 2), y * math.sin(q * PI / 2)))
        f = [(j * n + a, j * n + (a + 1) % n, (j + 1) * n + (a + 1) % n, (j + 1) * n + a) for j in range(m) for a in range(n)]
        o = K.mesh("h0", v, f, hr, E)
        o2 = K.mesh("h0", [(x, -y, z) for x, y, z in v], [q[::-1] for q in f], hr, E)
        HT.append((E, i))
    M = V.Guest("mary", (.95, 1.25, 0), -.6)
    K.light("AREA", (-1.4, -2.4, 2.4), 95, (1, .66, .55), 1., (0, 0, 1.2))
    K.light("AREA", (1.6, -1.2, 1.2), 28, (1, .25, .45), .6, (0, 0, 1.2))
    r = random.Random(2)
    PR = [(r.uniform(-1.3, 1.3), r.uniform(.1, .9), r.random(), r.uniform(.045, .10)) for _ in HT]

    def anim(t, lt, u):
        H.move(t, ())
        for c, i in CN:
            V.flick(c, t + i * 7)
        M.pose(t, look=(-.8, .3), wide=.2, brow=.4, smile=.4, pitch=.15, hands=[(-.06, -.36, 1.0 + .015 * math.sin(lt * 20)), (.20, -.32, .96)], blink=lt - .8)
        s = math.sin(lt * 2.6)
        place(b, -.18 + .05 * s, -.15, 0, .30 * s)
        C.act(t, T.amp(t, "B"), look=(.5 * s, .2), wide=.1, brow=-.2, tilt=.16 * s, arms=(1.0, 2.5 + .15 * math.sin(lt * 9)), blink=lt - .5 if lt < 1.4 else lt - 1.7)
        for (E, i), (x, y, p, z) in zip(HT, PR):
            q = (lt * .38 + p) % 1
            E.location = (x + .08 * math.sin(lt * 3 + i), y, .35 + 2.0 * q)
            k = z * min(1, q * 8) * min(1, (1 - q) * 6) * (1 + .12 * math.sin(lt * 9 + i)) + 1e-4
            E.scale = (k,) * 3
            E.rotation_euler = (0, .2 * math.sin(lt * 2 + i), .5 * math.sin(lt * 1.5 + i))
        cam((lerp(.8, -.5, ease(u)), lerp(-2.6, -2.1, u), lerp(1.05, 1.35, u)), (.10, 0, 1.25), 29, roll=lerp(.07, -.06, u))
        return {}
    return anim
