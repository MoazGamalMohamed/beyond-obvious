"""FILM 5, scene 7: cannons with no army.

(boom... boom... from behind the sea) Lines: 0 B what is this, cannons | 1 Z that is what the soldiers thought: they marched out to fight and found nobody | 2 B they are fighting the sound | 3 Z and the sound does not surrender |
4 Z a ship went out to look for pirates, for three days | 5 B did it find them | 6 Z no; and the people of a village said: it is the wedding of the queen of the sea | 7 B and she invited nobody |
8 Z the mountain was more than a thousand kilometres away | 9 B a thousand, and they heard it | 10 Z and that was the sound of a yawn | 11 B and when will it scream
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
    from f409_hit import vapour
    from f415_snow import birds, fly
    from f506_asleep import boat, puffs, sky
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_bowl", "s_muzzle", "s_army")
SOURCES = [(1, 1, "Scientific American"), (4, 4, "Scientific American"), (6, 6, "Scientific American"), (8, 8, "Scientific American")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_bowl)), dict(t0=w(0) - .35, f=live(s_muzzle)), dict(t0=w(1) - .3, f=live(s_army)), dict(t0=w(2) - .3, f=live(s_fight)), dict(t0=w(3) - .3, f=live(s_flag)), dict(t0=w(4) - .3, f=live(s_ship)),
            dict(t0=w(5) - .3, f=live(s_pirate)), dict(t0=w(6) - .3, f=live(s_wedding)), dict(t0=w(7) - .3, f=live(s_gift)), dict(t0=w(8) - .3, f=live(s_far)), dict(t0=w(9) - .3, f=live(s_ear)),
            dict(t0=w(10) - .3, f=live(s_yawn)), dict(t0=w(11) - .3, f=live(s_when))]


class Soldier(TB.Farmer if 'TB' in globals() else object):      # finish.py has no Blender
    """Red coat, white cross, a very tall hat."""

    def __init__(self, loc, rot=0., s=1., gun=True):
        super().__init__(loc, rot, (.55, .015, .02), s, straw=False)
        wh, bk, go = K.pbr("swh", (.92, .90, .84), .7), K.pbr("sbk", (.018, .018, .025), .6, bump=.4, bscale=60), K.pbr("gol", (1, .66, .22), .22, 1.)
        for q in (-1, 1):
            K.tube("s0", [(q * .115, -.075, .50), (0, -.158, .33), (-q * .15, -.115, .17)], .016, wh, self.B)
        S = self.shako = K.empty("shk", (0, .01, .30), self.H)
        V.lathe("s1", [(.165, 0), (.160, .05), (.150, .20), (.165, .33), (.05, .345), (0, .345)], bk, S, n=48)
        K.prim("cylinder", "s2", bk, S, loc=(0, -.12, .005), scale=(1, .75, 1), radius=.14, depth=.012, vertices=40)
        K.prim("cylinder", "s3", go, S, loc=(0, -.165, .17), rot=(PI / 2, 0, 0), radius=.05, depth=.015, vertices=30)
        self.plume = V.lathe("s4", [(0, 0), (.022, .03), (.035, .10), (.025, .17), (0, .21)], K.pbr("splm", (.95, .95, .98), .8, sss=.3), S, n=20)
        self.plume.location = (0, -.12, .32)
        self.gun = None
        if gun:
            G = self.gun = K.empty("gun", (0, 0, 0), self.B)
            wd = K.pbr("hwo", (.36, .17, .06), .75, bump=.6, bscale=8)
            K.tube("g0", [(0, 0, -.32), (0, .0, -.10), (0, 0, .30)], .024, wd, G, taper=(1.8, 1, .8))
            K.prim("cylinder", "g1", K.pbr("lme", (.75, .77, .80), .2, 1., bump=.15, bscale=8), G, loc=(0, -.015, .30), radius=.012, depth=.70, vertices=16)
            K.prim("cone", "g2", K.pbr("lme", (.75, .77, .80), .2, 1., bump=.15, bscale=8), G, loc=(0, -.015, .75), radius1=.012, radius2=0, depth=.24, vertices=10)


def ground(seed=1, col=None, size=(26, 22), amp=.06, sand=False):
    g = K.terrain("gd", TB.painted("gdm"), size, 130, lambda x, y: amp * K.fbm(x * .8 + seed, y * .8, 2, 4))
    c0, c1 = (TB.SAND, (.55, .33, .13)) if sand else (TB.GREEN, TB.LIME)
    TB.paint(g, lambda c, n: TB.mix(c0, c1, .5 + K.fbm(c.x * 1.5, c.y * 1.5, 0, 3)))
    return g


def cannon(loc=(0, 0, 0), rot=0., s=1., up=.25):
    """Returns (root, barrel empty). The muzzle looks along -y; barrel 1.6 long."""
    E = K.empty("can", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    ir = K.pbr("cir", (.045, .05, .06), .35, .9, bump=.35, bscale=16)
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    B = K.empty("brl", (0, .1, .62), E)
    B.rotation_euler.x = PI / 2 - up
    V.lathe("n0", [(0, -.62), (.06, -.60), (.07, -.55), (.05, -.50), (.24, -.46), (.27, -.36), (.25, .0), (.23, .05), (.21, .55), (.185, .90), (.26, 1.0), (.27, 1.06), (.215, 1.08), (.19, .95), (.18, .3), (0, .3)], ir, B, n=60)
    for z, r in ((-.30, .285), (.05, .26), (.55, .235)):
        K.prim("torus", "n1", K.pbr("gol", (1, .66, .22), .22, 1.), B, loc=(0, 0, z), major_radius=r, minor_radius=.016, major_segments=60)
    for q in (-1, 1):
        K.prim("cube", "n2", wd, E, loc=(q * .30, .22, .42), scale=(.05, .62, .16), bevel=.03, size=2)
        W = K.empty("wh", (q * .42, 0, .40), E)
        K.prim("torus", "n3", wd, W, rot=(0, PI / 2, 0), major_radius=.36, minor_radius=.042, major_segments=60)
        K.prim("cylinder", "n4", ir, W, rot=(0, PI / 2, 0), radius=.07, depth=.12, vertices=30)
        for i in range(8):
            a = PI / 4 * i
            K.prim("cylinder", "n5", wd, W, loc=(0, .18 * math.cos(a), .18 * math.sin(a)), rot=(PI / 2 - a, 0, 0), radius=.018, depth=.34, vertices=10)
    return E, B


def rings(n, name="snd", col=(.75, .92, 1), k=.55, thick=.045):
    """The sound itself: soft rings that open. Returns [(object, phase)]."""
    m = vapour(name, col, k)
    return [(K.prim("torus", "sr", m, None, rot=(PI / 2, 0, 0), major_radius=1., minor_radius=thick, major_segments=90), i / n) for i in range(n)]


def boom(t, times, k=9.):
    """0..1 kick of every far explosion."""
    return max([math.exp(-k * (t - s)) for s in times if t >= s] + [0.])


def fort(y=5.5):
    """A white wall with teeth, a gate, a flag."""
    wl = K.pbr("fow", (.78, .68, .54), .9, bump=.6, bscale=5, col2=(.62, .48, .34), cscale=1.2)
    for x0, x1 in ((-9, -1.0), (1.0, 9)):
        K.prim("cube", "w0", wl, None, loc=((x0 + x1) / 2, y, 1.1), scale=((x1 - x0) / 2, .35, 1.2), size=2)
    K.prim("cube", "w0", wl, None, loc=(0, y, 2.25), scale=(1.1, .35, .28), size=2)
    for i in range(23):
        K.prim("cube", "w1", wl, None, loc=(-8.8 + .8 * i, y - .1, 2.48 + .10 * (abs(-8.8 + .8 * i) < 1.2)), scale=(.24, .25, .20), bevel=.02, size=2)
    for q in (-1, 1):
        V.lathe("w2", [(.75, -.1), (.68, 2.6), (.80, 2.8), (.80, 3.2), (.66, 3.2), (.66, 2.9), (0, 2.9)], wl, None, n=40).location = (q * 1.75, y, 0)
        K.prim("cone", "w3", K.pbr("fro", (.55, .10, .04), .8, bump=.7, bscale=14), None, loc=(q * 1.75, y, 3.7), radius1=.9, radius2=0, depth=1.0, vertices=40)
    K.prim("cube", "w4", K.pbr("dkc", (.02, .015, .015), .9), None, loc=(0, y + .45, 1.0), scale=(1.1, .05, 1.1), size=2)
    return wl


def s_bowl(S, T):
    """Night watch. A bowl of rice water. A ring runs over it, and nobody touched it."""
    sky(.35)
    ground(3)
    fort(6.5)
    tb = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    K.prim("cylinder", "tb", tb, None, loc=(0, 0, .50), radius=.62, depth=.06, vertices=60, bevel=.015)
    K.prim("cylinder", "tc", tb, None, loc=(0, 0, .25), radius=.10, depth=.5, vertices=24)
    BW = K.empty("bw", (-.12, -.12, .53))
    V.lathe("b0", [(0, 0), (.10, 0), (.12, .02), (.24, .10), (.29, .20), (.275, .20), (.22, .11), (0, .05)], K.pbr("bwl", (.03, .16, .40), .15, coat=1.), BW, n=70)
    n, R, v = 80, 40, []
    for j in range(R + 1):
        for i in range(n):
            q, a = .262 * j / R, 2 * PI * i / n
            v.append((q * math.cos(a), q * math.sin(a), .168))
    WT = K.mesh("wt", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(R) for i in range(n)], K.pbr("bww", (.02, .10, .14), .03, coat=1.), BW)
    cn = V.candle((.30, .10, .53), .15, None, 16)
    G = Soldier((-.95, 1.0, 0), .25, 1.25, False)
    K.light("AREA", (-3, 3.5, 4), 150, (.35, .52, 1), 1.5, (0, .5, .6))
    K.light("AREA", (1.6, -1.8, 1.8), 14, (1, .7, .45), .5, (0, 0, .7))
    tm = (.35, 1.35)

    def anim(t, lt, u):
        b = boom(lt, tm)
        V.flick(cn, t, 1, .3 * b * math.sin(lt * 50))
        me = WT.data
        for j in range(R + 1):
            r = j / R
            z = .168
            for s in tm:
                a = lt - s
                if a > 0:
                    z += .011 * math.sin(26 * r - 24 * a) * math.exp(-1.6 * a) * min(1, r * 4 + .2) * (1 if r < a * 2.5 else 0)
            for i in range(n):
                me.vertices[j * n + i].co.z = z
        me.update()
        BW.location = (-.12 + .006 * b * math.sin(lt * 90), -.12, .53 + .012 * b * abs(math.sin(lt * 60)))
        w = seg(lt, tm[1], tm[1] + .12)
        G.pose(t, look=(.5 * w, .2 * w), wide=.9 * w, nod=.45 * (1 - w), mouth=.7 * w, arms=(.2 + .9 * w, .2 + .9 * w), hop=.10 * boom(lt, tm[1:], 6), blink=0 if w < .5 else 9)
        for e, p in G.eyes:
            if w < .5:
                e.scale.z = .08
        cam((lerp(-.75, .10, ease(u)), lerp(-1.25, -1.75, ease(u)), lerp(.95, 1.15, u)), (lerp(-.10, -.25, u), lerp(-.05, .4, ease(u)), lerp(.70, .84, ease(u))), 29, roll=lerp(-.10, .06, u) + .015 * b * math.sin(lt * 70))
        return {}
    return anim


def s_muzzle(S, T):
    """He slept in the quietest place of the fort."""
    sky(.8)
    ground(4)
    fort(6.0)
    E, B = cannon((.25, .35, 0), .0, 1.75, .12)
    b = V.burghi(False)
    PF = puffs(18, "gsm", (.75, .72, .70), .5)
    TB.day(k=.9, tgt=(0, 0, 1))
    r = random.Random(4)
    pr = [(r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.4, 1)) for _ in PF]

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .30))
        ov = 1 + .15 * math.exp(-6 * max(0, lt - .3)) * math.sin(22 * max(0, lt - .3))
        place(b, .25, lerp(-.4, -1.75, k * ov), lerp(.02, .06, k), .0)
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 4), .1), wide=.8, brow=-.6, nod=.0, tilt=.16 * math.sin(lt * 5), arms=(1.9 * k, 1.9 * k), blink=lt - .9)
        for (o, p), (a, c, s) in zip(PF, pr):
            q = seg(lt, .05 + .15 * p, .9 + .5 * p)
            o.location = (.25 + a * 1.0 * q, -1.5 - .6 * q * s, 1.15 + c * .8 * q + .4 * q)
            o.scale = ((.10 + .42 * q * s) * (1 - q) ** .6 * (q > 0) + 1e-4,) * 3
        cam((lerp(-1.6, .3, ease(u)), lerp(-4.0, -4.6, u), lerp(.8, 1.4, u)), (.22, 0, lerp(1.25, 1.35, u)), 29, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_army(S, T):
    """Forward! ... towards nobody."""
    sky(.9)
    ground(5)
    fort(6.0)
    r = random.Random(5)
    A = []
    for i in range(18):
        x, y = -2.4 + .95 * (i % 6) + .2 * (i // 6 % 2), .6 + 1.15 * (i // 6)
        A.append((Soldier((x, y, 0), .0, 1.1), i, x, y, r.uniform(0, 1)))
    L = Soldier((.0, -.75, 0), 0, 1.35, False)
    SW = K.empty("sw", (.10, -.055, -.30), L.arms[1][1])
    K.prim("cube", "s", K.pbr("lme", (.75, .77, .80), .2, 1., bump=.15, bscale=8), SW, loc=(0, -.30, 0), scale=(.008, .30, .022), bevel=.004, size=2)
    TM = K.prim("ico_sphere", "tw", K.pbr("twd", (.45, .30, .12), .95, bump=1., bscale=25), None, subdivisions=4, radius=.20)     # a dry ball of grass is all the enemy there is
    for i, x in enumerate((-4.6, 4.8, 5.6)):
        TB.palm((x, 3.0 + .6 * i, 0), 1.7, seed=i)
    TB.day((-4, -5, 6), 1.5, (0, 1, .8))

    def anim(t, lt, u):
        st = T.w(1, 4) - T.w(1) + .2 if len(T.lines[1]["words"]) > 4 else 1.8     # "and found..."
        k = ease(seg(lt, st - .25, st + .1))
        run = 1 - k
        s = lt * 13
        for f, i, x, y, p in A:
            yy = y + 2.4 * (1 - min(1, lt / st)) * run + .0
            bump_ = .28 * ease(seg(lt, st + .05 + .12 * (i // 6), st + .25 + .12 * (i // 6))) * (i // 6)      # the back rows run into the front
            f.E.location = (x, yy - bump_, 0)
            f.pose(t, look=(lerp(0, .7 * math.sin(lt * 3 + p * 6), k), 0), wide=.3 + .4 * k, mouth=lerp(.8, .15, k), arms=(1.9 * run + .5, 1.3 * run + .5), hop=.10 * abs(math.sin(s + p * 6)) * run, lean=.18 * run, yaw=.5 * math.sin(lt * 3 + p * 6) * k, blink=(lt + p) % 1.9)
            f.gun.location, f.gun.rotation_euler = (.16, -.24, .40), (lerp(.9, .15, k), 0, 0)
        L.E.location.y = -.75 + 2.0 * (1 - min(1, lt / st)) * run
        L.pose(t, look=(lerp(0, -.6, k), -.2 * k), wide=.7 * k, mouth=lerp(1, .1, k), arms=(.6, lerp(2.7, 1.4, k)), hop=.10 * abs(math.sin(s)) * run, lean=.15 * run - .08 * k, blink=lt - st - .5)
        q = max(0, lt - st - .2)
        TM.location, TM.rotation_euler = (-2.6 + 2.0 * q, -1.7, .20 + .10 * abs(math.sin(q * 6))), (0, q * 9, .4)
        cam((lerp(-2.0, .7, ease(u)), lerp(-4.0, -5.2, u), lerp(.55, 1.7, u)), (0, 1, lerp(.95, .85, u)), 28, roll=lerp(-.11, .05, u))
        return {}
    return anim


def s_fight(S, T):
    """One private fences with a ring of sound. The ring is winning."""
    sky(.8)
    ground(6)
    A = Soldier((-.70, .1, 0), .9, 1.35)
    D = Soldier((1.25, .75, 0), -.55, 1.3)
    b = V.burghi(False)
    R = rings(5)
    for i, x in enumerate((-3.6, 3.4)):
        TB.palm((x, 3.4, 0), 1.7, seed=i + 4)
    TB.day(k=.95, tgt=(0, 0, .9))

    def anim(t, lt, u):
        s = max(0, math.sin(lt * 7))
        A.pose(t, look=(.5, .2), wide=.4, mouth=.6 * s, arms=(1.5, 1.5), lean=.10 + .22 * s, hop=.05 * s, blink=lt - .6)
        A.gun.location, A.gun.rotation_euler = (.04, -.26 - .20 * s, .42), (1.45, 0, 0)
        D.pose(t, look=(-.6, .3), wide=.8, mouth=.4, arms=(2.6, 2.6), yaw=-.2, blink=lt - .9)
        D.gun.location, D.gun.rotation_euler = (0, -.12, .98), (0, PI / 2, 0)
        for o, p in R:
            q = (lt * .75 + p) % 1
            k = (.10 + .75 * q) * (1 if q < .9 else (1 - q) * 10) + 1e-4
            o.location, o.scale = (lerp(1.2, -.55, q), lerp(1.8, -.45, q), lerp(1.7, .95, q)), (k,) * 3
            o.rotation_euler = (PI / 2 + .1, 0, -.75)
        place(b, .30, 1.25, 0, -.1)
        C.act(t, T.amp(t, "B"), look=(-.4, .0), wide=.6, brow=-.3, tilt=.10 * math.sin(lt * 5), arms=(1.9, 1.9), blink=lt - .8)
        cam((lerp(1.4, -.2, ease(u)), lerp(-3.7, -3.9, u), lerp(.7, 1.2, u)), (.12, 0, lerp(1.0, 1.08, u)), 29, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_flag(S, T):
    """The captain offers peace. The answer takes his hat."""
    sky(.8)
    ground(7)
    A = Soldier((-.25, .0, 0), .35, 1.55, False)
    ST = K.empty("wf", (0, 0, 0))
    K.prim("cylinder", "s", K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), ST, loc=(0, 0, .5), radius=.018, depth=1.4, vertices=14)
    n, m = 22, 8
    FL = K.mesh("fl", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("wfl", (.96, .96, .98), .8, sss=.3), ST)
    R = rings(4)
    z, sc, A2 = V.ziad((1.75, .95, 0), -.45, False)
    TB.palm((-2.8, 3.4, 0), 1.7, seed=6)
    TB.hut((3.4, 5.0, 0), 1.4, -.5)
    TB.day(k=.95, tgt=(0, 0, 1))

    def anim(t, lt, u):
        hit = 1.05
        k = seg(lt, hit, hit + .1)
        for o, p in R:
            q = ((lt - hit) * 1.0 + 1 + p) % 1
            g = (.15 + 1.0 * q) * (1 if q < .9 else (1 - q) * 10) + 1e-4
            o.location, o.scale, o.rotation_euler = (lerp(-2.6, .0, q), lerp(2.2, -.1, q), lerp(1.9, 1.35, q)), (g,) * 3, (PI / 2, 0, .85)
        A.pose(t, look=(lerp(-.6, .4, k), lerp(.1, .8, k)), wide=.4 + .5 * k, mouth=.2 + .6 * k, arms=(.5, 2.2), lean=-.18 * k * math.exp(-2 * max(0, lt - hit)), blink=lt - .5)
        q = max(0, lt - hit)
        A.shako.location = (0 + 1.6 * q, .01 + .4 * q, .30 + 2.0 * q - 2.0 * q * q)
        A.shako.rotation_euler = (0, 7 * q, 2 * q)
        ST.location, ST.rotation_euler = (.12, -.52, .66), (.10, .16 + .2 * k * math.sin(lt * 20) * math.exp(-3 * q), 0)
        for j in range(m + 1):
            for i in range(n + 1):
                a = i / n
                FL.data.vertices[j * (n + 1) + i].co = (.02 + .62 * a, .09 * a * math.sin(9 * a - lt * 11), 1.18 - .42 * j / m - .05 * a + .03 * math.sin(7 * a - lt * 9))
        FL.data.update()
        hands(z, HANG, ((.30, -.40, 1.12, .2, .8), (-.34, -.40, 1.12, .2, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.35, lids=.1, jaw=T.amp(t, "Z"), yaw=-.25, pitch=.0, blink=lt - .7)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.6, -4.0, u), lerp(1.0, 1.3, u)), (.55, 0, lerp(1.22, 1.30, u)), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim


def ship(s=1.):
    """A small man-of-war with three masts of sails and one lantern."""
    E = K.empty("shp")
    E.scale = (s,) * 3
    wd, dk = K.pbr("shw1", (.34, .15, .05), .6, coat=.2, bump=.5, bscale=7), K.pbr("shw2", (.88, .70, .28), .5, coat=.2)
    n, m, v = 34, 8, []
    for i in range(n + 1):
        x = lerp(-1.5, 1.6, i / n)
        w = .42 * (1 - max(0, (x - .5) / 1.12) ** 2.2) * (1 - .25 * max(0, (-x - .9) / .6))
        sh = .10 * (x / 1.5) ** 2 + (.24 if x < -.75 else 0) * ease(seg(-x, .7, .85))
        for j in range(m + 1):
            a = PI * j / m
            v.append((x, -math.cos(a) * w * (1 - .12 * math.sin(a)), .32 + sh - .60 * math.sin(a) ** .8))
    o = K.mesh("h0", v, [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)], wd, E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .03
    K.prim("cube", "h1", K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), E, loc=(-.05, 0, .22), scale=(1.35, .33, .02), size=2)
    for q in (-1, 1):
        K.tube("h2", [(-1.45, q * .345, .14), (-.5, q * .435, .10), (.5, q * .43, .10), (1.2, q * .27, .14)], .035, dk, E)
        for i in range(6):
            K.prim("cube", "h3", K.pbr("dkc", (.02, .015, .015), .9), E, loc=(-1.1 + .38 * i, q * .452, .11), scale=(.05, .02, .05), size=2)
    K.tube("h4", [(1.4, 0, .38), (1.9, 0, .62), (2.3, 0, .80)], .03, wd, E, taper=(1.2, 1, .6))
    cl = K.pbr("shs", (.95, .92, .82), .8, sss=.25)
    SA = []
    for x, h in ((-.85, 1.55), (.05, 1.95), (.92, 1.6)):
        K.prim("cylinder", "h5", wd, E, loc=(x, 0, .2 + h / 2), radius=.032, depth=h, vertices=16)
        for k, (z0, z1, w) in enumerate(((.55, 1.05, .56), (1.10, 1.50, .44), (1.55, 1.82, .32))):
            if z1 > h + .1:
                continue
            vv, a, b = [], 8, 10
            for j in range(a + 1):
                for i in range(b + 1):
                    y, z = lerp(-w, w, i / b), lerp(z1, z0, j / a)
                    vv.append((x + .05 + .17 * math.sin(PI * j / a) ** .7 * math.cos(y / w * 1.3), y * (1 + .08 * j / a), z + .2))
            SA.append(K.mesh("h6", vv, [(j * (b + 1) + i, j * (b + 1) + i + 1, (j + 1) * (b + 1) + i + 1, (j + 1) * (b + 1) + i) for j in range(a) for i in range(b)], cl, E))
            K.prim("cylinder", "h7", wd, E, loc=(x + .04, 0, z1 + .2), rot=(PI / 2, 0, 0), radius=.016, depth=2 * w + .1, vertices=10)
    LN = K.empty("ln", (-1.55, 0, .78), E)
    K.prim("uv_sphere", "h8", K.pbr("lgw", (1, .8, .5), .2, emit=(1, .50, .13), es=2.2), LN, scale=(.05, .05, .07), segments=20, ring_count=12)
    K.light("POINT", (0, 0, .15), 14 * s * s, (1, .56, .22), .08, parent=LN)
    return E


def s_ship(S, T):
    """Three days in four seconds: the Sun goes over them three times, and the sea stays empty."""
    dm = sky(1.)
    TB.sea((.0, .22, .30), size=120)
    E = ship(1.)
    SU = K.prim("uv_sphere", "su", K.pbr("sun7", (1, .6, .2), .6, emit=(1, .34, .05), es=3.), None, scale=(1.5,) * 3, segments=50, ring_count=30)
    ky = K.light("AREA", (0, 8, 6), 900, (1, .8, .55), 2.5, (0, 0, .8))
    K.light("AREA", (-3, -6, 4), 180, (.6, .75, 1), 3, (0, 0, .8))
    em = next(n for n in dm.data.materials[0].node_tree.nodes if n.type == "EMISSION")
    e0 = em.inputs[1].default_value
    st = K.pbr("sta", (1, 1, 1), .5, emit=(.9, .95, 1), es=3.)
    r = random.Random(8)
    SS = [K.prim("ico_sphere", "st", st, None, loc=(r.uniform(-26, 26), 40, r.uniform(2, 24)), subdivisions=1, radius=r.uniform(.05, .13)) for _ in range(90)]
    M = Soldier((1.05, 0, .52), PI / 2, .42, False)
    M.E.parent = E
    M.E.location = (1.12, 0, .24)
    SG = K.empty("sg", (0, 0, 0), M.H)
    K.prim("cylinder", "g", K.pbr("gol", (1, .66, .22), .22, 1.), SG, loc=(.058, -.36, .185), rot=(PI / 2, 0, 0), radius=.035, depth=.42, vertices=20)

    def anim(t, lt, u):
        d = u * 3.0 + .18
        a = (d % 1)
        dl = max(0, math.sin(a * PI * 1.35)) if a < .74 else 0
        SU.location = (lerp(-24, 24, a / .74), 38, 2 + 17 * math.sin(PI * min(1, a / .74)))
        ky.data.energy, ky.data.color = 150 + 1000 * dl, (1, .55 + .33 * dl, .30 + .4 * dl)
        ky.location.x = lerp(-9, 9, min(1, a / .74))
        em.inputs[1].default_value = e0 * (.10 + 1.0 * dl)
        for o in SS:
            o.hide_render = dl > .15
        E.location = (lerp(-.7, .3, u), 0, .06 * math.sin(lt * 2.6))
        E.rotation_euler = (.07 * math.sin(lt * 2.1), .06 * math.sin(lt * 2.6 + 1), .35 + .1 * math.sin(lt))
        M.pose(t, look=(.3 * math.sin(lt * 5), 0), arms=(2.0, 2.0), yaw=.6 * math.sin(lt * 4), mouth=.1, blink=9)
        cam((lerp(2.4, -1.0, ease(u)), lerp(-4.2, -5.4, u), lerp(.5, 1.5, u)), (0, 0, lerp(1.0, 1.25, u)), 28, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_pirate(S, T):
    """In the crow's nest, one pirate has been found after all."""
    sky(.95)
    TB.sea((.0, .26, .32), z=-6, size=150)
    wd = K.pbr("shw1", (.34, .15, .05), .6, coat=.2, bump=.5, bscale=7)
    K.prim("cylinder", "ms", wd, None, loc=(0, .45, 0), radius=.13, depth=9, vertices=30)
    V.lathe("cn", [(0, -.05), (.62, -.05), (.72, .55), (.78, .58), (.76, .62), (.68, .58), (.58, .0), (0, .0)], wd, None, n=60).location = (0, .1, 0)
    for z, r in ((.08, .665), (.45, .725)):
        K.prim("torus", "hp", K.pbr("cir", (.045, .05, .06), .35, .9, bump=.35, bscale=16), None, loc=(0, .1, z), major_radius=r, minor_radius=.02, major_segments=70)
    b = V.burghi(False)
    bk = K.pbr("sbk", (.018, .018, .025), .6, bump=.4, bscale=60)
    HT = K.empty("ph")
    v, n = [], 48
    for i in range(n):                                       # a two-cornered hat of black paper
        a = 2 * PI * i / n
        v += [(.36 * math.cos(a), .15 * math.sin(a), 0), (.40 * math.cos(a), .20 * math.sin(a) - .02, .05 + .20 * (1 - abs(math.cos(a)) ** 2.2))]
    K.mesh("h", v, [(2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1) for i in range(n)], bk, HT).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.prim("uv_sphere", "h1", bk, HT, loc=(0, 0, .02), scale=(.26, .14, .16))
    wh = K.pbr("swh", (.92, .90, .84), .7)
    for q in (-1, 1):                                       # two crossed screws where a skull should be
        K.prim("cylinder", "h2", wh, HT, loc=(0, -.215, .14), rot=(0, q * .8, 0), radius=.012, depth=.17, vertices=12)
    PA = K.empty("par")
    gr, rd = K.pbr("pgr", (.03, .42, .08), .6, sss=.2), K.pbr("prd", (.85, .03, .02), .6, sss=.2)
    K.prim("ico_sphere", "p0", gr, PA, loc=(0, 0, .11), scale=(.07, .075, .11), subdivisions=5)
    K.prim("ico_sphere", "p1", rd, PA, loc=(0, -.01, .25), scale=(.07, .07, .07), subdivisions=5)
    K.prim("cone", "p2", K.pbr("dko", (1, .30, .02), .5), PA, loc=(0, -.09, .24), rot=(PI / 2 + .6, 0, 0), radius1=.03, radius2=0, depth=.09, vertices=16)
    K.tube("p3", [(0, .03, .05), (0, .09, -.08), (0, .10, -.22)], .03, K.pbr("pbl", (.02, .15, .70), .6), PA, taper=(1.2, 1, .3))
    pe = Z5.eyes(PA, .020, .036, -.058, .275)
    SG = K.empty("sg")
    for i, (r, l) in enumerate(((.075, .30), (.060, .26), (.046, .24))):
        K.prim("cylinder", "g%d" % i, K.pbr("gol", (1, .66, .22), .22, 1.), SG, loc=(0, -.15 - .24 * i, 0), rot=(PI / 2, 0, 0), radius=.046 + .015 * i, depth=l, vertices=36, bevel=.006)
    TB.day(k=.9, tgt=(0, 0, 1.2))
    B = birds(6, 9, .8)

    def anim(t, lt, u):
        s = .06 * math.sin(lt * 1.9)
        place(b, 0, .05, .02, .25 * math.sin(lt * 1.6))
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 3), 0), wide=.3, brow=-.3, tilt=s, arms=(1.2, 1.5), blink=lt - .9)
        HT.location, HT.rotation_euler = (.9 * s, .02, 1.66), (.05, s, .25 * math.sin(lt * 1.6))
        PA.location, PA.rotation_euler = (-.40, -.15, 1.02 + .02 * abs(math.sin(lt * 9))), (0, .1 * math.sin(lt * 9), .4)
        Z5.look(pe, .5, 0, .020, lt - .6)
        SG.location, SG.rotation_euler = (.42, -.42, 1.02), (.15, 0, .5 + .3 * math.sin(lt * 1.6))
        fly(B, t, (2.5 - lt, 9, 2.2), 0, .6, .8)
        cam((lerp(-1.3, .4, ease(u)), lerp(-3.2, -3.0, u), lerp(.8, 1.7, u)), (.02, 0, lerp(1.10, 1.20, u)), 28, roll=lerp(-.12, .12, u))
        return {}
    return anim


def undersea(seed=7):
    K.world((.010, .06, .14), 1)
    m = K.pbr("usb", (.0, .10, .20), .9, emit=(.0, .15, .28), es=.35, col2=(.0, .05, .14), cscale=.6)
    K.prim("plane", "bk", m, None, loc=(0, 9, 3), rot=(PI / 2, 0, 0), size=30)
    g = K.terrain("sb", TB.painted("sbm"), (18, 13), 140, lambda x, y: .10 * K.fbm(x * .7 + seed, y * .7, 1, 4) + .02 * math.sin(y * 9 + 2 * math.sin(x)) + .05 * max(0, y - 2) ** 1.5)
    TB.paint(g, lambda c, n: TB.mix((.52, .36, .20), (.14, .24, .28), .5 + K.fbm(c.x, c.y, 0, 3)))
    r = random.Random(seed)
    co = [K.pbr("cr%d" % i, c, .55, sss=.25, bump=.5, bscale=24) for i, c in enumerate(((.80, .06, .02), (1., .36, .04), (.92, .80, .56), (.80, .46, .05), (.02, .30, .27)))]
    for i in range(26):
        x, y = r.uniform(-5, 5), r.uniform(1.2, 5)
        if abs(x) < 1.0 and y < 3:
            x += 2.2 * (1 if x > 0 else -1)
        k, mm = i % 3, co[i % 5]
        E = K.empty("co", (x, y, 0))
        E.scale = (r.uniform(.7, 1.5),) * 3
        if k == 0:
            for j in range(7):
                a = j * .9
                K.tube("c0", [(0, 0, 0), (.10 * math.cos(a), .10 * math.sin(a), .25), (.22 * math.cos(a + .3), .16 * math.sin(a + .3), .45 + .1 * (j % 3))], .035, mm, E, taper=(1.2, 1, .8))
        elif k == 1:
            K.prim("ico_sphere", "c1", mm, E, loc=(0, 0, .10), scale=(.30, .28, .22), subdivisions=5)
        else:
            for j in range(5):
                a = lerp(-.8, .8, j / 4)
                V.lathe("c2", [(.03, 0), (.05, .2), (.07, .36), (.05, .37), (.03, .2), (0, .1)], mm, E, n=18).rotation_euler = (0, a, 0)
    K.light("AREA", (-2.5, -3.0, 5), 420, (.75, .95, 1), 1.6, (0, 0, .8))
    K.light("AREA", (3.5, 3.5, 4), 300, (.10, .55, 1), 2, (0, 0, .8))
    bm = vapour("ubb", (.7, .95, 1), .35)
    return co, [(K.prim("ico_sphere", "ub", bm, None, subdivisions=3, radius=r.uniform(.02, .06)), r.uniform(-3, 3), r.uniform(-.5, 3), r.random(), r.uniform(.2, .4)) for _ in range(40)]


def bubbles(O, lt):
    for o, x, y, p, v in O:
        q = (lt * v + p) % 1
        o.location = (x + .08 * math.sin(q * 14 + p * 9), y, 3.4 * q)


def guppy(col, s=1., stripe=(1, 1, 1)):
    """A small round fish with a good mood. Faces -y."""
    E = K.empty("gup")
    E.scale = (s,) * 3
    m, w = K.pbr("gp%d" % int(sum(c * 97 * (i + 1) for i, c in enumerate(col))), col, .35, coat=.6, sss=.2), K.pbr("gpw", stripe, .4, coat=.6)
    K.prim("ico_sphere", "q0", m, E, scale=(.085, .19, .14), subdivisions=5)
    for y in (-.05, .07):
        K.prim("torus", "q1", w, E, loc=(0, y, 0), rot=(PI / 2, 0, 0), scale=(.60, 1, 1), major_radius=.130, minor_radius=.014, major_segments=40)
    TL = K.empty("tl", (0, .17, 0), E)
    K.mesh("q2", [(0, 0, 0), (0, .16, .12), (0, .11, 0), (0, .16, -.12)], [(0, 1, 2), (0, 2, 3)], m, TL, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    K.mesh("q3", [(0, -.06, .12), (0, .04, .24), (0, .10, .11)], [(0, 1, 2)], m, E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    e = Z5.eyes(E, .034, .052, -.125, .045)
    return E, TL, e


def queen(loc, rot=0.):
    """The queen of the sea on her wedding day."""
    sv = dict(V.LOOK["mary"])
    V.LOOK["mary"].update(skin=(.20, .62, .58), hair=(.45, .06, .015), cloth=(.03, .40, .36), trim=(1., .55, .50))
    G = V.Guest("mary", loc, rot)
    V.LOOK["mary"].update(sv)
    if G.quill:
        for o in G.quill.children:
            o.hide_render = True
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    CR = K.empty("cr", (0, .04, .54), G.H)
    K.prim("torus", "c0", go, CR, major_radius=.125, minor_radius=.014, major_segments=50)
    for i in range(7):
        a = 2 * PI * i / 7 - PI / 2
        V.lathe("c1", [(.022, 0), (.016, .06), (.0, .14)], go, CR, n=12).location = (.125 * math.cos(a), .125 * math.sin(a), 0)
        K.prim("uv_sphere", "c2", K.pbr("prl", (.98, .92, .95), .12, coat=1., sss=.3), CR, loc=(.125 * math.cos(a), .125 * math.sin(a), .15), scale=(.020,) * 3, segments=20, ring_count=12)
    n, m = 20, 16
    VL = K.mesh("vl", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("vlm", (.90, 1, 1), .6, alpha=.40, sss=.2), G.R)

    def veil(t):
        for j in range(m + 1):
            for i in range(n + 1):
                q, a = j / m, lerp(-.95, .95, i / n)
                r = .23 + .55 * q ** 1.2
                VL.data.vertices[j * (n + 1) + i].co = (r * math.sin(a) + .03 * math.sin(6 * q - 3 * t + i), .05 + r * math.cos(a) * (1 + .5 * q) + .06 * math.sin(5 * q - 2.6 * t + i * .5), 1.52 - 1.35 * q + .03 * math.sin(4 * q + t * 2))
        VL.data.update()
    return G, veil


def s_wedding(S, T):
    """Drums under the sea, of course. A queen, a groom with eight arms, a hundred guests."""
    co, UB = undersea(7)
    G, veil = queen((-.42, .5, .05), .25)
    pu = K.pbr("oct", (.80, .13, .02), .35, coat=.6, sss=.3, bump=.3, bscale=18)                      # the groom
    O = K.empty("oc", (.55, .55, 0))
    K.prim("ico_sphere", "o0", pu, O, loc=(0, .06, 1.05), scale=(.30, .28, .36), subdivisions=5)
    K.prim("ico_sphere", "o1", pu, O, loc=(0, 0, .72), scale=(.24, .22, .20), subdivisions=5)
    oe = Z5.eyes(O, .068, .10, -.215, .80)
    bk = K.pbr("sbk", (.018, .018, .025), .6, bump=.4, bscale=60)
    K.prim("cylinder", "o2", bk, O, loc=(0, .08, 1.40), radius=.25, depth=.02, vertices=50)
    K.prim("cylinder", "o3", bk, O, loc=(0, .08, 1.53), radius=.165, depth=.26, vertices=50, bevel=.01)
    for q in (-1, 1):
        K.prim("cone", "o4", K.pbr("bow", (.95, .05, .08), .5), O, loc=(q * .065, -.235, .60), rot=(0, -q * PI / 2, 0), radius1=.065, radius2=.01, depth=.13, vertices=24)
    TE = []
    for i in range(8):
        a = PI * (i + .5) / 8
        TE.append((K.tube("o5", [(0, 0, 0), (.1, 0, 0), (.2, 0, 0), (.3, 0, 0)], .062, pu, O, taper=(1.2, 1, .7, .25)), PI + PI * (i + .5) / 8, i))
    AR = [(1.35 * math.cos(PI * i / 30), 1.9, 2.25 * math.sin(PI * i / 30) + .02) for i in range(31)]
    r = random.Random(3)
    for i, p in enumerate(AR):                                # an arch of anemones and pearls
        for k in range(3):
            K.prim("ico_sphere", "a0", co[(i + k) % 5], None, loc=(p[0] + r.uniform(-.10, .10), p[1] + r.uniform(-.1, .1), p[2] + r.uniform(-.1, .1)), subdivisions=3, radius=r.uniform(.07, .14))
        if i % 3 == 0:
            K.prim("uv_sphere", "a1", K.pbr("prl", (.98, .92, .95), .12, coat=1., sss=.3), None, loc=(p[0], p[1] - .2, p[2]), scale=(.05,) * 3)
    JL = []
    for i, (x, y, z) in enumerate(((-2.0, 1.4, 1.9), (2.1, 1.5, 2.1), (-1.2, 2.8, 2.7), (1.3, 2.9, 2.8), (-3., 2.6, 1.6), (3.1, 2.8, 1.5))):
        E = K.empty("jl", (x, y, z))
        c = ((1, .60, .22), (.35, .85, .72), (1, .80, .45))[i % 3]
        V.lathe("j0", [(0, .16), (.10, .14), (.17, .06), (.19, -.02), (.15, -.03), (0, .05)], K.pbr("jl%d" % (i % 3), c, .3, alpha=.75, emit=c, es=.55), E, n=30, wave=.0)
        for k in range(6):
            a = k * PI / 3
            K.tube("j1", [(.12 * math.cos(a), .12 * math.sin(a), -.02), (.13 * math.cos(a + .3), .13 * math.sin(a + .3), -.18), (.10 * math.cos(a), .10 * math.sin(a), -.36)], .008, K.pbr("jl%d" % (i % 3), c, .3, alpha=.75, emit=c, es=.55), E)
        K.light("POINT", (0, -.2, -.1), 9, c, .15, parent=E)
        JL.append((E, z, i))
    FI = [(guppy(c, s), x, y, z, i) for i, (c, s, x, y, z) in enumerate((((1, .30, .02), 1.2, -1.5, -.1, .55), ((.05, .30, .90), 1., 1.55, -.2, .75), ((1, .72, .03), .9, -1.15, -.45, 1.0), ((.75, .05, .02), 1., 1.25, -.5, 1.15), ((1, .30, .02), .8, 1.95, .5, 1.3), ((1, .72, .03), 1., -2.0, .5, 1.25)))]
    K.light("AREA", (0, -2.2, .7), 60, (1, .75, .65), .8, (0, .5, .9))

    def anim(t, lt, u):
        bubbles(UB, lt)
        veil(t)
        s = math.sin(lt * 5)
        G.pose(t, look=(.6, .05), wide=.2, brow=.6, smile=1., yaw=.25, roll=.08 * s, hop=.04 * abs(s), blink=lt - 1.2, hands=[(-.24, -.30, 1.0), (.36, -.18, .92 + .03 * s)])
        O.location.z, O.rotation_euler = .05 * abs(math.sin(lt * 5 + 1)), (0, .07 * math.sin(lt * 5 + 1), -.25)
        Z5.look(oe, -.6, .1, .068, lt - .8)
        for o, a, i in TE:
            sp = o.data.splines[0].bezier_points
            up = i in (0, 7)
            for j, p in enumerate(sp):
                d = .20 * j
                if up:                                          # two arms play the drum of the booms
                    q = 1 if i == 7 else -1
                    p.co = (q * (.16 + .13 * j), -.10 - .03 * j, .62 + .12 * j + .06 * j * math.sin(lt * 10 + i))
                else:
                    p.co = ((.14 + d) * math.cos(a) * 1.15, (.10 + d) * math.sin(a) * .8, .58 - .19 * j + (.07 if j == 3 else 0) + .03 * math.sin(lt * 4 + j + i))
        for E, z, i in JL:
            E.location.z = z + .10 * math.sin(lt * 1.6 + i)
            E.scale = (1 + .10 * math.sin(lt * 5 + i), 1 + .10 * math.sin(lt * 5 + i), 1 - .10 * math.sin(lt * 5 + i))
        for (E, TL, e), x, y, z, i in FI:
            E.location = (x + .05 * math.sin(lt * 2 + i), y, z + .07 * abs(math.sin(lt * 5 + i)))
            E.rotation_euler = (0, 0, (.9 if x < 0 else -.9) + .15 * math.sin(lt * 3 + i))
            TL.rotation_euler.z = .5 * math.sin(lt * 14 + i)
            Z5.look(e, 0, .1, .034, (lt + i * .3) % 1.7)
        cam((lerp(-1.7, .6, ease(u)), lerp(-3.7, -4.3, u), lerp(.6, 1.35, u)), (.02, .4, lerp(1.0, 1.18, u)), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_gift(S, T):
    """Best suit, best present, wrong list."""
    co, UB = undersea(8)
    b = V.burghi(False)
    HM = K.prim("uv_sphere", "hm", K.pbr("glm2", (.75, .95, 1), .02, coat=1., alpha=.16), None, scale=(.50, .48, .47), segments=70, ring_count=50)
    HR = K.prim("torus", "hr", K.pbr("cop", (.80, .32, .10), .3, 1.), None, major_radius=.28, minor_radius=.045, major_segments=60)
    GF = K.empty("gf")
    K.prim("cube", "g0", K.pbr("gfr", (.72, .05, .02), .5, coat=.5), GF, scale=(.17, .17, .14), bevel=.015, size=2)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for sc in ((.176, .03, .146), (.03, .176, .146)):
        K.prim("cube", "g1", go, GF, scale=sc, size=2)
    for q in (-1, 1):
        K.prim("torus", "g2", go, GF, loc=(q * .07, 0, .18), rot=(PI / 2, q * .5, 0), scale=(1, .7, 1), major_radius=.06, minor_radius=.016, major_segments=30)
    BW = K.empty("bw")
    for q in (-1, 1):
        K.prim("cone", "bt", K.pbr("bow", (.95, .05, .08), .5), BW, loc=(q * .075, 0, 0), rot=(0, -q * PI / 2, 0), radius1=.075, radius2=.012, depth=.15, vertices=24)
    # the doorman is a crab
    rd = K.pbr("crb", (.85, .07, .02), .35, coat=.6, bump=.3, bscale=20)
    CB = K.empty("cb", (1.05, -.05, .0))
    K.prim("ico_sphere", "r0", rd, CB, loc=(0, 0, .42), scale=(.36, .24, .21), subdivisions=5)
    CL = []
    for q in (-1, 1):
        for i in range(3):
            K.tube("r1", [(q * .25, .02 + .08 * i, .38), (q * (.44 + .05 * i), .05 + .1 * i, .42), (q * (.52 + .05 * i), .05 + .1 * i, .02)], .030, rd, CB, taper=(1.1, 1, .4))
        A = K.empty("cl", (q * .32, -.10, .45), CB)
        K.tube("r2", [(0, 0, 0), (q * .16, -.05, .06), (q * .18, -.10, .22)], .045, rd, A)
        for k in (-1, 1):
            K.prim("ico_sphere", "r3", rd, A, loc=(q * .18 + k * .055, -.11, .34), rot=(0, k * .35, 0), scale=(.055, .05, .13), subdivisions=4)
        CL.append((A, q))
        K.tube("r4", [(q * .09, -.12, .58), (q * .10, -.14, .72)], .018, rd, CB)
    ce = Z5.eyes(CB, .062, .10, -.14, .76)
    PP = K.prim("cube", "pp", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), CL[0][0], loc=(-.18, -.20, .30), rot=(.2, 0, 0), scale=(.10, .003, .16), size=2)
    for i in range(6):
        K.prim("cube", "pl", K.pbr("5k", (.01, .01, .02), .04, coat=1.), PP, loc=(-.02 * (i % 2), -1.5, .7 - .26 * i), scale=(.65, .3, .035), size=2)
    K.light("AREA", (-.6, -2.4, 1.2), 55, (1, .85, .75), .8, (0, 0, 1))

    def anim(t, lt, u):
        bubbles(UB, lt)
        s = math.sin(lt * 3)
        x = -.55
        place(b, x, 0, .03 + .03 * s, .35)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=.3, brow=-.9, tilt=.07 * s, arms=(1.4, 1.5), blink=lt - .8)
        HM.location, HR.location = (x + .03 * s, 0, 1.36 + .03 * s), (x, 0, .98 + .03 * s)
        GF.location, GF.rotation_euler = (x + .16, -.52, .78 + .03 * s), (0, .04 * s, .3)
        BW.location, BW.rotation_euler = (x + .09, -.30, .93 + .03 * s), (0, 0, .35)
        CB.location.z = .03 * abs(math.sin(lt * 4))
        CB.rotation_euler.z = -.45
        for A, q in CL:
            A.rotation_euler = (0, q * .10 * math.sin(lt * 9) if q > 0 else 0, 0)
        CL[1][0].rotation_euler.y = .55 * math.sin(lt * 10)                   # no, no, no
        Z5.look(ce, -.5, .5, .062, lt - 1.2)
        cam((lerp(1.0, -.4, ease(u)), lerp(-3.3, -3.5, u), lerp(.7, 1.15, u)), (.22, 0, lerp(.98, 1.05, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_far(S, T):
    """The map from the height of a satellite that does not exist yet: a red mountain, and rings that go on, and on, and on."""
    K.world((.006, .010, .03), 1)
    n = 260

    def land(x, y):
        a = K.fbm(x * .55 + 3.3, y * .75 + 1.2, 2.4, 6)
        arc = math.exp(-((y + .35 * math.sin(x * .55 + .4)) / .50) ** 2)              # a long chain of islands
        return a * .9 + arc * .62 - .33 - .25 * (abs(x) > 6)
    g = K.terrain("mp", TB.painted("mpm", .8, .25, 12), (17, 10), n, lambda x, y: .10 * math.sqrt(max(0, land(x, y))) + (.05 * max(0, K.fbm(x * 3, y * 3, 1, 4)) if land(x, y) > .1 else 0))
    TB.paint(g, lambda c, nn: TB.mix((.0, .15, .24), (.0, .035, .12), seg(-land(c.x, c.y), 0, .35)) if land(c.x, c.y) < 0 else (TB.SAND if land(c.x, c.y) < .035 else TB.mix(TB.GREEN, TB.LIME, .5 + K.fbm(c.x * 4, c.y * 4, 0, 3))))
    M = Vector((3.0, -.15, 0))
    V.lathe("mt", [(.62, -.05), (.40, .16), (.22, .42), (.13, .62), (.09, .56), (0, .50)], K.pbr("mtr", (.20, .06, .03), .9, bump=.8, bscale=6), None, n=48).location = M
    K.prim("uv_sphere", "gl", K.pbr("mgb", (1, .6, .1), .4, emit=(1, .22, .01), es=2.6), None, loc=M + Vector((0, 0, .55)), scale=(.10, .10, .03))
    K.light("POINT", M + Vector((0, 0, .95)), 30, (1, .25, .04), .1)
    RG = [(K.prim("torus", "rg", K.pbr("rgg", (1, .75, .3), .5, emit=(1, .42, .06), es=1.8), None, major_radius=1., minor_radius=.012, major_segments=140), i / 5) for i in range(5)]
    FT = K.empty("ft", (-3.1, .05, .08))                     # the fort, at the other end of the picture
    w = K.pbr("fow", (.78, .68, .54), .9, bump=.6, bscale=5, col2=(.62, .48, .34), cscale=1.2)
    for q in (-1, 1):
        K.prim("cylinder", "f0", w, FT, loc=(q * .26, 0, .20), radius=.09, depth=.42, vertices=24)
        K.prim("cone", "f1", K.pbr("fro", (.55, .10, .04), .8, bump=.7, bscale=14), FT, loc=(q * .26, 0, .50), radius1=.12, radius2=0, depth=.18, vertices=24)
    K.prim("cube", "f2", w, FT, loc=(0, 0, .14), scale=(.22, .05, .14), size=2)
    SD = Soldier((-3.1, -.45, .08), .0, .62, False)
    DO = [K.prim("uv_sphere", "do", K.pbr("dot", (1, 1, 1), .5, emit=(1, .92, .7), es=1.6), None, loc=(lerp(-2.65, 2.35, i / 20), -.55, .22 + 1.15 * math.sin(PI * i / 20)), scale=(.042,) * 3, segments=16, ring_count=10) for i in range(21)]
    K.light("AREA", (-5, -5, 6), 620, (1, .85, .65), 2, (0, 0, 0))
    K.light("AREA", (5, 4, 5), 260, (.35, .55, 1), 2, (0, 0, 0))

    def anim(t, lt, u):
        for o, p in RG:
            q = (lt * .36 + p) % 1
            r = .3 + 6.4 * q
            o.location, o.scale = M + Vector((0, 0, .20)), (r, r, 1.2 * (1 - q) + .1)
        for i, o in enumerate(DO):
            k = ease(seg(lt, .3 + .06 * (20 - i), .5 + .06 * (20 - i)))
            o.scale = (.042 * k + 1e-4,) * 3
        SD.pose(t, look=(.8, .1), wide=.7, mouth=.5, arms=(2.4, .5), yaw=.6, hop=.05 * abs(math.sin(lt * 8)), blink=lt - 1.)
        cam((lerp(3.6, -1.0, ease(u)), lerp(-3.9, -7.4, ease(u)), lerp(1.7, 4.2, ease(u))), (lerp(2.4, -.30, ease(u)), 0, lerp(.35, .10, u)), 28, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_ear(S, T):
    """He tests it himself, with the biggest ear in the camp."""
    sky(.85)
    ground(9, sand=True)
    TB.sea((.0, .34, .36), z=.0).location = (0, 33, .05)
    b = V.burghi(False)
    HR = K.empty("hn")
    V.lathe("h", [(.05, 0), (.06, .25), (.10, .55), (.20, .85), (.42, 1.08), (.62, 1.18), (.60, 1.19), (.40, 1.10), (.18, .87), (.08, .55), (.04, .25), (.03, .02)], K.pbr("cop", (.80, .32, .10), .3, 1.), HR, n=70)
    K.prim("torus", "h1", K.pbr("gol", (1, .66, .22), .22, 1.), HR, loc=(0, 0, 1.185), major_radius=.61, minor_radius=.022, major_segments=80)
    R = rings(5, "snd2", (1, .85, .55), .55, .05)
    S1 = Soldier((-1.35, .75, 0), .5, 1.3, False)
    for i, x in enumerate((-3.6, 3.9)):
        TB.palm((x, 2.6, 0), 1.7, seed=i + 14)
    TB.day(k=.95, tgt=(0, 0, 1.1))

    def anim(t, lt, u):
        place(b, -.40, 0, 0, .35)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.95, brow=-.8, tilt=.08 + .05 * math.sin(lt * 34), arms=(.7, 1.9), blink=9)
        HR.location, HR.rotation_euler = (-.10, -.02, 1.36), (.12, 1.12 + .02 * math.sin(lt * 30), -.18)
        d = Vector((math.sin(1.12), -.16, math.cos(1.12)))
        for o, p in R:
            q = 1 - (lt * 1.1 + p) % 1
            o.location = Vector((-.10, -.02, 1.36)) + d * (1.15 + 2.0 * q)
            k = (.45 + .55 * q) * (1 if q < .88 else (1 - q) * 8.3) + 1e-4
            o.scale, o.rotation_euler = (k,) * 3, (0, 1.12, -.18)
        S1.pose(t, look=(.8, .2), wide=.8, mouth=.5, arms=(2.5, 2.5), yaw=.2, blink=lt - .6)
        cam((lerp(-1.0, .55, ease(u)), lerp(-3.4, -4.0, u), lerp(.8, 1.35, u)), (.22, 0, lerp(1.28, 1.38, u)), 28, roll=lerp(-.10, .06, u))
        return {}
    return anim


def face_mount(sleepy=True):
    """The mountain itself, with two heavy eyes on its flank and its crater for a mouth."""
    o, h = TB.island(3.5, 3.3, 6.0, (17, 17), 220, 5., 0., .55)
    E = K.empty("fm", (0, 0, 0))
    ey = Z5.eyes(E, .30, .42, -1.32, 1.72)
    lm = K.pbr("fml", (.10, .07, .045), .9, bump=1., bscale=5)
    LD = []
    for q in (-1, 1):
        P = K.empty("fl", (q * .42, -1.32, 1.72), E)
        m = K.prim("uv_sphere", "l", lm, P, scale=(.345, .26, .38), segments=48, ring_count=32)
        for w in m.data.vertices:
            if w.co.z < .02:
                w.co.z = .02
        LD.append((q, P))
    return o, h, E, ey, LD


def s_yawn(S, T):
    """The crater opens like a mouth in the morning."""
    sky(.9)
    TB.sea((.0, .32, .36))
    o, h, E, ey, LD = face_mount()
    rk = K.pbr("lip", (.17, .07, .045), .8, bump=.7, bscale=7)
    LP = K.prim("torus", "lp", rk, None, loc=(0, 0, 2.55), major_radius=.50, minor_radius=.13, major_segments=80, minor_segments=30)
    MG = K.prim("uv_sphere", "mg", K.pbr("mgm2", (.8, .08, .01), .6, emit=(1, .035, .0), es=1.2, col2=(1, .20, .01), cscale=2.5), None, loc=(0, 0, 2.50), scale=(.46, .46, .10), segments=60, ring_count=30)
    SM = puffs(26, "smk", (.62, .56, .55), .75)
    TB.day((-6, -7, 7), 2.2, (0, 0, 1.4))
    r = random.Random(6)
    CL = [(K.prim("ico_sphere", "cl", vapour("cl6", (1, .93, .88), .60), None, subdivisions=4, radius=1.), r.uniform(-5, 5), r.uniform(1, 5), r.uniform(.35, .8)) for _ in range(9)]
    pr = [(r.uniform(-1, 1), r.uniform(-1, 1)) for _ in SM]
    R = rings(3, "snd3", (1, .95, .9), .45, .05)

    def anim(t, lt, u):
        k = ease(seg(lt, .3, 1.5)) * (1 - .55 * ease(seg(lt, 2.6, 3.2)))
        LP.scale = (.80 + .45 * k, .80 + .45 * k, .8 + 1.5 * k)
        LP.location.z = 2.52 + .16 * k
        MG.scale = (.38 + .22 * k, .38 + .22 * k, .10)
        o.scale.z = 1 + .05 * k
        E.location.z = .06 * k
        for q, P in LD:
            P.rotation_euler = (lerp(-.45, -.30, k), 0, 0)
        Z5.look(ey, .2 * math.sin(lt), -.2, .30, 9)
        for (e, p) in ey:
            e.scale.z = lerp(.75, .62, k)
        for (s, p), (a, c) in zip(SM, pr):
            q = (lt * .55 + p) % 1
            s.location = (a * .9 * q + .5 * q, c * .6 * q, 2.7 + 2.0 * q)
            g = (.14 + .50 * q) * (1 - q) ** .5 * (.25 + .75 * k) + 1e-4
            s.scale = (g,) * 3
        for s, p in R:
            q = (lt * .5 + p) % 1
            s.location, s.rotation_euler = (0, 0, 2.8 + 1.8 * q), (0, 0, 0)
            g = (.5 + 1.6 * q) * k * min(1, 5 * (1 - q)) + 1e-4
            s.scale = (g,) * 3
        for s, x, y, z in CL:
            s.location, s.scale = (x + .1 * lt, y, 2.0 + z), (1.1 * z, .7 * z, .26 * z)
        cam((lerp(-2.2, .7, ease(u)), lerp(-9.0, -7.4, u), lerp(1.6, 4.9, ease(u))), (0, 0, lerp(1.9, 2.25, u)), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_when(S, T):
    """The birds know. All of them leave at once."""
    dm = Q.dusk(top=(.05, .03, .12), mid=(.40, .10, .16), low=(1, .36, .10), sun=None, k=.9)
    ground(10, amp=.05)
    o, h = TB.island(4.0, 3.8, 9.0, (26, 26), 200, 1., .35)
    o.location = (1.2, 12, -.2)
    gl = K.light("POINT", (1.2, 11.2, 4.3), 0, (1, .22, .03), .5)
    SM = puffs(24, "smd", (.20, .15, .17), .9)
    b = V.burghi(False)
    H = TB.hat(None, 1.05)
    B = birds(26, 11, 1.1)
    r = random.Random(6)
    pr = [(r.uniform(-1, 1), r.uniform(-1, 1)) for _ in SM]
    for i, x in enumerate((-2.8, 3.6)):
        TB.palm((x, 3.0, 0), 1.8, seed=i + 24)
    TB.day((-3, -4, 4), .45, (0, 0, 1.1))
    K.light("AREA", (3, 5, 3), 380, (1, .36, .12), 2, (0, 0, 1.2))

    def anim(t, lt, u):
        rm = .012 * math.sin(lt * 47) * (.3 + u)
        gl.data.energy = 900 * (.35 + .65 * abs(math.sin(lt * 3.1))) * (.3 + u)
        place(b, -.75, 0, abs(rm), .55)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=.8, brow=-1., tilt=rm * 4, arms=(.8, .8), blink=lt - .6)
        H.location, H.rotation_euler = (-.75, 0, 1.56 + abs(rm)), (.04, rm * 4, 0)
        for (s, p), (a, c) in zip(SM, pr):
            q = (lt * .35 + p) % 1
            s.location = (1.2 + a * 1.3 * q, 12 + c * q, 3.5 + 3.2 * q)
            s.scale = ((.25 + 1.0 * q) * (1 - q) ** .4 + 1e-4,) * 3
        fly(B, t, (lerp(1.6, -2.5, u), lerp(9, 1.5, u), lerp(2.4, 3.3, u)), 0, .42, PI + .35)
        cam((lerp(1.0, -.4, ease(u)), lerp(-3.4, -4.2, u), lerp(1.4, .8, u)), (lerp(-.3, .10, u), 0, lerp(1.35, 1.60, u)), 27, roll=lerp(-.07, .10, u) + rm)
        return {}
    return anim
