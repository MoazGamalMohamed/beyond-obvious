"""FILM 28, scene 1: the fish in the sink slaps a paper on the counter: her own death certificate, 66 million years old.

Lines: 0 B she is angry, I understand bubbles | 1 Z what does she say? | 2 B she says she lives, and we wrote that she is dead! | 3 Z a death certificate! its date: 66 million years ago | 4 B she looks younger | 5 Z Burghi, this is a coelacanth! we thought they had all died | 6 B a fish of stone in our kitchen sink?! | 7 Z her story began with a heap of fish | 8 B she says: hurry, I have an appointment"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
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
SOURCES = [(3, 3, "NHM"), (5, 5, "NHM")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_slap)), dict(t0=w(0) - .3, f=live(s_angry)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_says)), dict(t0=w(3) - .3, f=live(s_cert)), dict(t0=g(3, .42), f=live(s_pages)),
            dict(t0=w(4) - .3, f=live(s_young)), dict(t0=w(5) - .3, f=live(s_star)), dict(t0=g(5, .52), f=live(s_stone)), dict(t0=w(6) - .3, f=live(s_knock)), dict(t0=w(7) - .3, f=live(s_whirl)), dict(t0=w(8) - .3, f=live(s_late))]


def lady(s=1.45, **k):
    F, act = CO.cola(None, s, glasses=True, **k)

    def f(t, x=.0, y=1.78, z=1.20, yaw=0., up=.50, mouth=0., look=(.6, .1), blink=9., brow=.35, fins=.5, tail=0.):
        """She stands in the sink; yaw 0 = she looks at us, + = to the right of the picture."""
        F.location, F.rotation_euler = (x, y, z + .02 * math.sin(3 * t)), (0, up + .04 * math.sin(2.6 * t), PI / 2 + yaw)
        act(t, .25, fins, mouth, look, blink, tail, brow)
    return F, f


def s_slap(S, T):
    """The tap drips. A fin on a stalk comes out of the water, a wet paper in it, and slaps it on the counter: bang; drops fly. Then two golden eyes behind gold glasses rise over the rim."""
    f = CO.basin()
    F, ld = lady()
    c = CO.cert(w=.36, h=.46)
    q = np.random.default_rng(3).random((90, 4))
    SP = W.Dots(90, (.50, .85, .68), .2, "spl")
    P.key(.35, (0, 1.4, 1.2))

    def anim(t, lt, u):
        h = seg(u, .22, .34)
        f(t, [t - lt + x * max(lt / max(u, 1e-3), .1) for x in (.05, .20, .62)], (.10, 1.72))
        r = ease(seg(u, .55, .85))
        ld(t, .22, 1.78, lerp(.58, 1.20, r), .15, .5, look=(.6, .3), blink=lt - 2.0)
        a = ease(seg(u, .10, .22))
        c.location = (lerp(-.10, -.20, h), lerp(1.62, 1.08, h * h), lerp(lerp(.85, 1.52, a), .875, h * h * h))
        c.rotation_euler = (lerp(-.2, -PI / 2 + .02, h * h), .3 * (1 - h) * math.sin(9 * t), lerp(.5, .18, h))
        j = max(0, u - .34) * 3.2
        b = 2 * PI * q[:, 0]
        SP.set(np.column_stack([-.20 + .75 * j * np.cos(b) * (.3 + q[:, 1]), 1.05 + .55 * j * np.sin(b) * q[:, 1], .90 + 1.5 * j * q[:, 2] - 2.4 * j * j]), .011 * q[:, 3] * (0 < j < .9))
        cam((lerp(.85, -.35, ease(u)), lerp(-.10, .02, u), lerp(1.95, 1.50, u)), (lerp(-.05, .06, u), 1.5, lerp(1.10, 1.12, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_angry(S, T):
    """She is angry, Ziad. And I understand the language of bubbles! Burghi, the brass snorkel over his ear, beside the sink; she blows bubbles in his face, he nods like an interpreter."""
    f = CO.basin()
    F, ld = lady()
    b = CO.burghi()
    BB = CO.Bub(46, .75, .020, .10)
    P.key(.45, (0, 1.2, 1.2))

    def anim(t, lt, u):
        f(t, [t - lt + .7 * i for i in range(int(lt / .7) + 1)], (.18, 1.7))
        ld(t, .24, 1.76, 1.20, -.75, .42, .75 * abs(math.sin(6 * lt)) * (u < .55), (.8, .2), lt - 2.6, .75, 1.)
        BB.set(t, (F.location.x - .42, 1.45, 1.58), 1. if u < .6 else .5)
        bu(T, t, lt, b, -.66, 1.05, lerp(.70, .15, seg(u, .45, .58)), z=.36 + .02 * math.sin(3 * lt), look=(lerp(.9, .1, seg(u, .45, .58)), .1), brow=.4, tilt=.12 * math.sin(2 * lt), arms=(.6 + .2 * math.sin(4 * lt), 1.3 + .3 * math.sin(5 * lt)), blink=lt - 1.4)
        cam((lerp(-.55, .25, u), lerp(-.75, -.45, u), lerp(1.45, 1.62, u)), (lerp(-.20, -.18, u), 1.3, 1.30), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_what(S, T):
    """And what does she say? Ziad bends down to her, eye to eye; she looks him up and down."""
    f = CO.basin()
    F, ld = lady()
    z = P.ziad((-.62, 1.02, 0), .55)
    P.key(.4, (-.2, 1.4, 1.4))

    def anim(t, lt, u):
        f(t, [t - lt], (.2, 1.7))
        ld(t, .26, 1.74, 1.20, -.85, .42, 0, (.7, lerp(-.8, .8, seg(u, .3, .8))), lt - .5, .55)
        zi(T, t, z, (.30, -.34, 1.02, -.6, .5), (-.32, -.30, 1.00, -.4, .5), 1, yaw=.35, pitch=.22, brows=.7, lean=.16, blink=lt - .8)
        cam((lerp(.95, .55, u), lerp(-.35, -.55, u), lerp(1.55, 1.70, u)), (lerp(-.12, -.18, u), 1.35, lerp(1.45, 1.42, u)), 24, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_says(S, T):
    """She says that she lives. And that we wrote that she is dead! Burghi holds the wet paper up beside her; she points at it with her fin, then at herself."""
    f = CO.basin()
    F, ld = lady()
    b = CO.burghi()
    c = CO.cert(w=.40, h=.52)
    BB = CO.Bub(40, .6, .016, .08, 2)
    P.key(.45, (0, 1.2, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .38, .52))
        f(t, [t - lt + .8 * i for i in range(int(lt / .8) + 1)], (.30, 1.7))
        ld(t, .44, 1.76, 1.20, lerp(.1, -.6, k), .46, .7 * abs(math.sin(7 * lt)) * (u < .45), (.6, .1), lt - 1.7, .5, 1.5)
        BB.set(t, (.40, 1.40, 1.58), u < .5)
        bu(T, t, lt, b, -.62, 1.02, .05, z=.36, look=(lerp(.7, -.1, k), .1), wide=.8 * k, brow=-.6 * k, tilt=.10 * math.sin(2.2 * lt), arms=(.5, lerp(.5, 1.6, k)), blink=lt - 2.2)
        c.location = (-.08, .90 + .03 * math.sin(2 * t), lerp(.62, 1.32, k))
        c.rotation_euler = (.06, .10 * math.sin(3 * t), .12 * math.sin(1.7 * t))
        c.scale = (max(.02, k),) * 3
        cam((lerp(.50, -.10, u), lerp(-.80, -.62, u), lerp(1.65, 1.42, u)), (-.08, 1.25, 1.27), 21, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_cert(S, T):
    """This is a death certificate! The paper fills the picture, drops on it like lenses; the camera glides over the word, the little drawn fish, the stamp."""
    P.kitchen(.7, win=1.4)
    P.table(0, .95, .63, .80, cloth=False)
    c = CO.cert(w=.84, h=1.12)
    c.location, c.rotation_euler = (0, .95, .70), (-PI / 2 + .55, 0, 0)
    q = random.Random(4)
    m = K.pbr("c_dro", (.75, .95, .82), .02, coat=1., alpha=.35)
    for i in range(34):
        r = q.uniform(.006, .020)
        K.prim("uv_sphere", "dro", m, c, loc=(q.uniform(-.38, .38), -.016, q.uniform(-.5, .5)), scale=(r, r * .45, r), segments=20, ring_count=14)
    z = P.ziad((.0, 1.95, 0), 0)
    K.light("AREA", (-1.1, .2, 2.1), 30, (1, .80, .46), .5, (0, 1, .8))

    def anim(t, lt, u):
        zi(T, t, z, (.42, -.40, 1.02, -.5, .5), (-.42, -.40, 1.02, -.5, .5), 1, yaw=.06 * math.sin(2 * lt), pitch=.35, brows=.9, lean=.10, blink=lt - .7)
        cam((lerp(-.75, .30, ease(u)), lerp(-.20, -.42, u), lerp(1.42, 1.86, u)), (lerp(-.10, .05, u), lerp(1.05, 1.35, u), lerp(.90, 1.12, u)), 22, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_pages(S, T):
    """And its date... sixty six million years ago! A wall calendar loses its leaves: one, ten, a storm; the kitchen is full of flying pages, Ziad in the middle with his hair full of paper."""
    P.kitchen(.9, win=1.5)
    z = P.ziad((.0, 1.35, 0), 0)
    b = CO.burghi()
    n = 420
    q = np.random.default_rng(8).random((n, 6))
    m = [K.pbr("c_pg%d" % i, c, .8, sss=.2) for i, c in enumerate(((.82, .70, .44), (.70, .52, .26), (.90, .80, .56)))]
    OB = []
    for i in range(n):
        OB.append(K.mesh("pg", [(-.06, 0, -.075), (.06, 0, -.075), (.066, .012, 0), (.06, 0, .075), (-.06, 0, .075), (-.066, .012, 0)], [(0, 1, 2, 5), (5, 2, 3, 4)], m[i % 3], None))
    K.prim("cube", "cal", P.RUST(), None, loc=(-1.05, 2.42, 1.42), scale=(.20, .03, .06), size=2, bevel=.01)
    P.key(.5, (0, 1.4, 1.3))

    def anim(t, lt, u):
        k = seg(u, .0, .5)
        for i, o in enumerate(OB):
            a = q[i]
            f = max(0, lt - 1.6 * a[0] ** .5 + .25) * .75
            g = min(1, f)
            r = .5 + 2.0 * a[1]
            an = 2 * PI * a[2] + f * (1.6 + a[3])
            x, y, zz = r * math.cos(an), 1.4 + .75 * r * math.sin(an), .2 + 2.4 * ((a[4] + .22 * f) % 1)
            o.location = (lerp(-1.05, x, g), lerp(2.36, y if y > -.1 else y + .8, g), lerp(1.30, zz, g))
            o.rotation_euler = (g * 6 * a[5] + f * 3, g * 5 * a[3] + f * 2, f * 2.5)
            o.hide_render = f <= 0
        zi(T, t, z, (.52, -.26, 1.30 + .04 * math.sin(3 * t), -.9, .5), (-.52, -.26, 1.26 + .04 * math.cos(3 * t), -.9, .5), 1, yaw=.4 * math.sin(1.8 * lt), pitch=-.12, brows=.9, lids=.2, blink=lt - 1.6)
        bu(T, t, lt, b, .85, 1.15, -.35, z=.03, look=(.5 * math.sin(5 * lt), .7), wide=1, brow=-.7, arms=(1.3, 1.3), blink=lt - 1.1)
        cam((lerp(-.7, .55, u), lerp(-1.6, -1.95, u), lerp(1.05, 1.55, u)), (lerp(.05, .22, u), 1.4, lerp(1.35, 1.20, u)), 21, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_young(S, T):
    """She looks younger than that. Burghi examines her through a brass lens, an enormous eye; behind it her eye, just as enormous; she bats her lid, flattered."""
    f = CO.basin()
    F, ld = lady(1.75)
    b = CO.burghi()
    L = N.magnifier(None, .85)
    P.key(.45, (0, 1.2, 1.3))

    def anim(t, lt, u):
        f(t, [t - lt], (.2, 1.7))
        ld(t, .34, 1.72, 1.20, -.45, .45, .12, (.7, .1), (lt - .9) if u < .75 else (lt * 1.0 - .9) % .55, .15, .7)
        bu(T, t, lt, b, -.60, .98, .55, z=.40, look=(.8, .0), wide=.6, brow=.6, tilt=-.10, arms=(.7, 1.7), blink=lt - 1.8)
        L.location = (lerp(-.10, .06, ease(u)), 1.05, 1.36 + .02 * math.sin(4 * t))
        L.rotation_euler = (0, .35, .55)
        cam((lerp(.35, -.05, u), lerp(-.55, -.25, u), lerp(1.34, 1.50, u)), (lerp(-.02, .02, u), 1.3, 1.38), 23, roll=lerp(.04, -.08, u))
        return {}
    return anim


def s_star(S, T):
    """Burghi... this is a coelacanth! In the dark, gold light from above: she turns once around herself like a star on a stage, cream spots, fins on stalks, golden eyes."""
    D.deep(.55, "green", 160)
    F, act = CO.cola(None, 2.6)
    K.light("AREA", (-1.6, -.4, 3.2), 120, (1, .80, .44), 1., (0, 2.2, 1.2))
    K.light("AREA", (2.2, .6, .6), 60, (.45, 1, .72), 1., (0, 2.2, 1.2))
    K.light("AREA", (.4, 5.0, 2.6), 90, (1, .66, .24), 1.2, (0, 2.2, 1.2)).visible_camera = False

    def anim(t, lt, u):
        F.location, F.rotation_euler = (.05 * math.sin(t), 2.3, 1.2 + .05 * math.sin(1.7 * t)), (.05 * math.sin(1.3 * t), .06 * math.sin(1.1 * t), lerp(-.55, 1.25, ease(u)))
        act(t, .8, 1, .10, (.4, .1), lt - 1.0, f=1.3)
        cam((lerp(-.9, .3, u), lerp(-1.6, -.9, u), lerp(.75, 1.45, u)), (0, 2.3, 1.2), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_stone(S, T):
    """We thought that they had all died! The same fish in stone on a plinth; a crack, dust, and one by one the stone fins fall off."""
    P.air("nite27", .9, (0, 2, 1))
    O.parquet(-4, 14, 7)
    F, act = CO.cola(None, 2.3, stone=True)
    F.location, F.rotation_euler = (0, 2.2, 1.35), (0, 0, .25)
    act(1.2, .7, 1)
    K.prim("cube", "plq", mat("g_ktg", (.022, .150, .095), .3, coat=.6), None, loc=(0, 2.2, .45), scale=(.95, .40, .45), size=2, bevel=.03)
    K.prim("cube", "plq", O.BRASS(), None, loc=(0, 1.79, .55), scale=(.45, .012, .10), size=2, bevel=.008)
    K.tube("plq", [(0, 2.2, .9), (0, 2.2, 1.15)], .03, O.BRASS(), None)
    q = np.random.default_rng(6).random((220, 4))
    DU = W.Dots(220, (.62, .47, .27), .0, "dus")
    K.light("SPOT", (-1.4, -.6, 3.8), 420, (1, .78, .42), .3, (0, 2.2, 1.2))
    K.light("AREA", (2.4, .4, 1.6), 30, (.6, 1, .78), 1., (0, 2.2, 1.2))

    def anim(t, lt, u):
        h = seg(u, .45, .49)
        F.rotation_euler = (.03 * math.sin(60 * t) * (0 < h < 1), .10 * ease(seg(u, .45, .9)), .25 + .02 * math.sin(50 * t) * (0 < h < 1))
        j = max(0, u - .46) * 1.9
        DU.set(np.column_stack([-1.1 + 2.2 * q[:, 0], 2.0 + .4 * (q[:, 1] - .5), 1.25 + .35 * (q[:, 2] - .5) - 1.6 * j * j * (.4 + q[:, 3])]), (.004 + .016 * q[:, 3] ** 3) * (j > 0))
        cam((lerp(1.0, -.5, u), lerp(-1.4, -1.0, u), lerp(1.0, 1.7, u)), (0, 2.2, 1.25), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_knock(S, T):
    """A fish of stone... in our kitchen sink?! Burghi knocks carefully on her head: tock; she knocks back with her fin on his: ding."""
    f = CO.basin()
    F, ld = lady(1.6)
    b = CO.burghi()
    P.key(.45, (0, 1.2, 1.2))

    def anim(t, lt, u):
        L_ = max(lt / max(u, 1e-3), .1)
        f(t, [t - lt, t - lt + .8 * L_], (.2, 1.7))
        k = seg(u, .74, .82)
        ld(t, lerp(.28, .20, math.sin(PI * k)), lerp(1.74, 1.60, math.sin(PI * k)), 1.20, -.75, .45 - .35 * math.sin(PI * k), .1, (.8, .2), lt - .4 * L_, .8, 1.2)
        r = .10 * math.sin(PI * seg(u, .80, .92))
        bu(T, t, lt, b, -.60 - r, 1.02, lerp(.60, .20, seg(u, .4, .5)), z=.36, look=(.7, .1), wide=1, brow=-.8, tilt=-1.6 * r, arms=(.8, 1.5 + .35 * abs(math.sin(9 * lt)) * (u < .35)), blink=lt - .84 * L_)
        cam((lerp(.60, -.15, u), lerp(-.65, -.52, u), lerp(1.72, 1.46, u)), (-.12, 1.3, 1.30), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_whirl(S, T):
    """Her story began with a heap of fish, in a far country. From above: the water of the sink starts to turn, a whirl, deeper and greener; in it a tiny green ship runs round and round; we fall in."""
    P.air("noon27", .8, (0, 1.5, 0))
    n, m = 160, 90
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    r = np.linspace(.02, 1, m) ** 1.5 * 3.4
    AA, RR = np.meshgrid(a, r)
    o = K.mesh("whl", np.zeros((n * m, 3)), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], K.pbr("c_whl", (.012, .19, .135), .06, coat=1., sss=.1), None)
    TR = N.trawler((0, 0, 0), .085)
    q = np.random.default_rng(2).random((500, 3))
    FO = W.Dots(500, (.82, .88, .66), .1, "foa")
    K.light("AREA", (-3, -2, 5), 260, (1, .80, .46), 1.5, (0, 0, 0))

    def anim(t, lt, u):
        H = lambda rr, aa: -2.4 * ease(seg(u, -.3, .55)) * np.exp(-1.05 * rr) + .035 * np.sin(3 * aa + 7 * np.log(rr + .15) + 7 * lt) * np.minimum(1, rr)
        A.put(o, np.stack([RR * np.cos(AA), RR * np.sin(AA), H(RR, AA)], -1).reshape(-1, 3))
        an, rr = 1.2 + 2.6 * lt, lerp(2.0, .75, ease(u))
        TR.location = (rr * math.cos(an), rr * math.sin(an), float(H(np.array(rr), np.array(an))) - .01)
        TR.rotation_euler = (.35, 0, an + PI / 2)
        f = q[:, 0] ** .6 * 3
        b = 2 * PI * q[:, 1] + 3.2 * lt / (.35 + f) - 3 * np.log(f + .1)
        FO.set(np.column_stack([f * np.cos(b), f * np.sin(b), H(f, b) + .012]), .006 + .016 * q[:, 2] ** 2)
        k = ease(seg(u, .35, 1))
        cam((lerp(1.6, .15, k), lerp(-2.6, -.25, k), lerp(3.0, .85, k)), (0, 0, lerp(-.4, -2.2, k)), 22, roll=lerp(-.2, 1.1, u))
        return {}
    return anim


def s_late(S, T):
    """She says: hurry up, I have an appointment! She taps with her fin on the counter; water slaps over the rim on Burghi's face; he wipes his beak."""
    f = CO.basin()
    F, ld = lady(1.6)
    b = CO.burghi()
    q = np.random.default_rng(5).random((120, 4))
    SP = W.Dots(120, (.50, .85, .68), .2, "spl")
    P.key(.45, (0, 1.2, 1.2))

    def anim(t, lt, u):
        L_ = max(lt / max(u, 1e-3), .1)
        k = seg(u, .62, .74)
        f(t, [t - lt + x * L_ for x in (0, .2, .4, .62)], (.1, 1.7))
        ld(t, .30, 1.70, 1.22, lerp(-.2, -.8, seg(u, .5, .6)), .42 - .25 * math.sin(PI * k), .8 * abs(math.sin(8 * lt)) * (u < .5), (.6, .1), lt - .55 * L_, .9, 2., tail=math.sin(PI * k))
        j = max(0, u - .64) * 3.4
        SP.set(np.column_stack([.10 - .95 * j * (.4 + .8 * q[:, 0]), 1.60 - .8 * j * q[:, 1], 1.10 + 1.7 * j * q[:, 2] - 2.2 * j * j]), .018 * q[:, 3] * (0 < j < .9))
        h = seg(u, .70, .78)
        bu(T, t, lt, b, -.64, 1.00, .15, z=.36, look=(lerp(.6, 0, h), 0), wide=.3, brow=lerp(.6, -.8, h), tilt=.10 * math.sin(3 * lt), arms=(lerp(1.4, .6, h), lerp(1.0, .6, h)), blink=(lt - .70 * L_) * .35 if u > .7 else 9)
        cam((lerp(-.35, .20, u), lerp(-.72, -.50, u), lerp(1.40, 1.58, u)), (-.14, 1.25, 1.27), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim
