"""FILM 33, scene 6: suspect one, the swamp.

Lines: 0 B I caught him! this swamp blows bubbles! | 1 Z that is gas. many thought it was the culprit | 2 B then the film is over! good night! | (he leaves) | 3 Z come back! if it were the cause, there would be more lightning in the dry months | 4 B and is there more? | 5 Z less! its weakest months are January and February | 6 B so... he is innocent? | 7 Z yes. tell him you are sorry | (a pause) | 8 B sorry my friend... Ziad! he burped in my face!"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Mental Floss")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_caught)), dict(t0=w(1) - .3, f=live(s_gas)), dict(t0=g(1, .5), f=live(s_many)), dict(t0=w(2) - .3, f=live(s_over)),
            dict(t0=w(3) - .3, f=live(s_back)), dict(t0=g(3, .42), f=live(s_dry)), dict(t0=w(4) - .3, f=live(s_ask)), dict(t0=w(5) - .3, f=live(s_less)),
            dict(t0=w(6) - .3, f=live(s_innocent)), dict(t0=w(7) - .3, f=live(s_say)), dict(t0=w(8) - .3, f=live(s_burp))]


def bog(k=1., lampx=0., n=70, s=1., guy=True, spot=True):
    """The swamp at night: black still water with leaves, reeds, mossy stumps, fireflies; one interrogation lamp over the suspect."""
    P.air("nit33", 1.0)
    m = K.pbr("l_bog", (.010, .030, .016), .10, coat=1., bump=.15, bscale=2)
    K.prim("plane", "bog", m, None, loc=(0, 10, 0), size=60)
    L.reeds(n, ((-5, 5), (3.6, 8)), gap=.0, seed=3, h=(.8, 2.0))
    L.reeds(16, ((-3.6, 3.6), (1.0, 2.2)), gap=1.7, seed=6)
    q = random.Random(5)
    lf = K.pbr("l_lil", (.030, .125, .035), .35, coat=.6, col2=(.060, .19, .040), cscale=3)
    for i in range(34):
        x, y, r = q.uniform(-4, 4), q.uniform(.6, 6), q.uniform(.10, .26)
        cyl(lf, None, (x, y, .012), r, .014, (0, 0, q.uniform(0, 6)))
        if i % 6 == 0:
            for a in range(7):
                ball(U.SAFF(), None, (x + .035 * math.cos(a * .9), y + .035 * math.sin(a * .9), .06), (.030, .016, .045), (0, .4, a * .9))
    for x, y, h in ((-2.6, 4.4, 1.2), (2.9, 4.9, 1.7), (3.8, 3.6, .8)):
        V.lathe("stm", [(.34, -.1), (.24, .25), (.20, h), (.17, h + .02), (0, h - .03)], K.pbr("l_stm", (.075, .045, .018), .95, bump=1.2, bscale=7, col2=(.07, .11, .025), cscale=2), None, n=30, wave=.18, k=7).location = (x, y, 0)
    d = dict(ff=W.Dots(40, (.80, 1, .20), 6., "ffl"), q=np.random.default_rng(7).random((40, 4)))
    if guy:
        d["s"] = L.Swamp((.25, 2.9, 0), s)
    if spot:
        la = d["la"] = K.empty("ila", (lampx, 2.5, 2.75))
        V.lathe("ila", [(.30, 0), (.27, .07), (.10, .20), (.045, .23), (.04, .30), (0, .31)], K.pbr("l_ish", (.020, .13, .07), .25, coat=1.), la, n=60)
        ball(glow("l_ibl", (1, .76, .36), 6.), la, (0, 0, .06), .065)
        K.tube("ila", [(0, 0, .30), (0, 0, 3)], .010, U.IRON(), la)
        l = K.light("SPOT", (0, 0, .02), 330 * k, (1, .80, .46), .08, None, la)
        l.data.spot_size, l.data.spot_blend = 1.5, .6
        l.visible_glossy = False
    K.light("AREA", (-2.8, -.8, 2.4), 85 * k, (1, .82, .56), 1.2, (0, 2.8, .9)).visible_glossy = False
    K.light("AREA", (3, 5.5, 2.4), 70 * k, (.55, 1, .55), 1.2, (.2, 2.9, .8)).visible_glossy = False
    return d


def flies(d, t):
    q = d["q"]
    X = np.stack([-4 + 8 * q[:, 0] + .3 * np.sin(.7 * t + 9 * q[:, 3]), 2 + 5 * q[:, 1], .3 + 1.8 * q[:, 2] + .2 * np.sin(.9 * t + 7 * q[:, 0])], -1)
    d["ff"].set(X, .015 * np.maximum(0, np.sin(1.6 * t + 20 * q[:, 3])) ** 2)


def s_caught(S, T):
    """I caught him! Click: the lamp goes on over a heap of mud with sleepy eyes; Burghi round the reeds with the magnifier; the heap blows a fat bubble; it bursts on his lens."""
    d = bog()
    b = L.burghi()
    g = OK.glass_(None, 1.1)
    bpy.data.objects["kcp"].rotation_euler.z = PI
    l = [o for o in bpy.data.objects["ila"].children if o.type == "LIGHT"][0]

    def anim(t, lt, u):
        flies(d, t)
        on = lt > .35
        l.data.energy = 330 * on * (1 if lt > .55 or int(lt * 30) % 2 else .3)
        H.power(bpy.data.materials["l_ibl"], 6 if on else .02)
        d["la"].rotation_euler = (.05 * math.sin(2 * t), .07 * math.sin(1.7 * t), 0)
        c = (lt * .62) % 1
        d["s"].set(t, (-.6, -.05), .35 + .55 * seg(lt, .4, .7), lt - 1.4, .15, c if lt > .6 else 0)
        bu(T, t, lt, b, lerp(-1.75, -1.05, ease(seg(u, .05, .35))), 2.35, .75, z=.0, look=(.8, -.2), wide=1.2, brow=-.6, tilt=.08, arms=(1.3, 1.95), blink=lt - 2.)
        g.location, g.rotation_euler = (b.location.x + .52, 1.95, 1.02 + .02 * math.sin(5 * t)), (0, .3, .5)
        dolly(u, (1.3, -1.6, 1.0), (.25, -.75, 1.10), (-.1, 2.8, .85), (-.25, 2.8, .80), 21, (.05, -.05))
        return {}
    return anim


def s_gas(S, T):
    """That is gas: a cut through the swamp: brown leaves lie at the bottom, small bubbles leave them, meet, become bigger, wobble up: blop at the surface."""
    d = bog(guy=False, spot=False, n=50)
    bpy.data.objects["bog"].location = (0, 32.2, 0)
    w = box(K.pbr("l_wtr", (.030, .105, .050), .08, coat=1., alpha=.35, emit=(.05, .22, .09), es=.10), None, (0, 3.6, -1.4), (9, 2.6, 2.8), bevel=0)
    w.visible_shadow = False
    gd = K.pbr("l_mdg", (.055, .034, .014), .95, bump=1.2, bscale=4, col2=(.095, .058, .022), cscale=2)
    x, y = np.meshgrid(np.linspace(-5, 5, 90), np.linspace(1.6, 5, 30))
    K.mesh("bed", np.stack([x, y, -1.75 + .16 * CO.noise(1.2 * x, 1.2 * y, 3)], -1).reshape(-1, 3), OK.grid(90, 30), gd, None)
    q = random.Random(4)
    for i in range(70):
        ball((mat("l_lf0", (.23, .10, .020), .7), mat("l_lf1", (.36, .19, .030), .7), mat("l_lf2", (.12, .13, .030), .7))[i % 3], None, (q.uniform(-3, 3), q.uniform(1.9, 4), -1.60 + q.uniform(-.05, .10)), (.13, .07, .010), (q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(0, 3)))
    bm = K.pbr("l_gbb", (.36, .48, .20), .04, coat=1., alpha=.50, emit=(.55, .80, .22), es=.12)
    BB = [(ball(bm, None, (0, 0, -9), .1), q.uniform(-1.9, 1.9), q.uniform(2.0, 2.9), q.random(), q.uniform(.05, .13), q.uniform(0, 6)) for _ in range(34)]
    K.light("AREA", (-1.6, -.9, .3), 120, (1, .84, .52), 1.4, (0, 3, -1)).visible_glossy = False
    K.light("AREA", (1.6, 2.8, 2.0), 150, (.70, 1, .50), 1.2, (0, 3, -1)).visible_glossy = False

    def anim(t, lt, u):
        flies(d, t)
        for o, x_, y_, p, r, a in BB:
            v = (p + .26 * t) % 1
            s = r * (.35 + 1.25 * v)
            o.location = (x_ * (1 - .25 * v) + .10 * math.sin(5 * t + a), y_, -1.62 + 1.62 * v ** 1.25)
            k = 1 + .14 * math.sin(11 * t + a)
            o.scale = (s * k, s, s / k) if v < .97 else (s * 1.5, s * 1.5, s * .2)
        dolly(u, (.6, -1.9, -1.0), (-.2, -1.5, -.35), (0, 3, -.95), (0, 3, -.45), 22, (-.05, .05))
        return {}
    return anim


def s_many(S, T):
    """Many thought he was the culprit: a crowd of learned people with lamps leans over the swamp from all sides and points at once; the swamp sinks down to his eyebrows."""
    d = bog()
    pp = [folk(k, p, r, .82) for k, p, r in (("expert1", (-1.35, 2.7, 0), .9), ("clerk1", (1.75, 2.7, 0), -.9), ("captain", (-.95, 3.9, 0), .3), ("clerk2", (1.45, 3.9, 0), -.3), ("mason", (.3, 4.25, 0), 0))]

    def anim(t, lt, u):
        flies(d, t)
        d["la"].rotation_euler = (.04 * math.sin(2 * t), .05 * math.sin(1.7 * t), 0)
        k = ease(seg(u, .30, .45))
        d["s"].set(t, (.7 * math.sin(5 * t) * (1 - .5 * k), .3), .9, lt - .9, .10, 0, .8 * k)
        d["s"].E.location.z = -.42 * ease(seg(u, .45, .8))
        for i, F in enumerate(pp):
            try:
                F.pose(OK.hd(1, .2 + (.8 * k if i % 2 else 0)), OK.hd(-1, .2 + (0 if i % 2 else .8 * k)), nod=.18 * k)
            except Exception:
                pass
            F.R.location.z = .02 * abs(math.sin(7 * t + i)) * k
        dolly(u, (-1.1, -1.5, 1.8), (.5, -1.2, 1.45), (.2, 3.1, .85), (.2, 3.1, .80), 22, (-.05, .05))
        return {}
    return anim


def s_over(S, T):
    """Then the film is over, good night! Burghi pulls a small red curtain from left and right across the picture, bows, switches the lamp off, and rolls out of the picture."""
    d = bog()
    b = L.burghi()
    from club import curtain
    cl, cr = curtain(-1.9, 0, 1.75, 3.0, K.pbr("l_cu6", (.15, .036, .010), .8, col2=(.24, .060, .015), cscale=4), 2.0, 1, .10), curtain(0, 1.9, 1.75, 3.0, K.pbr("l_cu6", (.15, .036, .010), .8, col2=(.24, .060, .015), cscale=4), 2.0, 2, .10)

    def anim(t, lt, u):
        flies(d, t)
        d["s"].set(t, (-.4, .2), 1.0, lt - 1., .2)
        k = ease(seg(u, .10, .42))
        cl.location.x, cr.location.x = -2.5 * (1 - k), 2.5 * (1 - k)
        out = seg(u, .72, 1.) ** 1.6
        bu(T, t, lt, b, .0 + 3.2 * out, 1.25, -.2 * (out == 0) + 1.2 * (out > 0), z=0, look=(.3, 0), wide=.9, brow=.5, nod=.45 * math.sin(PI * seg(u, .48, .66)), tilt=-.12 * (out > 0), arms=(1.9 - .6 * k, 1.9 + .5 * seg(u, .55, .7)), blink=lt - 1.)
        dolly(u, (.25, -1.9, 1.35), (-.1, -1.6, 1.30), (0, 2, 1.12), (.1, 2, 1.10), 21, (.03, -.04))
        return {}
    return anim


def s_back(S, T):
    """Come back! Ziad's arm comes through the slit of the curtain, his head follows, he pulls Burghi's cord whistle: back."""
    d = bog(.8)
    z = L.ziad((-.10, 2.15, 0), .1)
    from club import curtain
    cl, cr = curtain(-2.6, -.36, 1.95, 3.0, K.pbr("l_cu6", (.15, .036, .010), .8, col2=(.24, .060, .015), cscale=4), 2.0, 1, .10), curtain(.42, 2.6, 1.95, 3.0, K.pbr("l_cu6", (.15, .036, .010), .8, col2=(.24, .060, .015), cscale=4), 2.0, 2, .10)
    K.light("AREA", (-1.2, -.9, 2.4), 95, (1, .84, .60), 1., (0, 2, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        flies(d, t)
        d["s"].set(t, (-.2, .3), 1.1, lt - .7, .1)
        k = ease(seg(u, .0, .35))
        z.location.y = lerp(2.7, 2.02, k)
        zi(T, t, z, (.56, -.30, 1.40, .4, .7), (-.30, -.24, 1.12, .1, .2), 1, yaw=.45, pitch=.02, brows=-.5, tilt=.06, blink=lt - .8)
        cl.location.x, cr.location.x = -.05 + .03 * math.sin(2 * t), .05 + .03 * math.sin(2.3 * t)
        dolly(u, (.55, -.55, 1.55), (.20, -.30, 1.58), (.05, 2.1, 1.42), (.05, 2.1, 1.46), 21, (-.04, .04))
        return {}
    return anim


def s_dry(S, T):
    """More lightning in the dry months: two swamps side by side as on a balance: left, dry and cracked, bubbles hard; over it, by this idea, a thick storm; the picture tears like paper."""
    P.air("dry33", .9)
    x, y = np.meshgrid(np.linspace(-7, 7, 160), np.linspace(.4, 14, 120))
    c = np.abs(np.sin(2.1 * x + 1.4 * np.sin(1.3 * y))) * np.abs(np.sin(1.9 * y + 1.2 * np.sin(1.7 * x)))
    K.mesh("dry", np.stack([x, y, -.10 * np.exp(-(c / .10) ** 2) + .05 * CO.noise(x, y, 2)], -1).reshape(-1, 3), OK.grid(160, 120), K.pbr("l_dry", (.24, .125, .045), .95, bump=.8, bscale=8, col2=(.36, .20, .075), cscale=1.4), None)
    L.reeds(40, ((-5, 5), (4, 8)), gap=.4, seed=3, h=(.5, 1.2))
    s = L.Swamp((0, 3.2, 0), 1.)
    st = L.Storm(c=(0, 24), s=.55, h=9, base=5.0, w=2.2, light=False, n=60, bolts=5)
    K.light("AREA", (-2, -1, 3), 110, (1, .86, .60), 1.2, (0, 3, .8)).visible_glossy = False

    def anim(t, lt, u):
        c_ = (lt * 1.1) % 1
        s.set(t, (0, .7), 1.1, lt - 1.2, .3, c_, .4)
        st.set(t, 1.6 * seg(u, .15, .4), [(.7, 0), (1.2, 3), (1.7, 1), (2.2, 4), (2.7, 2)], lt, rate=1.6)
        dolly(u, (-.9, -1.9, .95), (.5, -2.3, 1.15), (0, 5, 1.9), (0, 5, 2.2), 21, (-.05, .05))
        return {}
    return anim


def s_ask(S, T):
    """And is there more? Burghi and the swamp lean in from both sides with the same question on their faces."""
    d = bog()
    b = L.burghi()

    def anim(t, lt, u):
        flies(d, t)
        d["la"].rotation_euler = (.04 * math.sin(2 * t), .05 * math.sin(1.7 * t), 0)
        k = ease(seg(u, .1, .5))
        d["s"].set(t, (-.1, .1), 1.15, lt - .9, .12, 0, .7)
        d["s"].E.rotation_euler.y = -.12 * k
        bu(T, t, lt, b, -.98, 2.35, .30, z=0, look=(.1, .1), wide=1.2, brow=.9, tilt=.16 * k, arms=(1.2, 1.3), blink=lt - .9)
        dolly(u, (-.25, -.8, 1.05), (-.32, -.45, 1.10), (-.25, 2.8, .95), (-.28, 2.8, .98), 22, (.03, -.03))
        return {}
    return anim


def s_less(S, T):
    """Less! Twelve small clouds in a row like cups on a shelf, one for each month, each lit by its own lightning: the row swells to the ninth, the first two hardly glow; Ziad walks along it and points at the two weak ones."""
    P.air("nit33", .9)
    U.planks(-1, 5, 7)
    box(O.WOOD(0), None, (0, 3.6, 1.02), (6.0, .55, .07))
    for x in (-2.8, 0, 2.8):
        box(O.WOOD(1), None, (x, 3.6, .5), (.09, .45, 1.0))
    q = random.Random(6)
    A_ = (.10, .10, .22, .45, .62, .55, .60, .80, 1., .95, .70, .35)
    G_ = []
    for i, a in enumerate(A_):
        m = K.pbr("l_mc%d" % i, (.16, .19, .14), .95, bump=.8, bscale=6, emit=(1, .70, .20), es=0.)
        x = -2.62 + .476 * i
        h = .16 + .60 * a
        for j in range(12):
            v = q.random()
            r = .11 * (1.1 - .25 * v)
            ball(m, None, (x + q.uniform(-.11, .11), 3.55 + q.uniform(-.09, .05), 1.17 + h * v), (r * 1.15, r, r))
        o = L.bolt(None, (x, 3.38, 1.16), (x + .02, 3.36, 1.06), 40 + i, .010, glow("l_mb%d" % i, (1, .84, .42), 0), n=5, amp=.05)
        G_.append((m, o, a, i))
    z = L.ziad((0, 2.7, 0), .2)
    L.key(1.3, (0, 3, 1.4))

    def anim(t, lt, u):
        k = seg(u, .02, .5) * 13
        for m, o, a, i in G_:
            f = max(0, math.sin((6 + 3 * a) * t + 1.7 * i)) ** 3 * a * (k > i)
            H.power(m, (.10 * a * (k > i)) + 1.1 * f)
            H.power(bpy.data.materials["l_mb%d" % i], 8 * f)
        w_ = ease(seg(u, .30, .62))
        z.location.x = lerp(.95, -1.45, w_)
        zi(T, t, z, RL, (-.52, -.05, 1.28, .1, .9), 1, yaw=lerp(.1, -.45, w_), brows=.7, blink=lt - 1.2)
        z.location.z = .02 * abs(math.sin(6 * t)) * (0 < w_ < 1)
        dolly(u, (1.4, -1.6, 1.75), (-.75, -.75, 1.60), (.5, 3.5, 1.28), (-1.25, 3.5, 1.35), 21, (.05, -.04))
        return {}
    return anim


def s_innocent(S, T):
    """So he is innocent? The swamp's eyes become big and wet; Burghi's claw scratches the cap; the lamp goes from hard to soft."""
    d = bog()
    b = L.burghi()

    def anim(t, lt, u):
        flies(d, t)
        d["la"].rotation_euler = (0, .03 * math.sin(1.7 * t), 0)
        d["s"].set(t, (-.6, .4), 1.35, lt - 1.1, .08, 0, 1.2)
        bu(T, t, lt, b, -1.02, 2.3, .5, z=0, look=(.8, -.2), wide=.95, brow=.7, tilt=.08, arms=(2.5 + .15 * math.sin(10 * t), 1.2), blink=lt - .7)
        dolly(u, (.95, -.35, .95), (.55, .05, .92), (-.15, 2.8, .85), (-.02, 2.8, .82), 22, (-.05, .04))
        return {}
    return anim


def s_say(S, T):
    """Yes. Tell him you are sorry: Ziad with folded... calm hands, a small nod towards the swamp, a firefly sits on his bun."""
    d = bog(guy=True)
    d["s"].E.location = (1.15, 3.6, 0)
    z = L.ziad((-.35, 2.8, 0), .35)

    def anim(t, lt, u):
        flies(d, t)
        d["s"].set(t, (-.7, .2), 1.2, lt - .5, .08, 0, .9)
        k = ease(seg(u, .3, .5))
        zi(T, t, z, (.50 * k + .22 * (1 - k), -.28, 1.02 + .20 * k, .1, .8), RR, 1, yaw=lerp(-.35, .5, k), pitch=.06 + .08 * math.sin(PI * seg(u, .5, .75)), brows=.4, blink=lt - .9)
        dolly(u, (.35, .05, 1.45), (.05, .30, 1.45), (.10, 3, 1.25), (.15, 3, 1.25), 21, (.04, -.04))
        return {}
    return anim


def s_burp(S, T):
    """Sorry my friend: Burghi goes near, hand on heart; the swamp smiles, swells, swells, and: a green cloud, a leaf, a small frog on Burghi's nose."""
    d = bog()
    b = L.burghi()
    m = mat("l_frg", (.10, .34, .035), .3, coat=1.)
    f = K.empty("frg", (0, 0, 0))
    ball(m, f, (0, 0, .03), (.05, .055, .035))
    for s in (-1, 1):
        ball(m, f, (s * .025, -.025, .065), .018)
        ball(O.INK(), f, (s * .027, -.040, .068), .008)
        ball(m, f, (s * .05, .015, .012), (.020, .040, .012), (0, 0, s * .5))
    D = W.Dots(80, (.52, .78, .16), .35, "brp")
    q = np.random.default_rng(6).random((80, 4))

    def anim(t, lt, u):
        flies(d, t)
        B = .40
        p = seg(u, .12, B)
        g = max(0, u - B) * T.dur * .16
        g = max(0, lt - B * D_) if D_ else g
        d["s"].set(t, (-.7, .1), lerp(1.0, .55, p) + .6 * (g > 0), 9, .15 + 1.1 * (0 < g < .7), .55 * p if g == 0 else 0, .3)
        sw = 1 + .22 * p ** 2 * (g == 0)
        d["s"].E.scale.x = d["s"].E.scale.y = sw
        hit = seg(g, .05, .22)
        bu(T, t, lt, b, lerp(-.95, -1.18, hit), 2.35, .55 - .35 * hit, z=0, look=(lerp(.8, 0, hit), .0), wide=lerp(.9, 1.45, hit), brow=lerp(.9, -.6, seg(g, .5, .8)), tilt=lerp(.10, -.24 * math.exp(-1.5 * g), hit), arms=(1.6, 1.4 + .5 * hit), blink=lt - .7 if g == 0 else 9)
        a = np.array((-.10, 2.12, .42))
        v = np.clip(g * 2.6 - .4 * q[:, 0], 0, 3)
        X = a + v[:, None] * np.stack([-.62 - .3 * q[:, 1], -.20 + .4 * (q[:, 2] - .5), .42 * (q[:, 3] + .2)], -1)
        D.set(X, (.02 + .05 * q[:, 1]) * (v > 0) * np.maximum(0, 1 - v / 2.2))
        w = seg(g, .10, .45)
        f.location = tuple(np.array((-.12, 2.1, .45)) * (1 - w) + np.array((-1.10, 1.955, 1.415)) * w + np.array((0, 0, .5 * w * (1 - w)))) if g > .1 else (0, 0, -5)
        dolly(u, (.55, -.45, 1.05), (.0, -.15, 1.15), (-.35, 2.6, .90), (-.65, 2.6, 1.08), 21, (-.04, .06))
        return {}
    D_ = max(1.5, T.we(8) - T.w(8))
    return anim
