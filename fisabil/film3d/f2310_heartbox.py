"""FILM 23, scene 10: a heart in a box.

Lines: (an engine; running steps; a clock) 0 B where is this doctor running to? | 1 Z in the box there is a heart, for a patient who waits | 2 B and why the running? | 3 Z because the heart waits in the box only a few hours | 4 B then let them freeze it! | 5 Z we cannot. The ice will tear it... like the strawberry |
6 B but my groom can! | 7 Z that is why the scientists ask him: how did you do it? | 8 B and what did he answer them? | 9 Z he has not said everything yet | 10 B you mean... a frog may save a human being? | 11 Z perhaps. One day | 12 B I shall order him a bigger cake!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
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
SOURCES = [(3, 3, "Live Science"), (7, 7, "National Park Service"), (11, 11, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .52
    m5 = w(5) + (e(5) - w(5)) * .40
    return [dict(t0=0, f=live(s_run)), dict(t0=w(0) - .3, f=live(s_where)), dict(t0=w(1) - .3, f=live(s_box)), dict(t0=m1, f=live(s_patient)), dict(t0=w(2) - .3, f=live(s_why)), dict(t0=w(3) - .3, f=live(s_hours)), dict(t0=w(4) - .3, f=live(s_freeze)), dict(t0=w(5) - .3, f=live(s_cannot)), dict(t0=m5, f=live(s_berry)),
            dict(t0=w(6) - .3, f=live(s_groom)), dict(t0=w(7) - .3, f=live(s_ask)), dict(t0=w(8) - .3, f=live(s_ear)), dict(t0=w(9) - .3, f=live(s_silent)), dict(t0=w(10) - .3, f=live(s_save)), dict(t0=w(11) - .3, f=live(s_oneday)), dict(t0=w(12) - .3, f=live(s_bigger))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def doctor(loc=(0, 0, 0), rot=0.):
    """A small round doctor: cream coat, green cap, a stethoscope."""
    m = A.Man(loc, rot, (.66, .62, .46), hat=None, beard=(.16, .08, .03), pants=(.035, .15, .10), skin=(.50, .27, .15), glasses=True)
    V.lathe("dc", [(.158, .195), (.166, .23), (.160, .30), (.10, .335), (0, .34)], mat("dcp", (.04, .24, .15), .85), m.H, n=50)
    K.tube("dc", [(-.10, -.05, 1.38), (-.13, -.20, 1.18), (0, -.245, 1.02), (.13, -.20, 1.18), (.10, -.05, 1.38)], .012, X.INK(), m.E)
    K.prim("cylinder", "dc", X.STEEL(), m.E, loc=(0, -.262, 1.00), rot=(PI / 2, 0, 0), radius=.032, depth=.014, vertices=30)
    return m


def carry(D_, HB, t, k=1.):
    """The doctor runs with the box held before the belly."""
    ph = t * 13
    D_.walk(ph, 1.25 * k)
    b = .02 * abs(math.sin(ph)) * k
    D_.arm(-1, (-.22, -.40, .98 + b))
    D_.arm(1, (.22, -.40, .98 + b))
    HB.E.location, HB.E.rotation_euler = (0, -.42, .84 + b), (0, .05 * math.sin(ph) * k, 0)


def splash(n=120, seed=1):
    r = np.random.default_rng(seed).random((n, 5))
    D_ = W.Dots(n, (.72, .80, .52), .5, "spl")

    def set_(t, x, y, sp):
        """Drops thrown up by feet that move with speed sp along -y."""
        f = (t * 2.2 + r[:, 0]) % 1
        a = 6.28 * r[:, 1]
        yy = y + sp * f / 2.2
        D_.set(np.column_stack([x + (r[:, 4] - .5) * .3 + .32 * f * np.cos(a), yy + .22 * f * np.sin(a), .02 + 1.1 * f * (1 - f) * (.3 + .7 * r[:, 2])]), .005 + .008 * r[:, 3])
    return set_


def s_run(S, T):
    """Engines, steps, the clock. Wet asphalt close to the eye; a pair of boots storms through the puddles; the camera flies back before the doctor and rises to the box, in which something glows amber."""
    X.wetfield(1)
    P = X.Plane((-4.2, 9, 0), .5)
    D_ = doctor()
    HB = X.HeartBox(1.15, D_.E)
    sp = splash(150)
    A.key(.75, (0, .2, .9), cool=(.35, 1, .72))
    LR = K.light("AREA", (.8, -2.2, 2.2), 60, (1, .72, .40), 1., (0, 0, 1.))
    LR.visible_glossy = False

    def anim(t, lt, u):
        P.set(t, 1.)
        y = 5.4 - 5.8 * u
        D_.E.location.x, D_.E.location.y = .15 * math.sin(3 * u), y
        carry(D_, HB, t)
        D_.look(.2 * math.sin(lt * 5), .1, 1, .35 + .3 * math.sin(lt * 9))
        HB.set(t, 1 + .3 * math.sin(lt * 3))
        sp(t, D_.E.location.x, y, 3.)
        LR.location.y = y - 2.4
        k = ease(seg(u, .25, .85))
        cam((lerp(.55, -.35, k), y - lerp(1.8, 1.55, k), lerp(.16, 1.20, k)), (.1, y, lerp(.34, 1.10, k)), lerp(22, 26, k), roll=.06 * math.sin(lt * 4))
        return {}
    return anim


def s_where(S, T):
    """Where is this doctor running to? Burghi with a luggage cart, on it the groom's leaf heap with a label; the doctor shoots past; his hat spins, his eyes go once round."""
    X.wetfield(2)
    P = X.Plane((4.4, 10, 0), -.5)
    b = X.burghi(wool=True)
    D_ = doctor()
    HB = X.HeartBox(1.15, D_.E)
    CR = K.empty("cr", (.62, .15, 0))
    K.prim("cube", "cr", X.WALN(), CR, loc=(0, 0, .20), scale=(.34, .26, .025), size=2, bevel=.015)
    for x in (-.25, .25):
        K.prim("torus", "cr", X.INK(), CR, loc=(x, -.24, .08), rot=(PI / 2, 0, 0), major_radius=.06, minor_radius=.022, major_segments=30)
    q = random.Random(2)
    for i in range(26):
        a, r = q.uniform(0, 6.28), q.random() ** .6
        X.leaf(CR, (.26 * r * math.cos(a), .19 * r * math.sin(a), .24 + .14 * (1 - r * r)), .10, (0, 1, 3, 4)[i % 4], rot=(-.6 * r * math.sin(a), .6 * r * math.cos(a), a), seed=i)
    F = X.Frog((.60, -.10, .26), .1, .50)
    A.key(1., (0, .2, 1.1), cool=(.35, 1, .72))

    def anim(t, lt, u):
        P.set(t, .8)
        F.set(ice=1)
        k = seg(u, .02, .40)
        D_.E.location.x, D_.E.location.y = lerp(-2.6, 3.0, k), -.62
        D_.E.rotation_euler.z = PI / 2
        carry(D_, HB, t)
        D_.look(.3, .1, 1, .5)
        HB.set(t)
        h = seg(u, .16, .34)
        bu(T, t, lt, b, -.08, .42, lerp(-.75, .8, ease(seg(u, .10, .34))), z=0, look=(lerp(-.5, .5, seg(u, .1, .34)), -.1), wide=1., brow=.9, tilt=.12 * math.sin(20 * u) * math.exp(-5 * h) * (h > 0), arms=(1.5, 1.3), blink=9)
        cam((lerp(-.7, .55, ease(u)), lerp(-2.25, -2.0, u), lerp(1.25, 1.1, u)), (lerp(-.05, .12, u), .2, lerp(.95, .92, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_box(S, T):
    """In the box there is a heart. The camera hangs over the clear lid, turns with it: the heart on green cloth; breath on the glass, the reflections of passing lamps."""
    X.wetfield(3, k=.6)
    HB = X.HeartBox(2.6)
    HB.E.location = (0, 0, .55)
    d = [K.prim("uv_sphere", "gl", X.CREAM(), None, scale=(.10, .13, .08), segments=30, ring_count=20) for _ in range(2)]
    LM = [K.light("AREA", (0, 0, 3), 0, (1, .70, .36), .5, (0, 0, .8)) for _ in range(2)]
    A.key(.75, (0, 0, .9), cool=(.35, 1, .72))

    def anim(t, lt, u):
        b = .02 * math.sin(lt * 13)
        HB.E.location = (.02 * math.sin(lt * 6), 0, .55 + b)
        HB.E.rotation_euler = (0, .02 * math.sin(lt * 6), lerp(.45, -.10, u))
        HB.set(t, 1.2)
        for i, o in enumerate(d):
            s = 2 * i - 1
            c = HB.E.matrix_basis @ Vector((s * .20, -.02, .12))
            o.location = c
        for i, l in enumerate(LM):
            p = (lt * .8 + .5 * i) % 1
            l.location, l.data.energy = (lerp(-2.5, 2.5, p), .6, 2.4), 60 * math.sin(PI * p)
        cam((lerp(-.45, .10, ease(u)), lerp(-1.35, -1.0, u), lerp(2.0, 1.95, u)), (0, .02, lerp(.95, 1.02, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_patient(S, T):
    """For a patient who waits. A dark room, one amber lamp; at the edge of the bed a small old person in a green blanket looks out through a big window: far off a blinking point comes down from the clouds."""
    K.world((.02, .045, .036), .7)
    H_.gradient((0, 40, -10), (120, 60), [(0, (.03, .06, .04)), (.30, (.45, .20, .04)), (.40, (.14, .19, .08)), (.62, (.03, .12, .085)), (1, (.008, .04, .034))], .9)
    wl = mat("rw", (.10, .17, .11), .9, bump=.2, bscale=6)
    for x, z_, a, h_ in ((-6.6, 4.0, 5.0, 5.0), (6.6, 4.0, 5.0, 5.0), (0, 6.55, 11., 4.0), (0, .15, 1.7, .55)):
        K.prim("cube", "rw", wl, None, loc=(x, 2.2, z_), scale=(a, .08, h_), size=2)
    for x in (-1.6, 0, 1.6):
        K.prim("cube", "rw", X.WALN(), None, loc=(x, 2.15, 1.6), scale=(.035, .05, .95), size=2)
    K.prim("cube", "rw", X.WALN(), None, loc=(0, 2.05, .72), scale=(1.75, .16, .03), size=2, bevel=.01)
    K.prim("cube", "rw", mat("rf", (.13, .085, .035), .4, coat=.4), None, loc=(0, 0, -.03), scale=(5, 3, .03), size=2)
    for i in range(40):
        q = random.Random(i)
        K.prim("cube", "ct", K.pbr("ctw%d" % (i % 3), (.8, .4, .1), .5, emit=(1, .5, .12), es=(.5, 1., 1.5)[i % 3]), None, loc=(q.uniform(-13, 13), 34, q.uniform(-.8, 2.2)), scale=(.10, .02, .13), size=2)
    K.prim("cube", "bd", X.CREAM(), None, loc=(.95, .55, .42), scale=(1.0, .48, .13), size=2, bevel=.09)
    K.prim("cube", "bd", X.WALN(), None, loc=(.95, .55, .24), scale=(1.05, .52, .05), size=2, bevel=.02)
    K.prim("cube", "bd", mat("pil", (.70, .62, .42), .9), None, loc=(1.65, .60, .63), scale=(.26, .34, .10), size=2, bevel=.09)
    M_ = A.Man((.05, .62, -.30), PI - .55, (.12, .30, .16), hat=None, beard=(.42, .40, .30), pants=(.26, .24, .15), skin=(.46, .25, .14))
    K.prim("torus", "bl", mat("blk_", (.52, .24, .05), .95, bump=.8, bscale=20), M_.E, loc=(0, .0, 1.14), scale=(1, .82, 1.4), major_radius=.235, minor_radius=.085, major_segments=60)
    K.prim("uv_sphere", "lp", K.pbr("lps", (.9, .5, .15), .5, emit=(1, .50, .12), es=1.2), None, loc=(-1.35, 1.7, 1.02), scale=(.16, .16, .13), segments=34, ring_count=20)
    K.tube("lp", [(-1.35, 1.7, .74), (-1.35, 1.7, .95)], .025, X.BRASS(), None)
    K.light("POINT", (-1.3, 1.35, 1.15), 34, (1, .58, .22), .15)
    PT = K.prim("uv_sphere", "pt", K.pbr("ptl", (1, .8, .4), .4, emit=(1, .66, .26), es=9.), None, radius=.10, segments=16, ring_count=10)
    PT.visible_shadow = False
    A.key(.45, (0, .5, .9), cool=(.35, 1, .72))

    def anim(t, lt, u):
        PT.location = (lerp(-6.5, 1.0, u), 32, lerp(8.8, 5.2, u))
        PT.scale = (1.3 + .7 * (math.sin(lt * 9) > 0),) * 3
        M_.sit(.44, lt)
        M_.H.rotation_euler = (lerp(-.05, -.16, u), 0, lerp(-.5, .1, u) + .55 - .3)
        M_.arm(-1, (-.16, -.26, .88))
        M_.arm(1, (.16, -.26, .88))
        cam((lerp(1.5, .3, ease(u)), lerp(-2.0, -1.8, u), lerp(1.3, 1.2, u)), (lerp(.05, -.1, u), 1.2, lerp(1.12, 1.25, u)), 21, roll=lerp(.04, -.03, u))
        return {}
    return anim


def s_why(S, T):
    """And why the running? Burghi rolls beside the doctor at full speed, bent forward, scarf like a flag behind him; he asks, the doctor just points with the chin: forward."""
    X.wetfield(5)
    b = X.burghi(wool=True)
    D_ = doctor()
    HB = X.HeartBox(1.15, D_.E)
    sp, s2 = splash(120, 2), splash(90, 3)
    A.key(1., (0, .2, 1.1), cool=(.35, 1, .72))
    P = X.Plane((-4.6, 16, 0), .3)
    LR = K.light("AREA", (.8, -2.2, 2.2), 45, (1, .72, .40), 1., (0, 0, 1.))
    LR.visible_glossy = False

    def anim(t, lt, u):
        P.set(t, 1)
        y = 7 - 6.5 * u
        D_.E.location.x, D_.E.location.y = .52, y
        carry(D_, HB, t)
        D_.H.rotation_euler = (.12 * seg(u, .4, .6), 0, -.5 * seg(u, .3, .45) * (1 - seg(u, .75, .9)))
        D_.look(-.4, 0, 1, .4 + .3 * math.sin(lt * 9))
        HB.set(t)
        g = math.sin(lt * 9)
        bu(T, t, lt, b, -.42 + .04 * g, y + .10 + .15 * math.sin(lt * 2), .28, z=.02 * abs(g), look=(.5, .0), wide=.8, brow=.9, tilt=.07 * g, arms=(1.4 + .5 * g, 1.4 - .5 * g), blink=lt - 1.2)
        b.rotation_euler.x = .22
        sp(t, .52, y, 3.)
        s2(t, -.42, y + .1, 3.)
        LR.location.y = y - 2.4
        cam((lerp(.75, -.65, ease(u)), y - lerp(1.95, 2.15, u), lerp(1.0, 1.3, u)), (.04, y, lerp(1.02, 1.0, u)), 22, roll=.05 * math.sin(lt * 3))
        return {}
    return anim


def s_hours(S, T):
    """Because the heart waits in the box only a few hours. The airfield from above is one enormous clock; its copper hand sweeps over the asphalt like a scythe; tiny, before it, runs the doctor."""
    K.world((.02, .05, .038), 1.)
    H_.gradient((0, 60, -30), (260, 100), [(0, (.02, .05, .035)), (1, (.008, .040, .032))], .8)
    K.mesh("asf", [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], K.pbr("asf2", (.024, .040, .028), .22, coat=1., bump=.3, bscale=3, col2=(.045, .06, .036), cscale=.4), None, smooth=False)
    a, cr = K.pbr("rla", (1, .5, .1), .4, emit=(1, .42, .06), es=2.4), K.pbr("cks", (.72, .64, .40), .4, coat=.5, emit=(.9, .8, .4), es=.10)
    for i in range(60):
        g = 2 * PI * i / 60
        if i % 5 == 0:
            K.prim("cube", "ck", cr, None, loc=(4.7 * math.cos(g), 4.7 * math.sin(g), .012), rot=(0, 0, g), scale=(.42, .10, .012), size=2)
        K.prim("uv_sphere", "ck", a, None, loc=(5.6 * math.cos(g), 5.6 * math.sin(g), .07), radius=.055, segments=16, ring_count=10)
    K.prim("torus", "ck", X.BRASS(), None, loc=(0, 0, .0), major_radius=6.0, minor_radius=.08, major_segments=140)
    HD = K.empty("hd", (0, 0, .30))
    co = X.COPPER()
    K.mesh("hd", [(-.5, -.10, 0), (.3, -.22, 0), (4.9, 0, 0), (.3, .22, 0), (-.5, .10, 0)], [(0, 1, 2, 3, 4)], co, HD, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .10
    H2 = K.empty("h2", (0, 0, .20))
    K.mesh("hd", [(-.4, -.12, 0), (.3, -.26, 0), (3.0, 0, 0), (.3, .26, 0), (-.4, .12, 0)], [(0, 1, 2, 3, 4)], X.WALN(), H2, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .08
    K.prim("cylinder", "hd", X.BRASS(), None, loc=(0, 0, .30), radius=.24, depth=.4, vertices=50, bevel=.05)
    D_ = doctor()
    HB = X.HeartBox(1.15, D_.E)
    A.key(1.5, (0, 0, .5), cool=(.35, 1, .72))
    K.light("AREA", (2, -3, 7), 700, (1, .76, .45), 3., (0, 0, 0)).visible_glossy = False
    LG = K.light("POINT", (0, 0, 1.2), 24, (1, .6, .25), .2)

    def anim(t, lt, u):
        g = lerp(-1.0, -3.0, u)
        HD.rotation_euler.z = g + .62 - .22 * ease(u) + .015 * math.sin(20 * (lt * 2 % 1)) * math.exp(-6 * (lt * 2 % 1))
        H2.rotation_euler.z = 1.9 - .12 * u
        r = 3.7
        x, y = r * math.cos(g), r * math.sin(g)
        D_.E.location.x, D_.E.location.y = x, y
        D_.E.rotation_euler.z = g - PI / 2 + PI / 2
        carry(D_, HB, t)
        D_.look(0, .1, 1, .4)
        HB.set(t)
        LG.location = (x + .3 * math.sin(g), y - .3 * math.cos(g), 1.5)
        cam((lerp(3.4, -.5, ease(u)), lerp(-7.4, -8.2, u), lerp(2.6, 6.0, ease(u))), (lerp(x * .75, 0, ease(u)), lerp(y * .8, -1.0, ease(u)), .4), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_freeze(S, T):
    """Then let them freeze it! Burghi throws the door of a great ice chest open, cold smoke rolls over the edge; proudly he shows the free place between a fish, a cake and his own hat."""
    X.wetfield(7)
    b = X.burghi(wool=True)
    CH = K.empty("ch", (.55, .55, 0))
    gn = K.pbr("chg", (.030, .22, .14), .3, coat=.8)
    K.prim("cube", "ch", gn, CH, loc=(0, 0, .32), scale=(.52, .32, .30), size=2, bevel=.05)
    K.prim("cube", "ch", X.CREAM(), CH, loc=(0, 0, .63), scale=(.50, .30, .012), size=2)
    LD = K.empty("ld", (0, .32, .65), CH)
    K.prim("cube", "ch", gn, LD, loc=(0, -.32, .05), scale=(.52, .32, .05), size=2, bevel=.04)
    F_ = K.prim("uv_sphere", "fsh", K.pbr("fsh", (.24, .36, .20), .3, coat=.8, bump=.6, bscale=20), CH, loc=(-.28, .02, .70), rot=(0, -.9, .3), scale=(.20, .045, .075), segments=40, ring_count=24)
    K.mesh("fsh", [(-.44, .02, .52), (-.40, .04, .50), (-.50, .06, .40)], [(0, 1, 2)], mat("fst_", (.30, .22, .07), .5), CH)
    CK = X.cake((.30, .05, .62), .55, CH, frost=1)
    E8 = X.PUFF(.22)
    SM = [K.prim("uv_sphere", "smk", E8, None, segments=30, ring_count=18) for _ in range(14)]
    for o in SM:
        X.thin(o)
    L_ = K.light("POINT", (.55, .45, .95), 0, (.55, 1, .72), .2)
    A.key(1., (0, .2, 1.1), cool=(.35, 1, .72))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .26))
        LD.rotation_euler.x = -1.75 * k + .10 * math.sin(26 * (u - .26)) * math.exp(-10 * max(0, u - .26)) * (u > .26)
        L_.data.energy = 26 * k
        g = math.sin(lt * 4)
        for i, o in enumerate(SM):
            p = (lt * .45 + i / 14) % 1
            a = i * 2.4
            o.location = (.55 + (.35 + .55 * p) * math.cos(a), .35 + (.1 + .5 * p) * math.sin(a) - .2 * p, lerp(.72, .10, p ** 1.4) + .08 * math.sin(3 * p))
            o.scale = ((.10 + .20 * p) * k + 1e-3, (.10 + .20 * p) * k + 1e-3, (.05 + .08 * p) * k + 1e-3)
        bu(T, t, lt, b, -.42, .38, lerp(.55, .15, seg(u, .4, .6)), z=0, look=(lerp(.5, .0, seg(u, .4, .6)), -.05), wide=.9, brow=1, tilt=.08 * g, arms=(1.4, lerp(1.5, 2.3, k) - .3 * seg(u, .5, .7)), blink=lt - 1.)
        cam((lerp(.75, -.35, ease(u)), lerp(-1.85, -1.95, u), lerp(1.35, 1.2, u)), (lerp(.15, .10, u), .4, lerp(.88, .92, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_cannot(S, T):
    """We cannot. Ziad closes the chest with two fingers, shakes his head; Burghi's arm is still in it."""
    X.wetfield(8)
    P = X.Plane((-5, 13, 0), .5)
    z = X.ziad((0, 0, 0), 0, cap=False)
    HB = X.HeartBox(1.1)
    HB.E.location = (.42, -.10, .72)
    K.prim("cube", "tb", X.WALN(), None, loc=(.42, -.05, .69), scale=(.36, .24, .022), size=2, bevel=.01)
    for x in (-.28, .28):
        K.tube("tb", [(.42 + x, .05, .68), (.42 + x * 1.1, .05, 0)], .022, X.STEEL(), None)
    A.key(1., (0, .2, 1.2), cool=(.35, 1, .72))

    def anim(t, lt, u):
        P.set(t, 1)
        HB.set(t, 1.3)
        g = math.sin(lt * 1.8)
        s = math.sin(lt * 6) * (1 - seg(u, .35, .6))
        z.location, z.rotation_euler = (-.22, .28, 0), (0, 0, .15)
        zi(T, t, z, (.36, -.30, lerp(1.32, 1.14, ease(seg(u, .4, .8))), .0, .1), (-.24, -.28, 1.14 + .015 * g, .2, .4), 1, yaw=.14 * s + .12, pitch=.05, brows=.2, blink=lt - 1.2)
        cam((lerp(-.6, .4, ease(u)), lerp(-1.65, -1.45, u), lerp(1.45, 1.35, u)), (lerp(-.05, .08, u), .2, lerp(1.28, 1.20, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_berry(S, T):
    """The ice will tear it... like the strawberry. On the lid of the box: a frozen strawberry, frost on it, stands like a small monument; it thaws, sags, and runs out through a hundred small cracks, until it is a puddle with a green hat."""
    X.wetfield(9, k=.7)
    K.prim("cylinder", "pl", X.CREAM(), None, loc=(0, 0, .60), radius=.60, depth=.03, vertices=90, bevel=.01)
    K.prim("torus", "pl", X.COPPER(), None, loc=(0, 0, .617), major_radius=.585, minor_radius=.012, major_segments=90)
    K.tube("pl", [(0, 0, .59), (0, 0, 0)], .06, X.WALN(), None)
    BE, sb = X.berry(None, 1.)
    BE.location = (0, -.02, .616)
    HB = X.HeartBox(1.6)
    HB.E.location, HB.E.rotation_euler.z = (.75, 1.1, .40), .3
    A.key(1., (0, 0, .85), cool=(.35, 1, .72))

    def anim(t, lt, u):
        HB.set(t, 1.3)
        sb(ease(seg(u, .15, .80)), t)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.25, -1.10, u), lerp(.95, 1.10, u)), (lerp(.02, .05, u), .05, lerp(.80, .72, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_groom(S, T):
    """But my groom can! Two floodlights cross on him: Burghi lifts the white, stiff frog over his head like a cup; frost falls as glitter; behind him the plane blinks its applause."""
    X.wetfield(10)
    P = X.Plane((0, 9.5, 0), .0, 1.1)
    b = X.burghi(wool=True)
    F = X.Frog((0, 0, 0), .1, .72)
    n = 130
    D_ = W.Dots(n, (.84, .96, .70), 1., "gli")
    r_ = np.random.default_rng(3).random((n, 4))
    for s in (-1, 1):
        K.light("AREA", (s * 2.4, -1.2, 3.2), 150, (1, .82, .5), .4, (0, .2, 1.7)).visible_glossy = False
    A.key(.8, (0, .3, 1.4), cool=(.35, 1, .72))

    def anim(t, lt, u):
        P.set(t, 1, .7 + .7 * (math.sin(lt * 16) > 0))
        F.set(ice=1)
        k = ease(seg(u, .04, .30))
        g = math.sin(lt * 7)
        bu(T, t, lt, b, .0, .40, .08 * g, z=.05 * abs(g) * k, look=(0, lerp(-.1, .45, k)), wide=1., brow=1, tilt=.04 * g, arms=(lerp(1.5, 2.35, k), lerp(1.5, 2.35, k)), blink=9)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_head"].matrix_world @ Vector((0, .0, .53))
        F.E.location = (c.x, c.y, c.z + .30 * math.sin(PI * seg(u, .02, .20)) - .02)
        F.E.rotation_euler.z = .25 * g
        f = (lt * .5 + r_[:, 0]) % 1
        D_.set(np.column_stack([c.x + 1.0 * (r_[:, 1] - .5) * (.4 + f), c.y + .5 * (r_[:, 2] - .5), c.z + .15 - 1.1 * f]), (.003 + .008 * r_[:, 3]) * (.4 + .6 * np.sin(lt * 9 + 40 * r_[:, 3]) ** 2) * k + 1e-6)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.1, -1.8, u), lerp(.75, .95, u)), (0, .35, lerp(1.25, 1.45, k)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def mike(h=.5, a=0., col=0):
    """A microphone on a thin stand that leans to one side."""
    E = K.empty("mk", (0, 0, 0))
    K.tube("mk", [(0, 0, 0), (0, 0, h * .7), (.0, .05, h)], .010, X.STEEL(), E)
    K.prim("cylinder", "mk", X.STEEL(), E, loc=(0, 0, .008), radius=.07, depth=.016, vertices=36)
    K.prim("uv_sphere", "mk", mat("mkf%d" % col, ((.50, .20, .03), (.05, .24, .15), (.56, .44, .12))[col % 3], 1., bump=1.5, bscale=60), E, loc=(0, .08, h + .02), scale=(.036, .048, .036), segments=26, ring_count=18)
    E.rotation_euler.z = a
    return E


def s_ask(S, T):
    """That is why the scientists ask him: how did you do it? A press conference: on a small table the stone-hard groom before five microphones; round him three scientists with notebooks, all bent forward, pencils up."""
    K.world((.03, .055, .040), 1.)
    H_.gradient((0, 26, -8), (80, 40), [(0, (.06, .10, .06)), (.5, (.10, .19, .11)), (1, (.03, .09, .06))], .8)
    K.mesh("fl", [(-12, -6, 0), (12, -6, 0), (12, 20, 0), (-12, 20, 0)], [(0, 1, 2, 3)], K.pbr("flo", (.17, .10, .035), .3, coat=.6, bump=.1, bscale=6), None, smooth=False)
    Q.curtain(-6, 6, 3.4, 4.6, mat("cur", (.035, .19, .12), .85, bump=.2, bscale=14))
    K.prim("cylinder", "tb", X.WALN(), None, loc=(0, 0, .70), radius=.52, depth=.05, vertices=80, bevel=.015)
    K.tube("tb", [(0, 0, .7), (0, 0, 0)], .07, X.WALN(), None)
    F = X.Frog((0, .02, .725), .0, .95)
    for i in range(5):
        a = -.95 + .475 * i
        m = mike(.10 + .02 * (i % 2), a, i)
        m.location = (.36 * math.sin(a), -.36 * math.cos(a) + .02, .725)
    G = [A.Man((-.95, .55, 0), .95, (.62, .56, .38), hat=None, beard=None, glasses=True, skin=(.40, .20, .10), pants=(.05, .16, .10)),
         A.Man((.98, .50, 0), -1.0, (.62, .56, .38), hat=None, beard=(.42, .40, .30), glasses=True, skin=(.62, .38, .24)),
         A.Man((.12, 1.05, 0), .0, (.62, .56, .38), hat="scarf", beard=None, glasses=True, skin=(.52, .29, .17), pants=(.05, .16, .10))]
    NB = []
    for m in G:
        n_ = K.prim("cube", "nb", X.CREAM(), m.E, scale=(.10, .07, .010), size=2)
        p = K.tube("nb", [(0, 0, 0), (0, 0, .13)], .008, X.AMB(), m.E)
        NB.append((n_, p))
    A.key(1.15, (0, .2, 1.1), cool=(.35, 1, .72))
    LF = K.light("AREA", (.5, -1.8, 2.), 0, (1, .92, .7), .3, (0, 0, .9))
    LF.visible_glossy = False

    def anim(t, lt, u):
        F.set(ice=1)
        for i, (m, (n_, p)) in enumerate(zip(G, NB)):
            k = ease(seg(u, .25 + .06 * i, .50 + .06 * i))
            m.E.rotation_euler.x = lerp(.02, .16, k)
            m.H.rotation_euler = (.12 + .10 * k, .10 * math.sin(lt * 1.6 + 2 * i), 0)
            s = math.sin(lt * 16 + i)
            m.arm(-1, (-.14, -.34, 1.02))
            m.arm(1, (.12 + .02 * s, -.36, 1.10 + .01 * s))
            n_.location, n_.rotation_euler = (-.05, -.38, 1.04), (.35, 0, 0)
            p.location, p.rotation_euler = (.12 + .02 * s, -.38, 1.06), (.2, .5, 0)
            m.look(0, -.4, .1 if (lt + i * .7) % 2.3 < .12 else 1., .3 + .2 * s)
        f = (lt * 1.4) % 1
        LF.data.energy = 160 * math.exp(-14 * f) * (u < .8)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.8, -1.5, u), lerp(1.35, 1.12, u)), (0, .25, lerp(1.02, .96, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ear(S, T):
    """And what did he answer them? From behind the frog Burghi's head rises over the table's edge between the microphones, ear first, then one huge eye."""
    X.wetfield(12, k=.7)
    b = X.burghi(wool=True)
    K.prim("cylinder", "tb", X.WALN(), None, loc=(0, -.35, .70), radius=.55, depth=.05, vertices=80, bevel=.015)
    F = X.Frog((.20, -.42, .725), -.55, .80)
    for i, x in enumerate((-.22, -.02, .44)):
        mike(.11 + .02 * i, .4 - .4 * i, i).location = (x, -.72, .725)
    A.key(1., (0, 0, 1.1), cool=(.35, 1, .72))

    def anim(t, lt, u):
        F.set(ice=1)
        k = ease(seg(u, .0, .25))
        q = ease(seg(u, .40, .60))
        bu(T, t, lt, b, lerp(-.45, -.30, q), .38, lerp(1.1, .30, q), z=lerp(-.95, -.28, k), look=(lerp(0, .5, q), -.35), wide=lerp(.3, 1.1, q), brow=.8, tilt=lerp(.45, .16, q), arms=(1.0, lerp(1.2, 2.0, k)), blink=lt - .9)
        cam((lerp(.75, -.1, ease(u)), lerp(-1.75, -1.55, u), lerp(1.02, 1.12, u)), (lerp(.02, -.02, u), -.1, lerp(.98, 1.02, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_silent(S, T):
    """He has not said everything yet. Very near: the white face, the eye like a frosted pearl; a flash runs over the ice; far behind, soft, all wait; a tiny drop of light wanders through the crystals to the mouth... and goes out."""
    X.wetfield(13, k=.55)
    F = X.Frog((0, 0, .02), .55, 2.2)
    K.mesh("tbx", [(-3, -2, .02), (3, -2, .02), (3, 2.4, .02), (-3, 2.4, .02)], [(0, 1, 2, 3)], X.WALN(), None, smooth=False)
    m = mike(.32, .5, 0)
    m.location, m.scale = (-.42, -.95, 0), (1.5,) * 3
    LP = K.light("POINT", (0, 0, .4), 0, (1, .70, .32), .03)
    A.key(.95, (0, 0, .4), cool=(.35, 1, .72))
    LS = K.light("AREA", (-2, -1.6, 1.4), 0, (.75, 1, .8), .25, (0, 0, .3))

    def anim(t, lt, u):
        F.set(ice=1)
        LP.location = (lerp(.45, -.25, u), lerp(-.35, -.75, u), lerp(.62, .34, u))
        LP.data.energy = 5 * math.sin(PI * min(1, u * 1.25)) if u < .8 else 0
        a = seg(u, .15, .75)
        LS.location, LS.data.energy = (lerp(-2.2, 2.2, a), -1.5, 1.4), 70 * math.sin(PI * a)
        cam((lerp(-.95, -.35, ease(u)), lerp(-1.55, -1.75, u), lerp(.55, .42, u)), (lerp(.0, -.05, u), -.25, lerp(.34, .32, u)), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_save(S, T):
    """You mean... a frog may save a human being? In Burghi's head: a hospital room, amber light; the bed with the old patient; at the bedside, in a doctor's coat sleeve cap and with a stethoscope, a frog as big as a dog, very serious, a hand on the patient's pulse."""
    K.world((.03, .055, .040), 1.)
    H_.gradient((0, 26, -8), (80, 40), [(0, (.10, .11, .05)), (.5, (.30, .24, .08)), (1, (.06, .13, .08))], .9)
    K.mesh("fl", [(-12, -6, 0), (12, -6, 0), (12, 20, 0), (-12, 20, 0)], [(0, 1, 2, 3)], K.pbr("flo", (.06, .15, .095), .25, coat=.8), None, smooth=False)
    K.prim("cube", "bd", X.CREAM(), None, loc=(.45, .55, .48), scale=(1.0, .46, .13), size=2, bevel=.09)
    K.prim("cube", "bd", X.STEEL(), None, loc=(.45, .55, .30), scale=(1.05, .48, .03), size=2, bevel=.02)
    for x in (-.55, 1.45):
        K.tube("bd", [(x, .15, 0), (x, .15, .95), (x, .95, .95), (x, .95, 0)], .026, X.BRASS(), None)
    K.prim("cube", "bd", mat("pil", (.70, .62, .42), .9), None, loc=(1.15, .60, .72), rot=(0, -.5, 0), scale=(.26, .34, .09), size=2, bevel=.09)
    K.prim("cube", "bd", mat("dek", (.50, .22, .04), .95, bump=.6, bscale=16), None, loc=(.05, .55, .60), scale=(.66, .47, .09), size=2, bevel=.09)
    M_ = A.Man((.80, .60, -.24), 0, (.12, .30, .16), hat=None, beard=(.42, .40, .30), pants=(.26, .24, .15), skin=(.46, .25, .14))
    F = X.Frog((-.55, -.10, .30), .85, 1.75, bow=True)
    K.prim("cylinder", "st", X.WALN(), None, loc=(-.55, -.05, .15), radius=.46, depth=.30, vertices=60, bevel=.03)
    b = X.burghi(wool=True)
    CP = K.empty("cp", (.03, 0, .068), F.H)
    CP.scale = (.62,) * 3
    V.lathe("cp", [(.105, -.01), (.115, .02), (.11, .07), (.06, .095), (0, .10)], mat("dcp", (.04, .24, .15), .85), CP, n=50)
    A.key(1.25, (0, .2, 1.), cool=(.35, 1, .72))

    def anim(t, lt, u):
        g = math.sin(lt * 2)
        F.set(ice=0, look=(.3, .1), breathe=lt * 3, lid=1 if .5 < u < .54 else 0)
        M_.E.rotation_euler.x = -.10
        M_.sit(.02)
        M_.look(-.8, -.3, 1, .2 + .2 * abs(g))
        M_.H.rotation_euler = (.05, .05 * g, -.7)
        M_.arm(-1, (-.55, -.45, .98 + .04 * g))
        M_.arm(1, (.22, -.26, .92))
        bu(T, t, lt, b, -1.25, .95, .75, z=0, look=(.4, 0), wide=1.1, brow=1, tilt=.05 * g, arms=(1.8, 1.9), blink=lt - 1.3)
        cam((lerp(.85, -.35, ease(u)), lerp(-2.3, -2.05, u), lerp(1.35, 1.2, u)), (lerp(.05, -.12, u), .3, lerp(.88, .92, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_oneday(S, T):
    """Perhaps. One day. The plane rolls, lifts, over the row of lamps, into the last copper line of the sky; small in front from behind: Ziad, Burghi, and on Burghi's hand the frog, all looking after it."""
    X.wetfield(15)
    P = X.Plane((0, 6, 0), PI)
    z = X.ziad((0, 0, 0), 0, cap=False)
    b = X.burghi(wool=True)
    F = X.Frog((0, 0, 0), PI, .55, bow=False)
    sp = splash(160, 5)
    A.key(.75, (0, .4, 1.3), cool=(.35, 1, .72))

    def anim(t, lt, u):
        v = ease(u) if u < .5 else .5 + (u - .5) * 1.4
        up = max(0, u - .28)
        P.E.location = (.35 + .5 * u, 4.2 + 26 * u ** 1.6, 10.5 * up ** 1.45)
        P.E.rotation_euler = (-.26 * seg(u, .22, .40), 0, PI)
        P.set(t, 1, 1.2)
        sp(t, .35, P.E.location.y if up == 0 else -40, -4.)
        z.location, z.rotation_euler = (-.55, .75, 0), (0, 0, PI - .25)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.18, lerp(1.0, 1.50, ease(seg(u, .3, .6))), .1, .3), 1, yaw=lerp(.0, -.35, seg(u, .35, .6)), pitch=-.12 - .1 * u, brows=.6, blink=9)
        bu(T, t, lt, b, .42, .78, PI + .3, z=0, look=(0, .3), wide=.7, brow=.8, tilt=.05 * math.sin(lt * 1.6), arms=(1.9, 1.0), blink=9)
        bpy.context.view_layer.update()
        c = claw(-1)
        F.E.location, F.E.rotation_euler.z = (c.x, c.y, c.z + .05), PI
        F.set(ice=1)
        cam((lerp(.55, -.35, ease(u)), lerp(-1.6, -1.9, u), lerp(1.05, 1.35, u)), (lerp(.1, .15, u), 5, lerp(1.3, 2.3, ease(u))), 21, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_bigger(S, T):
    """I shall order him a bigger cake! Burghi pulls a luggage cart into the picture; on it a cake as high as the plane's door; it leans, leans; he runs to the other side, it leans there."""
    X.wetfield(16)
    P = X.Plane((3.6, 9, 0), -.6)
    b = X.burghi(wool=True)
    CR = K.empty("cr", (0, 0, 0))
    K.prim("cube", "cr", X.STEEL(), CR, loc=(0, 0, .16), scale=(.62, .46, .03), size=2, bevel=.015)
    for x in (-.45, .45):
        K.prim("torus", "cr", X.INK(), CR, loc=(x, -.44, .08), rot=(PI / 2, 0, 0), major_radius=.06, minor_radius=.025, major_segments=30)
    LV = []
    cr, gn, am = K.pbr("bck", (.76, .66, .42), .6, bump=.2, bscale=8, sss=.05), K.pbr("bcg", (.10, .36, .16), .4, coat=.5), K.pbr("bca", (.70, .28, .02), .3, coat=.8)
    zz = .19
    for i in range(7):
        r, h_ = .44 - .052 * i, .24 - .012 * i
        e = K.empty("lv", (0, 0, 0))
        K.prim("cylinder", "bc", cr, e, loc=(0, 0, h_ / 2), radius=r, depth=h_ - .015, vertices=80, bevel=.03)
        for j in range(18):
            a = j * 2 * PI / 18
            K.prim("uv_sphere", "bc", gn if (i + j) % 2 else am, e, loc=((r - .01) * math.cos(a), (r - .01) * math.sin(a), h_ - .015), scale=(.030, .030, .026), segments=18, ring_count=12)
        LV.append((e, h_))
    F = X.Frog((0, 0, 0), 0, .42)
    A.key(1.1, (0, .2, 1.2), cool=(.35, 1, .72))

    def anim(t, lt, u):
        P.set(t, .8)
        k = ease(seg(u, .0, .28))
        cx = lerp(1.9, .42, k)
        CR.location = (cx, .55, 0)
        a = .085 * math.sin(PI * 2.2 * seg(u, .2, 1.)) * (1 + .6 * u) + .05 * (1 - k)
        x, z_, th = cx, .19, 0.
        for e, h_ in LV:
            th += a * .45
            e.location, e.rotation_euler = (x, .55, z_), (0, th, 0)
            x, z_ = x + h_ * math.sin(th), z_ + h_ * math.cos(th)
        F.E.location, F.E.rotation_euler = (x, .55, z_ - .01), (0, th, 0)
        F.set(ice=1)
        g = math.sin(lt * 8)
        bu(T, t, lt, b, lerp(.95, -.42, k), .30, lerp(.7, .55, k), z=0, look=(.5, lerp(0, .6, seg(u, .3, .5))), wide=1., brow=1, tilt=.06 * g, arms=(2.2 + .3 * g, lerp(1.4, 2.4, seg(u, .3, .45))), blink=9)
        cam((lerp(.45, -.5, ease(u)), lerp(-2.3, -2.9, ease(u)), lerp(.70, .90, u)), (lerp(.15, .08, u), .5, lerp(.90, 1.12, ease(u))), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim
