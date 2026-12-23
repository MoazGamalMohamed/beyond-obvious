"""FILM 13, scene 12: ten birthdays.

Lines: 0 B and the card? Where did the ten dates come from? | 1 Z a Japanese scientist whose name is Kubota. He looked after them every day | 2 B every day? Not one day off? | 3 Z and in two years they went back to their childhood ten times | (ten doors open one after the other, a baby from each) |
4 B ten times! So her card is right! | 5 Z they are all her birthdays | 6 Z but that was in a laboratory. In the sea nobody knows how many times | 7 B and I wronged her! And ten cakes... I did not taste one of them!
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
    from f1309_watch import dome
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Natural History Museum"), (3, 3, "Natural History Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_card)), dict(t0=w(1) - .3, f=live(s_kubota)), dict(t0=w(1, 5) - .3, f=live(s_care)), dict(t0=w(2) - .3, f=live(s_dayoff)), dict(t0=w(3) - .3, f=live(s_ten)), dict(t0=T.we(3) + .3, f=live(s_doors)), dict(t0=w(4) - .3, f=live(s_right)),
            dict(t0=w(5) - .3, f=live(s_all)), dict(t0=w(6) - .3, f=live(s_lab)), dict(t0=w(6, 4) - .3, f=live(s_sea)), dict(t0=w(7) - .3, f=live(s_wronged)), dict(t0=w(7, 2) - .3, f=live(s_plates))]


def night(k=1., y=2.3):
    """The laboratory in Japan at night: sliding doors of paper with a warm garden lamp behind them, dark wood, low shelves. Returns the garden light."""
    K.world((.018, .034, .028), 1)
    wd = Q.mat("nwd", (.10, .040, .014), .55, coat=.3, bump=.4, bscale=6)
    pp = K.pbr("npp2", (.92, .74, .42), .9, emit=(1, .56, .20), es=.42, sss=.2)
    Q.box((0, y + .1, 1.6), (3.2, .01, 1.6), pp, bev=0)
    for i in range(9):
        Q.box((-3.2 + .8 * i, y, 1.6), (.028 if i % 2 else .05, .05, 1.6), wd, bev=.004)
    for z in (.35, .95, 1.55, 2.15, 2.75):
        Q.box((0, y + .01, z), (3.2, .03, .018), wd, bev=0)
    Q.box((0, y - .1, 3.15), (3.4, .16, .09), wd)
    fl = Q.mat("nfl", (.34, .28, .10), .8, bump=.7, bscale=26, col2=(.26, .20, .07), cscale=8)
    K.prim("plane", "nfl", fl, None, size=16)
    for x in (-2, 0, 2):
        Q.box((x, 0, .004), (.03, 6, .004), Q.mat("ned", (.03, .10, .08), .8), bev=0)
    for s in (-1, 1):
        Q.box((s * 3.4, 0, 1.6), (.08, 3, 1.7), Q.mat("nwl", (.09, .20, .15), .9, bump=.15, bscale=12), bev=0)
    K.light("AREA", (-2.3, -3.0, 2.8), 95 * k, (1, .78, .46), 1.2, (0, 0, .9)).visible_glossy = False
    K.light("AREA", (2.6, .9, 2.4), 90 * k, (.20, .92, .72), 1.2, (0, 0, .9)).visible_glossy = False


def dishes(n=5, z=.86, y=.0, x0=-1.1, dx=.55, s=1.):
    """Flat glass dishes in a row, in each a polyp or a tiny bell. Returns [(polyp, jelly)]."""
    out = []
    for i in range(n):
        V.lathe("dh", [(0, 0), (.20 * s, 0), (.215 * s, .02), (.215 * s, .13 * s), (.20 * s, .13 * s), (.198 * s, .02), (0, .015)], Q.mat("c_jar", (.80, 1, .92), .03, coat=1., alpha=.13), None, n=50).location = (x0 + dx * i, y, z)
        P = Pd.Polyp((x0 + dx * i, y, z + .015), .30 * s)
        J = Pd.Jelly(.10 * s)
        J.E.location = (x0 + dx * i, y, z + .20 * s)
        out.append((P, J))
    return out


def s_card(S, T):
    """And the card? The card as high as a house wall on the stage; ten golden dates; Burghi climbs along them on a ladder with the lens and knocks on each one."""
    bb = Q.hall(.9, 3.4, xs=(-3.5, 3.5))
    CD = Q.card(None, 8.)
    CD.location = (.35, .9, 1.45)
    b = Q.burghi()
    LD = K.empty("lad", (0, 0, 0))
    for s in (-1, 1):
        K.tube("ld", [(s * .20, 0, 0), (s * .17, .55, 2.6)], .024, Q.GOLD(), LD)
    for i in range(9):
        q = (i + .6) / 9
        K.tube("ld", [(-lerp(.20, .17, q), .55 * q, 2.6 * q), (lerp(.20, .17, q), .55 * q, 2.6 * q)], .016, Q.GOLD(), LD)
    LN = Q.lens(None, 1.5)

    def anim(t, lt, u):
        bb(t)
        x = lerp(-.95, .75, ease(seg(u, .05, .95)))
        LD.location = (x, .12, 0)
        h = lerp(.45, .85, .5 + .5 * math.sin(lt * 1.4))
        bu(T, t, lt, b, x, .05 + .12 * h, PI - 1.25, z=h, look=(-.6, .4), wide=.5, brow=.3, yaw=.6, arms=(1.8, 2.2 + .25 * (math.sin(lt * 10) > .3)), blink=lt - 1.)
        LN.location, LN.rotation_euler = (x + .48, .10 + .12 * h, h + 1.25), (0, .4, .2)
        cam((lerp(-1.2, .9, u), lerp(-3.9, -3.5, u), lerp(1.2, 1.7, u)), (lerp(-.2, .4, u), 0, 1.42), 31, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_kubota(S, T):
    """A Japanese scientist whose name is Kubota. Night, paper doors with a warm light behind them; a quiet man with a small lamp walks along his row of dishes; from each a tiny bell greets him."""
    night()
    m = Q.mat("wbn", (.36, .16, .05), .6, bump=.5, bscale=6)
    Q.box((0, .1, .82), (1.7, .34, .035), m, bev=.008)
    for x in (-1.5, 1.5):
        Q.box((x, .1, .40), (.05, .28, .40), m, bev=.004)
    D = dishes(6, .855, .02, -1.25, .5)
    F = Q.folk("lamp", (0, .85, 0), 0)
    LP = K.empty("lnt", (0, 0, 0))
    V.lathe("lnt", [(.03, .10), (.075, .07), (.085, 0), (.075, -.07), (.03, -.10)], Q.LAMP(2.2), LP, n=40, wave=.0)
    K.tube("lnt", [(0, 0, .10), (0, 0, .24)], .006, Q.GOLD(), LP)
    LL = K.light("POINT", (0, -.2, 0), 26, (1, .70, .34), .10, None, LP)
    LL.visible_glossy = False

    def anim(t, lt, u):
        x = lerp(-1.1, .75, ease(u))
        F.R.location = (x, .82, .012 * abs(math.sin(lt * 6)))
        F.R.rotation_euler.z = .25
        F.pose(t, look=(.4, -.6), wide=.1, brow=.3, nod=.10, a=(.40, -.42, .98), b=None, blink=lt - 1.2)
        LP.location = (x + .48, .34, 1.12 + .01 * math.sin(lt * 5))
        for i, (P, J) in enumerate(D):
            near = math.exp(-((x + .5 - (-1.25 + .5 * i)) / .35) ** 2)
            P.set(t + i)
            P.E.scale = (.30 * (i % 2), .30 * (i % 2), .30 * (i % 2)) if i % 2 else (1e-3,) * 3
            J.set(t + i, None, 0)
            J.E.scale = (1e-3 if i % 2 else .13,) * 3
            J.E.location.z = 1.06 + .16 * near
        cam((lerp(-1.4, .6, u), lerp(-3.1, -2.8, u), lerp(1.5, 1.3, u)), (lerp(-.45, .35, u), 0, 1.10), 30, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_care(S, T):
    """He looked after them every day. One dish, very near; a pipette lets golden crumbs fall; behind the paper doors day and night change, leaves fly past as shadows, then snow, then swallows."""
    night(.8)
    m = Q.mat("wbn", (.36, .16, .05), .6, bump=.5, bscale=6)
    Q.box((0, 0, .82), (1.7, .5, .035), m, bev=.008)
    V.lathe("dh", [(0, 0), (.44, 0), (.47, .03), (.47, .30), (.445, .30), (.44, .03), (0, .02)], Q.mat("c_jar", (.80, 1, .92), .03, coat=1., alpha=.13), None, n=70).location = (0, -.05, .855)
    PL = [Pd.Polyp((x, y, .88), s) for x, y, s in ((-.20, -.05, .62), (.12, .08, .74), (.22, -.18, .52))]
    F = Q.folk("lamp", (.55, .85, 0), -.25)
    PT = K.empty("pip", (0, 0, 0))
    K.prim("cylinder", "pp", Q.mat("c_jar", (.80, 1, .92), .03, coat=1., alpha=.13), PT, radius=.022, depth=.34, vertices=24)
    K.prim("uv_sphere", "pp", Q.VELV(), PT, loc=(0, 0, .22), scale=(.045, .045, .075), segments=24, ring_count=16)
    CR = [K.prim("uv_sphere", "crb", Q.LAMP(1.2), None, radius=.014, segments=12, ring_count=8) for _ in range(12)]
    sh = Q.mat("shd", (.10, .05, .02), 1.)
    FLY = [K.prim("uv_sphere", "fly", sh, None, scale=(.09, .006, .05), segments=16, ring_count=8) for _ in range(22)]
    pp = bpy.data.materials["npp2"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    A = np.random.default_rng(3).uniform(0, 1, (22, 3))

    def anim(t, lt, u):
        d = .5 + .5 * math.cos(u * 2 * PI * 4)
        pp.default_value = .06 + .62 * d
        se = min(2, int(u * 3))
        for i, o in enumerate(FLY):
            k = (A[i, 0] + lt * (.5, .35, .8)[se]) % 1
            if se == 0:
                o.location, o.rotation_euler, o.scale = (lerp(-3, 3, k), 2.36, lerp(2.9, .5, k) + .5 * A[i, 1]), (0, lt * 5 + i, 0), (.085, .006, .045)
            elif se == 1:
                o.location, o.rotation_euler, o.scale = (-3 + 6 * A[i, 1] + .1 * math.sin(lt * 3 + i), 2.36, lerp(3.1, .2, k)), (0, 0, 0), (.035, .006, .035)
            else:
                o.location, o.rotation_euler, o.scale = (lerp(3.2, -3.2, k), 2.36, 1.0 + 1.8 * A[i, 2] + .1 * math.sin(lt * 9 + i)), (0, .5 * math.sin(lt * 18 + i), 0), (.13, .006, .022)
        for i, P in enumerate(PL):
            P.set(t * 1.3 + i)
        F.pose(t, look=(-.6, -.6), wide=.2, brow=.3, nod=.14, lean=.10, b=(-.44, -.50, 1.12), a=None, blink=lt - 1.)
        PT.location, PT.rotation_euler = (.06, .16, 1.42 + .02 * math.sin(lt * 8)), (0, .22, 0)
        for i, o in enumerate(CR):
            k = (lt * .7 + i / 12) % 1
            o.location = (.02 + .10 * math.sin(i * 2.3) * k, .12 - .2 * k * math.cos(i), 1.26 - .30 * k)
        cam((lerp(.9, -.5, u), lerp(-2.3, -2.0, u), lerp(1.5, 1.25, u)), (lerp(.12, .06, u), 0, 1.14), 31, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_dayoff(S, T):
    """Not one day off? Holiday on the beach: under the parasol two deck chairs; in one the quiet man in swimming goggles, in the other, strapped in with a belt and wearing a sun hat, the jar. Burghi drops his ice cream."""
    K.world((.10, .10, .065), 1)
    G.H_.gradient((0, 49, -3), (150, 50), [(0, (.80, .56, .20)), (.12, (.95, .72, .34)), (.35, (.30, .66, .56)), (1, (.02, .34, .42))], 1.)
    sa = Q.mat("bsd", (.72, .48, .20), .9, bump=.6, bscale=12)
    n = 80
    K.mesh("bsd", [((i / (n - 1) - .5) * 24, -5 + 11 * j / (n - 1), .10 * K.fbm(i * .15, j * .15, 2., 3) - .02 * max(0, -5 + 11 * j / (n - 1) - 2)) for j in range(n) for i in range(n)], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], sa)
    K.prim("plane", "bay", K.pbr("bay", (.02, .30, .28), .10, coat=1., bump=.8, bscale=1.6), None, loc=(0, 34, .0), size=62)
    K.light("SUN", (-4, -4, 7), 2.0, (1, .82, .52), .04, (0, 0, .5))
    U = R.Um(0, 1.9, 2.75, None, (.55, .75, 0), crook=False, name="bum")
    U.set(1.)

    def deck(x, rot, par=None):
        E = K.empty("dck", (x, .1, 0))
        E.rotation_euler.z = rot
        for s in (-1, 1):
            K.tube("dk", [(s * .30, -.42, .02), (s * .30, .55, 1.05)], .022, G.WOOD(), E)
            K.tube("dk", [(s * .30, .45, .02), (s * .30, -.30, .48)], .022, G.WOOD(), E)
        c = [Q.mat("dkc0", (.86, .40, .03), .85), Q.mat("dkc1", (.90, .72, .38), .85)]
        for k in range(7):
            v = []
            for j in range(16):
                q = j / 15
                for x_ in (0, 1):
                    v.append((-.27 + .54 * (k + x_) / 7, lerp(-.36, .52, q), lerp(.44, 1.02, q ** 1.4) - .22 * math.sin(PI * q)))
            K.mesh("dk", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(15)], c[k % 2], E)
        return E
    deck(-.05, .12)
    D2 = deck(.85, -.12)
    F = Q.folk("lamp", (-.05, .16, .22), .12, .82)
    J = Q.jar((0, .05, .42), .62, D2)
    PL = [Pd.Polyp((.11 * (i % 3) - .11, .11 * (i // 3) - .05, .02), .17, J) for i in range(5)]
    H = K.empty("sht", (0, .0, .60), J)
    V.lathe("sht", [(.50, -.02), (.46, .0), (.22, .04), (.20, .16), (.12, .22), (0, .23)], Q.mat("shm", (.85, .60, .22), .9, bump=.6, bscale=40), H, n=60, wave=.03)
    K.prim("torus", "sht", Q.VELV(), H, loc=(0, 0, .06), scale=(1, 1, 2), major_radius=.21, minor_radius=.012)
    K.prim("torus", "blt", Q.VELV(), J, loc=(0, 0, .28), scale=(1, 1, 2.4), major_radius=.232, minor_radius=.010, major_segments=60)
    b = Q.burghi()
    IC = K.empty("ice", (0, 0, 0))
    K.prim("cone", "ic", Q.mat("icc", (.62, .36, .12), .8, bump=.6, bscale=40), IC, loc=(0, 0, -.10), rot=(PI, 0, 0), radius1=.055, radius2=.004, depth=.20, vertices=24)
    BA = K.prim("uv_sphere", "ic", Q.mat("icb", (.95, .58, .10), .5, sss=.3), None, radius=.075, segments=30, ring_count=20)

    def anim(t, lt, u):
        for i, P in enumerate(PL):
            P.set(t + i)
        F.pose(t, look=(.8, .2), wide=.1, brow=.2, lean=-.42, nod=.25, a=(.42, -.20, .75), b=(-.30, -.32, .62), blink=lt - 1.1)
        H.rotation_euler = (0, .06 * math.sin(lt * 2), 0)
        bu(T, t, lt, b, -.98, -.30, .85, look=(.7, -.1), wide=.4 + .6 * seg(u, .3, .4), brow=.7, arms=(.6, 1.55), blink=lt - 1.2)
        IC.location = (-.62, -.64, 1.02)
        f = seg(u, .42, .58)
        BA.location = (-.62 + .06 * f, -.64 - .04 * f, lerp(1.07, .05, f * f))
        BA.scale = (1 + .5 * (f >= 1), 1 + .5 * (f >= 1), 1 - .55 * (f >= 1))
        cam((lerp(-.9, .7, u), lerp(-3.7, -3.3, u), lerp(1.2, 1.45, u)), (.02, 0, .95), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ten(S, T):
    """In two years back to her childhood ten times. The bell swims round a great clock ring of ten lamps; at every lamp she folds up to a stalk, opens again to a bell, and a lamp goes on; faster and faster until all ten burn."""
    bb = Q.seabed(.6, 5., rocks=3)
    LM = []
    for i in range(10):
        a = 2 * PI * (i + .5) / 10
        m = K.pbr("tn%d" % i, (1, .7, .3), .4, emit=(1, .46, .10), es=0)
        x, z = 1.32 * math.sin(a), 1.62 + 1.32 * math.cos(a)
        K.prim("uv_sphere", "tn", m, None, loc=(x, .55, z), radius=.085, segments=30, ring_count=20)
        K.prim("torus", "tn", Q.GOLD(), None, loc=(x, .55, z), rot=(PI / 2, 0, 0), major_radius=.115, minor_radius=.014)
        LM.append(m)
    K.prim("torus", "tn", Q.GOLD(), None, loc=(0, .58, 1.62), rot=(PI / 2, 0, 0), major_radius=1.32, minor_radius=.012, major_segments=140)
    J, P = Pd.Jelly(.62), Pd.Polyp((0, 0, 0), .95)
    KL = K.light("POINT", (0, -.8, 1.7), 20, (1, .66, .30), .2)
    KL.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        p = 10 * seg(u, .04, .92) ** 1.35
        n, f = int(p), p - int(p)
        k = ease(seg(f, .30, .55)) * (1 - ease(seg(f, .80, 1.))) if p < 10 else 0
        for i, m in enumerate(LM):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3. * seg(p, i + .5, i + .6) + 4 * math.exp(-((p - i - .55) / .25) ** 2)
        J.set(t, None, .9 * k)
        J.E.location = (0, 0, lerp(1.72, 1.45, k) + .04 * math.sin(lt * 3))
        J.E.scale = (max(1e-3, .62 * (1 - ease(seg(k, .45, .75)))),) * 3
        J.E.rotation_euler.z = lt
        P.set(t)
        P.E.location = (0, 0, 1.25)
        P.E.scale = (max(1e-3, .95 * ease(seg(k, .5, .9))),) * 3
        KL.data.energy = 20 + 40 * k
        cam((lerp(-1.0, .8, u), lerp(-4.6, -4.1, u), lerp(1.1, 1.6, u)), (0, 0, 1.58), 31, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_doors(S, T):
    """Ten small doors in a wall like an advent calendar, each with a lamp and a shell knocker; one after the other they fly open and out of each comes a baby bell, blinking, until the picture is full of them."""
    K.world((.012, .026, .022), 1)
    Q.shaft(40, k=.4)
    Q.floor((16, 14), 4.)
    Q.box((0, 1.0, 1.55), (2.35, .20, 1.55), Q.VELV(), bev=.02)
    DR, JL = [], []
    fr = Q.GOLD()
    for i in range(10):
        x, z = -1.72 + .86 * (i % 5), 2.12 if i < 5 else .72
        Q.box((x, .795, z), (.30, .012, .44), Q.mat("dho", (.02, .006, .004), .9), bev=0)
        for s in (-1, 1):
            Q.box((x + s * .32, .77, z), (.028, .05, .46), fr, bev=.008)
        Q.box((x, .77, z + .47), (.36, .06, .030), fr, bev=.01)
        Q.shell(None, (x, .74, z + .50), .14, fr, 7)
        H = K.empty("dh", (x - .29, .76, z))
        Q.box((.29, 0, 0), (.285, .022, .43), Q.mat("dc%d" % (i % 3), ((.05, .28, .20), (.72, .36, .04), (.10, .16, .14))[i % 3], .5, coat=.4), H, bev=.01)
        K.prim("uv_sphere", "dk", fr, H, loc=(.50, -.04, 0), radius=.028, segments=20, ring_count=14)
        L = K.light("POINT", (x, .55, z), 0, (1, .62, .26), .06)
        L.visible_glossy = False
        J = Pd.Jelly(.20)
        DR.append((H, L))
        JL.append((J, x, z))
    K.light("AREA", (-2.6, -3.4, 3.4), 170, (1, .82, .52), 1.5, (0, .8, 1.4)).visible_glossy = False
    K.light("AREA", (2.8, -1.6, 3.0), 130, (.22, .92, .74), 1.4, (0, .8, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        for i, ((H, L), (J, x, z)) in enumerate(zip(DR, JL)):
            t0 = .05 + .072 * i
            k = seg(u, t0, t0 + .07)
            H.rotation_euler.z = -2.0 * ease(k) + .12 * math.sin(lt * 14) * math.exp(-8 * max(0, u - t0 - .07)) * (k >= 1)
            L.data.energy = 9 * k
            g = ease(seg(u, t0 + .03, t0 + .22))
            J.set(t + i, None, 0)
            J.E.scale = (max(1e-3, .21 * g),) * 3
            J.E.location = (x + .10 * math.sin(lt * 2 + i) * g, lerp(.70, .12, g), z + .02 + .10 * math.sin(lt * 3.4 + i) * g)
        cam((lerp(-1.3, .9, ease(u)), lerp(-3.4, -4.4, u), lerp(1.8, 1.4, u)), (lerp(-.5, 0, u), 0, 1.45), 32, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_right(S, T):
    """Ten times! So her card is right! He lifts a stamp as big as himself, jumps, and bang: on the giant card on the floor glows a golden seal; dust rolls away."""
    bb = Q.hall(1., 3.4, window=True, xs=(-3.6, -2.1, 2.1, 3.6))
    CD = Q.card(None, 7.)
    CD.location, CD.rotation_euler = (.2, .15, .04), (-PI / 2, 0, 0)
    b = Q.burghi()
    ST = K.empty("stp", (0, 0, 0))
    V.lathe("stp", [(0, 0), (.30, 0), (.30, .10), (.10, .16), (.06, .34), (.09, .52), (.11, .60), (.08, .68), (0, .70)], G.WOOD(), ST, n=60)
    K.prim("cylinder", "stp", Q.GOLD(), ST, loc=(0, 0, .012), radius=.31, depth=.03, vertices=60)
    SL = K.empty("sl", (.62, -.35, .066))
    g = K.pbr("slg", (1, .52, .10), .4, emit=(1, .42, .06), es=.5)
    K.prim("torus", "sl", g, SL, major_radius=.27, minor_radius=.016, major_segments=80)
    K.tube("sl", [(-.12, .0, 0), (-.03, -.10, 0), (.15, .12, 0)], .022, g, SL)
    D = W.Dots(120, (.95, .75, .45), .4, "dst")
    q = np.random.default_rng(3)
    A = q.uniform(0, 2 * PI, 120)

    def anim(t, lt, u):
        bb(t)
        up, dn = ease(seg(u, .08, .40)), seg(u, .44, .52)
        z = lerp(.35, 1.75, up) - 1.68 * dn ** 2
        lift = ease(seg(u, .68, .84))
        ST.location = (.62 + .55 * lift, -.35, max(.07, z) + .55 * math.sin(PI * lift * .5))
        ST.rotation_euler = (0, .12 * math.sin(lt * 4) * up * (1 - dn) + .3 * lift, 0)
        SL.scale = (1 if dn >= 1 else 1e-3,) * 3
        j = .45 * math.sin(PI * seg(u, .30, .52))
        bu(T, t, lt, b, -.10, -.10, .55, z=.06 + j, look=(.7, lerp(.6, -.7, dn)), wide=.6, brow=lerp(-.6, .6, dn), arms=(lerp(1.0, 2.3, up) - 1.3 * dn, lerp(1.2, 2.5, up) - 1.3 * dn), blink=lt - 1.)
        h = seg(u, .52, .85)
        r = .32 + .9 * h ** .5
        D.set(np.stack([.62 + r * np.cos(A), -.35 + .8 * r * np.sin(A), .08 + .22 * h * (1 - h) * (1 + np.sin(A * 7))], 1), .020 * (0 < h < 1) * (1 - h) + 1e-4)
        s = .03 * math.exp(-10 * h) * math.sin(h * 70) * (h > 0)
        cam((lerp(-1.0, .7, u), lerp(-3.4, -3.7, u), lerp(1.7, 2.2, u) + s), (.22, 0, lerp(.95, .72, u) + s), 31, roll=lerp(.05, -.05, u) + s)
        return {}
    return anim


def s_all(S, T):
    """All of them are her birthdays. Ten cakes in a circle on glass stands, their candles light one after the other round her; in the middle she dances."""
    bb = Q.hall(.46, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    J = Pd.Jelly(.62)
    CK = []
    for i in range(10):
        a = 2 * PI * i / 10 - PI / 2 + PI / 10
        x, y = 1.55 * math.cos(a), .25 + 1.15 * math.sin(a)
        V.lathe("cst", [(0, .50), (.22, .50), (.225, .485), (.03, .46), (.025, .10), (.11, .02), (.12, 0)], Q.MARB(), None, n=40).location = (x, y, 0)
        E, F = Q.cake((x, y, .50), .52)
        CK.append((E, F))
    star = K.light("SPOT", (0, -.4, 4.4), 300, (1, .80, .50), .12, (0, .2, 1.), None, 26)
    star.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        J.set(t, None, 0)
        a = lt * 1.5
        J.E.location = (.22 * math.sin(a), .2 + .15 * math.cos(a), 1.22 + .10 * math.sin(lt * 3.4))
        J.E.rotation_euler = (.12 * math.sin(a), .12 * math.cos(a), lt * 1.2)
        for i, (E, F) in enumerate(CK):
            on = seg(u, .06 + .05 * i, .10 + .05 * i)
            r, f, l = F[0]
            f.scale = tuple(max(1e-3, c * on * (1 + .1 * math.sin(lt * 15 + i))) for c in FS[i])
            l.data.energy = 5 * on
            E.rotation_euler.z = lt * .4
        c = lerp(-.5, .5, ease(u))
        cam((4.3 * math.sin(c), .1 - 4.3 * math.cos(c), lerp(1.5, 2.2, u)), (0, .15, .86), 30, roll=lerp(-.05, .05, u))
        return {}
    FS = [tuple(F[0][1].scale) for _, F in CK]
    return anim


def s_lab(S, T):
    """But that was in a laboratory. One dish on a table under one lamp; the camera goes up and back: the table, the room; the walls of the room are suddenly paper and fold away to all four sides."""
    K.world((.010, .030, .028), 1)
    Q.shaft(40, k=.7)
    n = 90
    WA = K.mesh("wtr", [((i / (n - 1) - .5) * 30, (j / (n - 1) - .3) * 30, 0) for j in range(n) for i in range(n)], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("wtr", (.01, .20, .18), .10, coat=1.))
    pp = Q.mat("lpp", (.88, .66, .32), .9, sss=.2, bump=.1, bscale=20)
    Q.box((0, 0, .02), (1.6, 1.2, .02), Q.mat("nfl", (.34, .28, .10), .8, bump=.7, bscale=26), bev=0)
    WL = []
    for x, y, r, w in ((0, 1.2, 0, 1.6), (-1.6, 0, PI / 2, 1.2), (1.6, 0, -PI / 2, 1.2)):
        H = K.empty("wl", (x, y, .04))
        H.rotation_mode = "ZXY"
        H.rotation_euler.z = r
        Q.box((0, 0, .85), (w, .015, .85), pp, H, bev=0)
        for i in range(5):
            Q.box((lerp(-w, w, i / 4), -.02, .85), (.02, .02, .85), Q.mat("nwd", (.10, .040, .014), .55, coat=.3), H, bev=0)
        WL.append((H, r))
    Q.table((0, 0, .04), .42, .62)
    P = Pd.Polyp((0, 0, .68), .55)
    V.lathe("dh", [(0, 0), (.24, 0), (.26, .02), (.26, .14), (.245, .14), (.24, .02), (0, .015)], Q.mat("c_jar", (.80, 1, .92), .03, coat=1., alpha=.13), None, n=60).location = (0, 0, .665)
    F = Q.folk("lamp", (-.75, .25, .04), .7, .85)
    SP = K.light("SPOT", (0, -.2, 3.2), 190, (1, .78, .44), .08, (0, 0, .6), None, 46)
    SP.visible_glossy = False
    K.light("AREA", (2.5, 3, 4), 200, (.2, .92, .74), 2, (0, 0, .5)).visible_glossy = False

    def anim(t, lt, u):
        P.set(t)
        F.pose(t, look=(.6, -.3), brow=.3, a=(.34, -.40, .92), blink=lt - 1.)
        k = ease(seg(u, .45, .85))
        for H, r in WL:
            H.rotation_euler = (-1.62 * k, 0, r)
        co = np.zeros(n * n * 3)
        X, Y = np.meshgrid((np.arange(n) / (n - 1) - .5) * 30, (np.arange(n) / (n - 1) - .3) * 30)
        co[0::3], co[1::3], co[2::3] = X.ravel(), Y.ravel(), (-.10 + .06 * np.sin(X * 1.3 + lt * 1.6) + .05 * np.sin(Y * 1.7 - lt * 1.3)).ravel()
        WA.data.vertices.foreach_set("co", co)
        WA.data.update()
        cam((lerp(.5, -.5, u), lerp(-1.7, -5.4, ease(u)), lerp(1.15, 2.4, ease(u))), (0, 0, lerp(.88, .62, u)), 32, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_sea(S, T):
    """In the sea nobody knows how many times. A diver as small as a pin with a lamp hangs over the blue-black deep; and out of the dark, near and far, come thousands of red hearts."""
    bb = Pd.sea(.7)
    H = [Pd.Jelly(s) for s in (.55, .42, .34, .28, .24)]
    PO = [(-1.5, .4, 1.0), (1.55, .9, .55), (-.7, 2.4, -.5), (1.0, 3.2, 1.7), (-2.6, 3.6, 2.1)]
    n = 900
    q = np.random.default_rng(6)
    X = q.uniform(-1, 1, (n, 3)) * (11, 7, 6) + (0, 11, .5)
    D = W.Dots(n, (1, .02, .001), .45, "hrt")
    r0, p0 = q.uniform(.025, .055, n), q.uniform(0, 6.28, n)
    z = Q.ziad((0, 1.2, -.62), .15)
    z.scale = tuple(.42 * c for c in z.scale)
    LP = K.light("POINT", (.28, .8, .25), 10, (1, .84, .52), .06)
    LP.visible_glossy = False

    def anim(t, lt, u):
        bb(t)
        k = np.clip((u - .08 - .45 * (X[:, 1] - 4) / 14) / .25, 0, 1)
        D.set(X + .25 * np.sin(t * .8 + p0)[:, None] * (0, 0, 1), r0 * k * (1 + .25 * np.sin(t * 3.4 + p0)) + 1e-4)
        for i, (o, p) in enumerate(zip(H, PO)):
            o.set(t + i, None, 0)
            o.E.location = (p[0] + .1 * math.sin(t + i), p[1], p[2] + .25 * u + .08 * math.sin(t * 3.4 + i))
            o.E.rotation_euler = (.2 * math.sin(t * .7 + i), .25 * math.sin(t * .6 + 2 * i), t * .4)
        z.location = (0, 1.2, -.62 + .05 * math.sin(lt * 1.6))
        zi(T, t, z, (.52, -.30, 1.45, -.8, .3), (-.52, -.25, 1.30, -.8, .3), 1, wob=.0, brows=.6, pitch=-.15, blink=lt - 1.)
        cam((lerp(-.9, .7, u), lerp(-3.3, -4.4, ease(u)), lerp(-.1, .5, u)), (0, 1, .35), 32, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_wronged(S, T):
    """And I wronged her! He takes off his hat to the dome and pushes a tiny velvet chair up to it; the small stalk nods."""
    bb = Q.hall(.78, 3.2, xs=(-3., 3.))
    Q.table((.55, -.20, 0), .52, .72)
    E, D = dome((.70, -.20, .72), 1.05)
    D.scale = (1e-3,) * 3
    P = Pd.Polyp((0, 0, .10), .46, E)
    b = Q.burghi()
    H = bpy.data.objects["dhat"]
    CH = Q.chair((0, 0, 0), 0, .30)

    def anim(t, lt, u):
        bb(t)
        P.set(t)
        P.E.rotation_euler = (0, -.22 * max(0, math.sin(lt * 5)) * seg(u, .6, .7), 0)
        k = ease(seg(u, .05, .35))
        H.location, H.rotation_euler = (lerp(.02, -.34, k), lerp(.02, -.30, k), lerp(.425, -.20, k) + .3 * math.sin(PI * k)), (-.3 * k, -.4 * k, 0)
        CH.location = (lerp(.05, .32, ease(seg(u, .4, .65))), -.35, .72)
        bu(T, t, lt, b, -.42, -.10, .65, look=(.7, -.4), wide=.1, brow=.9, nod=.16 * k, arms=(1.5, lerp(1.2, 1.8, seg(u, .35, .5))), blink=lt - 1.1)
        cam((lerp(.8, -.4, u), lerp(-3.0, -2.6, u), lerp(1.5, 1.3, u)), (.12, 0, 1.08), 30, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_plates(S, T):
    """Ten cakes, and I did not taste one of them! Ten empty plates with crumbs; behind them the lobster with a moustache of cream, the clam with her cheeks full, the shark asleep with a candle on his nose; Burghi scrapes with a fork."""
    bb = Q.hall(1., 3.6, xs=(-3.6, 3.6))
    Q.box((0, -.20, .72), (1.75, .42, .035), Q.VELV(), bev=.01)
    for x in (-1.5, 1.5):
        V.lathe("lg", [(.05, .70), (.035, .35), (.10, 0)], Q.GOLD(), None, n=30).location = (x, -.2, 0)
    q = random.Random(4)
    cr = Q.mat("c_cho", (.16, .055, .018), .6, bump=.3, bscale=30)
    for i in range(10):
        x, y = -1.45 + .72 * (i % 5) - .0, -.38 if i < 5 else -.02
        V.lathe("plt", [(0, .76), (.10, .76), (.165, .785), (.17, .79), (.10, .77), (0, .768)], Q.IVORY(), None, n=50).location = (x + .18 * (i > 4), y, 0)
        for k in range(9):
            K.prim("ico_sphere", "crm", cr, None, loc=(x + .18 * (i > 4) + q.uniform(-.09, .09), y + q.uniform(-.09, .09), .78), subdivisions=2, radius=q.uniform(.006, .014))
    L = Q.Lobster((-1.05, .62, .15), 1., .3)
    M = Q.Clam((1.05, .55, 1.02), .8, -.25)
    Q.table((1.05, .6, 0), .5, .80)
    b = Q.burghi()
    cm = Q.mat("c_cre", (.96, .84, .58), .5, sss=.3)
    for x in (-.3, -.1, .12, .3):
        K.prim("uv_sphere", "crm", cm, None, loc=(1.05 + x * .9, .16 + .5 * x * x, 1.02), scale=(.075, .05, .05), segments=20, ring_count=14)
    FK = K.empty("frk", (0, 0, 0))
    K.tube("fk", [(0, 0, .30), (0, 0, .08)], .010, Q.GOLD(), FK)
    for x in (-.022, 0, .022):
        K.tube("fk", [(0, 0, .08), (x, 0, .05), (x, 0, -.03)], .0055, Q.GOLD(), FK)

    def anim(t, lt, u):
        bb(t)
        L.set(t, (.3, .2), (.2, .1), bow=-.10, tail=.3 + .2 * math.sin(lt * 3), look=.4)
        M.set(.10 + .10 * abs(math.sin(lt * 6)), (-.6, .3))
        s = math.sin(lt * 11) * (u < .55)
        bu(T, t, lt, b, .02, .42, 0, z=.05, look=(lerp(0, -.6, seg(u, .55, .65)) + .9 * seg(u, .75, .82), -.7 + .7 * seg(u, .55, .65)), wide=.6, brow=.9, nod=.10 * (u < .55), arms=(.9, 1.35 + .04 * s), blink=lt - 1.3)
        FK.location, FK.rotation_euler = (.30 + .05 * s, -.30, .84), (.5, .15, 0)
        cam((lerp(-1.1, .6, u), lerp(-3.5, -3.1, u), lerp(1.7, 1.45, u)), (0, 0, 1.05), 32, roll=lerp(.05, -.04, u))
        return {}
    return anim
