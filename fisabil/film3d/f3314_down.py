"""FILM 33, scene 14: come down from there.

Lines: 0 B I will hang the cup for it here, on the highest pole! | 1 Z Burghi! come down quickly! you are made of iron! | 2 B and what about that? | 3 Z lightning heats the air until it becomes hotter than the face of the Sun! | 4 B they did not write this in the advertisement! | 5 Z if you hear thunder, go into a closed house at once | 6 B and the fishers? who tells them? | 7 Z scientists made a lightning forecast! it tells them months before: will the season be strong? | 8 B a lightning forecast? I will present it! with a necktie!"""
import math
import random
from mathutils import Vector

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
SOURCES = [(3, 3, "NWS"), (5, 5, "NWS"), (7, 7, "IRI Columbia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_pole)), dict(t0=w(1) - .3, f=live(s_down)), dict(t0=w(2) - .3, f=live(s_hum)), dict(t0=w(3) - .3, f=live(s_hot)),
            dict(t0=g(3, .5), f=live(s_sunface)), dict(t0=w(4) - .3, f=live(s_slide)), dict(t0=w(5) - .3, f=live(s_inside)), dict(t0=g(5, .55), f=live(s_shut)),
            dict(t0=w(6) - .3, f=live(s_fishers)), dict(t0=w(7) - .3, f=live(s_forecast)), dict(t0=g(7, .5), f=live(s_months)), dict(t0=w(8) - .3, f=live(s_tie))]


def pole(x=0., y=3.4, h=6.):
    """The highest pole of the village: a long mast with iron steps; at its foot the jetty."""
    K.tube("mst", [(x, y, -1), (x, y, h)], .055, O.WOOD(1), None, [1.3, .8])
    for i in range(int(h / .34)):
        s = 1 if i % 2 else -1
        K.tube("stp", [(x, y, .3 + .34 * i), (x + s * .16, y - .02, .30 + .34 * i)], .013, U.IRON())
    ball(U.GOLD(), None, (x, y, h + .04), .075)


def s_pole(S, T):
    """I will hang the cup here! High over the lake, on the tip of a thin pole, Burghi balances with the gold cup; far under him the lamps of the village; behind him the dark cloud leans nearer."""
    oc = L.lake(1.)
    L.village(1.)
    st = L.Storm(c=(4, 30), s=1.1, h=15, base=6.2, watt=1.1)
    pole(0, 3.4, 5.6)
    b = L.burghi()
    c = L.cup(None, (0, 0, 0), .55)[0]
    K.light("AREA", (-1.8, .6, 7.6), 105, (1, .82, .56), 1., (0, 3.4, 6.5)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 1.0, [(1.1, 1), (2.6, 3)], lt, rate=1.1)
        s = .10 * math.sin(1.9 * t)
        bu(T, t, lt, b, .5 * s, 3.4, .1, z=5.70, look=(.4, .7), wide=1.2, brow=.7, tilt=s, arms=(1.5 + 2 * s, 2.55), blink=lt - 1.1)
        c.location, c.rotation_euler = (.50 + .9 * s, 3.18, 6.92 + .04 * math.sin(3 * t)), (0, s, .3)
        dolly(u, (-.9, .1, 8.4), (.45, -.35, 6.9), (.0, 4.2, 5.9), (.1, 3.8, 6.45), 20, (-.10, .08))
        return {}
    return anim


def s_down(S, T):
    """Come down! From the foot of the pole: Ziad, hands as a funnel at the mouth, looks up; the pole runs away into the sky, at its end a very small Burghi."""
    oc = L.lake(1.)
    st = L.Storm(c=(6, 34), s=1.1, h=16, base=6., watt=1.)
    pole(.55, 4.4, 5.2)
    U.planks(1.8, 5., 3.6, z=.0)
    z = L.ziad((-.30, 2.9, 0), .3)
    b = L.burghi()
    b.scale = (.55,) * 3
    L.key(1.3, (-.2, 2.9, 1.5))

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.0, [(.9, 0), (2.0, 2)], lt, rate=1.2)
        s = .12 * math.sin(2.4 * t)
        bu(T, t, lt, b, .55 + s * .3, 4.4, .2, z=5.28, look=(-.3, -.7), wide=1.1, brow=.6, tilt=s, arms=(1.5, 2.5), blink=9)
        k = seg(u, .55, .65)
        zi(T, t, z, tuple(l3((.13, -.30, 1.50), (.42, -.30, 1.35), k)) + (.5, .3), tuple(l3((-.13, -.30, 1.50), (-.42, -.30, 1.35), k)) + (.5, .3), 1, yaw=.15, pitch=-.42, brows=.9, blink=lt - .9)
        dolly(u, (-.65, .5, .55), (-.25, .3, .75), (.0, 3.2, 1.75), (.08, 3.4, 2.35), 16, (-.05, .05))
        return {}
    return anim


def s_hum(S, T):
    """And what about that? A thin hum: his bolts glow a little, the bow tie stands up, small lemon threads of glow sit on the cup, the cap and the claws like brushes."""
    oc = L.lake(.85)
    st = L.Storm(c=(4, 30), s=1.1, h=15, base=6.2, light=False)
    pole(0, 3.4, 5.6)
    b = L.burghi()
    c = L.cup(None, (.50, 3.16, 6.92), .55)[0]
    K.light("AREA", (-1.6, 1.0, 7.4), 80, (1, .82, .56), .8, (0, 3.4, 6.7)).visible_glossy = False
    m = glow("l_elm", (.80, 1, .30), 4.)
    q = random.Random(4)
    BR = []
    for cx, cy, cz in ((-.02, 3.36, 7.32), (.36, 3.16, 7.35), (.64, 3.16, 7.35), (-.44, 3.2, 6.55), (.44, 3.2, 6.9)):
        for i in range(9):
            a = lerp(-.8, .8, i / 8)
            BR.append((K.tube("elm", [(0, 0, 0)] * 4, .0055, m, None, [1.4, 1, .7, .1]), (cx, cy, cz), a, q.uniform(.10, .19), q.uniform(0, 6)))
    pl = K.light("POINT", (.2, 2.9, 7.2), 5, (.80, 1, .35), .1)
    pl.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .03)
        st.set(t, .25, (), lt, rate=.6)
        k = ease(seg(u, .05, .5))
        H.power(m, 4.5 * k * (.8 + .2 * math.sin(40 * t)))
        pl.data.energy = 6 * k
        bu(T, t, lt, b, .008 * math.sin(50 * t) * k, 3.4, .08, z=5.70, look=(.7 * math.sin(2.2 * t), .5 * k), wide=lerp(.9, 1.4, k), brow=lerp(0, 1, k), tilt=.05, arms=(1.5, 2.5), blink=lt - .7)
        for o, p, a, l, f in BR:
            l_ = l * k * (.8 + .2 * math.sin(23 * t + f))
            A.pts(o, [(p[0] + math.sin(a) * l_ * j / 3 + .012 * math.sin(37 * t + 2 * j + f) * j / 3, p[1], p[2] + math.cos(a) * l_ * j / 3) for j in range(4)])
        dolly(u, (.45, 1.1, 6.75), (-.05, 1.55, 6.85), (.08, 3.4, 6.80), (.08, 3.4, 6.95), 21, (.05, -.05))
        return {}
    return anim


def s_hot(S, T):
    """Lightning heats the air: inside a bolt: we fly along the channel: a gold-white tube, walls of amber air burst away from it in rings."""
    P.air("nit33", .5)
    core = glow("l_cor", (1, .72, .26), 3.4)
    q = random.Random(8)
    pts = [(.55 * math.sin(1.3 * i + 1) * (i > 0) + q.uniform(-.15, .15), 2.0 + 1.35 * i, 1.4 + .45 * math.sin(2.1 * i) + q.uniform(-.1, .1)) for i in range(22)]
    K.tube("cor", pts, .07, core)
    for i in range(2, 21, 2):
        s = 1 if i % 4 else -1
        p = np.array(pts[i])
        K.tube("cob", [tuple(p), tuple(p + np.array((s * .9, .5, .5 * s))), tuple(p + np.array((s * 1.5, 1.3, .3)))], .035, core, None, [1.2, .8, .1])
    RG = [ring(K.pbr("l_ar%d" % (i % 3), ((1, .42, .05), (1, .30, .03), (1, .58, .12))[i % 3], .5, emit=((1, .42, .05), (1, .24, .02), (1, .58, .12))[i % 3], es=1.3), None, pts[i], 1., .045, (PI / 2, 0, 0)) for i in range(1, 21)]
    D = W.Dots(260, (1, .62, .16), 5., "ion")
    r = np.random.default_rng(3).random((260, 4))
    Pn = np.array(pts)

    def anim(t, lt, u):
        H.power(core, 3.4 + 1.2 * math.sin(37 * t))
        for i, o in enumerate(RG):
            v = (.9 * t + .13 * i) % 1
            s = .15 + 1.5 * v
            o.scale = (s, s, max(.05, 1 - v))
        v = (r[:, 0] + .7 * t) % 1
        a = 2 * PI * r[:, 1]
        y = r[:, 2] * 26 + 1.5
        i = np.clip((y - 2) / 1.35, 0, 20.99)
        c = np.stack([np.interp(y, Pn[:, 1], Pn[:, 0]), y, np.interp(y, Pn[:, 1], Pn[:, 2])], -1)
        R = .12 + 1.6 * v
        D.set(c + np.stack([R * np.cos(a), 0 * a, R * np.sin(a)], -1), .022 * (1 - v))
        y0 = lerp(-1.2, 7.5, u)
        dolly(u, (2.0, -2.2, 2.3), (-1.7, 5.2, 2.5), (.1, 6, 1.4), (.1, 14, 1.4), 18, (-.15, .18))
        return {}
    return anim


def s_sunface(S, T):
    """Hotter than the face of the Sun! The Sun with a face looks over the horizon, sees the bolt, breaks out in sweat, and holds a leaf fan."""
    oc = L.lake(.9)
    su = K.empty("sun", (-1.9, 12, 1.6))
    m = K.pbr("l_snf", (1, .46, .06), .6, bump=.4, bscale=3, col2=(1, .30, .03), cscale=2, emit=(1, .42, .05), es=1.1)
    ball(m, su, (0, 0, 0), 1.9)
    for i in range(20):
        a = 2 * PI * i / 20
        K.tube("sry", [(2.05 * math.cos(a), .3, 2.05 * math.sin(a)), (2.55 * math.cos(a + .10), .3, 2.55 * math.sin(a + .10)), (2.75 * math.cos(a), .3, 2.75 * math.sin(a))], .20, m, su, [1.2, .8, .1])
    e = H.Eyes(su, 1.55, 1.7, gap=.62, z=0, brow=mat("l_sbr", (.40, .10, .01), .6))
    for y, *_ in e.e:
        y.location.z += .35
    mo = ball(mat("l_smo", (.18, .025, .008), .6), su, (.0, -1.83, -.62), (.22, .10, .16))
    dr = [ball(K.pbr("l_drp", (.25, .62, .48), .02, coat=1., alpha=.7, emit=(.45, .95, .72), es=.35), su, (0, 0, -20), (.10, .06, .16)) for _ in range(6)]
    st = L.Storm(c=(9, 34), s=1.0, seed=6, h=15, watt=1.6)
    fb = L.bolt(None, (2.9, 11, 8), (2.4, 10.6, .0), 71, .085, glow("l_fb", (1, .90, .58), 12), n=17, amp=.75)
    pg = K.light("POINT", (2.3, 9.5, 3), 0, (1, .86, .5), .4)
    pg.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .045)
        on = (lt > .25) * (.55 + .45 * (math.sin(33 * t) > -.3))
        H.power(bpy.data.materials["l_fb"], 13 * on)
        pg.data.energy = 900 * on
        st.set(t, .8, (), lt)
        k = ease(seg(u, .1, .3))
        su.location.z = 1.6 - .35 * seg(u, .3, 1)
        su.rotation_euler = (0, .05 * math.sin(3 * t), .25 * k)
        e.set((.8 * k, .2), lerp(.6, 1.35, k), 9, .9 * k)
        mo.scale = (.16 + .10 * k, .10, .06 + .18 * k)
        for i, o in enumerate(dr):
            v = (.7 * t + i / 6) % 1
            x = (-1.05, 1.0, -.7, .75, -1.3, 1.25)[i]
            o.location = (x, -1.55 + .25 * abs(x), 1.1 - 1.7 * v * v) if k > .5 else (0, 0, -20)
        dolly(u, (.5, -.9, 1.6), (-.1, .1, 1.7), (.1, 10, 2.2), (.15, 10, 2.2), 19, (.05, -.05))
        return {}
    return anim


def s_slide(S, T):
    """They did not write this in the advertisement! Down the pole like a fire fighter, spinning round it, smoke at the claws; the camera falls with him; the job paper flies past."""
    oc = L.lake(1.)
    st = L.Storm(c=(5, 34), s=1.1, h=16, base=6., watt=1.4)
    pole(0, 3.4, 5.6)
    U.planks(1.8, 5., 3.6, z=.0)
    b = L.burghi()
    p = L.note("s33_ad.png", .46, .32)
    D = W.Dots(90, (.55, .50, .34), .05, "smk")
    q = np.random.default_rng(3).random((90, 4))
    K1 = K.light("AREA", (-1.6, .9, 5.8), 110, (1, .82, .56), .9, None)
    K1.visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 1.3, [(.4, 0), (1.3, 3), (2.1, 1)], lt, rate=1.5)
        k = seg(u, .06, .88)
        z = lerp(5.2, .05, k * k * (1.6 - .6 * k))
        a = 7.5 * k
        bu(T, t, lt, b, .34 * math.sin(a), 3.4 - .34 * math.cos(a), a * .0 + .5 * math.sin(a), z=z, look=(0, -.8), wide=1.5, brow=1., tilt=.15 * math.sin(a), arms=(2.1, 2.1), blink=9)
        K1.location.z = z + 1.9
        K1.rotation_euler = Vector((1.6, 2.4, -.9)).to_track_quat("-Z", "Y").to_euler()
        p.location, p.rotation_euler = (.75 + .1 * math.sin(3 * t), 2.9, z + 1.5 + .7 * math.sin(2.2 * lt)), (1.4 + .4 * math.sin(4 * t), .3 * math.sin(3 * t), .3)
        v = (q[:, 0] + 1.3 * t) % 1
        D.set(np.stack([.12 * (q[:, 1] - .5) * (1 + 4 * v), 3.3 + .1 * q[:, 2], z + 1.05 + 1.6 * v], -1), .015 + .05 * v * (1 - v))
        c = z + 1.0
        dolly(u, (.55, .05, lerp(6.3, 1.45, 0)), (-.25, .05, 1.35), (0, 3.4, 6.0), (0, 3.4, 1.1), 20, (.08, -.08))
        cam = bpy.context.scene.camera
        cam.location.z = c + .25
        cam.rotation_euler = (Vector((0, 3.3, c)) - cam.location).to_track_quat("-Z", "Y").to_euler()
        return {}
    return anim


def hut():
    """Inside a stilt house: warm: plank walls, a window with the storm behind, lamp, pots, a hammock."""
    P.air("nit33", .9)
    U.planks(-1.2, 4.6, 7, across=True)
    for i in range(21):
        x = -4.2 + .42 * i
        if .55 < x < 1.75:
            box(O.WOOD(i % 3), None, (x, 4.5, .50), (.405, .07, 1.0), bevel=.006)
            box(O.WOOD(i % 3), None, (x, 4.5, 2.65), (.405, .07, .9), bevel=.006)
        else:
            box(O.WOOD(i % 3), None, (x, 4.5, 1.55), (.405, .07, 3.1), bevel=.006)
    for x in (.52, 1.80):
        box(O.WOOD(0), None, (x, 4.44, 1.6), (.09, .10, 1.32))
    for z in (.98, 1.60, 2.22):
        box(O.WOOD(0), None, (1.16, 4.44, z), (1.30, .10, .07))
    box(K.pbr("l_win", (.30, .60, .45), .03, coat=1., alpha=.10), None, (1.16, 4.47, 1.6), (1.2, .01, 1.2), bevel=0)
    la = K.empty("hla", (-.55, 3.5, 2.55))
    V.lathe("hla", [(.24, 0), (.21, .06), (.08, .15), (.04, .17), (0, .18)], K.pbr("l_ish", (.020, .13, .07), .25, coat=1.), la, n=50)
    ball(glow("l_ibl", (1, .76, .36), 5.), la, (0, 0, .05), .055)
    K.tube("hla", [(0, 0, .17), (0, 0, 2)], .008, U.IRON(), la)
    l = K.light("SPOT", (0, 0, 0), 190, (1, .80, .46), .08, None, la)
    l.data.spot_size, l.data.spot_blend = 2.0, .7
    l.visible_glossy = False
    for i, (x, c) in enumerate(((-2.4, U.TERRA), (-1.95, U.GOLD), (-1.55, U.TEAL))):
        V.lathe("pot", [(0, 0), (.13, 0), (.17, .10), (.14, .22), (.10, .25), (.12, .28), (0, .27)], c(), None, n=50).location = (x, 4.2, 1.60)
    box(O.WOOD(1), None, (-2.0, 4.25, 1.57), (1.5, .36, .05))
    K.light("AREA", (-2.0, .0, 2.4), 85, (1, .82, .56), 1.1, (0, 3, 1.2)).visible_glossy = False
    st = L.Storm(c=(5, 34), s=1.0, seed=5, h=15, watt=1.3)
    return st, la


def s_inside(S, T):
    """If you hear thunder, go into a closed house: a warm room; the window flashes; Ziad with a finger at the ear: listen: boom."""
    st, la = hut()
    z = L.ziad((-.25, 3.0, 0), .15)
    b = L.burghi()

    def anim(t, lt, u):
        br = st.set(t, 1.4, [(.3, 0), (.7, 3), (1.9, 1)], lt, rate=1.)
        s = .05 * math.exp(-2.2 * max(0, lt - .9)) * math.sin(17 * lt) * (lt > .9)
        la.rotation_euler = (0, .10 * math.sin(1.9 * t) + s, 0)
        zi(T, t, z, (.24, -.12, 1.62, .1, .5), (-.42, -.34, 1.16, .1, .8), 1, yaw=-.15 + .25 * math.sin(.9 * t), tilt=.10, brows=.5, blink=lt - .8)
        bu(T, t, lt, b, -1.15, 3.15, .55, z=.02 + abs(s), look=(.8, .5), wide=1.3, brow=.9, tilt=.05 + s, arms=(2.2, 2.2), blink=lt - 1.5)
        dolly(u, (.35, -.55, 1.45), (-.05, -.10, 1.50), (.0, 3.4, 1.35), (.05, 3.4, 1.42), 20, (.05, -.05))
        return {}
    return anim


def s_shut(S, T):
    """A closed house, at once: from outside: rain over the lake, the lit hut on stilts; door and shutters clap to: one, two, three; the bolt goes down far off; inside all is well."""
    oc = L.lake(1.05)
    st = L.Storm(c=(7, 34), s=1.1, watt=1.5)
    h = L.house((0, 7.2, 0), 1.35, .15, 0)
    n = 330
    q = np.random.default_rng(3).random((n, 4))
    R = [K.tube("rai", [(0, 0, 0), (0, 0, 0)], .0045, K.pbr("l_rai", (.40, .70, .55), .2, emit=(.5, .9, .7), es=.35)) for _ in range(0)]
    ln = K.mesh("rai", np.zeros((n * 4, 3)), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], K.pbr("l_rai", (.45, .75, .60), .3, emit=(.5, .9, .7), es=.45), None)
    ln.visible_shadow = False
    F_ = [o for o in bpy.data.objects if o.name.startswith("hou") and o.parent is None]
    K.light("AREA", (-3, 2, 4), 170, (1, .82, .56), 1.4, (0, 7, 1.8)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(1.5 * t, .055)
        st.set(t, 1.5, [(.2, 0), (.9, 2), (1.6, 4), (2.3, 1)], lt, rate=1.7)
        v = (q[:, 0] + 1.5 * t * (.8 + .4 * q[:, 1])) % 1
        x, y = -4.5 + 9 * q[:, 2] - .5 * v, 1.5 + 9 * q[:, 3]
        z = 5.5 * (1 - v)
        w, l = .0035 * (.6 + .12 * y), .30
        X = np.stack([np.stack([x - w, y, z], -1), np.stack([x + w, y, z], -1), np.stack([x + w + .03, y, z + l], -1), np.stack([x - w + .03, y, z + l], -1)], 1)
        ln.data.vertices.foreach_set("co", X.reshape(-1).astype("f"))
        ln.data.update()
        dolly(u, (-1.4, -1.4, 1.3), (.3, 1.1, 1.8), (.1, 7.2, 1.9), (.05, 7.2, 2.0), 21, (-.06, .05))
        return {}
    return anim


def s_fishers(S, T):
    """And the fishers? who tells them? Through the wet window: small lamps of canoes on the dark lake; Burghi's nose... face at the pane, his claw draws a little boat in the mist."""
    st, la = hut()
    oc = U.Ocean(None, (-26, 30), (6, 60), (160, 160), .0, 0, pw=.9)
    b = L.burghi()
    CC = []
    for i, (x, y) in enumerate(((1.0, 9.5), (2.4, 12), (3.0, 17), (1.6, 15), (4.6, 21))):
        c = L.canoe(.8, i % 3, True)
        CC.append((c, x, y))
    dr = K.tube("dbt", [(0, 0, 0)] * 30, .009, mat("l_mst", (.70, .92, .74), .6), None)
    PT = [(-.20, .0), (-.13, -.10), (.13, -.10), (.20, .0), (-.20, .0)]
    P_ = [(1.12 + x, 4.42, 1.86 + z) for x, z in PT] + [(1.12, 4.42, 1.86), (1.12, 4.42, 2.05), (1.24, 4.42, 1.92), (1.12, 4.42, 1.90)]
    seglen = np.linspace(0, 1, len(P_))

    def at(v):
        return tuple(np.interp(v, seglen, [p[k] for p in P_]) for k in range(3))

    def anim(t, lt, u):
        oc.set(t, .05)
        st.set(t, 1.1, [(.6, 0), (1.7, 3)], lt, rate=1.2)
        for i, (c, x, y) in enumerate(CC):
            c.location, c.rotation_euler = (x + .2 * math.sin(.5 * t + i), y, .03 * math.sin(1.4 * t + i)), (.05 * math.sin(1.3 * t + i), .04 * math.sin(t + i), .3 * i)
        k = max(.03, ease(seg(u, .05, .8)))
        A.pts(dr, [at(k * i / 29) for i in range(30)])
        bu(T, t, lt, b, .52, 3.80, PI - .55, z=.10, look=(.4, .3), wide=1.1, brow=.9, tilt=.08, arms=(2.05 + .15 * math.sin(9 * t), 1.1), blink=lt - 1.2)
        dolly(u, (.25, 1.0, 1.55), (.62, 1.6, 1.62), (.85, 4.5, 1.55), (.95, 4.5, 1.62), 21, (-.05, .05))
        return {}
    return anim


def card(i, k):
    """A wooden forecast card with a little cloud and k bolts."""
    e = K.empty("crd", (0, 0, 0))
    box(U.CREAM() if i % 2 else K.pbr("l_ccd", (.84, .66, .34), .8), e, (0, 0, 0), (.52, .035, .66), bevel=.03)
    m = K.pbr("l_ccl", (.045, .12, .095), .8)
    for x, z, r in ((-.10, .11, .075), (0, .16, .10), (.11, .12, .080), (.02, .08, .08)):
        ball(m, e, (x, -.02, z), (r, .02, r))
    for j in range(k):
        x = -.085 * (k - 1) + .17 * j
        K.mesh("cbo", [(x + a, y, z) for y in (-.032, -.020) for a, z in ((.02, .02), (.06, .02), (.025, -.08), (.055, -.08), (-.035, -.24), (-.005, -.11), (-.035, -.11))], [tuple(range(6, -1, -1)), tuple(range(7, 14))] + [(q, (q + 1) % 7, 7 + (q + 1) % 7, 7 + q) for q in range(7)], glow("l_cbo", (1, .52, .05), 1.3), e)
    return e


def s_forecast(S, T):
    """Scientists made a lightning forecast! A studio on the raft: a big wooden board of the lake; Ziad pushes a cloud card with three bolts onto it; a lamp rail, storm behind."""
    oc = L.lake(.95)
    st = L.Storm(c=(9, 38), s=1.1, watt=1.1)
    L.raft((0, 3.4, .05), 4.4, 2.6)
    box(O.WOOD(0), None, (.52, 3.95, 1.30), (2.0, .08, 1.45), bevel=.02)
    box(K.pbr("l_bld", (.20, .30, .12), .85, bump=.4, bscale=10), None, (.52, 3.90, 1.30), (1.86, .03, 1.30), bevel=.01)
    lk = K.pbr("l_blk", (.015, .22, .19), .3, coat=.6)
    V_ = [(.46 * math.cos(a) * (1 + .10 * math.sin(3 * a)), .40 * math.sin(a) * (1 + .12 * math.cos(2 * a))) for a in np.linspace(0, 2 * PI, 50)[:-1]]
    ov = K.mesh("blk", [(x, 0, z) for x, z in V_], [tuple(range(49))], lk, None)
    ov.location = (.62, 3.878, 1.18)
    K.tube("bch", [(.62, 3.875, 1.5), (.58, 3.875, 1.70), (.66, 3.875, 1.93)], .055, lk)
    for x, z in ((-.12, 1.55), (.05, .95), (1.25, 1.55), (1.22, .92), (.12, 1.78)):
        K.tube("mtk", [(x - .10, 3.875, z - .06), (x, 3.875, z + .07), (x + .10, 3.875, z - .06)], .014, U.TERRA())
    for x in (-.35, 1.40):
        cyl(O.WOOD(1), None, (x, 3.98, .65), .04, 1.3)
    z = L.ziad((-.85, 3.15, .05), .35)
    c = card(0, 3)
    c.scale = (.72,) * 3
    L.key(1.35, (0, 3.4, 1.4))

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 1.0, [(.8, 0), (2.2, 3)], lt)
        k = ease(seg(u, .12, .50))
        h = l3((.40, -.40, 1.05), (.62, .10, 1.38), k)
        zi(T, t, z, (*h, .1, .6), RR, 1, yaw=lerp(-.10, .45, seg(u, .1, .3)) - .5 * ease(seg(u, .6, .75)), brows=.8, blink=lt - .9)
        a = .35
        w = np.array((-.85 + h[0] * math.cos(a) - h[1] * math.sin(a), 3.15 + h[0] * math.sin(a) + h[1] * math.cos(a), .05 + h[2]))
        c.location = tuple(l3(tuple(w + np.array((.20, -.10, .02))), (.62, 3.82, 1.22), k))
        c.rotation_euler = (0, .08 * math.sin(4 * t) * (1 - k), .2 * (1 - k))
        dolly(u, (-.45, -.75, 1.40), (.10, -.35, 1.45), (-.05, 3.5, 1.28), (.0, 3.5, 1.30), 20, (-.05, .05))
        return {}
    return anim


def s_months(S, T):
    """Months before: will the season be strong? Along a line over the water hang cards, month after month: one bolt, two, three; the wind turns them round one by one; a canoe with a fisher stops and reads."""
    oc = L.lake(1.05)
    st = L.Storm(c=(-6, 36), s=1.1, watt=1.1)
    CR = []
    for i, k in enumerate((1, 1, 2, 2, 3, 3, 2)):
        c = card(i, k)
        CR.append((c, (-1.95 + .66 * i, 4.6 - .10 * i, 1.60 - .12 * math.sin(PI * i / 6))))
    K.tube("cln", [(-2.6, 4.7, 2.12)] + [(x, y, z + .37) for _, (x, y, z) in CR] + [(2.7, 3.9, 2.12)], .010, U.CREAM())
    for x, y in ((-2.6, 4.7), (2.7, 3.9)):
        cyl(O.WOOD(1), None, (x, y, .9), .05, 2.6)
    c0 = L.canoe(.72, 0, True)
    F = folk("captain", (0, 0, 0), .3, .62)
    L.key(1.5, (0, 4.4, 1.3))

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.1, [(.7, 0), (1.8, 2)], lt)
        for i, (c, p) in enumerate(CR):
            k = ease(seg(u, .05 + .10 * i, .20 + .10 * i))
            c.location = p
            c.rotation_euler = (.05 * math.sin(2 * t + i), 0, PI * (1 - k) + .08 * math.sin(1.7 * t + i))
        x = lerp(-2.0, -.25, ease(u))
        s = .03 * math.sin(1.5 * t)
        c0.location, c0.rotation_euler = (x, 3.6, .02 + s), (.03 * math.sin(1.3 * t), .03 * math.sin(t), .05)
        F.R.location = (x, 3.6, .07 + s)
        F.H.rotation_euler = (-.30, 0, .5)
        dolly(u, (-1.3, -.7, 1.15), (.5, -.9, 1.35), (-.8, 4.4, 1.2), (.25, 4.4, 1.25), 21, (-.06, .06))
        return {}
    return anim


def s_tie(S, T):
    """I will present it! With a necktie! Burghi before the board as the forecaster: a far too long yellow-green tie to the wheel, a pointer in the claw, hair... cap combed; he bows to the camera; the tie catches in the wheel."""
    oc = L.lake(.95)
    st = L.Storm(c=(8, 38), s=1.1, watt=1.1)
    L.raft((0, 3.2, .05), 3.6, 2.2)
    b = L.burghi(badge=False)
    B = bpy.data.objects["b_body"]
    bpy.data.objects.remove(bpy.data.objects["tie"]) if "tie" in bpy.data.objects else None
    m = K.pbr("l_ntk", (.62, .56, .05), .6, coat=.2)
    m2 = K.pbr("l_nt2", (.05, .22, .12), .6)
    kn = box(m, B, (0, -.285, .345), (.095, .06, .085), bevel=.02)
    tb = K.mesh("ntk", [(0, 0, 0)] * (30 * 5), OK.grid(5, 30), m, None)
    tb.modifiers.new("s", "SOLIDIFY").thickness = .012
    SP = [box(m2, None, (0, 0, 0), (.12, .016, .028), bevel=.003) for _ in range(7)]
    pt = K.empty("ptr", (0, 0, 0))
    K.tube("ptr", [(0, 0, 0), (0, 0, .62)], .014, O.WOOD(1), pt, [1.2, .7])
    ball(U.TERRA(), pt, (0, 0, .63), .026)
    CR = []
    for i, k in enumerate((1, 2, 3)):
        c = card(i, k)
        c.scale = (.85,) * 3
        c.location = (-1.15 + .52 * i + (1.28 if i else 0), 3.9, 1.35 + .12 * (i % 2))
        CR.append(c)
    CR[1].location, CR[2].location = (.62, 3.9, 1.55), (1.15, 3.9, 1.35)
    L.key(1.35, (0, 3, 1.3))

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, 1.0, [(.6, 0), (1.9, 3)], lt)
        bw = math.sin(PI * seg(u, .55, .85))
        bu(T, t, lt, b, -.18, 2.8, .05, z=.08, look=(0, .1), wide=1.15, brow=.6, tilt=.05 * math.sin(2.4 * t), nod=.45 * bw, arms=(1.2, lerp(2.3, 1.6, bw)), blink=lt - 1.)
        a = B.matrix_world @ Vector((0, -.30, .31))
        for i in range(3):
            CR[i].rotation_euler = (0, .05 * math.sin(2 * t + i), 0)
        n = 30
        X = []
        C_ = []
        for i in range(n):
            v = i / (n - 1)
            c = np.array((a[0] + .05 * v * math.sin(3 * t + 4 * v), a[1] - .06 - .10 * math.sin(PI * min(1, v * 1.4)) - .05 * v, a[2] - .80 * v))
            C_.append(c)
            w = .035 + .055 * v if v < .92 else .09 * (1 - v) / .08
            X += [(c[0] + w * q, c[1], c[2]) for q in (-1, -.5, 0, .5, 1)]
        tb.data.vertices.foreach_set("co", np.array(X, "f").reshape(-1))
        tb.data.update()
        for i, o in enumerate(SP):
            c = C_[4 + 3 * i]
            o.location, o.rotation_euler = (c[0], c[1] - .008, c[2]), (0, .5, 0)
            o.scale.x = .55 + .10 * i
        pt.location, pt.rotation_euler = (.24, 2.45, lerp(1.10, .85, bw)), (-.5, .55 + .12 * math.sin(3 * t), 0)
        dolly(u, (.45, -.25, 1.30), (.0, .25, 1.25), (.05, 3, 1.10), (.02, 3, 1.12), 20, (.05, -.05))
        return {}
    return anim
