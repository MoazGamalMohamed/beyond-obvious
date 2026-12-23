"""FILM 13, scene 11: the forgotten jar.

Lines: 0 B and who uncovered her secret? A great scientist? | 1 Z a student and his friend. And a jar of glass that the student forgot | 2 B forgot it?! I forget every day and have discovered nothing! | 3 Z they left small jellyfish in it. Then they came back after some days |
(he lifts the jar into the sun: the floor is a small garden) 4 B and where are the jellyfish? Did somebody steal them? | 5 Z on the bottom. All of them had become children | 6 B and did people believe them? | 7 Z a great professor came, and believed nothing | 8 B and what did they do? |
9 Z they pinched a jellyfish in front of him. And it went back to being a child before his eyes! | 10 Z even after that, a big magazine refused their paper | 11 B what a magazine! It missed the most beautiful news in the sea!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import f1215_ponds as Pd
    import grove as G
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "The Biologist"), (5, 5, "The Biologist"), (7, 7, "The Biologist"), (9, 10, "The Biologist")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_statue)), dict(t0=w(1) - .3, f=live(s_jar)), dict(t0=w(2) - .3, f=live(s_forget)), dict(t0=w(3) - .3, f=live(s_days)), dict(t0=T.we(3) + .3, f=live(s_lift)), dict(t0=w(4) - .3, f=live(s_stolen)), dict(t0=w(5) - .3, f=live(s_garden)),
            dict(t0=w(6) - .3, f=live(s_believe)), dict(t0=w(7) - .3, f=live(s_prof)), dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_pinch)), dict(t0=w(10) - .3, f=live(s_refuse)), dict(t0=w(11) - .3, f=live(s_news))]


def lab(k=1., sun=True, y=2.2):
    """The laboratory by the sea in summer: green wall, a wide window with the bay in it, a long wooden bench, glass on the shelves. Returns (sun light, sky plane)."""
    K.world((.060, .060, .036), 1)
    wall = Q.mat("lbw", (.12, .34, .24), .85, bump=.15, bscale=12)
    for loc, s in (((-3.75, y, 2.4), (2.55, .06, 2.5)), ((3.75, y, 2.4), (2.55, .06, 2.5)), ((0, y, .45), (1.3, .05, .55)), ((0, y, 3.65), (1.3, .05, 1.25))):
        Q.box(loc, s, wall, bev=0)
    fr = Q.mat("lbf", (.86, .70, .42), .6)
    for x in (-1.22, 0, 1.22):
        Q.box((x, y - .05, 1.7), (.035 if x == 0 else .06, .05, .72), fr, bev=.006)
    for z in (1.0, 2.42):
        Q.box((0, y - .08, z), (1.32, .10, .045), fr, bev=.006)
    K.prim("plane", "lfl", Q.mat("lfl", (.42, .20, .07), .5, bump=.3, bscale=5, col2=(.30, .13, .04), cscale=2, coat=.2), None, loc=(0, 0, 0), size=14)
    G.H_.gradient((0, 49, -2), (120, 46), [(0, (.75, .50, .16)), (.10, (.95, .62, .20)), (.26, (.40, .62, .48)), (.6, (.06, .36, .42)), (1, (.03, .26, .34))], 1.)
    sea = K.prim("plane", "bay", K.pbr("bay", (.02, .26, .26), .12, coat=1., bump=.9, bscale=1.4), None, loc=(0, 26, .2), size=48)
    for i, (x, r, h) in enumerate(((-7, 5, 2.4), (8, 6, 3.2))):
        K.prim("uv_sphere", "hil", Q.mat("hil", (.16, .28, .07), .9, bump=.6, bscale=2), None, loc=(x, 32, 0), scale=(r, 3, h), segments=50, ring_count=30)
    for z in (1.55, 2.15):
        for s in (-1, 1):
            Q.box((s * 2.35, y - .22, z), (.78, .16, .022), fr, bev=.004)
            for i in range(5):
                c = ((.95, .46, .06), (.06, .44, .34), (.70, .12, .03), (.72, .62, .10))[(i + int(z * 3)) % 4]
                h = .16 + .05 * ((i * 3) % 4)
                V.lathe("btl", [(0, 0), (.065, 0), (.07, .02), (.07, h * .6), (.025, h * .8), (.025, h), (.033, h + .01)], K.pbr("bt%.2f" % c[0], c, .06, coat=1., alpha=.72, emit=c, es=.06), None, n=36).location = (s * 2.35 - .58 + .29 * i, y - .24, z + .022)
    S_ = K.light("SUN", (3.2, 9, 6.2), 3.0 * k if sun else 0, (1, .80, .48), .03, (0, 0, .8))
    K.light("AREA", (-2.2, -3.2, 3.0), 130 * k, (1, .84, .58), 1.8, (0, 0, 1)).visible_glossy = False
    K.light("AREA", (0, 1.9, 1.75), 90 * k, (.75, 1, .85), 1.3, (0, -2, .9)).visible_glossy = False
    return S_


def bench(y=0., z=.86, w=1.9):
    m = Q.mat("wbn", (.36, .16, .05), .6, bump=.5, bscale=6)
    Q.box((0, y, z - .035), (w, .40, .035), m, bev=.008)
    for x in (-w + .15, w - .15):
        for d in (-.3, .3):
            Q.box((x, y + d, (z - .07) / 2), (.04, .04, (z - .07) / 2), m, bev=.004)


def talk(F, t, T, on=False, **k):
    F.pose(t, talk=T.amp(t, "Z") if on else 0, **k)


def s_statue(S, T):
    """Who uncovered her secret? A great scientist? In the club stands a monument under a cloth, twice as high as he is; Burghi salutes, pulls the cloth with a flourish: on the great column stands a small empty jar."""
    bb = Q.hall(.95, 3.6, window=True, xs=(-3.6, -2.1, 2.1, 3.6))
    V.lathe("mon", [(0, 0), (.50, 0), (.50, .10), (.40, .14), (.32, .20), (.30, 1.20), (.36, 1.28), (.42, 1.32), (.42, 1.40), (0, 1.40)], Q.MARB(), None, n=70).location = (.65, .4, 0)
    J = Q.jar((.65, .4, 1.40), .62)
    b = Q.burghi()
    n, m = 90, 40
    CL = K.mesh("clo", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], Q.mat("clo", (.62, .30, .03), .8, bump=.2, bscale=40))
    CL.modifiers.new("t", "SOLIDIFY").thickness = .012
    SP = K.light("SPOT", (.6, -1.2, 4.6), 0, (1, .84, .54), .1, (.65, .4, 1.6), None, 16)
    SP.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .60, .82))
        X = []
        for j in range(m):
            q = j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                r = lerp(.05, .62, q ** .55) * (1 + .13 * q * math.sin(a * 9 + 2 * math.sin(a * 2)))
                p = Vector((.65 + r * math.cos(a), .4 + r * math.sin(a), 2.55 - 2.5 * q ** 1.15 + .10 * math.sin(a * 2) * (1 - q)))
                e = Vector((-.55 + .9 * (p.x - .65) - .5 * q, -.75 + .4 * (p.y - .4), .55 * (1 - q) + .10 + .09 * math.sin(a * 5 + q * 8)))
                f = min(1, max(0, k * 1.5 - .5 * q))
                X += tuple(p.lerp(e, f) + Vector((0, 0, .5 * math.sin(PI * f))))
        CL.data.vertices.foreach_set("co", X)
        CL.data.update()
        SP.data.energy = 330 * seg(u, .72, .85)
        s = seg(u, .1, .2) * (1 - seg(u, .5, .56))
        bu(T, t, lt, b, -.70, -.25, .75 - .5 * s, look=(.7, .7), wide=.4 + .6 * seg(u, .8, .86), brow=.5, nod=-.10, arms=(lerp(.8, 2.75, s), lerp(1.4, 2.3, seg(u, .54, .6)) - 1.2 * k), blink=lt - .7)
        cam((lerp(-1.3, .6, u), lerp(-4.3, -4.8, u), lerp(.9, 1.6, u)), (.08, 0, 1.38), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_jar(S, T):
    """A student and his friend, and a jar the student forgot. Summer holidays: both grab their bags; the student puts the jar down on the bench 'for a moment'; the friend pulls him out; the jar stays alone in the sun."""
    lab()
    bench(.35)
    F, P = Q.folk("student", (.2, -.45, 0), .5), Q.folk("pal", (1.5, -.5, 0), -.5)
    J = Q.jar((0, .22, .86), .72)
    JL = [Pd.Jelly(.045) for _ in range(4)]

    def anim(t, lt, u):
        k = ease(seg(u, .40, .78))
        F.R.location = (lerp(.42, 3.4, k), -.42, .03 * abs(math.sin(lt * 9)) * (0 < k < 1))
        F.R.rotation_euler.z = lerp(2.6, 1.45, seg(u, .36, .44))
        P.R.location = (lerp(1.45, 4.2, k), -.45, .03 * abs(math.sin(lt * 9 + 1)) * (0 < k < 1))
        P.R.rotation_euler.z = lerp(-.7, 1.4, seg(u, .38, .46))
        h = 1 - ease(seg(u, .22, .34))
        F.pose(t, look=(.3, 0), wide=.3, brow=.3, a=(.18, -.40, .98) if h > .02 else None, b=(-.12, -.42, .98) if h > .02 else None, blink=lt - .8)
        P.pose(t, look=(-.6, 0), wide=.4, brow=.4, a=None, b=(-.42, -.34, .95 + .12 * math.sin(lt * 12)) if u < .5 else (.1, -.5, .9), blink=lt - 1.4)
        J.location = (lerp(0, .18, h), lerp(.12, .04, h), .86 + .16 * h)
        for i, o in enumerate(JL):
            o.set(t + i, None, 0)
            o.E.location = J.location + Vector((.07 * math.cos(i * 1.7 + lt * .5), .07 * math.sin(i * 1.7 + lt * .5), .12 + .045 * i + .012 * math.sin(lt * 3 + i)))
        cam((lerp(1.0, -.5, u), lerp(-3.9, -2.7, ease(u)), lerp(1.5, 1.25, u)), (lerp(.45, .02, ease(u)), 0, lerp(1.12, 1.08, u)), 31, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_forget(S, T):
    """I forget every day and have discovered nothing! He searches for his hat: under the carpet, in the pot, behind the clam; it is on his head. Around him a hill of forgotten umbrellas, keys and one left shoe."""
    bb = Q.hall(1., 3.2, xs=(-3., 3.))
    b = Q.burghi()
    q = random.Random(5)
    co = [(.75, .13, .03), (.92, .52, .06), (.08, .36, .28)]
    for i in range(9):
        E = K.empty("um", (1.05 + q.uniform(-.55, .6), .55 + q.uniform(-.2, .5), .12 + .05 * i))
        E.rotation_euler = (q.uniform(1.2, 1.9), q.uniform(-.7, .7), q.uniform(-1.5, 1.5))
        V.lathe("um", [(.012, .42), (.05, .30), (.085, 0), (.03, -.02), (0, -.02)], Q.mat("umc%d" % (i % 3), co[i % 3], .8, bump=.2, bscale=30), E, n=24, wave=.10)
        K.tube("um", [(0, 0, 0), (0, 0, -.34), (.05, 0, -.40), (.09, 0, -.33)], .012, Q.GOLD(), E)
    for i in range(12):
        E = K.empty("ky", (1.0 + q.uniform(-.7, .7), .1 + q.uniform(-.4, .3), .03 + .02 * (i % 3)))
        E.rotation_euler = (PI / 2 + q.uniform(-.2, .2), 0, q.uniform(0, 6))
        K.prim("torus", "ky", Q.GOLD(), E, rot=(PI / 2, 0, 0), major_radius=.045, minor_radius=.011)
        K.prim("cylinder", "ky", Q.GOLD(), E, loc=(0, 0, -.11), radius=.010, depth=.14, vertices=12)
        Q.box((.025, 0, -.16), (.022, .008, .014), Q.GOLD(), E, bev=0)
    K.prim("uv_sphere", "sho", Q.mat("sho", (.34, .13, .03), .4, coat=.6), None, loc=(.42, -.42, .07), scale=(.09, .19, .07), segments=30, ring_count=18)
    RG = Q.box((-1.35, -.15, .02), (.5, .5, .012), Q.VELV(), bev=.004)

    def anim(t, lt, u):
        bb(t)
        a = ease(seg(u, .05, .30)) * (1 - seg(u, .32, .40))
        c = ease(seg(u, .62, .72))
        RG.rotation_euler.y = .55 * a
        RG.location.z = .02 + .25 * a
        bu(T, t, lt, b, lerp(-.55, -.25, seg(u, .4, .6)), 0, lerp(-.8, .15, seg(u, .32, .5)), look=(-.6 * (1 - c) + .5 * math.sin(lt * 5) * (.4 < u < .62), lerp(-.8, .9, c)), wide=lerp(.3, 1, c), brow=lerp(-.4, .8, c), nod=.24 * a, arms=(lerp(1.6, 2.8, c), lerp(1.2, 2.8, c)), blink=lt - 1.7)
        cam((lerp(-1.2, .6, u), lerp(-3.8, -3.4, u), 1.4), (.12, 0, .95), 30, roll=lerp(.04, -.05, u))
        return {}
    return anim


def s_days(S, T):
    """They left small jellyfish in it, and came back after some days. The jar before the window: sun and moon race over the bay, light and shadow chase over the bench; in the jar the bells sink, slower and slower; dust, a spider's thread, then the door opens."""
    SN = lab()
    bench(.35)
    J = Q.jar((0, .15, .86), 1.25)
    JL = [Pd.Jelly(.075) for _ in range(5)]
    PL = [Pd.Polyp((.15 * math.cos(i * 1.3), .15 + .13 * math.sin(i * 1.3), .885), .001) for i in range(5)]
    B = K.prim("uv_sphere", "snn", Q.LAMP(6), None, radius=1.1, segments=40, ring_count=24)
    M = K.prim("uv_sphere", "moo", K.pbr("moo", (.9, .9, .7), .8, emit=(.9, .92, .7), es=1.6), None, radius=.9, segments=40, ring_count=24)
    F, P = Q.folk("student", (0, 0, 0), .5), Q.folk("pal", (0, 0, 0), .5)

    def anim(t, lt, u):
        d = seg(u, .05, .72) * 3.0
        a = 2 * PI * d
        day = .5 + .5 * math.cos(a)
        SN.data.energy = 3.0 * day ** 1.5 + .05
        SN.rotation_euler = (Vector((0, 0, .8)) - Vector((6 * math.sin(a), 9, 2.5 + 4 * day))).to_track_quat("-Z", "Y").to_euler()
        B.location = (13 * math.sin(a), 38, -4 + 13 * math.cos(a))
        M.location = (-13 * math.sin(a), 38, -4 - 13 * math.cos(a))
        for i, (o, p) in enumerate(zip(JL, PL)):
            k = ease(seg(u, .15 + .05 * i, .60 + .04 * i))
            o.set(t + i, None, .9 * k)
            o.E.scale = (max(1e-3, .075 * (1 - seg(k, .85, 1))),) * 3
            o.E.location = (.12 * math.cos(i * 1.3 + lt * (1 - k)), .15 + .10 * math.sin(i * 1.3 + lt * (1 - k)), lerp(1.06 + .055 * i, .92, k))
            p.set(t)
            p.E.scale = (max(1e-3, .17 * ease(seg(k, .85, 1))),) * 3
        e = ease(seg(u, .74, .96))
        for f, x, s in ((F, .85, 0), (P, 1.45, 1)):
            f.R.location = (lerp(3.6, x, e), .95 + .1 * s, .03 * abs(math.sin(lt * 9 + s)) * (0 < e < 1))
            f.R.rotation_euler.z = lerp(-1.4, -.5, seg(e, .7, 1))
            f.pose(t, look=(-.6, -.2), wide=.7, brow=.5, blink=lt - 9)
        cam((lerp(-.9, .5, u), lerp(-2.5, -2.9, u), lerp(1.25, 1.45, u)), (lerp(0, .22, ease(seg(u, .7, 1))), 0, 1.20), 30, roll=lerp(.03, -.03, u))
        return {}
    return anim


def s_lift(S, T):
    """He lifts the jar into the sun. From below: two hands, the jar against the bright window; no bell swims in it; on the glass floor stands a small golden garden."""
    lab(1.1)
    F = Q.folk("student", (0, .55, 0), 0)
    J = Q.jar((0, 0, 0), .95)
    PL = [Pd.Polyp((.14 * (i % 4) - .21 + .04 * (i // 4), .11 * (i // 4) - .10, .02), .17 + .03 * (i % 3), J) for i in range(11)]

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        z = lerp(.95, 1.32, k)
        J.location, J.rotation_euler = (0, .02, z), (.12 * k, .10 * math.sin(lt * 1.6), lt * .4)
        for i, p in enumerate(PL):
            p.set(t + i)
        F.pose(t, look=(0, .3 * k), wide=1., brow=.8, nod=-.06, a=(.25, -.48, z + .14), b=(-.25, -.48, z + .14), blink=lt - 1.5)
        F.H.location.z = .99
        cam((lerp(-.8, .4, u), lerp(-2.6, -1.9, ease(u)), lerp(1.0, 1.25, u)), (0, 0, lerp(1.2, 1.50, k)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_stolen(S, T):
    """Where are the jellyfish? Did somebody steal them? His face through the jar, wide as a melon; one eye right, one left; he looks for the thief in the lid."""
    lab()
    bench(.0, .86, 1.5)
    J = Q.jar((0, -.1, .86), 1.35)
    PL = [Pd.Polyp((.13 * (i % 4) - .20 + .04 * (i // 4), .10 * (i // 4) - .10, .02), .15 + .03 * (i % 3), J) for i in range(9)]
    b = Q.burghi()

    def anim(t, lt, u):
        for i, p in enumerate(PL):
            p.set(t + i)
        k = ease(seg(u, .35, .6))
        x = lerp(-.02, .62, k)
        bu(T, t, lt, b, x, lerp(.62, .55, k), -.35 * k, z=.05, look=(-.7 * k + .5 * math.sin(lt * 3) * (1 - k), -.5), wide=.8, brow=-.3, tilt=.2 * math.sin(lt * 2.4) * (1 - k) - .22 * k, arms=(1.2, 1.6), blink=lt - 1.3)
        cam((lerp(-.7, .4, u), lerp(-2.7, -2.4, u), lerp(1.3, 1.45, u)), (lerp(0, .20, u), 0, 1.22), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_garden(S, T):
    """On the bottom. All of them had become children. We are inside the jar, as small as they are: a golden grove on a glass floor, crowns opening and closing, sunbeams, the student's huge eye outside the glass."""
    K.world((.05, .085, .060), 1)
    G.H_.gradient((0, 40, -30), (220, 90), [(0, (.05, .20, .14)), (.35, (.18, .46, .30)), (.62, (.62, .66, .28)), (1, (.95, .70, .25))], 1.)
    K.prim("plane", "gfl", K.pbr("gfl", (.05, .24, .18), .08, coat=1., bump=.2, bscale=2), None, size=30)
    q = random.Random(8)
    PL = []
    for i in range(24):
        x, y = q.uniform(-3.2, 3.2), q.uniform(-.2, 5)
        if abs(x) < .45 and y < 1.2:
            x += .9
        PL.append(Pd.Polyp((x, y, 0), q.uniform(1.4, 2.6)))
    E = Q.eyeball(None, (1.2, 9.5, 3.0), 2.3, (.30, .16, .03))
    for i in range(4):
        L = K.light("SPOT", (-4 + 2.6 * i, 3 + i, 8), 420, (1, .82, .46), .1, (-1.6 + 1.2 * i, 1.2, 0), None, 16)
        L.visible_glossy = False
    K.light("AREA", (-2.5, -3, 3), 170, (1, .84, .55), 1.4, (0, .6, .8)).visible_glossy = False
    bb = Q.bubbles(50, ((-3, 3), (-1, 4), (0, 4)), 3, .5)

    def anim(t, lt, u):
        bb(t)
        for i, p in enumerate(PL):
            p.set(t * 1.2 + i)
            p.E.rotation_euler = (.05 * math.sin(lt + i), .08 * math.sin(lt * 1.3 + i * 2), i)
        cam((lerp(-1.3, .8, ease(u)), lerp(-3.0, -1.7, u), lerp(.55, 1.25, u)), (lerp(.2, -.1, u), 2, lerp(1.1, 1.2, u)), 34, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_believe(S, T):
    """Did people believe them? The student holds up his jar on a box in the market of the learned; in front of him a row of backs; one after the other turns round to us, shakes the head and walks off."""
    lab(.95)
    Q.box((0, .95, .16), (.55, .30, .16), Q.mat("wbn", (.36, .16, .05), .6, bump=.5, bscale=6), bev=.01)
    F = Q.folk("student", (0, .95, .32), 0)
    J = Q.jar((0, 0, 0), .45)
    PP = [Q.folk(k, (x, y, 0), PI) for k, x, y in (("pal", -1.25, -.35), ("mail", -.45, -.55), ("lamp", .45, -.55), ("prof", 1.25, -.35))]

    def anim(t, lt, u):
        F.pose(t, look=(.4 * math.sin(lt * 2), -.3), wide=.5, brow=.9, a=(.20, -.40, .98), b=(-.20, -.40, .98), blink=lt - 1.1)
        J.location = (0, .52, 1.12 + .02 * math.sin(lt * 5))
        for i, f in enumerate(PP):
            t0 = .18 + .13 * (1, 0, 3, 2)[i]
            k = ease(seg(u, t0, t0 + .10))
            g = seg(u, t0 + .22, 1.2)
            d = -1 if i < 2 else 1
            f.R.rotation_euler.z = PI * (1 - k) + d * 1.2 * ease(seg(g, 0, .15))
            f.R.location.x = (-1.25, -.45, .45, 1.25)[i] + d * 1.7 * g
            f.R.location.z = .03 * abs(math.sin(lt * 9 + i)) * (g > 0)
            f.pose(t, look=(0, .1), brow=-.8, yaw=.35 * math.sin(lt * 9) * k * (g < .1), a=(.10, -.30, .72) if k > .3 else None, b=(-.08, -.32, .66) if k > .3 else None, blink=lt - 1 - .3 * i)
        cam((lerp(.9, -.5, u), lerp(-3.9, -4.3, u), lerp(1.1, 1.5, u)), (0, 0, 1.12), 30, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_prof(S, T):
    """A great professor came, and believed nothing. From the height of a jar: a mountain in brown cloth, arms crossed; he bends down, the monocle grows until it fills half the picture, and he says no with his moustache."""
    lab()
    bench(-.55, .62, 1.6)
    F = Q.folk("prof", (0, .35, 0), 0, 1.35)
    J = Q.jar((.62, -.55, .62), .62)
    PL = [Pd.Polyp((.11 * (i % 3) - .11, .11 * (i // 3) - .05, .02), .16, J) for i in range(5)]

    def anim(t, lt, u):
        k = ease(seg(u, .30, .62))
        for i, p in enumerate(PL):
            p.set(t + i)
        s = math.sin(lt * 7) * seg(u, .64, .70)
        F.pose(t, look=(lerp(0, .5, k), -.6), brow=-1., wide=.1, lean=.30 * k, nod=.12 * k, yaw=-.10 * k + .16 * s, tilt=.05 * s, a=(.12, -.34, .70), b=(-.10, -.36, .64), blink=lt - 1.4)
        F.mono.scale = (1 + .55 * k,) * 3
        cam((lerp(-.7, .5, u), lerp(-3.2, -2.5, ease(u)), lerp(.85, 1.1, u)), (.08, 0, lerp(1.25, 1.35, u)), 33, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_what(S, T):
    """What did they do? He sits in the front row of the lab with a paper bag of dried algae, chewing faster and faster, does not take his eyes off the stage."""
    lab(.9)
    b = Q.burghi()
    P, F = Q.folk("pal", (-1.15, .75, 0), .2, 1.), Q.folk("mail", (1.15, .8, 0), -.2, 1.)
    BG = K.empty("bag", (0, 0, 0))
    V.lathe("bg", [(0, 0), (.12, 0), (.125, .02), (.14, .25), (.15, .27)], Q.mat("bgp", (.72, .48, .20), .9, bump=.3, bscale=20), BG, n=36, wave=.06).modifiers.new("t", "SOLIDIFY").thickness = .006
    q = random.Random(3)
    for i in range(16):
        o = Q.box((q.uniform(-.09, .09), q.uniform(-.08, .08), .27 + q.uniform(0, .06)), (.045, .004, .03), Q.mat("alg", (.05, .24, .06), .5, bump=.4, bscale=30), BG, bev=0)
        o.rotation_euler = tuple(q.uniform(-1, 1, ) for _ in range(3))
    CH = Q.box((0, 0, 0), (.040, .004, .028), Q.mat("alg", (.05, .24, .06), .5, bump=.4, bscale=30), None, bev=0)

    def anim(t, lt, u):
        r = 6 + 9 * u
        w = (.5 - .5 * math.cos(lt * r))
        bu(T, t, lt, b, 0, -.05, .05, look=(.1, .1), wide=.8, brow=.6, nod=.05 * w, arms=(1.5, lerp(1.4, 2.55, w)), blink=lt - 1.6)
        BG.location = (-.30, -.42, .72)
        CH.location = (lerp(.30, .12, w), -.46, lerp(.90, 1.18, w))
        for f, s in ((P, .5), (F, -.5)):
            f.pose(t, look=(s, .1), wide=.5, brow=.4, blink=lt - 1.1 - s)
        cam((lerp(-.8, .4, u), lerp(-3.0, -2.5, u), 1.35), (0, 0, 1.12), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pinch(S, T):
    """They pinched a jellyfish before him, and it went back to being a child before his eyes. Golden tweezers come down to the bell in the dish: snip; she jumps, folds, sinks, puts out a stalk and a crown; the professor's monocle drops into the dish: plop."""
    lab(1.)
    bench(-.35, .80, 1.5)
    V.lathe("dsh", [(0, .80), (.34, .80), (.38, .83), (.40, .92), (.385, .92), (.36, .84), (0, .82)], K.pbr("dsg", (.8, 1, .92), .04, coat=1., alpha=.28), None, n=70).location = (0, -.45, 0)
    K.prim("cylinder", "dsw", K.pbr("dsw", (.04, .42, .34), .03, coat=1., alpha=.35), None, loc=(0, -.45, .865), radius=.37, depth=.07, vertices=60)
    F, P = Q.folk("prof", (.02, .55, 0), 0, 1.15), Q.folk("student", (-1.02, .25, 0), .55, 1.)
    J, PO = Pd.Jelly(.30), Pd.Polyp((0, -.45, .84), .78)
    TW = K.empty("tw", (0, 0, 0))
    A_ = []
    for s in (-1, 1):
        A = K.empty("ta", (0, 0, .42), TW)
        K.tube("tw", [(0, 0, 0), (s * .045, 0, -.18), (s * .006, 0, -.42)], .012, Q.GOLD(), A, [1.3, 1.1, .5])
        A_.append((s, A))
    D = W.Dots(50, (.6, 1, .85), .4, "drp")
    q = np.random.default_rng(3)
    X, V0 = q.normal(0, 1, (50, 2)), q.uniform(.6, 1.5, 50)
    MN = K.empty("mn2", (0, 0, 0))
    K.prim("torus", "mn", Q.GOLD(), MN, rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.009, major_segments=40)

    def anim(t, lt, u):
        a, c = ease(seg(u, .06, .20)), seg(u, .20, .24)
        x = .10 + .5 * ease(seg(u, .26, .36))
        TW.location, TW.rotation_euler = (x, -.45, lerp(1.75, 1.22, a) + .6 * ease(seg(u, .26, .36))), (0, .45, 0)
        for s, A in A_:
            A.rotation_euler.y = -s * lerp(.16, .03, c)
        g = ease(seg(u, .24, .50))
        j = math.sin(PI * seg(u, .22, .30))
        J.set(t, None if g < .05 else .4, g)
        J.E.location = (0, -.45, lerp(1.18, .90, g) + .14 * j)
        J.E.scale = (max(1e-3, .30 * lerp(1, .5, g) * (1 - seg(u, .50, .56))),) * 3
        k = ease(seg(u, .52, .72))
        PO.set(t)
        PO.E.scale = (max(1e-3, .78 * k), max(1e-3, .78 * k), max(1e-3, .78 * k * (1 + .15 * math.sin(k * PI))))
        w = seg(u, .55, .66)
        F.pose(t, look=(0, -.7), wide=w, brow=lerp(-1, 1, w), nod=.12, lean=.10, talk=.9 * w, a=(.12, -.34, .70) if w < .5 else (.42, -.30, .95), b=(-.10, -.36, .64) if w < .5 else (-.42, -.30, .95), blink=lt - 1.1)
        P.pose(t, look=(.5, -.5), wide=.4, brow=.5, a=(.45, -.42, 1.02) if u < .4 else (.25, -.35, 1.25), b=None if u < .75 else (-.30, -.30, 1.35), blink=lt - 1.9)
        f = seg(u, .70, .82)
        F.mono.scale = (1 if f <= 0 else 1e-3,) * 3
        MN.scale = (1 if f > 0 else 1e-3,) * 3
        MN.location, MN.rotation_euler = (lerp(.12, .20, f), lerp(.10, -.45, f), lerp(1.42, .88, f * f)), (6 * f, 0, 0)
        h = max(0, u - .82) * 3
        D.set(np.stack([.20 + X[:, 0] * .22 * h, -.45 + X[:, 1] * .15 * h, .90 + V0 * h * .7 - 1.5 * h * h], 1), .014 * (0 < h < .6) + 1e-4)
        cam((lerp(-.9, .5, u), lerp(-2.7, -2.9, u), lerp(1.35, 1.45, u)), (lerp(-.02, -.05, u), 0, lerp(1.10, 1.18, u)), 31, roll=lerp(.04, -.04, u))
        return {}
    return anim


def envelope(par=None, s=1.):
    E = K.empty("env", (0, 0, 0), par)
    E.scale = (s,) * 3
    pp = Q.mat("evp", (.92, .78, .50), .85)
    Q.box((0, 0, 0), (.24, .010, .155), pp, E, bev=.004)
    for a, b_ in (((-.24, .155), (0, -.02)), ((.24, .155), (0, -.02))):
        K.tube("ev", [(a[0], -.012, a[1]), (b_[0], -.014, b_[1])], .004, Q.mat("evl", (.45, .28, .10), .8), E)
    K.prim("cylinder", "ev", Q.VELV(), E, loc=(0, -.016, -.02), rot=(PI / 2, 0, 0), radius=.034, depth=.016, vertices=30, bevel=.004)
    return E


def s_refuse(S, T):
    """Even after that, a big magazine refused their paper. A palace of marble with a mouth-shaped letter slot: the two push their letter in; the slot chews, thinks, and spits it back with a red cross on it; the letter knocks the student's hair flat."""
    K.world((.05, .060, .040), 1)
    G.H_.gradient((0, 40, -8), (220, 60), [(0, (.80, .46, .10)), (.35, (.85, .60, .20)), (.6, (.25, .55, .46)), (1, (.03, .28, .30))], 1.)
    K.prim("plane", "sq", Q.mat("sqm", (.46, .34, .18), .7, bump=.4, bscale=3, col2=(.36, .25, .12), cscale=2), None, size=40)
    m = Q.MARB()
    Q.box((.7, 2.0, 2.2), (2.4, .4, 2.2), Q.mat("plc", (.70, .54, .28), .7, bump=.3, bscale=5), bev=.02)
    for x in (-1.5, -.6, 2.0, 2.9):
        Q.column(x, 1.35, 4.4, .20)
    for i in range(3):
        Q.box((.7, 1.1 - .28 * i, .30 - .10 * i), (2.6, .35, .05 + .0 * i), m, bev=.01)
    DO = K.empty("dor", (.7, 1.50, 1.55))
    Q.box((0, 0, 0), (.62, .06, 1.2), Q.VELV(), DO, bev=.02)
    LU = K.prim("torus", "slt", Q.GOLD(), DO, loc=(0, -.10, -.05), rot=(PI / 2, 0, 0), major_radius=.33, minor_radius=.05, major_segments=70)
    IN = K.prim("uv_sphere", "slt", Q.BLACK(), DO, loc=(0, -.05, -.05), scale=(.32, .04, .30), segments=40, ring_count=24)
    ey = Q.eyes(DO, .10, .17, -.08, .55)
    F, P = Q.folk("student", (-.30, .10, 0), 2.6), Q.folk("pal", (-1.0, -.05, 0), 2.5)
    EV = envelope(None, 1.15)
    CR = [Q.box((0, -.022, 0), (.19, .006, .022), Q.mat("crx", (.62, .02, .008), .6), EV, (0, s * .62, 0), 0) for s in (-1, 1)]
    K.light("SUN", (-4, -5, 6), 1.6, (1, .80, .50), .05, (0, 0, 1))
    K.light("AREA", (2.8, -2.6, 3), 130, (.45, 1, .80), 1.6, (.4, 0, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        i_ = ease(seg(u, .10, .26))
        o_ = seg(u, .62, .76)
        ch = (.28 < u < .60)
        op = max(seg(u, .06, .14) * (1 - seg(u, .26, .30)), .55 * abs(math.sin(lt * 9)) * ch, seg(u, .59, .62) * (1 - seg(u, .80, .9)))
        for o in (LU, IN):
            o.scale.y = max(.10, op) if o is LU else o.scale.y
        LU.scale = (1, max(.12, .75 * op), 1)
        IN.scale = (.32, .04, max(.01, .30 * .75 * op))
        for q, p in ey:
            q.rotation_euler = (-.25 + .5 * (u > .6), 0, .5 * math.sin(lt * 2.2) * ch - .35 * (not ch))
        if u < .45:
            EV.location, EV.rotation_euler = Vector((-.18, -.30, 1.25)).lerp(Vector((.7, 1.40, 1.50)), i_), (0, 0, .4 * (1 - i_))
        else:
            EV.location, EV.rotation_euler = Vector((.7, 1.35, 1.50)).lerp(Vector((-.28, -.36, 1.28)), o_) + Vector((0, 0, .3 * math.sin(PI * o_))), (0, 2 * PI * o_, 0)
        EV.scale = (1.15 * (1 if (u < .27 or u > .61) else 1e-3),) * 3
        for c in CR:
            c.hide_render = u < .6
        h = math.exp(-9 * max(0, u - .76)) * (u > .76)
        F.R.rotation_euler.z = lerp(2.3, .35, ease(seg(u, .72, .86)))
        F.pose(t, look=(.3, .2), wide=.6, brow=lerp(.6, 1, seg(u, .7, .8)), lean=-.25 * h, a=(.35, -.42, 1.10) if u < .3 or u > .74 else None, b=(-.2, -.40, 1.05) if u > .74 else None, blink=lt - 1.2)
        P.R.rotation_euler.z = lerp(2.3, .5, ease(seg(u, .76, .9)))
        P.pose(t, look=(.4, .2), wide=.4, brow=.6, a=None if u < .8 else (.20, -.24, 1.20), blink=lt - 1.8)
        cam((lerp(-1.5, .4, u), lerp(-3.9, -4.5, u), lerp(1.0, 1.4, u)), (.05, 0, 1.38), 32, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_news(S, T):
    """What a magazine! It missed the most beautiful news in the sea! Burghi as a newspaper boy on a stack of papers; every paper shows the same large picture: one golden stalk; papers fly, the lobster catches one in his claw."""
    bb = Q.hall(1., 3.6, window=True, xs=(-3.6, -2.1, 2.1, 3.6))
    b = Q.burghi()
    pp, ik = Q.mat("npp", (.90, .78, .52), .9), Q.mat("npi", (.06, .05, .035), .9)

    def paper(par=None):
        E = K.empty("npr", (0, 0, 0), par)
        Q.box((0, 0, 0), (.20, .006, .27), pp, E, bev=.002)
        Q.box((0, -.008, .215), (.165, .002, .022), ik, E, bev=0)
        for i in range(5):
            Q.box((-.085, -.008, -.10 - .032 * i), (.075, .002, .006), ik, E, bev=0)
            Q.box((.085, -.008, -.10 - .032 * i), (.075, .002, .006), ik, E, bev=0)
        Q.box((0, -.008, .05), (.165, .002, .115), Q.mat("npb", (.03, .22, .17), .8), E, bev=0)
        P = Pd.Polyp((0, -.012, -.055), .36, E)
        P.E.scale = (.36, .02, .36)
        P.set(0)
        return E
    for i in range(9):
        o = Q.box((.02 * math.sin(i * 2), .1, .035 + .07 * i), (.34, .26, .033), pp, None, (0, 0, .10 * math.sin(i * 3)), .004)
    N = [paper() for _ in range(6)]
    HP = paper()
    L = Q.Lobster((1.45, .35, 0), .95, -.5)

    def anim(t, lt, u):
        bb(t)
        bu(T, t, lt, b, 0, .05, .1 + .15 * math.sin(lt * 3), z=.64 + .05 * abs(math.sin(lt * 7)), look=(.4 * math.sin(lt * 2), 0), wide=.7, brow=.5, arms=(1.5, 2.65 + .15 * math.sin(lt * 8)), blink=lt - 1.4)
        HP.location, HP.rotation_euler = (.46, -.12, 2.05 + .03 * math.sin(lt * 8)), (0, .15 * math.sin(lt * 8), 0)
        for i, E in enumerate(N):
            k = (lt * .42 + i / 6) % 1
            a = -2.2 + 1.05 * i
            E.location = (.2 + 2.3 * k * math.sin(a), -.2 - 1.0 * k * abs(math.cos(a)), 1.5 + 2.4 * k - 3.0 * k * k + .1 * math.sin(lt * 5 + i))
            E.rotation_euler = (.5 * math.sin(lt * 4 + i), .8 * math.sin(lt * 3 + i * 2), .6 * math.sin(lt * 2.3 + i))
            E.scale = (max(1e-3, .85 * seg(k, 0, .1) * (1 - seg(k, .9, 1))),) * 3
        L.set(t, (1.0, .8 + .3 * math.sin(lt * 7)), (.5 + .5 * math.sin(lt * 7), .2), tail=.4, look=-.4)
        cam((lerp(-1.1, .7, u), lerp(-4.0, -4.4, u), lerp(1.2, 1.7, u)), (.12, 0, 1.42), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim
