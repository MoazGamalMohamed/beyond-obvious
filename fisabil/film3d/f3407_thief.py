"""FILM 34, scene 7: seventy years of insults.

Lines: 0 B I know who began! Velo came to steal the eggs! | 1 Z possible, but the egg charge is dangerous in this desert | 2 B why dangerous? | 3 Z a hundred years ago they found a nest here and on it a strange dinosaur | 4 B a thief! hold them at once! | 5 Z so they said, and named them Oviraptor: the egg thief! | 6 Z seventy years later an egg like it, with a little one inside | 7 B whose little one? | 8 Z a little one of the thief's own family! | 9 B wait, they sat on their own eggs?! | 10 Z yes: not stealing: guarding their children | 11 B seventy years of insults, and nobody said sorry!"""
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
    import gobi as Y
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "AMNH"), (3, 3, "Smithsonian"), (5, 5, "Wikipedia"), (6, 6, "Smithsonian"), (10, 10, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_burglar)), dict(t0=w(1) - .3, f=live(s_danger)), dict(t0=w(2) - .3, f=live(s_why)), dict(t0=w(3) - .3, f=live(s_find)),
            dict(t0=w(4) - .3, f=live(s_caught)), dict(t0=w(5) - .3, f=live(s_name)), dict(t0=w(6) - .3, f=live(s_egg)), dict(t0=w(7) - .3, f=live(s_whose)),
            dict(t0=w(8) - .3, f=live(s_hatch)), dict(t0=w(9) - .3, f=live(s_sits)), dict(t0=w(10) - .3, f=live(s_guard)), dict(t0=w(11) - .3, f=live(s_sorry))]


def rope(E, pts, r=.012):
    return K.tube("rpe", pts, r, mat("w_rop", (.46, .30, .12), .9), E)


def s_burglar(S, T):
    """Velo came to steal the eggs! In Burghi's head: a moonlit night, Velo on the tips of the toes, a sack on the back, a black band over the eyes; round the nest hang little bells on a string: ting! Burghi's lamp catches them."""
    Y.dunes("nit34", 1., 6)
    E, L_ = Y.nest((.75, 2.0, .0), 1.15)
    R = Y.Raptor((-1.0, 2.1, .015), PI / 2)
    mk = ring(mat("w_bnd", (.012, .010, .008), .8), R.H, (0, -.01, .045), .070, .020, (PI / 2 - .35, 0, 0))
    mk.scale = (1.0, .75, 1.5)
    sk = ball(K.pbr("w_sck", (.40, .25, .10), .95, bump=.8, bscale=50), R.B, (0, .14, .27), (.17, .21, .17))
    K.tube("sck", [(0, -.05, .30), (0, -.16, .36)], .05, sk.active_material, R.B, [1, .6])
    BL = []
    for i in range(9):
        a = PI * .75 + i / 8 * 1.5 * PI
        p = (.75 + .95 * math.cos(a), 2.0 + .95 * math.sin(a))
        cyl(O.WOOD(0), None, (*p, .16), .014, .34)
        if i:
            K.tube("rpe", [(*p0, .31), ((p[0] + p0[0]) / 2, (p[1] + p0[1]) / 2, .25), (*p, .31)], .006, mat("w_rop", (.46, .30, .12), .9), None)
            e = K.empty("bel", ((p[0] + p0[0]) / 2, (p[1] + p0[1]) / 2, .245))
            V.lathe("bel", [(.045, -.085), (.036, -.05), (.026, -.015), (0, 0)], U.GOLD(), e, n=30)
            BL.append(e)
        p0 = p
    sp = K.light("SPOT", (2.4, -.6, 1.7), 0, (1, .80, .42), .06, (-.3, 2.1, .7))
    sp.data.spot_size, sp.data.spot_blend = .55, .3

    def anim(t, lt, u):
        k = seg(u, .66, .72)
        x = lerp(-1.75, -.72, min(1, u / .66))
        st = .06 * abs(math.sin(6 * x))
        R.E.location = (x, 2.1, .015 + st)
        R.set(t, walk=x if k < 1 else None, look=(-.75 * k, .15 - .3 * (1 - k)), jaw=.35 * k, crouch=.18 * (1 - k), pitch=.10 * (1 - k), arms=((-1.2 - .9 * k, -.6, .3 + .5 * k),) * 2, lid=0)
        for i, e in enumerate(BL):
            e.rotation_euler = (.7 * math.sin(26 * t + i) * k, .5 * math.sin(22 * t + 2 * i) * k, 0)
        sp.data.energy = 900 * k
        dolly(u, (.55, -.9, .55), (-.15, -.75, .75), (-.10, 2.1, .50), (-.10, 2.1, .55), 23, (.06, -.05))
        return {}
    return anim


def s_danger(S, T):
    """The egg charge is dangerous in this desert: the charge is an egg, tall as Ziad, that stands on its point on a dune crest; it leans; Ziad holds it with one finger."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.1, (0, 2, 1))
    z = Y.ziad((-.75, 2.1, 0), .55)
    E = K.empty("beg", (.42, 2.15, -.03))
    v, n = [], 90
    a, h = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 70))
    r = .46 * np.sqrt(np.clip(1 - (2 * h - 1) ** 2, 0, 1)) * (1 + .16 * (h - .5)) * (1 + .010 * np.sin(26 * a + 5 * np.sin(9 * h)))
    K.mesh("beg", np.stack([r * np.cos(a), r * np.sin(a), 1.75 * h], -1).reshape(-1, 3), OK.grid(n, 70), K.pbr("w_beg", (.20, .34, .22), .4, bump=.45, bscale=30, col2=(.42, .44, .26), cscale=5, coat=.3), E)
    C = [K.tube("crk", [(.02 * math.sin(3 * i + j) + .10 * (j - 2), -.462 + .03 * abs(j - 2) + .02 * abs(i - 3), .95 + .09 * i) for i in range(6)], .006, O.INK(), E) for j in (1, 3)]

    def anim(t, lt, u):
        w = .10 * math.sin(2.6 * t) * (1 - .4 * u) + .10 * math.sin(PI * seg(u, .5, .8))
        E.rotation_euler = (.04 * math.sin(1.9 * t), w, 0)
        for i, c in enumerate(C):
            c.scale = (1, 1, 1) if u > .55 + .15 * i else (0, 0, 0)
        zi(T, t, z, (.58, -.24, 1.30 + .1 * w, .0, .2), RR, 1, yaw=.55, pitch=-.05, lean=-.2 * w, brows=.5, blink=lt - 1.1)
        dolly(u, (.8, -1.2, .45), (.2, -1.1, .85), (-.05, 2.1, .95), (-.05, 2.1, .95), 23, (-.07, .05))
        return {}
    return anim


def s_why(S, T):
    """And why is it dangerous? Burghi has an egg on a spoon in the mouth... no: on the hat: it rolls round the brim, Burghi follows it with both eyes, bends, catches it behind the back."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.2, (0, 1.9, 1))
    b = Y.burghi()
    g = ball(K.pbr("w_egg", (.30, .36, .24), .45, bump=.5, bscale=60, col2=(.42, .42, .25), cscale=8, coat=.15), None, (0, 0, 0), (.075, .075, .125))

    def anim(t, lt, u):
        a = 7 * u
        bu(T, t, lt, b, .05, 2.0, 0, z=.03, look=(.8 * math.sin(a), .5), wide=1.3, brow=.7, tilt=-.16 * math.sin(a), nod=.10 * math.cos(a), arms=(2.1, 2.1), blink=9)
        g.location = (.05 + .37 * math.sin(a), 2.0 - .36 * math.cos(a), 1.50 + .05 * math.sin(a) * -math.sin(a) + .03 * abs(math.sin(2 * a)))
        g.rotation_euler = (1.4, 0, 2 * a)
        dolly(u, (-.35, -.35, 1.45), (.25, -.40, 1.25), (.05, 2.0, 1.22), (.05, 2.0, 1.25), 25, (.05, -.05))
        return {}
    return anim


def s_find(S, T):
    """A hundred years ago: red cliffs, an old car with a spare wheel, a hunter of bones on the knees with a broom; under it the nest and over the nest a skeleton with spread arms; the lamp light goes over it."""
    P.air("eve34", 1.)
    Y.dunes("eve34", 1., 3, m=2, flat=7, amp=2.4)
    Y.key(1.2, (0, 2, .5))
    E, L_ = Y.nest((.15, 1.9, .02), 1.35)
    R = Y.Raptor((.15, 1.98, -.20), .35, 1., "bone")
    m = folk("sailor", (-1.05, 2.35, 0), .75, .95)
    br = K.empty("brm", (0, 0, 0))
    cyl(O.WOOD(0), br, (0, 0, .16), .014, .20)
    for i in range(9):
        K.tube("brm", [(0, 0, .06), (.05 * math.cos(i), .05 * math.sin(i), -.02)], .007, U.SAFF(), br)
    c = K.empty("car", (1.9, 5.2, 0))
    c.rotation_euler.z = -.6
    bm = K.pbr("w_car", (.028, .13, .075), .35, coat=.6)
    box(bm, c, (0, 0, .75), (2.5, 1.1, .45), bevel=.05)
    box(bm, c, (-1.0, 0, .85), (1.1, .8, .5), bevel=.08)
    box(mat("w_cnv", (.44, .29, .12), .9), c, (.45, 0, 1.75), (1.8, 1.2, .08), bevel=.04)
    for x in (-.35, .35, 1.25):
        for y in (-.55, .55):
            cyl(U.GOLD(), c, (x, y, 1.35), .02, .8)
    for x in (-1.1, .95):
        for y in (-.62, .62):
            ring(mat("w_tyr", (.015, .013, .010), .8), c, (x, y, .42), .36, .075, (PI / 2, 0, 0))
            for i in range(5):
                box(U.SAFF(), c, (x, y, .42), (.66, .025, .035), (0, i * PI / 5, 0), 0)
    for y in (-.32, .32):
        ball(glow("w_hl", (1, .78, .36), 3), c, (-1.58, y, .92), .10)
    G_ = Y.grains(120, 3, es=.4)

    def anim(t, lt, u):
        R.set(t, look=(-.3, .35), jaw=.12, crouch=.30, arms=((-.9, -.5, 1.0),) * 2, tail=(.5, -.2), breathe=0.)
        s = math.sin(5 * t)
        m.pose(t, look=(.5, -.7), wide=.4, brow=.4, nod=.25, lean=.25, a=(.34 + .05 * s, -.42, .62), b=(-.05, -.35, .72), blink=lt - 1.5)
        br.location, br.rotation_euler = (-.52 + .07 * s, 1.95, .28), (.2, .5 + .3 * s, 0)
        G_(t, .6)
        dolly(u, (1.0, -1.5, 1.35), (.1, -1.0, 1.0), (.0, 2.3, .6), (.05, 2.0, .45), 22, (-.05, .05))
        return {}
    return anim


def s_caught(S, T):
    """A thief! Burghi in a hurry: whistle, net on a long handle: swish, over the head of the strange cousin, who only wanted to sit: big round eyes."""
    Y.dunes("strm34", 1., 9)
    Y.key(1.2, (0, 2, .9))
    b = Y.burghi()
    R = Y.Raptor((-.55, 2.1, .015), .5, 1.05, "ovi")
    nt = K.empty("net", (0, 0, 0))
    cyl(O.WOOD(1), nt, (.60, 0, 0), .018, 1.2, (0, PI / 2, 0))
    ring(U.GOLD(), nt, (-.22, 0, 0), .22, .012)
    ms = mat("w_nmsh", (.62, .44, .18), .8)
    for i in range(16):
        a = 2 * PI * i / 16
        K.tube("nms", [(-.22 + .22 * math.cos(a), .22 * math.sin(a), 0), (-.22 + .17 * math.cos(a + .5), .17 * math.sin(a + .5), .20), (-.22 + .03 * math.cos(a + 1), .03 * math.sin(a + 1), .36)], .004, ms, nt)
        K.tube("nms", [(-.22 + .22 * math.cos(a), .22 * math.sin(a), 0), (-.22 + .17 * math.cos(a - .5), .17 * math.sin(a - .5), .20), (-.22 + .03 * math.cos(a - 1), .03 * math.sin(a - 1), .36)], .004, ms, nt)

    def anim(t, lt, u):
        k = ease(seg(u, .18, .38))
        j = .06 * math.sin(30 * t) * math.exp(-8 * max(0, u - .38)) * (u > .38)
        bu(T, t, lt, b, .75 - .1 * k, 1.85, -.45, z=.03 + .06 * math.sin(PI * k), look=(-.6, .05), wide=1.25, brow=-.8, tilt=-.1, arms=(1.6 - .3 * k, 1.5), blink=lt - 1.2)
        R.set(t, look=(.35, .1 + j), jaw=.10 + .2 * (u > .38), lid=0, arms=((-1.2 - .5 * k, -.6, .4),) * 2, crouch=.06 * k)
        h = R.H.matrix_world.translation
        nt.location = (lerp(.7, h.x + .22, k), lerp(1.7, h.y - .02, k), lerp(1.9, h.z - .10, k) + j)
        nt.rotation_euler = (0, lerp(-.9, .05, k), .0)
        dolly(u, (-.6, -1.1, .75), (-.2, -.6, .95), (.0, 2.0, .85), (.0, 2.0, .92), 23, (.06, -.05))
        return {}
    return anim


def s_name(S, T):
    """So they said, and they gave a name: a board on a rope falls round the neck: سارق البيض; the cousin reads it upside down, the crest drops; flash lights of the press left and right."""
    P.air("nit34", .4)
    for i in range(9):
        box(mat("w_hl%d" % (i % 2), ((.10, .22, .16), (.46, .30, .10))[i % 2], .8), None, (0, 3.4, .13 + .26 * i), (5.4, .05, .26), bevel=0)
    box(O.WOOD(1), None, (0, 2.5, -.03), (7, 6, .06), bevel=0)
    R = Y.Raptor((0, 2.35, .01), 0.12, 1.05, "ovi")
    s = OK.sign("s34_thief.png", .74, .26, None, (0, 0, 0), O.WOOD(0))
    r1 = [rope(None, [(q * .3, 0, 0), (0, .2, .4)], .008) for q in (-1, 1)]
    FL = [K.light("POINT", (q * 1.5, .4, 1.5), 0, (1, .86, .55), .12) for q in (-1, 1)]
    K.light("AREA", (-.5, .6, 2.0), 70, (1, .72, .36), .8, (0, 2.4, .6)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .46, .56)
        d = math.exp(-6 * max(0, u - .56) * 3) * math.cos(20 * (u - .56)) * (u > .56)
        lk = lerp(-.05, .42, ease(seg(u, .60, .75)))
        R.set(t, look=(.55 * math.sin(2.1 * t) * (1 - k), lk), jaw=.05, lid=.30 * seg(u, .7, .9), arms=((-.4, -.5, .1),) * 2, crouch=.05 * k + .03 * d)
        h = R.H.matrix_world.translation
        z = lerp(2.6, .66, k ** 2) + .03 * d
        s.location, s.rotation_euler = (h.x * .5, 1.56, z), (.05, .06 * d, 0)
        for q, o in zip((-1, 1), r1):
            A.pts(o, [(h.x * .5 + q * .32, 1.57, z + .12), (h.x * .5 + q * .13, 1.72, z + .34), (h.x * .5 + q * .02, 1.95, z + .44)])
        for i, f in enumerate(FL):
            f.data.energy = 260 * max(0, math.sin(9 * t + 2 * i)) ** 30 * (u > .56)
        dolly(u, (-.75, -.9, .85), (.15, -.35, .85), (0, 2.2, .82), (0, 2.0, .78), 24, (-.05, .04))
        return {}
    return anim


def s_egg(S, T):
    """Seventy years later: an egg like it, and in it a little one: we go to an egg as big as a house on red sand; it begins to glow from inside like a lantern; a curled small body, a heart that beats, a foot that kicks."""
    P.air("nit34", .7)
    Y.dunes("nit34", .8, 6, m=2)
    E = K.empty("beg", (0, 3.1, .55))
    E.rotation_euler = (0, .10, 0)
    n = 90
    a, h = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(-1, 1, 70))
    r = .62 * np.sqrt(np.clip(1 - h ** 2, 0, 1)) * (1 + .012 * np.sin(30 * a + 4 * np.sin(6 * h)))
    sh = K.pbr("w_shl", (.95, .45, .11), .35, coat=.6, alpha=.30, bump=.3, bscale=22)
    K.mesh("beg", np.stack([1.0 * h, r * np.cos(a), .02 + r * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, 70), sh, E)
    B = K.empty("emb", (0, 0, 0), E)
    fl = K.pbr("w_emb", (.62, .22, .06), .4, coat=.5, sss=.4)
    K.tube("emb", [(.50 * math.cos(a_), 0, .33 * math.sin(a_)) for a_ in np.linspace(-.3, 3.6, 24)], .15, fl, B, [.5 + .9 * math.sin(PI * i / 23) ** .7 if i < 18 else 1.1 - .16 * (i - 18) for i in range(24)])
    hd = K.empty("emh", (.42, -.06, -.10), B)
    ball(fl, hd, (0, 0, 0), (.17, .13, .14))
    K.tube("emk", [(-.08, -.0, -.03), (-.22, -.0, -.09), (-.27, 0, -.15)], .06, fl, hd, [1.4, .8, .15])
    ball(mat("w_eye2", (.010, .008, .006), .05, coat=1.), hd, (-.05, -.115, .03), .042)
    ball(glow("w_gl2", (1, .9, .7), 2), hd, (-.065, -.152, .045), .010)
    LG = []
    for q in (-1, 1):
        e = K.empty("eml", (-.16, q * .08, .02), B)
        K.tube("eml", [(0, 0, 0), (.20, 0, -.10), (.02, 0, -.22), (.16, 0, -.28)], .045, fl, e, [1.3, 1, .7, .5])
        LG.append(e)
    ht = ball(glow("w_hrt", (1, .20, .01), 1.6), B, (.05, -.12, .16), .06)
    lt_ = K.light("POINT", (0, 3.25, .58), 0, (1, .58, .10), .35)
    lt_.visible_glossy = False
    z = Y.ziad((-1.55, 3.3, 0), .7)

    def anim(t, lt, u):
        k = ease(seg(u, .30, .52))
        bt = max(0, math.sin(7 * t)) ** 4
        lt_.data.energy = 60 * k * (1 + .25 * bt)
        ht.scale = (.06 * (1 + .35 * bt),) * 3
        B.scale = (lerp(.001, 1, k),) * 3
        B.rotation_euler = (0, .10 * math.sin(1.3 * t), 0)
        LG[0].rotation_euler.y = -.5 * max(0, math.sin(3.1 * t)) ** 6
        hd.rotation_euler.y = .10 * math.sin(1.7 * t)
        zi(T, t, z, (.42, -.38, 1.15, .1, .9), RR, 1, yaw=.60, pitch=.25, brows=.6 * k, blink=lt - 1.4)
        dolly(u, (-1.6, -1.3, 1.25), (.1, -.35, .62), (-.45, 3.1, .75), (.0, 3.1, .55), 23, (.07, -.05))
        return {}
    return anim


def s_whose(S, T):
    """Whose little one is this? Out of the egg: we look with the little one: Burghi's huge eye before the shell, honey light, a wave; the eye goes away, a hand waves back."""
    P.air("nit34", .5)
    b = Y.burghi()
    sh = K.pbr("w_shl", (.95, .45, .11), .35, coat=.6, alpha=.22, bump=.5, bscale=9)
    a, h = np.meshgrid(np.linspace(-.9, .9, 60), np.linspace(-.7, .7, 50))
    K.mesh("shw", np.stack([1.3 * np.sin(a), 1.25 * np.cos(a) * np.cos(h) - .2, 1.15 + 1.1 * np.sin(h)], -1).reshape(-1, 3), OK.grid(60, 50), sh)
    VN = [K.tube("vei", [(1.28 * math.sin(a_ + .12 * j), 1.22 * math.cos(a_ + .12 * j) * math.cos(.12 * j + .1 * math.sin(3 * j + a_)) - .2, 1.15 + 1.1 * math.sin(-.6 + .22 * j + .15 * math.sin(2 * j + 5 * a_))) for j in range(7)], .010, K.pbr("w_vei", (.62, .10, .01), .5), None, [1.3, 1.1, .9, .7, .5, .3, .1]) for a_ in (-.8, -.35, .15, .5)]     # noqa: F841
    f = K.empty("fst", (0, 0, 0))
    fl = K.pbr("w_emb", (.62, .22, .06), .4, coat=.5, sss=.4)
    K.tube("fsa", [(.55, -.6, .35), (.40, -.25, .60), (.28, .05, .78)], .055, fl, f, [1.4, 1.1, .7])
    for q in (-.35, 0, .35):
        K.tube("fsf", [(.28, .05, .78), (.27 + .12 * math.sin(q), .10, .88), (.25 + .22 * math.sin(q), .10, .97)], .022, fl, f, [1.2, .9, .4])
    K.light("POINT", (0, .2, 1.9), 22, (1, .55, .16), .3).visible_glossy = False
    K.light("AREA", (-1.4, .9, 2.3), 45, (1, .82, .5), .7, (0, 2.2, 1.1)).visible_glossy = False

    def anim(t, lt, u):
        y = lerp(1.62, 2.1, ease(seg(u, .55, .85)))
        bu(T, t, lt, b, .02 + .1 * math.sin(2 * t), y, 0, z=.06, look=(.15 * math.sin(3 * t), -.15), wide=1.35, brow=.5, tilt=.18 * math.sin(2 * t), arms=(1.6, 2.4 + .3 * math.sin(13 * t) * (u > .5)), blink=lt - 1.)
        f.rotation_euler = (0, .10 * math.sin(11 * t) * (u > .2), 0)
        dolly(u, (-.10, -1.15, 1.10), (.05, -1.35, 1.15), (.0, 2.0, 1.12), (.0, 2.0, 1.12), 22, (-.06, .06))
        return {}
    return anim


def s_hatch(S, T):
    """A little one of the thief's own family: the shell opens: pop, a small head with the very same crest; above it a big head with the same crest bends down; the two look at each other; the board سارق البيض still hangs there."""
    Y.dunes("dwn34", 1., 6, m=2)
    Y.key(1.2, (0, 2, .5))
    E, L_ = Y.nest((-.15, 1.75, .02), 1.5)
    M = Y.Raptor((1.15, 2.2, .015), -PI / 2 - .25, 1.15, "ovi")
    C = Y.Raptor((-.35, 1.42, -.02), 1.25, .26, "ovi")
    s = OK.sign("s34_thief.png", .52, .18, None, (0, 0, 0), O.WOOD(0))
    m = L_[0].children[0].active_material
    CP = []
    for i in range(6):
        o = K.prim("uv_sphere", "shp", m, None, loc=(0, 0, -5), scale=(.10, .09, .07), segments=24, ring_count=14)
        K.keep(o, lambda c, i=i: c.z > .35 and math.cos(math.atan2(c.y, c.x) - i * PI / 3) > .78)
        CP.append((o, i))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .28))
        hop = .03 * abs(math.sin(9 * t)) * (u > .3)
        C.E.location = (-.35, 1.42, lerp(-.14, .055, k) + hop)
        C.set(t, look=(.10 + .15 * math.sin(3 * t), -.45 * k), jaw=.30 * max(0, math.sin(8 * t)) * (u > .3), arms=((-1.4 - .3 * math.sin(16 * t), -.4, .5),) * 2, lid=0)
        M.set(t, look=(.10, lerp(.0, .50, ease(seg(u, .25, .6)))), pitch=lerp(.0, .34, ease(seg(u, .25, .6))), crouch=.10, lid=.05, jaw=.04, arms=((-.6, -.5, .2),) * 2)
        h = M.H.matrix_world.translation
        s.location, s.rotation_euler = (h.x + .36, h.y - .30, h.z - .24), (0, .12 + .06 * math.sin(3 * t), .1)
        for o, i in CP:
            a_ = i * PI / 3
            o.location = (-.35 + (.02 + .5 * k) * math.cos(a_), 1.42 + (.02 + .4 * k) * math.sin(a_), .10 + 1.0 * k * (1 - k) - .02 * k)
            o.rotation_euler = (3 * k * math.sin(a_), -3 * k * math.cos(a_), 0)
        dolly(u, (-1.0, -.55, .55), (-.35, -.45, .72), (.0, 1.7, .42), (.10, 1.8, .52), 25, (-.06, .05))
        return {}
    return anim


def s_sits(S, T):
    """Wait, they sat on their own eggs?! Burghi gets up in fright: they have been sitting on the eggs too, on a tiny cushion; a small one is stuck to the hat; the cousin sits on the nest with shut eyes, content."""
    Y.dunes("dwn34", 1., 6, m=2)
    Y.key(1.2, (0, 2, .7))
    E, L_ = Y.nest((-.55, 2.2, .02), 1.4)
    R = Y.Raptor((-.55, 2.3, -.30), .25, 1.1, "ovi")
    b = Y.burghi()
    E2, L2 = Y.nest((.75, 1.85, .02), .8)

    def anim(t, lt, u):
        k = ease(seg(u, .34, .48))
        R.set(t, look=(.45 * k, .05), crouch=.26, arms=((-.75, -.5, 1.0),) * 2, lid=lerp(.95, .0, k), tail=(.3, 0), breathe=1.6)
        bu(T, t, lt, b, .75, 1.85, lerp(-.2, -.35, k), z=lerp(.10, .16, k) + .30 * math.sin(PI * seg(u, .34, .56)), look=(lerp(0, -.6, k), lerp(.1, -.1, k)), wide=lerp(.6, 1.35, k), brow=.8 * k, tilt=.06 * math.sin(20 * t) * k, arms=(lerp(1.0, 2.2, k), lerp(1.0, 2.2, k)), blink=lt - .7)
        dolly(u, (.8, -1.0, .65), (.25, -.8, .85), (.05, 2.1, .72), (.0, 2.1, .72), 22, (.05, -.05))
        return {}
    return anim


def s_guard(S, T):
    """Not stealing: guarding their children: a storm of sand; the cousin over the nest with wings spread wide like an umbrella; the feathers shake, the eggs lie still; the eyes half shut against the wind."""
    Y.dunes("strm34", 1., 6, m=2)
    K.light("AREA", (-2.6, .2, 2.2), 120, (1, .66, .28), 1., (0, 2, .5)).visible_glossy = False
    K.light("AREA", (2.2, -1.2, 1.2), 34, (.45, 1, .74), 1., (0, 2, .5)).visible_glossy = False
    E, L_ = Y.nest((0, 2.0, .02), 1.4)
    R = Y.Raptor((0, 2.12, -.27), .28, 1.15, "ovi")
    G1, G2 = Y.grains(500, 3, es=.6), Y.grains(260, 8, es=.6)
    WG = []
    for q in (-1, 1):
        w = K.empty("wng", (q * .12, 2.02, .56))
        gm = K.pbr("w_ovf", (.035, .15, .085), .75, bump=.8, bscale=70, col2=(.10, .22, .07), cscale=9)
        for i in range(11):
            f, o = P.feather(.98 - .035 * abs(i - 5), .115, "dark", w, (q * (.02 + .018 * i), .012 * i, .008 * (i % 2)), (-.36, 0, -q * (2.75 - .20 * i)))
            o.data.materials[0] = gm
            o.data.materials[1] = mat("w_ove", (.42, .40, .10), .8)
        WG.append((w, q))

    def anim(t, lt, u):
        g = math.sin(3 * t) + .5 * math.sin(7.3 * t)
        R.set(t, look=(-.25 + .03 * g, -.12), crouch=.14, arms=((-.9, -.3, 1.2),) * 2, lid=.45, tail=(.5 + .06 * g, .0), breathe=1.4)
        for w, q in WG:
            w.rotation_euler = (.05 * math.sin(13 * t + q), q * (.30 + .05 * g), 0)
        G1(t, 1.0, 6, ((-5, 5), (1.2, 8), (.02, 2.4)))
        G2(t, .8, 9, ((-4, 4), (1.0, 1.8), (.02, 1.4)))
        dolly(u, (-1.0, -.75, .62), (-.35, -.85, .95), (-.05, 2.0, .48), (0, 2.0, .50), 24, (-.08, .06))
        return {}
    return anim


def s_sorry(S, T):
    """Seventy years of insults and nobody said sorry! Burghi breaks the board over the wheel, offers a flower with a deep bow: the cousin turns the head away, looks back with one eye, takes the flower and eats it."""
    Y.dunes("dwn34", 1., 6, m=2)
    Y.key(1.3, (0, 2, .8))
    b = Y.burghi()
    R = Y.Raptor((-.95, 2.1, .015), 1.1, 1.05, "ovi")
    hf = []
    for q in (-1, 1):
        s = OK.sign("s34_thief.png", .74, .26, None, (0, 0, 0), O.WOOD(0))
        hf.append((s, q))
        for o in list(s.children):
            if o.type == "MESH":
                o.data = o.data.copy()
    fw = K.empty("flw", (0, 0, 0))
    K.tube("flw", [(0, 0, -.30), (.02, 0, -.12), (0, 0, 0)], .010, mat("l_rd0", (.055, .150, .035), .7), fw)
    for i in range(9):
        ball(U.SAFF(), fw, (.055 * math.cos(.7 * i), .055 * math.sin(.7 * i), .012), (.036, .036, .014))
    ball(Y.ORANGE(), fw, (0, 0, .02), .032)

    def anim(t, lt, u):
        k, e = ease(seg(u, .30, .45)), ease(seg(u, .72, .80))
        bu(T, t, lt, b, .75, 1.9, -.5, z=.03, look=(-.6, -.1), wide=1.1, brow=lerp(-.8, .9, k), tilt=-.05, nod=.25 * math.sin(PI * seg(u, .4, .7)), arms=(lerp(2.4, 1.55, k), 1.2), blink=lt - 1.6)
        yw = lerp(-.1, -.75, ease(seg(u, .36, .5)))
        yw = lerp(yw, .15, ease(seg(u, .60, .72)))
        R.set(t, look=(yw, lerp(.15, -.02, e)), jaw=.35 * math.sin(PI * seg(u, .70, .80)) + .12 * max(0, math.sin(18 * t)) * (u > .82), lid=lerp(.45, .1, e), arms=((-.4, -.6, .1),) * 2)
        h = R.H.matrix_world.translation
        a_, b_ = np.array((.30, 1.60, .98)), np.array((h.x + .22, h.y - .16, h.z - .03))
        fw.location = tuple(a_ + (b_ - a_) * e)
        fw.scale = ((k * (1 - .95 * seg(u, .86, .96)) + .001) * 1.4,) * 3
        fw.rotation_euler = (.25, .7 - .3 * e, 0)
        for s, q in hf:
            f = seg(u, .10, .26)
            s.scale = (1, 1, 1) if (q < 0) else (.001,) * 3
            s.location = (lerp(.45, 1.25, f), 1.35, .95 + 1.4 * f * (1 - f) - .90 * f)
            s.rotation_euler = (lerp(.1, -1.35, f), 0, 1.5 * f)
        dolly(u, (.55, -1.2, .75), (.0, -.9, .95), (.0, 2.0, .80), (-.05, 2.0, .86), 22, (.06, -.04))
        return {}
    return anim
