"""FILM 5, scene 12: the hungry horse and the machine that does not eat.

Lines: 0 Z the wheat died, and bread grew dear | 1 B and the horse? | 2 Z it found no food, so travel became dear | 3 B and how do people go to their work? | 4 Z maybe for this reason, the strange invention appeared |
5 B what? | 6 Z the bicycle | 7 B it has two wheels? what a waste | 8 Z what matters is that it does not eat | 9 B and where do you put the horse?   (then the horse answers, without a word)
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f507_cannons import Soldier, ground
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_sacks", "s_bike", "s_shed")
SOURCES = [(0, 0, "UCAR"), (2, 2, "UCAR"), (4, 6, "UCAR")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bread)), dict(t0=w(1) - .3, f=live(s_bowl)), dict(t0=w(2) - .3, f=live(s_coach)), dict(t0=w(3) - .3, f=live(s_sacks)), dict(t0=w(4) - .3, f=live(s_shed)), dict(t0=w(5) - .25, f=live(s_spokes)),
            dict(t0=w(6) - .3, f=live(s_bike)), dict(t0=w(7) - .3, f=live(s_two)), dict(t0=w(8) - .3, f=live(s_feed)), dict(t0=w(9) - .3, f=live(s_where)), dict(t0=T.we(9) + .25, f=live(s_ride))]


def oak():
    return K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)


class Horse:
    """A thin, polite horse, 1.75 tall to the ears; faces -y."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., hat=False):
        E = self.E = K.empty("hor", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        co = K.pbr("hco", (.42, .16, .05), .55, sss=.15, bump=.25, bscale=60, coat=.1)
        cr = K.pbr("hcr", (.88, .74, .55), .6, sss=.2, bump=.2, bscale=60)
        ma = self.ma = K.pbr("hma", (.86, .62, .22), .7, bump=.6, bscale=40, sss=.2)
        dk = K.pbr("hho", (.05, .025, .015), .4, coat=.2)
        B = self.B = K.empty("hb", (0, 0, .88), E)
        o = K.prim("ico_sphere", "b0", co, B, scale=(.27, .52, .28), subdivisions=6)
        for w in o.data.vertices:                                # it has not eaten: the ribs show
            c = w.co
            c *= 1 + .035 * math.sin(c.y * 26) * max(0, 1 - abs(c.y) * 1.6) * min(1, abs(c.x) * 2)
        K.tube("b1", [(0, -.34, .08), (0, -.52, .34), (0, -.62, .62)], .155, co, B, taper=(1.25, .95, .8))
        for k in range(8):
            q = k / 7
            K.prim("ico_sphere", "b2", ma, B, loc=(0, lerp(-.30, -.50, q) + .06, lerp(.32, .80, q)), scale=(.05, .10, .10), subdivisions=4)
        self.T = K.empty("ht", (0, .48, .12), B)
        K.tube("b3", [(0, 0, 0), (0, .16, .02), (0, .24, -.20), (.02, .22, -.46)], .062, ma, self.T, taper=(.6, 1.2, 1.4, .3))
        H = self.H = K.empty("hh", (0, -.63, .66), B)
        K.prim("ico_sphere", "h0", co, H, loc=(0, 0, .07), scale=(.165, .19, .185), subdivisions=5)
        K.prim("ico_sphere", "h1", co, H, loc=(0, -.17, .0), scale=(.125, .20, .125), subdivisions=5)
        K.prim("ico_sphere", "h2", cr, H, loc=(0, -.31, -.045), scale=(.130, .125, .115), subdivisions=5)
        K.prim("ico_sphere", "h3", cr, H, loc=(0, -.15, .115), scale=(.045, .14, .045), subdivisions=4)
        for q in (-1, 1):
            K.prim("ico_sphere", "h4", dk, H, loc=(q * .052, -.425, -.01), scale=(.020, .012, .026), subdivisions=3)
            a = K.empty("he", (q * .11, .05, .21), H)
            a.rotation_euler = (.1, q * .35, 0)
            V.lathe("h5", [(0, 0), (.05, .02), (.055, .09), (.03, .18), (0, .22)], co, a, n=24, sy=.55)
            setattr(self, "earL" if q < 0 else "earR", a)
        for k in range(3):
            K.prim("ico_sphere", "h6", ma, H, loc=((k - 1) * .05, -.06 - .03 * (k % 2), .25), scale=(.055, .10, .075), subdivisions=4)
        self.eyes = Z5.eyes(H, .070, .088, -.135, .135)
        self.lids = []
        for q in (-1, 1):
            u = K.prim("uv_sphere", "h7", co, H, loc=(q * .088, -.135, .135), scale=(.078, .060, .084), segments=36, ring_count=24)
            K.keep(u, lambda c: c.z > .01)
            self.lids.append(u)
        self.mo = K.prim("uv_sphere", "h8", K.pbr("gmo", (.22, .01, .015), .4), H, loc=(0, -.40, -.09), scale=(.05, .02, .008), segments=30, ring_count=18)
        self.legs = []
        for x, y in ((-.15, -.32), (.15, -.32), (-.15, .34), (.15, .34)):
            A = K.empty("hl", (x, y, -.12), B)
            K.tube("l0", [(0, 0, 0), (0, 0, -.18), (0, 0, -.36)], .062, co, A, taper=(1.5, 1, .8))
            N = K.empty("hn", (0, 0, -.36), A)
            K.prim("ico_sphere", "l1", co, N, subdivisions=3, radius=.060)
            K.tube("l2", [(0, 0, 0), (0, 0, -.15), (0, 0, -.31)], .045, cr, N, taper=(1.1, .9, 1.2))
            K.prim("cylinder", "l3", dk, N, loc=(0, -.01, -.355), radius=.070, depth=.09, vertices=30, bevel=.012)
            self.legs.append((A, N))

    def pose(self, t, look=(0, 0), wide=0., lid=.25, mouth=0., nod=0., yaw=0., tilt=0., rear=0., up=0., legs=None, blink=9.):
        """rear = body raised at the front (radians); legs = four (hip, knee) angles, + = foot forward."""
        self.B.rotation_euler = (-rear, 0, 0)
        self.B.location.z = .88 + up + .006 * math.sin(t * 1.7)
        self.H.rotation_euler = (nod + rear, tilt, yaw)
        Z5.look(self.eyes, look[0], look[1], .070, blink, wide)
        for u in self.lids:
            u.rotation_euler.x = lerp(-1.25, .15, lid)
        self.mo.scale = (.045 + .02 * mouth, .02, .006 + .035 * mouth)
        self.T.rotation_euler = (rear * .6, .25 * math.sin(t * 2.1), .15 * math.sin(t * 1.7))
        self.earL.rotation_euler.y, self.earR.rotation_euler.y = -.35 - .12 * math.sin(t * 2.7), .35 + .12 * math.sin(t * 2.3)
        for i, (A, N) in enumerate(self.legs):
            h, k = legs[i] if legs else (0, 0)
            A.rotation_euler.x, N.rotation_euler.x = -h, k


class Bike:
    """The running machine of 1817: a beam, two wheels, and no pedals at all. Faces -y."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("bik", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        wd, ir, go, rd = oak(), K.pbr("bir", (.06, .05, .05), .35, .9), K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("bsd", (.45, .02, .02), .5, coat=.3)
        self.wh = []
        for y in (-.56, .56):
            W = K.empty("bw", (0, y, .36), E)
            K.prim("torus", "w0", wd, W, rot=(0, PI / 2, 0), major_radius=.325, minor_radius=.026, major_segments=80, minor_segments=14)
            K.prim("torus", "w1", ir, W, rot=(0, PI / 2, 0), major_radius=.350, minor_radius=.011, major_segments=80, minor_segments=10)
            K.prim("cylinder", "w2", go, W, rot=(0, PI / 2, 0), radius=.055, depth=.11, vertices=30, bevel=.01)
            for k in range(10):
                a = 2 * PI * k / 10
                K.prim("cylinder", "w3", wd, W, loc=(0, .18 * math.cos(a), .18 * math.sin(a)), rot=(PI / 2 + a, 0, 0), radius=.013, depth=.30, vertices=12)
            self.wh.append(W)
            for q in (-1, 1):
                K.tube("w4", [(q * .075, y, .36), (q * .075, y * .93, .55), (q * .05, y * .85, .74)], .018, wd, E)
        K.tube("f0", [(0, -.60, .76), (0, -.25, .74), (0, .25, .73), (0, .58, .74)], .040, wd, E, taper=(.9, 1.1, 1.1, .8))
        K.prim("ico_sphere", "f1", rd, E, loc=(0, .16, .82), scale=(.10, .20, .055), subdivisions=5)
        K.prim("cylinder", "f2", wd, E, loc=(0, -.50, .92), radius=.018, depth=.36, vertices=14)
        self.hb = K.empty("bh", (0, -.47, 1.10), E)
        K.tube("f3", [(-.30, .10, -.02), (-.18, .02, .01), (0, 0, 0), (.18, .02, .01), (.30, .10, -.02)], .017, wd, self.hb)
        for q in (-1, 1):
            K.prim("ico_sphere", "f4", rd, self.hb, loc=(q * .30, .10, -.02), scale=(.03, .05, .03), subdivisions=3)
        K.prim("uv_sphere", "f5", go, self.hb, loc=(.10, -.02, .045), scale=(.035, .035, .03))

    def roll(self, d):
        for w in self.wh:
            w.rotation_euler.x = d / .36


class Maker(object):
    """The inventor: a top hat, a moustache, and legs that do not agree with each other."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.35, legs=True):
        F = self.F = TB.Farmer(loc, rot, (.03, .10, .30), s, False)
        bk, br = K.pbr("mbk", (.02, .02, .025), .35, coat=.4), K.pbr("mms", (.30, .10, .03), .6, bump=.6, bscale=50)
        for m in F.H.children:
            if m.name.startswith(("f1", "f2")):
                m.data.materials[0] = K.pbr("msk", (.80, .48, .34), .5, sss=.25)
        V.lathe("t0", [(.27, .30), (.27, .325), (.165, .33), (.160, .45), (.185, .60), (.178, .62), (0, .625)], bk, F.H, n=50)
        K.prim("cylinder", "t1", K.pbr("rbb", (.70, .03, .05), .6), F.H, loc=(0, 0, .355), radius=.168, depth=.045, vertices=50)
        for q in (-1, 1):
            K.tube("t2", [(0, -.165, .105), (q * .06, -.170, .092), (q * .115, -.150, .125)], .020, br, F.H, taper=(1.1, 1, .3))
        self.legs = []
        for q in (-1, 1):
            A = K.empty("ml", (q * .09, 0, .10), F.B)
            if legs:
                K.tube("t3", [(0, 0, 0), (0, -.01, -.14), (0, 0, -.28)], .048, K.pbr("mtr", (.55, .45, .30), .8), A)
                K.prim("ico_sphere", "t4", bk, A, loc=(0, -.04, -.30), scale=(.055, .105, .045), subdivisions=4)
            self.legs.append(A)


def frame_house(loc, col, s=1., rot=0., seed=0):
    """A timber-frame house, the kind that leans over to listen."""
    E = K.empty("tfh", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    wl, tb = K.pbr("tw%.2f%.2f" % (col[0], col[2]), col, .85, bump=.3, bscale=12), K.pbr("ttb", (.10, .045, .02), .7, bump=.6, bscale=9)
    rf = K.pbr("trf%d" % (seed % 2), ((.42, .09, .04), (.30, .12, .07))[seed % 2], .75, bump=1., bscale=20)
    lit = K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2)
    K.prim("cube", "a0", wl, E, loc=(0, 0, 1.1), scale=(.9, .8, 1.1), size=2)
    K.mesh("a1", [(-.9, -.8, 2.2), (.9, -.8, 2.2), (0, -.8, 3.35), (-.9, .8, 2.2), (.9, .8, 2.2), (0, .8, 3.35)], [(0, 1, 2), (3, 5, 4)], wl, E, smooth=False)
    for q in (-1, 1):
        o = K.prim("cube", "a2", rf, E, loc=(q * .52, 0, 2.74), rot=(0, q * .905, 0), scale=(.82, .98, .05), bevel=.02, size=2)
    def bar(x0, z0, x1, z1):
        l = math.hypot(x1 - x0, z1 - z0)
        K.prim("cube", "a3", tb, E, loc=((x0 + x1) / 2, -.81, (z0 + z1) / 2), rot=(0, -math.atan2(z1 - z0, x1 - x0), 0), scale=(l / 2, .03, .045), bevel=.01, size=2)
    for b in ((-.9, .05, -.9, 2.2), (.9, .05, .9, 2.2), (-.9, 1.12, .9, 1.12), (-.9, 2.2, .9, 2.2), (-.30, 1.12, -.30, 2.2), (.30, 1.12, .30, 2.2), (-.9, 1.12, -.30, 2.2), (.9, 1.12, .30, 2.2), (0, 2.2, 0, 3.2), (-.45, 2.72, .45, 2.72)):
        bar(*b)
    for x, z in ((-.60, 1.62), (0, 1.66), (.60, 1.62), (.52, .62)):
        if abs(x) == .60:
            continue
        K.prim("cube", "a4", lit, E, loc=(x, -.80, z), scale=(.17, .02, .22), size=2)
        K.prim("cube", "a5", tb, E, loc=(x, -.83, z), scale=(.012, .012, .22), size=2)
        K.prim("cube", "a6", K.pbr("tsh", (.05, .22, .16), .7), E, loc=(x, -.86, z - .27), scale=(.20, .06, .04), bevel=.01, size=2)
    K.prim("cube", "a7", K.pbr("tdr", (.03, .16, .22), .6), E, loc=(-.42, -.81, .48), scale=(.22, .03, .48), bevel=.02, size=2)
    return E


COLS = ((.86, .72, .46), (.78, .44, .32), (.46, .62, .58), (.88, .82, .70), (.66, .54, .70))


def street(n=7, x0=-7.5, y=4.2, seed=1, gap=2.15):
    r = random.Random(seed)
    return [frame_house((x0 + gap * i, y + r.uniform(-.2, .3), 0), COLS[(i + seed) % 5], r.uniform(.95, 1.2), r.uniform(-.06, .06), i + seed) for i in range(n)]


def evening(k=1.):
    Q.dusk(top=(.05, .13, .28), mid=(.38, .38, .42), low=(1., .62, .32), sun=None, k=.9)
    K.light("AREA", (-4, -4, 5), 420 * k, (1, .80, .56), 1.8, (0, 0, .8))
    K.light("AREA", (4, -3, 3), 130 * k, (.6, .75, 1), 2.4, (0, 0, .8))
    K.light("AREA", (2, 4, 4), 260 * k, (1, .62, .40), 1.6, (0, 0, 1))


def road(seed):
    ground(seed)
    K.terrain("rd2", K.pbr("cob", (.36, .30, .26), .85, bump=1., bscale=16, col2=(.24, .20, .18), cscale=6), (30, 10), 60, lambda x, y: .035 + .015 * K.fbm(x * 2, y * 2, 1, 3)).location = (0, -2.5, .02)


def s_bread(S, T):
    """One loaf of bread, under glass, with an army."""
    Q.dusk(top=(.04, .07, .13), mid=(.26, .28, .32), low=(.66, .50, .34), sun=None, k=.85)
    ground(51, sand=True)
    r = random.Random(5)
    st, hd = K.pbr("wht", (.36, .24, .10), .9, bump=.4, bscale=30), K.pbr("whh", (.44, .28, .10), .9, bump=.8, bscale=40)
    for i in range(420):                                     # the dead wheat
        x, y = r.uniform(-6, 6), r.uniform(-1.6, 6)
        if abs(x) < 1.5 and y < 1.4:
            continue
        h, d = r.uniform(.55, .85), r.uniform(-.25, .25)
        o = K.tube("wh", [(0, 0, 0), (d * .3, 0, h * .6), (d, .02, h), (d * 1.6, .03, h * .86)], .010, st)
        o.location = (x, y, 0)
        K.prim("ico_sphere", "we", hd, o, loc=(d * 1.65, .03, h * .82), rot=(0, 2.4 if d > 0 else -2.4, 0), scale=(.022, .022, .075), subdivisions=2)
    mb = K.pbr("mrb", (.72, .70, .68), .25, coat=.5, bump=.1, bscale=6, col2=(.52, .50, .50), cscale=2)
    V.lathe("p0", [(.44, 0), (.44, .10), (.32, .16), (.26, .25), (.26, .72), (.32, .80), (.40, .84), (.40, .90), (0, .90)], mb, None, n=70)
    K.prim("ico_sphere", "p1", K.pbr("vlv", (.36, .01, .04), .9, sss=.1, bump=.3, bscale=60), None, loc=(0, 0, .96), scale=(.32, .27, .085), subdivisions=5)
    for x, y in ((-.27, -.20), (.27, -.20)):
        K.prim("uv_sphere", "p2", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(x, y, .94), scale=(.03,) * 3)
    BR = K.empty("br", (0, 0, 1.11))
    cr = K.pbr("crs", (.62, .28, .07), .6, bump=.9, bscale=9, col2=(.42, .16, .03), cscale=3, coat=.15)
    K.prim("ico_sphere", "b0", cr, BR, scale=(.25, .15, .12), subdivisions=6)
    for i in range(4):
        K.tube("b1", [(-.15 + .10 * i - .03, -.09, .085), (-.15 + .10 * i, 0, .125), (-.15 + .10 * i + .03, .09, .085)], .017, K.pbr("crm", (.92, .74, .44), .8), BR, taper=(.4, 1, .4))
    V.lathe("gl", [(.37, .90), (.37, 1.28), (.33, 1.44), (.20, 1.56), (.04, 1.60), (.04, 1.63), (.055, 1.66), (0, 1.69)], K.pbr("gls", (.80, .92, 1), .02, coat=1., alpha=.13), None, n=80)
    A, D = Soldier((-1.0, -.05, 0), .25, 1.2), Soldier((1.0, -.05, 0), -.25, 1.2)
    D.B.children[0].data.materials[0] = K.pbr("dbl", (.02, .10, .40), .8, bump=.3, bscale=60)
    K.light("SPOT", (0, -1.6, 4.6), 620, (1, .82, .5), .2, (0, 0, 1.0), angle=26)
    K.light("AREA", (-3, -4, 3), 170, (1, .82, .62), 1.6, (0, 0, .9))
    K.light("AREA", (3, 3, 4), 240, (.6, .75, 1), 2, (0, 0, .9))

    def anim(t, lt, u):
        BR.rotation_euler.z = .5 * lt
        for f, q in ((A, 1), (D, -1)):
            k = ease(seg((lt + .7 * (q > 0)) % 2.6, .5, .9)) * (1 - ease(seg((lt + .7 * (q > 0)) % 2.6, 1.6, 1.9)))   # each of them looks at the bread when nobody sees
            f.pose(t, look=(q * k, .05), wide=.4 * k, arms=(.2, .9), yaw=q * .55 * k, blink=(lt + q * .3) % 2.2)
            f.gun.location, f.gun.rotation_euler = (.18, -.20, .42), (.05, 0, 0)
        cam((lerp(-1.9, .5, ease(u)), lerp(-3.9, -3.5, u), lerp(.55, 1.35, u)), (0, 0, lerp(.95, 1.02, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_bowl(S, T):
    """Seen by the only grain that is left."""
    evening(.8)
    BW = K.empty("bw")
    V.lathe("w0", [(0, -.05), (.30, -.05), (.50, .06), (.58, .25), (.60, .50), (.63, .53), (.66, .50), (.63, .20), (.52, -.03), (.30, -.10)], K.pbr("bwm", (.12, .30, .42), .5, coat=.3, bump=.3, bscale=9), BW, n=90)
    H = Horse((.10, 1.30, 0), 0, 1.15)
    b = V.burghi(False)
    K.light("AREA", (0, -.6, .5), 26, (1, .86, .66), .8, (0, .3, 1.5))
    G = K.prim("ico_sphere", "gr", K.pbr("grn", (.90, .58, .16), .5, coat=.2), None, loc=(.20, .06, -.02), scale=(.028, .045, .026), subdivisions=4)

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        H.pose(t, look=(.25, -.7), wide=.5, lid=.05, nod=.62 + .06 * s, yaw=.08 * s, blink=lt - .7)
        place(b, -.80, .55, .10, .75)
        b.rotation_euler.y = .10
        C.act(t, T.amp(t, "B"), look=(.35, -.75), wide=.4, brow=-.5, nod=.32, tilt=-.10, arms=(.5, .5), blink=lt - 1.)
        G.rotation_euler.z = .8 * lt
        cam((lerp(.18, -.06, u), lerp(-.44, -.36, u), lerp(.10, .06, u)), (lerp(-.20, -.14, u), .42, lerp(1.02, .92, u)), 15.5, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_coach(S, T):
    """No food, no horse power. So the passengers pull, and the horse travels first class."""
    evening()
    road(52)
    HS = street(8, -5, 4.4, 2)
    CO = K.empty("co", (-1.0, .55, 0))
    gr, go, ir = K.pbr("cog", (.02, .16, .12), .35, coat=.7), K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("bir", (.06, .05, .05), .35, .9)
    K.prim("cube", "c0", gr, CO, loc=(0, 0, 1.02), scale=(.82, .48, .52), bevel=.12, size=2)
    K.prim("cube", "c1", K.pbr("mbk", (.02, .02, .025), .35, coat=.4), CO, loc=(0, 0, 1.58), scale=(.90, .54, .06), bevel=.05, size=2)
    for z in (.62, 1.50):
        K.prim("cube", "c2", go, CO, loc=(0, -.485, z), scale=(.74, .012, .014), size=2)
    K.prim("cube", "c3", K.pbr("cwn", (.03, .02, .03), .6), CO, loc=(.02, -.475, 1.16), scale=(.34, .012, .27), size=2)
    for x, z, a, c in ((-.33, 1.16, .02, .30), (.37, 1.16, .02, .30), (.02, 1.44, .37, .02), (.02, .88, .37, .02)):
        K.prim("cube", "c4", go, CO, loc=(x, -.49, z), scale=(a, .02, c), bevel=.008, size=2)
    WS = []
    for x, rr in ((-.62, .46), (.70, .36)):
        for y in (-.58, .50):
            W = K.empty("cw", (x, y, rr), CO)
            K.prim("torus", "w0", K.pbr("cwr", (.62, .04, .02), .5, coat=.4), W, rot=(PI / 2, 0, 0), major_radius=rr - .04, minor_radius=.032, major_segments=70)
            for k in range(10):
                a = 2 * PI * k / 10
                K.prim("cylinder", "w1", go, W, loc=(rr * .45 * math.cos(a), 0, rr * .45 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius=.014, depth=rr * .85, vertices=10)
            K.prim("cylinder", "w2", ir, W, rot=(PI / 2, 0, 0), radius=.06, depth=.12, vertices=24)
            WS.append((W, rr))
    H = Horse((-.98, .66, .10), 0, .82)
    K.prim("cylinder", "s0", K.pbr("mbk", (.02, .02, .025), .35, coat=.4), H.H, loc=(0, .03, .27), radius=.19, depth=.02, vertices=40)
    K.prim("cylinder", "s1", K.pbr("mbk", (.02, .02, .025), .35, coat=.4), H.H, loc=(0, .03, .38), radius=.125, depth=.22, vertices=40, bevel=.01)
    P, D = V.Guest("poet", (1.55, .10, 0), .95), V.Guest("doctor", (.75, .95, 0), .95)
    rp = K.pbr("rpe", (.60, .42, .20), .9, bump=.8, bscale=40)
    R1 = K.tube("r1", [(-.10, .2, .75), (.7, .1, .78), (1.38, .1, .86)], .016, rp)
    R2 = K.tube("r2", [(-.10, .8, .75), (.3, .9, .78), (.62, .95, .86)], .016, rp)

    def anim(t, lt, u):
        v = 1.15
        for h in HS:
            pass
        for i, h in enumerate(HS):
            h.location.x = -5 + 2.15 * i - v * lt + 1.6
        for W, rr in WS:
            W.rotation_euler.y = v * lt / rr
        s = math.sin(lt * 7)
        CO.location.z, CO.rotation_euler = .012 * abs(s), (0, .012 * s, 0)
        H.pose(t, look=(.5 * math.sin(lt * 1.2), .1), lid=.45, nod=.12, yaw=.25 * math.sin(lt * 1.1), blink=lt - 1.1)
        for g, p, x in ((P, 0, 1.55), (D, 1.6, .75)):
            q = math.sin(lt * 7 + p)
            g.pose(t, look=(.2, -.2), lids=.5, brow=-.4, smile=-.7, mouth=.35 + .2 * q, lean=.32, roll=.05 * q, blink=(lt + p) % 2.4, hands=[(-.16, -.28, .92), (.16, -.28, .92)])
            g.R.location.z = .035 * abs(q)
        cam((lerp(-1.2, .9, ease(u)), lerp(-4.3, -4.8, u), lerp(.75, 1.35, u)), (lerp(.0, .30, u), .2, lerp(1.0, 1.08, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_sacks(S, T):
    """The eight o'clock rush."""
    evening()
    road(53)
    street(8, -7.6, 4.0, 3)
    b = V.burghi(False)
    sk = K.pbr("sck", (.46, .32, .16), .95, bump=1., bscale=45, col2=(.36, .24, .11), cscale=4)
    bk, lt_ = K.pbr("mbk", (.02, .02, .025), .35, coat=.4), K.pbr("ltr", (.32, .12, .04), .45, coat=.3)
    FS = []
    for i, (c, x, y) in enumerate((((.05, .20, .42), -1.6, 1.0), ((.50, .06, .10), -.35, .35), ((.10, .34, .14), .75, 1.2))):
        F = TB.Farmer((x, y, 0), .12, c, 1.35, False)
        V.lathe("t0", [(.27, .30), (.27, .325), (.165, .33), (.160, .45), (.185, .60), (.178, .62), (0, .625)], bk, F.H, n=50)
        V.lathe("k0", [(0, 0), (.19, 0), (.25, .08), (.24, .28), (.215, .34), (.25, .40), (.235, .40), (.20, .34)], sk, F.B, n=60, wave=.07, k=9)
        CS = K.empty("cs", (.09, -.05, -.42), F.arms[1][1])
        K.prim("cube", "c0", lt_, CS, scale=(.03, .13, .09), bevel=.012, size=2)
        FS.append((F, i, x, y))
    BA = K.empty("ba", (0, 2.2, .42))                          # and one that takes the barrel
    V.lathe("b0", [(.30, -.45), (.36, -.25), (.39, 0), (.36, .25), (.30, .45)], oak(), BA, n=50).rotation_euler = (0, PI / 2, 0)
    for z in (-.28, .28):
        K.prim("torus", "b1", K.pbr("bir", (.06, .05, .05), .35, .9), BA, loc=(z, 0, 0), rot=(0, PI / 2, 0), major_radius=.365, minor_radius=.02, major_segments=60)

    def anim(t, lt, u):
        for F, i, x, y in FS:
            p = (lt * 1.75 + .33 * i) % 1
            h = .30 * 4 * p * (1 - p)
            F.E.location = (x + .12 * math.sin(lt + i), y - .62 * (math.floor(lt * 1.75 + .33 * i) + ease(p)) * .55, h)
            sq = 1 - .14 * max(0, 1 - 6 * min(p, 1 - p))
            F.E.scale = (1.35 / math.sqrt(sq), 1.35 / math.sqrt(sq), 1.35 * sq)
            F.pose(t, look=(.1, .3), wide=.4, mouth=.4 * (h > .15), arms=(.9, .5 + h), nod=-.05, blink=(lt + .6 * i) % 2.1)
        BA.location.x = lerp(-4.5, 4.2, u)
        BA.rotation_euler = (0, 0, 0)
        BA.rotation_euler.x = 0
        BA.location = (lerp(-3.4, 3.4, u), 2.35, .40)
        BA.rotation_euler.z = PI / 2
        BA.rotation_euler.x = 0
        for c in BA.children:
            pass
        place(b, 1.62, -.55, 0, -.75)
        C.act(t, T.amp(t, "B"), look=(-.6 + .4 * math.sin(lt * 3), .1), wide=.3, brow=-.5, tilt=-.06, arms=(1.2, .7), blink=lt - .7)
        cam((lerp(-1.2, .7, ease(u)), lerp(-4.7, -4.4, u), lerp(.5, 1.2, u)), (.15, 0, lerp(.98, 1.02, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_shed(S, T):
    """A light in a workshop, late. Somebody is building something that nobody asked for."""
    K.world((.010, .012, .03), 1)
    pl = K.pbr("pln", (.20, .09, .04), .8, bump=.7, bscale=5, col2=(.13, .055, .025), cscale=2)
    for i in range(14):
        K.prim("cube", "w0", pl, None, loc=(-3.6 + .56 * i, 2.2, 1.6), scale=(.272, .06, 1.7), bevel=.012, size=2)
        K.prim("cube", "w1", pl, None, loc=(-3.6 + .56 * i, 0, -.03), scale=(.272, 3.4, .03), bevel=.008, size=2)
    M = Maker((-.75, .30, 0), .75, 1.45)
    M.F.B.location.z = .3
    BN = K.empty("bn", (.15, .05, 0))
    K.prim("cube", "n0", oak(), BN, loc=(0, 0, .62), scale=(.42, .30, .05), bevel=.015, size=2)
    for x in (-.34, .34):
        for y in (-.22, .22):
            K.prim("cube", "n1", oak(), BN, loc=(x, y, .30), scale=(.045, .045, .30), size=2)
    AN = K.pbr("bir", (.06, .05, .05), .35, .9)
    K.prim("cube", "n2", AN, BN, loc=(0, 0, .74), scale=(.20, .09, .07), bevel=.03, size=2)
    HO = K.pbr("hot", (1, .2, .04), .5, emit=(1, .10, .01), es=2.)
    K.prim("cylinder", "n3", HO, BN, loc=(.04, 0, .83), rot=(0, PI / 2, .3), radius=.022, depth=.34, vertices=16)
    HM = K.empty("hm", (.09, -.06, -.30), M.F.arms[1][1])
    K.prim("cylinder", "m0", oak(), HM, loc=(0, -.14, 0), rot=(PI / 2, 0, 0), radius=.018, depth=.36, vertices=14)
    K.prim("cube", "m1", AN, HM, loc=(0, -.32, -.02), scale=(.045, .045, .085), bevel=.012, size=2)
    B = Bike((1.35, 1.05, 0), -.9, 1.15)                     # under a sheet: only the wheels are out
    n = 34
    v = []
    for j in range(n + 1):
        for i in range(n + 1):
            y, x = lerp(-.98, .95, j / n), lerp(-.55, .55, i / n)
            top = 1.0 + .12 * math.cos((y + .48) * 3.2) if abs(y) < .75 else 1.0
            z = lerp(top, .42, min(1, (abs(x) / .42)) ** 1.6) + .035 * math.sin(y * 13 + x * 4) * min(1, abs(x) * 3)
            z -= .5 * max(0, abs(y) - .72)
            v.append((x * lerp(.35, .55, min(1, abs(x) / .5)), y, z))
    SH = K.mesh("sh", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], K.pbr("shm", (.80, .74, .62), .9, sss=.2, bump=.3, bscale=30), B.E)
    SH.modifiers.new("t", "SOLIDIFY").thickness = .015
    W2 = Bike((-2.1, 2.0, .62), 0, .9)                        # a spare wheel on the wall
    for c in list(W2.E.children):
        if c is not W2.wh[0]:
            c.hide_render = True
            for d in c.children_recursive:
                d.hide_render = True
    bp = K.pbr("blp", (.04, .14, .34), .85)
    K.prim("cube", "b0", bp, None, loc=(-.55, 2.12, 1.95), rot=(0, .05, 0), scale=(.55, .008, .38), size=2)
    wl = K.pbr("bll", (.80, .88, .95), .8)
    for x in (-.85, -.25):
        K.prim("torus", "b1", wl, None, loc=(x, 2.105, 1.86), rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.006, major_segments=50)
    K.tube("b2", [(-.85, 2.10, 1.86), (-.70, 2.10, 2.08), (-.40, 2.10, 2.08), (-.25, 2.10, 1.86)], .006, wl)
    LP = K.empty("lp", (.1, .8, 2.75))
    K.prim("uv_sphere", "l0", K.pbr("lgl", (1, .8, .4), .3, emit=(1, .50, .13), es=3.), LP, scale=(.10, .10, .14))
    V.lathe("l1", [(.20, .08), (.12, .17), (.05, .22), (0, .22)], AN, LP, n=40)
    K.tube("l2", [(0, 0, .2), (0, 0, .7), (0, 0, 1.4)], .008, AN, LP)
    LT = K.light("AREA", (.1, .6, 2.6), 90, (1, .66, .32), .5, (.1, .2, .6))
    HL = K.light("POINT", (.2, -.15, .95), 4, (1, .35, .08), .1)
    K.light("AREA", (-2.5, -3.5, 2.6), 90, (.45, .6, 1), 1.6, (0, 0, .8))
    K.light("AREA", (2.8, -2.6, 1.6), 60, (1, .75, .5), 1., (.6, .4, .8))
    r = random.Random(6)
    sp = K.pbr("spk", (1, .6, .2), .4, emit=(1, .42, .08), es=6.)
    SP = [(K.prim("ico_sphere", "sp", sp, None, subdivisions=2, radius=.011), r.uniform(0, 2 * PI), r.uniform(.5, 1.9), r.uniform(1., 2.6), r.uniform(0, .1)) for _ in range(70)]

    def anim(t, lt, u):
        per = .72
        p = (lt % per) / per
        a = lerp(.95, 2.5, ease(min(1, p / .62))) if p < .62 else lerp(2.5, .95, ((p - .62) / .38) ** 2)
        M.F.pose(t, look=(.3, -.4), wide=.2, mouth=.25, arms=(1.0, a), nod=.12, lean=.06, blink=lt - 1.2)
        q = (lt + per * .0) % per
        for o, an, v, vz, d in SP:
            x = q - d * .3
            on = lt > .1 and 0 < x < .45
            o.location = (.20 + v * x * math.cos(an), -.0 + v * x * math.sin(an), .86 + vz * x - 4.9 * x * x) if on else (0, 0, -5)
            k = 1 - x / .45
            o.scale = (k, k, k) if on else (.01,) * 3
        HL.data.energy = 4 + 26 * max(0, 1 - q / .16)
        LP.rotation_euler = (0, .06 * math.sin(lt * 2), 0)
        W2.wh[0].rotation_euler.x = .3 * lt
        cam((lerp(2.1, -.4, ease(u)), lerp(-3.3, -4.1, u), lerp(.55, 1.6, u)), (lerp(.05, .25, u), .4, lerp(.85, .95, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_spokes(S, T):
    """What? He looks at it through its own wheel."""
    evening(.8)
    road(54)
    street(8, -7.6, 4.4, 4)
    b = V.burghi(False)
    B = Bike((0, 0, 0), PI / 2, 1.)

    def anim(t, lt, u):
        B.E.location, B.E.rotation_euler = (-.30, -.42, .98), (0, 0, PI / 2)
        B.E.scale = (1.1,) * 3
        B.roll(1.6 * ease(u))
        place(b, .30, .28, 0, -.05)
        C.act(t, T.amp(t, "B"), look=(-.1 + .25 * math.sin(lt * 5), -.05), wide=.9, brow=.6, tilt=.12, arms=(.8, .8), blink=lt - .5)
        cam((lerp(.15, .45, u), lerp(-2.1, -1.55, ease(u)), lerp(1.30, 1.42, u)), (.31, 0, 1.42), 27, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_bike(S, T):
    """Downhill, no pedals, no brakes, no regrets."""
    evening(1.05)
    road(55)
    HS = street(9, -5, 3.6, 5)
    B = Bike((0, 0, 0), PI / 2, 1.25)
    M = Maker((0, 0, 0), PI / 2, 1.5)
    HN = [TB.Farmer((0, 1.75, 0), 0, c, 1.3, False) for c in ((.50, .06, .10), (.70, .50, .06), (.10, .34, .14))]
    r = random.Random(3)
    ch = K.pbr("chk", (.92, .86, .74), .9, sss=.3, bump=.6, bscale=30)
    CK = []
    for i in range(3):                                      # chickens in the way
        E = K.empty("ck")
        K.prim("ico_sphere", "c0", ch, E, loc=(0, 0, .20), scale=(.11, .16, .12), subdivisions=4)
        K.prim("ico_sphere", "c1", ch, E, loc=(0, -.13, .36), scale=(.06, .06, .07), subdivisions=4)
        K.prim("cone", "c2", K.pbr("bkk", (1, .50, .04), .5), E, loc=(0, -.21, .35), rot=(PI / 2, 0, 0), radius1=.022, radius2=0, depth=.06)
        K.prim("ico_sphere", "c3", K.pbr("rbb", (.70, .03, .05), .6), E, loc=(0, -.13, .44), scale=(.012, .04, .03), subdivisions=3)
        e = Z5.eyes(E, .022, .032, -.175, .385)
        wg = [K.prim("ico_sphere", "c4", ch, K.empty("cw", (q * .10, 0, .24), E), loc=(q * .06, .02, 0), scale=(.09, .10, .02), subdivisions=3).parent for q in (-1, 1)]
        CK.append((E, wg, e, i))

    def anim(t, lt, u):
        v = 4.2
        for i, h in enumerate(HS):
            x = (-5 + 2.15 * i - v * lt) % (9 * 2.15)
            h.location.x = x - 9.0
        for i, f in enumerate(HN):
            x = 1.4 + 2.6 * i - v * lt * .9
            f.E.location.x = x
            f.pose(t, look=(max(-1, min(1, -x)), .1), wide=.8, mouth=.9, arms=(2.6, 2.6), yaw=max(-.9, min(.9, -.6 * x)), hop=.08 * abs(math.sin(lt * 9 + i)))
        z = .05 * abs(math.sin(lt * 6))
        B.E.location, B.E.rotation_euler = (0, 0, z), (0, .04 * math.sin(lt * 6) + .06, PI / 2)
        B.roll(v * lt)
        M.F.E.location = (-.20, 0, .98 + z)
        M.F.pose(t, look=(.1, .2), wide=.9, mouth=1., arms=(1.45 + .1 * math.sin(lt * 9), 2.7), lean=.18, nod=-.12, hop=.05 * abs(math.sin(lt * 7)), blink=lt - 1.3)
        for q, A in zip((0, PI), M.legs):
            A.rotation_euler.x = -.55 + .75 * math.sin(lt * 13 + q)
        for E, wg, e, i in CK:
            p = seg(lt, .05 + .25 * i, .95 + .25 * i)
            E.location = (lerp(1.7 + .3 * i, -2.4, p), -.55 - .5 * p - .15 * i, 1.4 * 4 * p * (1 - p) * .6)
            E.rotation_euler = (.3, 6 * p * (.3 if i % 2 else -.3), -1.2 + 3 * p)
            for w, q in zip(wg, (-1, 1)):
                w.rotation_euler.y = -q * .9 * math.sin(lt * 34)
        cam((lerp(2.1, .5, ease(u)), lerp(-4.5, -5.0, u), lerp(.55, 1.25, u)), (lerp(.1, -.05, u), 0, lerp(1.38, 1.40, u)), 27, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_two(S, T):
    """An expert on wheels gives his opinion. He has always managed with one."""
    evening()
    road(56)
    X = windmill((-3.6, 6.0, .1), 1.15)
    K.terrain("hl", K.pbr("hl2", (.12, .20, .08), .95, bump=.4, bscale=3), (44, 12), 90, lambda x, y: 1.6 * max(0, K.fbm(x * .16 + 3, y * .1, 1, 3) + .25) * seg(y, -6, 2)).location = (0, 15, 0)
    b = V.burghi(False)
    B = Bike((.55, .35, 0), PI / 2 + .35, 1.25)
    K.tube("pr", [(.62, .72, .02), (.60, .55, .45), (.58, .42, .85)], .020, oak())

    def anim(t, lt, u):
        a = lerp(-2.5, -1.35, ease(u))                         # half a circle round the machine
        place(b, lerp(-1.55, -.72, ease(u)), lerp(.55, -.72, ease(u)), 0, lerp(-.2, .55, ease(u)) + .06 * math.sin(lt * 4))
        b.rotation_euler.y = .06 * math.sin(lt * 4)
        C.act(t, T.amp(t, "B"), look=(.6, -.35 + .2 * math.sin(lt * 3)), wide=.2, brow=-.5, tilt=.10, arms=(.7, 1.5 + .4 * math.sin(lt * 5)), blink=lt - 1.)
        X.rotation_euler.y = .7 * lt
        for w in B.wh:
            w.rotation_euler.x = .5 * lt
        cam((lerp(1.5, -.5, ease(u)), lerp(-3.7, -4.0, u), lerp(.45, 1.25, u)), (.0, .1, lerp(.92, .98, u)), 27, roll=lerp(-.09, .06, u))
        return {}
    return anim


def windmill(loc, s=1.):
    E = K.empty("wm", loc)
    E.scale = (s,) * 3
    V.lathe("m0", [(1.15, 0), (1.05, .8), (.80, 2.6), (.70, 3.6), (.78, 3.62), (.78, 3.72), (0, 3.72)], K.pbr("wml", (.88, .80, .66), .85, bump=.4, bscale=8), E, n=50)
    V.lathe("m1", [(.80, 3.70), (.72, 4.1), (.45, 4.5), (0, 4.75)], K.pbr("trf0", (.42, .09, .04), .75, bump=1., bscale=20), E, n=50)
    lit = K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2)
    for z, y in ((1.3, -1.0), (2.5, -.82)):
        K.prim("cube", "m2", lit, E, loc=(0, y, z), scale=(.16, .04, .22), size=2)
    X = K.empty("wx", (0, -1.0, 3.75), E)
    cv = K.pbr("wcv", (.90, .84, .70), .9, sss=.2)
    for k in range(4):
        A = K.empty("wa", (0, 0, 0), X)
        A.rotation_euler.y = PI / 2 * k
        K.prim("cube", "m3", oak(), A, loc=(0, 0, 1.35), scale=(.045, .04, 1.35), size=2)
        K.prim("cube", "m4", cv, A, loc=(.26, .02, 1.55), rot=(0, 0, .2), scale=(.24, .012, 1.05), size=2)
        for j in range(5):
            K.prim("cube", "m5", oak(), A, loc=(.26, -.02, .6 + .47 * j), rot=(0, 0, .2), scale=(.25, .02, .018), size=2)
    return X


def stable():
    """Warm planks, straw, and a door full of evening."""
    K.world((.05, .045, .05), 1)
    pl = K.pbr("pln", (.20, .09, .04), .8, bump=.7, bscale=5, col2=(.13, .055, .025), cscale=2)
    for i in range(24):
        x = -8.68 + .56 * i
        if not .95 < x < 2.4:
            K.prim("cube", "w0", pl, None, loc=(x, 3.0, 1.9), scale=(.272, .06, 2.0), bevel=.012, size=2)
    K.prim("cube", "w1", pl, None, loc=(1.65, 3.0, 3.3), scale=(.85, .07, .60), bevel=.012, size=2)
    K.terrain("sf", K.pbr("stf", (.46, .30, .11), .95, bump=1.2, bscale=26, col2=(.34, .20, .07), cscale=5), (14, 12), 70, lambda x, y: .02 * K.fbm(x * 3, y * 3, 1, 3))
    Q.dusk(top=(.10, .20, .40), mid=(.70, .44, .34), low=(1., .66, .30), sun=None, k=1.)
    ground(60).location.z = -.12
    hb = K.pbr("hbl", (.66, .45, .13), .95, bump=1.4, bscale=34, col2=(.50, .31, .08), cscale=7)
    for x, y, z, a in ((-3.0, 2.2, .32, .1), (-2.0, 2.4, .32, -.1), (-2.55, 2.3, .94, .05), (3.1, 2.1, .32, .3)):
        K.prim("cube", "hb", hb, None, loc=(x, y, z), rot=(0, 0, a), scale=(.50, .34, .31), bevel=.07, size=2)
        for q in (-.2, .2):
            K.prim("cube", "hc", K.pbr("rbb", (.70, .03, .05), .6), None, loc=(x + q * math.cos(a), y + q * math.sin(a), z), rot=(0, 0, a), scale=(.012, .350, .32), bevel=.01, size=2)
    K.light("AREA", (1.7, 5.0, 2.6), 520, (1, .66, .34), 1.4, (0, 0, .6))
    K.light("AREA", (-3, -4, 3.4), 260, (1, .80, .58), 1.6, (0, 0, 1))
    K.light("AREA", (3.5, -3, 2.4), 90, (.55, .7, 1), 2., (0, 0, 1))


def hay(par=None):
    E = K.empty("hay", (0, 0, 0), par)
    m = K.pbr("hym", (.80, .60, .18), .9, sss=.2)
    r = random.Random(8)
    for i in range(46):
        a, b = r.uniform(0, 2 * PI), r.uniform(.02, .11)
        K.tube("h0", [(.02 * math.cos(a), .02 * math.sin(a), -.16), (.02 * math.cos(a), .02 * math.sin(a), 0), (b * math.cos(a), b * math.sin(a), r.uniform(.16, .26))], .006, m, E)
    K.prim("torus", "h1", K.pbr("rbb", (.70, .03, .05), .6), E, major_radius=.030, minor_radius=.012)
    return E


def s_feed(S, T):
    """He offers it breakfast. It is not hungry. Somebody else is."""
    stable()
    z, sc, A = V.ziad((-.95, .15, 0), .55)
    B = Bike((.95, -.10, 0), -PI / 2 + .15, 1.2)
    H = Horse((1.15, 1.35, 0), -.55, 1.05)
    Y = hay()

    def anim(t, lt, u):
        W = T.we(8) - T.w(8)
        k = ease(seg(lt, .1, .5))
        g = ease(seg(lt, .8, W + .1))
        hands(z, HANG, ((.42, -.42, 1.28, .5, .2), (-.40, -.28, 1.05, .2, .5)), k)
        K.face(z, brows=.35, lids=0, jaw=T.amp(t, "Z"), yaw=.25, pitch=.05, blink=lt - .9)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 3), 0)
        p = A.matrix_world.translation if False else Vector((-.25, -.42, 1.33))
        Y.location, Y.rotation_euler = p + Vector((0, 0, .02 * math.sin(lt * 3))), (.1, .75, 0)
        B.hb.rotation_euler.z = .12 * math.sin(lt * 1.5)
        H.E.location = (lerp(1.55, .72, g), lerp(1.35, .62, g), 0)
        c = max(0, math.sin(lt * 16)) * (g > .9)
        H.pose(t, look=(-.6, -.35), wide=.6 * (1 - g), lid=.1, mouth=.4 * g + .8 * c, nod=lerp(-.05, .22, g), yaw=-.28, blink=lt - .6, legs=[(.4 * math.sin(lt * 8) * (1 - g), 0), (-.4 * math.sin(lt * 8) * (1 - g), 0), (-.4 * math.sin(lt * 8) * (1 - g), 0), (.4 * math.sin(lt * 8) * (1 - g), 0)])
        cam((lerp(1.3, -.2, ease(u)), lerp(-4.0, -3.7, u), lerp(.9, 1.35, u)), (.05, .1, lerp(1.10, 1.16, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """A fair question. The horse has been listening the whole time."""
    evening()
    road(58)
    street(8, -7.6, 4.2, 8)
    b = V.burghi(False)
    B = Bike((-.85, .55, 0), .85, 1.15)
    H = Horse((.90, .55, 0), -.45, 1.1)

    def anim(t, lt, u):
        W = T.we(9) - T.w(9)
        place(b, -.62, -.55, 0, lerp(-.5, .55, ease(seg(lt, .3, .8))))
        C.act(t, T.amp(t, "B"), look=(lerp(-.6, .6, ease(seg(lt, .3, .7))), .0), wide=.3, brow=-.5, tilt=.08, arms=(1.2, 1.4), blink=lt - .9)
        k = ease(seg(lt, W - .3, W + .1))
        H.pose(t, look=(lerp(-.9, -.1, k), lerp(-.1, .05, k)), wide=.0, lid=lerp(.15, .62, k), yaw=lerp(-.25, .40, k), nod=.05, blink=lt - .6)
        cam((lerp(-1.4, .9, ease(u)), lerp(-4.1, -3.2, ease(u)), lerp(.8, 1.35, u)), (lerp(-.05, .35, u), 0, lerp(1.02, 1.28, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_ride(S, T):
    """The horse resigns."""
    Q.dusk(top=(.06, .10, .30), mid=(.70, .32, .30), low=(1., .58, .16), sun=None, k=1.)
    ground(59)
    K.terrain("rd2", K.pbr("cob", (.36, .30, .26), .85, bump=1., bscale=16, col2=(.24, .20, .18), cscale=6), (2.2, 40), 60, lambda x, y: .035 + .015 * K.fbm(x * 2, y * 2, 1, 3)).location = (0, 10, .02)
    for i in range(6):
        for q in (-1, 1):
            frame_house((q * (2.9 + .1 * (i % 2)), 1.6 + 2.5 * i, 0), COLS[(i + 2 * (q > 0)) % 5], 1.05, q * (PI / 2 - .25) * -1, i)
    K.prim("uv_sphere", "su", K.pbr("sun5", (1, .8, .4), .5, emit=(1, .52, .12), es=3.), None, loc=(0, 40, 4.2), scale=(3.4,) * 3)
    B = Bike((0, 0, 0), PI, 1.25)
    H = Horse((0, 0, 0), PI, 1.0)
    K.light("AREA", (0, 9, 5), 700, (1, .55, .22), 2, (0, 0, 1))
    K.light("AREA", (-2.5, -4, 3), 300, (.75, .82, 1), 2, (0, 1, 1))
    r = random.Random(4)
    ds = K.pbr("dst", (.70, .56, .42), 1., alpha=.35)
    DS = [(K.prim("ico_sphere", "ds", ds, None, subdivisions=3, radius=1.), r.random(), r.uniform(-.3, .3), r.uniform(.06, .16)) for _ in range(26)]

    def anim(t, lt, u):
        y = -.55 + 2.1 * max(0, lt - .15) * lerp(.35, 1, u)
        s = math.sin(lt * 9)
        B.E.location, B.E.rotation_euler = (.03 * s, y, .02 * abs(s)), (0, .05 * s, PI)
        B.roll(3 * y)
        H.E.location, H.E.rotation_euler = (.03 * s, y - .16, .36 + .02 * abs(s)), (0, .05 * s, PI)
        k = ease(seg(lt, .5, .9)) * (1 - ease(seg(lt, 2.2, 2.6)))   # one look back at the whole of mankind
        a = lt * 10
        H.pose(t, look=(.5 * k, .05), lid=lerp(.3, .66, k), rear=.80, nod=-.0, yaw=2.55 * k, tilt=.0, legs=[(.55, .15), (.55, .15), (.35 + .75 * math.sin(a), .4 + .3 * math.cos(a)), (.35 - .75 * math.sin(a), .4 - .3 * math.cos(a))], blink=lt - 1.4)
        for o, p, x, rr in DS:
            q = (lt * 1.6 + p) % 1
            on = lt > .3
            o.location = (x * (1 + 1.5 * q), y - .5 - 1.3 * q, .10 + .28 * q)
            o.scale = (rr * (.4 + q) * on + 1e-4,) * 3
        cam((lerp(.95, .25, ease(u)), lerp(-4.0, -3.1, u), lerp(.75, 1.75, u)), (0, lerp(0, 2.4, u), lerp(1.05, 1.15, u)), 30, roll=lerp(.09, -.04, u))
        return {}
    return anim
