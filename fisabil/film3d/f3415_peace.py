"""FILM 34, scene 15: the peace.

Lines: 0 B this is the peace contract! sign here, Velo, and you here, Proto | 1 Z the hand is busy, Burghi | 2 B wait... one holds the other's hand! they made peace! | 3 Z holds it with the teeth! | 4 B details! my office has succeeded! | 5 Z so who won? nobody knows until today | 6 Z and you, whom do you choose? Velo? Proto? or the sand of the desert? | 7 B write to us! I choose whoever drinks tea with me! | 8 Z follow us: in the next film a farmer went out to the field and found a volcano being born | 9 B a volcano in the field?! who planted it?!"""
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
SOURCES = [(5, 5, "AMNH")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_contract)), dict(t0=w(1) - .3, f=live(s_busy)), dict(t0=w(2) - .3, f=live(s_peace)), dict(t0=w(3) - .4, f=live(s_teeth)),
            dict(t0=w(4) - .3, f=live(s_success)), dict(t0=w(5) - .3, f=live(s_nobody)), dict(t0=w(6) - .3, f=live(s_choose)), dict(t0=w(7) - .5, f=live(s_tea)),
            dict(t0=w(8) - .3, f=live(s_field)), dict(t0=g(8, .54), f=live(s_born)), dict(t0=w(9) - .3, f=live(s_planted))]


def pair(kind="live", c=(0, 2.45, 0), a=1.35, s=1.):
    R, Q = Y.Raptor(kind=kind, s=s), Y.Proto(c, a, s, kind)
    Y.locked(R, Q, 0., 1.)
    return R, Q


def maize(loc, h=1.7, seed=1):
    """One maize plant: a stem, long bent leaves, an ear, a tassel."""
    E = K.empty("mze", loc)
    r = random.Random(seed)
    g, g2 = mat("w_mz0", (.060, .20, .030), .6), mat("w_mz1", (.12, .27, .045), .6)
    K.tube("mzs", [(0, 0, 0), (.02, 0, h * .5), (0, 0, h)], .020, g, E, [1.2, 1, .5])
    for i in range(8):
        a, z = 2.4 * i + r.random(), h * (.18 + .095 * i)
        L_ = r.uniform(.42, .62)
        s, w = np.meshgrid(np.linspace(0, 1, 12), np.linspace(-1, 1, 5))
        ww = .045 * np.sin(PI * np.clip(.12 + .88 * s, 0, 1)) ** .7
        rr, zz = L_ * s, z + .42 * s - .62 * s ** 2 - .02 * np.abs(w)
        K.mesh("mzl", np.stack([rr * math.cos(a) - w * ww * math.sin(a), rr * math.sin(a) + w * ww * math.cos(a), zz], -1).reshape(-1, 3), OK.grid(12, 5), (g, g2)[i % 2], E)
    ball(U.SAFF(), E, (.05, -.03, h * .55), (.035, .035, .11), (.2, .25, 0))
    for i in range(6):
        K.tube("mzt", [(0, 0, h - .03), (.10 * math.cos(i), .10 * math.sin(i), h + .16)], .006, U.SAFF(), E)
    return E


def field(k=.8, look="eve34", rows=5, gap=1.0):
    """A maize field in dark earth, a path in the middle."""
    P.air(look, k)
    a, b = np.meshgrid(np.linspace(-14, 14, 260), np.linspace(-4, 26, 160))
    z = .06 * np.sin(2 * PI * a / .70) * np.clip((np.abs(a) - gap * .6) * 3, 0, 1) + .03 * CO.noise(a, b, 3)
    K.mesh("erd", np.stack([a, b, z - .03], -1).reshape(-1, 3), OK.grid(260, 160), K.pbr("w_erd", (.10, .045, .018), .95, bump=.8, bscale=26, col2=(.17, .080, .030), cscale=3))
    PL = [maize((0, 0, -30), 1.6 + .1 * i, i) for i in range(4)]
    r = random.Random(7)
    out = []

    def dup(o, par):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        c.parent = par
        for ch in o.children:
            dup(ch, c)
        return c
    for q in (-1, 1):
        for i in range(rows):
            for j in range(11):
                e = dup(PL[r.randrange(4)], None)
                e.location = (q * (gap + .70 * i + r.uniform(-.06, .06)), 1.6 + .62 * j + r.uniform(-.1, .1), 0)
                e.rotation_euler.z, s = r.uniform(0, 6), r.uniform(.85, 1.1)
                e.scale = (s, s, s)
                out.append((e, r.random()))
    return out


def smoke(n=60, seed=1, col=(.20, .16, .12)):
    """Balls of smoke that rise from a point. set(t, p, k, h, w)."""
    r = np.random.default_rng(seed).random((n, 4))
    m = mat("w_smk%d" % seed, col, .95)
    B = [K.prim("ico_sphere", "smb", m, None, loc=(0, 0, -30), scale=(.1,) * 3, subdivisions=3) for _ in range(n)]
    for i, o in enumerate(B):
        v = np.array([p.co for p in o.data.vertices])
        A.put(o, v * (1 + .22 * CO.noise(v[:, 0] * 1.7 + i, v[:, 1] * 1.7 + v[:, 2] * 1.7, 3))[:, None])

    def f(t, p, k=1., h=2.2, w=.5, sp=.35, s=.30):
        for i, o in enumerate(B):
            q = (r[i, 0] + sp * t * (.8 + .4 * r[i, 1])) % 1
            a = 2 * PI * r[i, 2] + .6 * t
            o.location = (p[0] + w * q * math.cos(a) * r[i, 3] + .25 * q * q * h * .4, p[1] + w * q * math.sin(a) * r[i, 3], p[2] + h * q)
            o.scale = (s * k * (.15 + q) * (1 - q ** 5) + .0001,) * 3
            o.rotation_euler = (t * .4 + i, t * .3 + i, 0)
    return f


def s_contract(S, T):
    """The peace contract! sign here, and you here: Burghi unrolls a paper as long as a carpet before the two lying in the sand; a pen as big as a spear."""
    Y.dunes("eve34", 1., 6)
    Y.key(1.25, (0, 2.1, .7))
    R, Q = pair("bone", (.35, 3.0, 0), 1.2)
    b = Y.burghi()
    ct = OK.sign("s34_deal.png", .92, 1.20, None, (0, 0, 0), Y.CREAM())
    rl = cyl(Y.CREAM(), None, (0, 0, 0), .055, 1.02, (0, PI / 2, 0))
    pn = K.empty("pen", (0, 0, 0))
    P.feather(.85, .13, "dark", pn, (0, .0, 0), (PI / 2, 0, 0))
    V.lathe("pen", [(.014, 0), (.018, -.06), (.004, -.15), (0, -.16)], U.GOLD(), pn, n=20)

    def anim(t, lt, u):
        k = ease(seg(u, .06, .30))
        ct.scale = (1, 1, max(.02, k))
        ct.location, ct.rotation_euler = (-.62, 1.72, 1.32 - .60 * k), (-.12, 0, .16)
        rl.location = (-.62, 1.72 + .12 * k, 1.32 - 1.20 * k)
        p2 = seg(u, .45, .55), seg(u, .74, .84)
        x = lerp(-.84, -.40, p2[1])
        bu(T, t, lt, b, -1.30 + .1 * p2[1], 2.05, .45, z=.03, look=(.45, -.2), wide=1.15, brow=.7, tilt=.06, arms=(1.2, 2.3 - .4 * p2[0]), blink=lt - 2.)
        q = lerp(0, 1, ease(p2[0]))
        pn.location, pn.rotation_euler = (lerp(.02, x, q), 1.58, lerp(1.10, .52 + .05 * math.sin(12 * t) * (p2[0] >= 1), q)), (.25, .30, 0)
        dolly(u, (.65, -.85, 1.15), (-.15, -.55, 1.05), (-.25, 2.2, .80), (-.35, 2.2, .74), 22, (-.05, .05))
        return {}
    return anim


def s_busy(S, T):
    """The hand is busy, Burghi: near: Burghi's claw holds the pen to Velo's bony fingers... which are deep in Proto's mouth; taps the beak: knock knock."""
    Y.dunes("eve34", 1., 6)
    Y.key(1.25, (.4, 2.1, .4))
    R, Q = pair("bone", (-.15, 2.45, 0))
    pn = K.empty("pen", (0, 0, 0))
    P.feather(.55, .09, "dark", pn, (0, .0, 0), (PI / 2, 0, 0))
    V.lathe("pen", [(.010, 0), (.013, -.045), (.003, -.11), (0, -.115)], U.GOLD(), pn, n=20)
    z = Y.ziad((1.35, 2.85, 0), -.65)

    def anim(t, lt, u):
        kn = max(0, math.sin(13 * t)) * (.35 < u < .75)
        Q.set(t, crouch=.09, look=(.10, .16 + .02 * kn), jaw=.17, pitch=.06, breathe=0)
        p = Q.H.matrix_world.translation
        pn.location, pn.rotation_euler = (p.x + .42 - .05 * kn, p.y - .30, p.z + .05), (.1, 1.0 + .2 * kn, .2)
        zi(T, t, z, RL, (-.36, -.42, 1.12, .0, .9), 1, yaw=-.40, pitch=.25, brows=.6, tilt=.06, blink=lt - .6)
        dolly(u, (.25, -.55, .92), (.62, -.35, .85), (.50, 2.3, .72), (.62, 2.3, .72), 22, (.05, -.05))
        return {}
    return anim


def s_peace(S, T):
    """One holds the other's hand! They made peace! Burghi throws the hat, rolls round the two in a circle, arms wide, leaves of paper rain."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.25, (0, 2.3, .7))
    R, Q = pair("bone", (-.05, 2.75, 0))
    b = Y.burghi(hat=False)
    ht = K.empty("hat2", (0, 0, 0))
    V.lathe("hat2", [(0, .16), (.12, .155), (.17, .11), (.18, .03), (.30, .0), (.31, -.012), (.18, .0), (0, .0)], Y.ORANGE(), ht, n=70)
    q = np.random.default_rng(5).random((200, 5))
    CF = []
    for j, m in enumerate((U.SAFF(), Y.ORANGE(), K.pbr("w_cgr", (.018, .17, .095), .5))):
        CF.append([box(m, None, (0, 0, -9), (.045, .003, .07), bevel=0) for _ in range(26)])

    def anim(t, lt, u):
        a = -PI / 2 - .9 + 3.2 * u
        x, y = 1.25 * math.cos(a), 2.6 + 1.05 * math.sin(a)
        bu(T, t, lt, b, x, y, a + PI / 2 - PI / 2 - .3 + 1.2 * (1 - u), z=.05 + .10 * abs(math.sin(8 * t)), look=(0, .15), wide=1.15, brow=.95, tilt=.12 * math.sin(8 * t), arms=(2.6 + .2 * math.sin(12 * t), 2.6 - .2 * math.sin(12 * t)), blink=lt - 1.)
        f = seg(u, .08, .7)
        ht.location, ht.rotation_euler = (-.5 + .9 * f, 2.0, 1.4 + 3.4 * f * (1 - f)), (6 * f, 4 * f, 0)
        for j, L_ in enumerate(CF):
            for i, o in enumerate(L_):
                c = q[(26 * j + i) % 200]
                v = (c[2] + .22 * t * (.7 + c[3])) % 1
                o.location = (-1.8 + 3.6 * c[0] + .1 * math.sin(3 * t + i), 1.2 + 2.6 * c[1], 2.5 * (1 - v))
                o.rotation_euler = (5 * t * c[4] + i, 4 * t * c[3] + i, i)
        dolly(u, (-.75, -1.45, 1.05), (.35, -1.35, 1.25), (.0, 2.4, .75), (.0, 2.4, .82), 21, (-.06, .06))
        return {}
    return anim


def s_teeth(S, T):
    """Holds it with the teeth! The live ones, very near: Proto's eye looks to the side at us, the beak grips once more: crunch; Velo's eye goes to the sky."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.25, (.4, 2.1, .5))
    R, Q = pair(c=(-.15, 2.45, 0))

    def anim(t, lt, u):
        k = math.sin(PI * seg(u, .35, .55)) + math.sin(PI * seg(u, .62, .8))
        Y.locked(R, Q, t, 1., .3)
        Q.set(t, crouch=.09, look=(.10, .16 + .05 * k), jaw=.17 + .10 * k, lid=.15, eye=(-.7, 0), pitch=.06)
        dolly(u, (.95, .20, .72), (.72, .42, .62), (.45, 2.2, .52), (.48, 2.2, .52), 26, (.05, -.04))
        return {}
    return anim


def s_success(S, T):
    """Details! my office has succeeded! The round tent in the evening: strings of lanterns go on one after the other; Burghi hammers the board «مكتب الصلح» straight; the whole tent gives a jump."""
    Y.dunes("nit34", 1., 9)
    O.stars(300, big=.35)(0)
    E, hg = Y.tent((-.55, 5.0, 0), 1., .1)
    K.light("AREA", (-1.8, -.6, 2.4), 90, (1, .74, .42), .8, (0, 2.6, .9)).visible_glossy = False
    OK.sign("s34_office.png", 1.3, .42, None, (-.55, 2.25, 1.72), O.WOOD(1))
    for x in (-1.12, .02):
        cyl(O.WOOD(1), None, (x, 2.29, .80), .03, 1.6)
    LT = []
    for i in range(9):
        s = i / 8
        LT.append(Y.lantern((-2.3 + 4.9 * s, 2.9 - .3 * math.sin(PI * s), 2.25 - .55 * math.sin(PI * s) + .02), .85, 6))
    K.tube("lst", [(-2.3 + 4.9 * s, 2.9 - .3 * math.sin(PI * s), 2.44 - .55 * math.sin(PI * s)) for s in np.linspace(0, 1, 12)], .006, O.INK())
    b = Y.burghi()

    def anim(t, lt, u):
        for i, (e, on) in enumerate(LT):
            on(seg(u, .10 + .07 * i, .16 + .07 * i), t)
            e.rotation_euler = (0, .10 * math.sin(3 * t + i), 0)
        E.scale = (1, 1, 1 + .06 * math.sin(PI * seg(u, .5, .6)))
        bu(T, t, lt, b, .85, 2.15, -.30, z=.03 + .10 * abs(math.sin(7 * t)) * (u > .45), look=(-.1, .15), wide=1.1, brow=.8, tilt=.08 * math.sin(7 * t), arms=(1.5 + 1.2 * (u > .45), 2.6), blink=lt - .9)
        dolly(u, (-.45, -1.35, .95), (.15, -1.75, 1.15), (.05, 2.6, 1.10), (.05, 2.6, 1.22), 21, (.05, -.05))
        return {}
    return anim


def s_nobody(S, T):
    """So who won? Nobody knows until today: the find alone under the whole starry sky; the stars turn slowly round it."""
    P.air("nit34", 1.)
    Y.dunes("nit34", 1., 7)
    ST = [O.stars(420, big=.35)]
    R, Q = pair("bone", (-.05, 2.75, .02))
    K.light("AREA", (-1.8, -.2, 2.6), 90, (1, .76, .44), .8, (0, 2.6, .4)).visible_glossy = False
    K.light("AREA", (2.4, 4.4, 2.0), 90, (.42, 1, .74), .8, (0, 2.6, .4)).visible_glossy = False

    def anim(t, lt, u):
        ST[0](t)
        dolly(u, (-1.25, -.75, .55), (.85, -1.25, .62), (.05, 2.7, .72), (.0, 2.7, 1.05), 21, (-.06, .05))
        return {}
    return anim


def s_choose(S, T):
    """And you, whom do you choose? Three stone blocks, three beams of light, one after the other: Velo; Proto; a small heap of sand with a flag."""
    P.air("nit34", .22)
    Y.dunes("nit34", .22, 8)
    K.light("AREA", (-1.8, -1.0, 2.6), 26, (.60, 1, .78), 1., (0, 2.8, .8)).visible_glossy = False
    X = (-1.35, 0, 1.35)
    for x in X:
        cyl(Y.SANDM(2), None, (x, 2.8, .17), .56, .34, n=60)
    R, Q = Y.Raptor((X[0] + .05, 2.85, .35), .35, .85), Y.Proto((X[1] + .02, 2.85, .34), -.25, .78)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 70), np.linspace(0, 1, 26))
    K.mesh("hep", np.stack([X[2] + .46 * q * np.cos(a), 2.8 + .46 * q * np.sin(a), .34 + .42 * (1 - q) ** 1.15], -1).reshape(-1, 3), OK.grid(70, 26), Y.SANDM(0))
    cyl(O.WOOD(0), None, (X[2], 2.8, .92), .010, .52)
    fg = K.mesh("flg", np.zeros((60, 3)), OK.grid(12, 5), Y.ORANGE())
    s_, w_ = np.meshgrid(np.linspace(0, 1, 12), np.linspace(0, 1, 5))
    SP = []
    for x in X:
        l_ = K.light("SPOT", (x, 1.4, 4.2), 0, (1, .82, .5), .06, (x, 2.8, .5))
        l_.data.spot_size, l_.data.spot_blend = .42, .25
        SP.append(l_)
    D = W.Dots(200, (1, .62, .24), .6, "chd")
    r = np.random.default_rng(3).random((200, 4))

    def anim(t, lt, u):
        for i, l_ in enumerate(SP):
            on = seg(u, (.36, .52, .70)[i], (.39, .55, .73)[i])
            l_.data.energy = 1700 * on
        R.set(t, look=(.2 * math.sin(2 * t), .05 - .25 * seg(u, .38, .5)), jaw=.25 * math.sin(PI * seg(u, .38, .52)), lid=.05, arms=((-.8, -.6, .2),) * 2)
        Q.set(t, look=(.15 * math.sin(2 * t), .05 - .25 * seg(u, .54, .66)), jaw=.25 * math.sin(PI * seg(u, .54, .68)), lid=.15)
        A.put(fg, np.stack([X[2] + .30 * s_, 2.8 + .05 * s_ * np.sin(6 * s_ - 8 * t), 1.16 - .17 * w_ + .015 * s_ * np.sin(5 * s_ - 8 * t)], -1).reshape(-1, 3))
        f = (r[:, 0] + .8 * t) % 1
        D.set(np.stack([X[2] - .46 - .06 * f + .03 * r[:, 1], 2.45 + .4 * r[:, 2], .36 - .36 * f ** 2], -1), .005 * (.4 + r[:, 3]))
        dolly(u, (-.95, -.75, 1.05), (.55, -.60, 1.10), (-.35, 2.8, .74), (.20, 2.8, .74), 21, (-.05, .05))
        return {}
    return anim


def s_tea(S, T):
    """Write to us! I choose whoever drinks tea with me: a low table in the tent: Burghi pours from the kettle; Velo and Proto sit there with bowls; Proto puts the beak in; the third bowl stands before a heap of sand."""
    d = Y.inside(1.1)
    tb = cyl(Y.ORANGE(), None, (0, 1.85, .33), .62, .05, n=80)               # noqa: F841
    cyl(O.WOOD(0), None, (0, 1.85, .16), .10, .32)
    b = Y.burghi()
    R, Q = Y.Raptor((-.98, 1.98, .01), PI / 2 - .25, .72), Y.Proto((1.05, 1.98, 0), -PI / 2 + .25, .66)
    BW = [Y.bowl(None, p, 1.) for p in ((-.36, 1.72, .355), (.36, 1.72, .355), (.0, 1.55, .355))]     # noqa: F841
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 70), np.linspace(0, 1, 26))
    K.mesh("hep", np.stack([.26 * q * np.cos(a), 1.02 + .20 * q * np.sin(a), .02 + .20 * (1 - q) ** 1.15], -1).reshape(-1, 3), OK.grid(70, 26), Y.SANDM(0))
    kt = Y.kettle()
    st = K.tube("tea", [(0, 0, 0)] * 3, .010, K.pbr("w_tea", (.42, .12, .015), .05, coat=1.), None, [1, .8, .9])

    def anim(t, lt, u):
        d["st"].data.energy = 34 * (1 + .3 * math.sin(9 * t))
        bu(T, t, lt, b, 0, 2.55, .05 * math.sin(3 * t), z=.03, look=(-.2 + .4 * seg(u, .4, .6), lerp(.0, -.2, seg(u, .3, .5))), wide=1.05, brow=.8, tilt=.08 * math.sin(3 * t), arms=(1.4, 1.75), blink=lt - 1.3)
        p = .5 + .5 * math.sin(3.4 * t)
        kt.location, kt.rotation_euler = (.10, 1.98, .86 + .05 * p), (0, -.42 * p, 0)
        s0 = (-.17, 1.94, .90 + .05 * p - .12 * p)
        A.pts(st, [s0, (-.30, 1.80, .72), (-.34, 1.73, .40)])
        st.hide_render = p < .55
        R.set(t, look=(-.05, .25 + .15 * math.sin(2 * t)), jaw=.06, lid=.35, crouch=.05, arms=((-1.0, -.9, .1),) * 2)
        Q.set(t, look=(.05, .18 + .15 * max(0, math.sin(4 * t))), jaw=.10, lid=.45, crouch=.08)
        dolly(u, (.60, -.75, 1.10), (-.05, -.55, 1.00), (.0, 2.0, .68), (.0, 2.0, .70), 22, (.05, -.05))
        return {}
    return anim


def s_field(S, T):
    """A farmer went out to the field: evening sun between tall maize; the farmer with a straw hat and a hoe on a path; before the feet a crack runs through the furrows, thin smoke comes out; the hat lifts a little."""
    PL = field(.85)
    K.light("AREA", (2.6, 6.5, 3.4), 320, (1, .58, .20), 1.4, (0, 2.4, .6)).visible_glossy = False
    K.light("AREA", (-1.6, -1.6, 2.4), 60, (1, .80, .5), .8, (0, 2.2, .7)).visible_glossy = False
    m = folk("sailor", (.10, 3.2, 0), 0, .95)
    sh = V.lathe("sth", [(0, .15), (.09, .145), (.13, .10), (.14, .02), (.33, -.03), (.34, -.045), (.14, .0), (0, .0)], U.SAFF(), m.H, n=60)
    sh.location = (0, 0, .30)
    ho = K.empty("hoe", (0, 0, 0))
    cyl(O.WOOD(0), ho, (0, 0, .6), .016, 1.25)
    box(H.COPPER(), ho, (.07, 0, .02), (.16, .05, .012), (0, .5, 0))
    r = random.Random(3)
    cp = [(.10 + .16 * r.uniform(-1, 1), 1.0 + .16 * i) for i in range(12)]
    CK = [K.tube("crk", [(x0, y0, .035), ((x0 + x1) / 2 + .02, (y0 + y1) / 2, .035), (x1, y1, .035)], .030, mat("w_crk", (.80, .14, .005), .4, emit=(1, .15, .004), es=.7)) for (x0, y0), (x1, y1) in zip(cp[:-1], cp[1:])]
    SM = smoke(26, 2, (.52, .46, .38))

    def anim(t, lt, u):
        for e, p in PL:
            e.rotation_euler.x = .035 * math.sin(1.7 * t + 9 * p) + .03 * math.sin(23 * t + 9 * p) * seg(u, .35, .5)
        for i, o in enumerate(CK):
            k = seg(u, .30 + .035 * (11 - i), .34 + .035 * (11 - i))
            o.scale = (1, 1, 1)
            o.data.bevel_depth = .024 * k + .0001
        k = seg(u, .45, .6)
        m.R.location.y = lerp(3.9, 3.1, ease(seg(u, 0, .35)))
        m.pose(t, look=(0, lerp(.1, -.75, k)), wide=.9 * k, brow=.9 * k, nod=.15 * k, a=(.40, -.24, 1.02), b=(-.38, -.20 - .15 * k, .85 + .35 * k), blink=lt - .7, bob=.03 * abs(math.sin(9 * t)) * (u < .35))
        sh.location.z = .30 + .10 * math.sin(PI * seg(u, .5, .64))
        ho.location, ho.rotation_euler = (.10 + .38 * .95, m.R.location.y - .24, .02), (0, 0, 0)
        SM(t, (.42, 1.75, .02), k, 1.3, .16, .5, .10)
        dolly(u, (-.35, -1.5, .85), (.15, -1.2, 1.05), (.05, 2.8, .72), (.08, 2.6, .62), 21, (-.05, .05))
        return {}
    return anim


def s_born(S, T):
    """And found a volcano being born: night: in the middle of the maize a small black cone breathes, grows with every breath, throws glowing stones in high bows; the smoke column goes up to the stars."""
    PL = field(.8, "nit34", 5, 1.9)
    n, m_ = 150, 60
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m_))
    nz = CO.noise(3 * np.cos(a) + 5 * q, 3 * np.sin(a) + 5 * q, 3)
    co = K.mesh("con", np.zeros((n * m_, 3)), OK.grid(n, m_), K.pbr("w_con", (.030, .022, .018), .95, bump=.9, bscale=18, col2=(.075, .045, .030), cscale=4))
    lv = cyl(glow("w_lav", (1, .26, .02), 6), None, (0, 4.2, .5), .22, .02)
    D = W.Dots(420, (1, .32, .03), 7., "bmb")
    r = np.random.default_rng(3).random((420, 5))
    SM = smoke(70, 3, (.10, .075, .060))
    lp = K.light("POINT", (0, 4.0, 1.8), 200, (1, .34, .06), .3)
    lp.visible_glossy = False
    K.light("AREA", (-2.2, -1.2, 2.8), 60, (.42, 1, .74), 1., (0, 3.6, .7)).visible_glossy = False

    def anim(t, lt, u):
        br = max(0, math.sin(5.2 * t)) ** 2
        h = .35 + 1.25 * ease(u) + .05 * br
        R_ = .5 + 1.15 * ease(u)
        rr = lerp(.16, R_, q)
        z = h * (1 - q) ** 1.05 * (1 + .06 * nz) - .10 * h * np.exp(-(q / .06) ** 2) - .03 * q
        A.put(co, np.stack([rr * np.cos(a) * (1 + .04 * nz), 4.2 + rr * np.sin(a) * (1 + .04 * nz), z], -1).reshape(-1, 3))
        lv.location.z = h * .90
        lp.location.z, lp.data.energy = h + .5, 130 + 260 * br
        f = (r[:, 0] + .75 * t) % 1
        an, v = 2 * PI * r[:, 1], .35 + .9 * r[:, 2]
        D.set(np.stack([v * f * np.cos(an) * (.5 + h), 4.2 + v * f * np.sin(an) * (.5 + h), np.maximum(h + (2.6 + 1.6 * r[:, 3]) * f * (1.0 - f) * 1.6 - h * f ** 2, .02)], -1), (.008 + .022 * r[:, 4]) * (1 - .6 * f))
        SM(t, (0, 4.25, h * .9), .8 + .3 * br, 4.6, .8, .22, .62)
        for e, p in PL:
            e.rotation_euler.x = .05 * math.sin(2 * t + 9 * p) + .04 * br
        dolly(u, (-1.15, -1.6, .75), (.35, -2.2, 1.15), (.0, 4, 1.15), (.0, 4, 1.75), 21, (-.05, .05))
        return {}
    return anim


def s_planted(S, T):
    """A volcano in the field?! who planted it?! Burghi with a watering can before a flower pot: a tiny volcano sits in it: puff; puts a spoon of earth on it; puff!: black face? no: the hat smokes."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.25, (0, 2, .9))
    b = Y.burghi()
    V.lathe("pot", [(0, .02), (.17, .02), (.23, .36), (.26, .36), (.26, .42), (.225, .42), (.215, .37), (0, .37)], Y.ORANGE(), None, n=80).location = (-.42, 1.62, .0)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 80), np.linspace(0, 1, 30))
    vc = K.mesh("vol", np.stack([lerp(.035, .20, q) * np.cos(a), lerp(.035, .20, q) * np.sin(a), .24 * (1 - q) ** 1.1 * (1 + .06 * np.sin(7 * a))], -1).reshape(-1, 3), OK.grid(80, 30), K.pbr("w_con", (.030, .022, .018), .95, bump=.9, bscale=18, col2=(.075, .045, .030), cscale=4))
    vc.location = (-.42, 1.62, .38)
    cyl(glow("w_lav", (1, .26, .02), 6), None, (-.42, 1.62, .595), .036, .01)
    SM = smoke(22, 4, (.40, .34, .28))
    D = W.Dots(90, (1, .32, .03), 5., "bm2")
    r = np.random.default_rng(3).random((90, 4))
    cn = K.empty("can", (0, 0, 0))
    V.lathe("can", [(0, 0), (.13, 0), (.13, .24), (.10, .27), (.09, .27), (0, .25)], H.COPPER(), cn, n=50)
    K.tube("can", [(-.12, 0, .06), (-.26, 0, .16), (-.36, 0, .32)], .020, H.COPPER(), cn, [1.3, 1, .9])
    ball(H.COPPER(), cn, (-.37, 0, .335), (.045, .045, .022), (0, -.6, 0))
    K.tube("can", [(.12, 0, .05), (.24, 0, .14), (.09, 0, .28)], .013, H.COPPER(), cn)

    def anim(t, lt, u):
        k = seg(u, .52, .56)
        v = math.exp(-7 * max(0, u - .52)) * (u > .52)
        SM(t, (-.42, 1.62, .60), .55 + 1.2 * v, .9 + .5 * v, .22, .7, .13)
        f = (r[:, 0] + 1.4 * t) % 1
        an = 2 * PI * r[:, 1]
        D.set(np.stack([-.42 + .30 * f * np.cos(an) * (1 + 1.5 * v), 1.62 + .30 * f * np.sin(an) * (1 + 1.5 * v), .60 + (1.0 + 2.5 * v) * f * (1 - f) * (.5 + r[:, 2]) - .3 * f * f], -1), (.004 + .007 * r[:, 3]) * (1 - .5 * f))
        bu(T, t, lt, b, .42 + .10 * k, 1.95, -.40, z=.03 + .16 * math.sin(PI * seg(u, .52, .70)), look=(-.45, lerp(-.55, -.2, k)), wide=lerp(1.0, 1.4, k), brow=lerp(.2, .95, k), nod=.12 * (1 - k), tilt=-.05, arms=(1.7 + .8 * k, 1.2 + 1.2 * k), blink=lt - .8)
        cn.location, cn.rotation_euler = (.18 + .1 * k, 1.60, .78 + .10 * k), (0, lerp(-.45, .1, k), .1)
        dolly(u, (-.75, -.95, .85), (-.10, -.75, .90), (-.05, 1.9, .72), (.0, 1.9, .82), 22, (-.05, .05))
        return {}
    return anim
