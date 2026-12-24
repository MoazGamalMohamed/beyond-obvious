"""FILM 36, scene 2: a line in a picture.

Lines: 0 Z come to a mountain in Hawaii. here a telescope photographs the sky every night | 1 B all these pictures... and I am in none of them! | 2 Z and in October Robert Weryk saw a small line in a picture | 3 B this is a scratch! I swear I did not touch it! | 4 Z the line was moving! and with a strange speed | 5 B stop it! close the road! | 6 Z no. it had passed the sun forty days before! | 7 B forty days?! and I am the traffic policeman?! | 8 Z we saw only its back... while it was leaving"""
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
    import milpa as M
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Space.com"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_mountain)), dict(t0=w(1) - .3, f=live(s_pictures)), dict(t0=w(2) - .3, f=live(s_weryk)), dict(t0=w(3) - .3, f=live(s_scratch)),
            dict(t0=w(4) - .3, f=live(s_moving)), dict(t0=w(5) - .3, f=live(s_close)), dict(t0=w(6) - .3, f=live(s_forty)), dict(t0=w(7) - .3, f=live(s_me)),
            dict(t0=w(8) - .3, f=live(s_back))]


def dome(loc=(0, 0, 0), s=1., rot=0.):
    """An observatory: an ivory dome with a slit, a tube of jade looks out. Returns the empty of the turning part."""
    E = K.empty("dmb", loc)
    E.scale = (s,) * 3
    iv = K.pbr("q_dom", (.70, .64, .50), .45, coat=.3)
    cyl(iv, E, (0, 0, .45), 1.0, .9)
    T_ = K.empty("dmt", (0, 0, .9), E)
    T_.rotation_euler.z = rot
    n, k = 72, 24
    v = [(1.02 * math.cos(PI / 2 * j / k) * math.sin(2 * PI * i / n), -1.02 * math.cos(PI / 2 * j / k) * math.cos(2 * PI * i / n), 1.02 * math.sin(PI / 2 * j / k)) for j in range(k + 1) for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n) if not (j > 2 and abs(v[j * n + i][0] + .02) < .22 and v[j * n + i][1] < .1)]
    K.mesh("dmo", v, f, iv, T_).modifiers.new("t", "SOLIDIFY").thickness = .03
    ring(R.GOLD(), T_, (0, 0, .01), 1.03, .025)
    q = K.empty("dtb", (0, 0, .15), T_)
    q.rotation_euler = (PI / 2 - .85, 0, 0)
    cyl(K.pbr("q_tub", (.030, .22, .17), .4, coat=.6), q, (0, 0, .55), .17, 1.1)
    ring(R.GOLD(), q, (0, 0, 1.1), .17, .02)
    ball(K.pbr("q_len", (.02, .10, .10), .04, coat=1.), q, (0, 0, 1.09), (.155, .155, .02))
    return T_


def s_mountain(S, T):
    """A sea of clouds in moonlight; a brown summit stands out like an island; on it a small ivory dome turns, its slit opens on the stars."""
    P.air("nit36", 1.2)
    ST = O.stars(1000, 11, 70, 1.5, up=True)
    n = 200
    xs, ys = np.meshgrid(np.linspace(-34, 34, n), np.linspace(1, 60, n))
    cl = K.mesh("cld", np.stack([xs, ys, 0 * xs], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("q_cld", (.42, .50, .44), .95, sss=.2))
    h0 = 1.1 * CO.noise(.32 * xs, .32 * ys, 4) + .35 * CO.noise(1.1 * xs, 1.1 * ys, 5)
    a, r = np.meshgrid(np.linspace(0, 2 * PI, 160), np.linspace(.22, 6.5, 90))
    z = 1.65 - .62 * r + .20 * CO.noise(1.4 * r * np.cos(a), 1.4 * r * np.sin(a), 6) * np.minimum(1, r - .2) - .10 * np.abs(np.sin(5 * a + 2 * r)) * np.minimum(1, r)
    K.mesh("mnt", np.stack([.6 + r * np.cos(a), 9.5 + r * np.sin(a), z], -1).reshape(-1, 3), OK.grid(160, 90), K.pbr("q_mnt", (.20, .095, .045), .9, bump=.8, bscale=18, col2=(.10, .060, .040), cscale=3))
    cyl(K.pbr("q_mnt", (.2, .1, .05), .9), None, (.6, 9.5, 1.44), .9, .22)
    D_ = dome((.6, 9.5, 1.5), .62)
    K.light("SUN", (8, 2, 9), 1.5, (.85, 1, .88), .02, (0, 9, 0))
    K.light("AREA", (-3, 5, 4), 260, (1, .78, .46), 1.6, (.6, 9.5, 1.6)).visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        A.put(cl, np.stack([xs, ys, -.55 + h0 * (.9 + .1 * math.sin(.6 * t)) + .16 * np.sin(.5 * xs + .7 * t)], -1).reshape(-1, 3))
        D_.rotation_euler.z = lerp(-1.5, .35, ease(seg(u, .1, .75)))
        dolly(u, (-3.0, -1.5, 1.3), (.2, 3.6, 2.5), (.2, 9, 1.4), (.55, 9.5, 2.1), 25, (-.05, .04))
        return {}
    return anim


def rack(n=26, seed=3, y=3.2, z=1.5, w=5.2, rows=3):
    """Prints that dry on lines: a night sky in each one. Returns the cards."""
    r = random.Random(seed)
    pp, sk = R.CREAM(), K.pbr("q_nig", (.012, .055, .055), .6)
    C_ = []
    for j in range(rows):
        K.tube("lin", [(-w / 2 - .6, y + .35 * j, z + .42 * j + .20), (0, y + .35 * j, z + .42 * j + .12), (w / 2 + .6, y + .35 * j, z + .42 * j + .20)], .006, R.IRON())
        for i in range(n // rows):
            x = -w / 2 + w * (i + .5) / (n // rows)
            e = K.empty("prt", (x, y + .35 * j, z + .42 * j + .13))
            box(pp, e, (0, 0, -.16), (.36, .006, .30), bevel=.002)
            box(sk, e, (0, -.005, -.15), (.31, .003, .23), bevel=0)
            box(O.WOOD(1), e, (0, -.008, .0), (.02, .02, .06), bevel=.003)
            for _ in range(9):
                ball(R.glow("q_dtc", (1, .82, .50), 1.5), e, (r.uniform(-.14, .14), -.008, -.15 + r.uniform(-.10, .10)), (.0045 + .004 * r.random(),) * 3)
            C_.append(e)
    return C_


def lab(k=1.):
    P.air("blk36", .8)
    K.light("AREA", (-2.4, -1.4, 2.8), 95 * k, (1, .80, .48), 1., (0, 2.4, 1.1)).visible_glossy = False
    K.light("AREA", (2.6, .6, 2.0), 50 * k, (.42, 1, .82), 1., (0, 2.4, 1.1)).visible_glossy = False
    box(O.WOOD(0), None, (0, 6, -.03), (12, 16, .06))


def s_pictures(S, T):
    """All these pictures! Burghi pushes his way through hundreds of prints on lines, turns one after the other, poses before each: he is in none."""
    lab()
    C_ = rack(27, 3, 2.9, 1.12, 4.6, 3)
    b = R.burghi()

    def anim(t, lt, u):
        for i, e in enumerate(C_):
            e.rotation_euler = (.10 * math.sin(2.4 * t + i), 0, .22 * math.sin(1.7 * t + 2 * i) * (1 if abs(e.location.x - lerp(-.8, .7, u)) < .9 else .3))
        bu(T, t, lt, b, lerp(-.55, .45, ease(u)), 2.25, .3 * math.sin(3 * t), z=.02 + .02 * abs(math.sin(7 * t)), look=(.7 * math.sin(3.4 * t), .55), wide=.9, brow=.8 * math.sin(2 * t), tilt=.10 * math.sin(3 * t), arms=(1.3 + .8 * math.sin(3 * t), 1.3 - .8 * math.sin(3 * t)), blink=lt - 1.2)
        dolly(u, (-.75, -.35, 1.05), (.55, -.35, 1.20), (-.15, 2.6, 1.08), (.15, 2.6, 1.12), 22, (.04, -.05))
        return {}
    return anim


def s_weryk(S, T):
    """Robert Weryk: a man at a desk by a lamp, late; he bends over one print, goes closer with a glass, closer: under the glass a short honey line."""
    lab(.75)
    M.people()
    f = folk("officer", (.42, 3.0, 0), .12, 1.02)
    for o in [o for o in f.H.children if o.name.startswith("cph")]:
        bpy.data.objects.remove(o)
    R.desk((.35, 2.35, 0), 1.9, .75)
    e = K.empty("prb", (.30, 2.16, .775))
    e.rotation_euler = (.32, 0, 0)
    box(R.CREAM(), e, (0, 0, 0), (.62, .46, .008), bevel=.002)
    box(K.pbr("q_nig", (.012, .055, .055), .6), e, (0, .01, .006), (.55, .37, .003), bevel=0)
    r = random.Random(5)
    for _ in range(40):
        ball(R.glow("q_dtc", (1, .82, .50), 1.5), e, (r.uniform(-.25, .25), .01 + r.uniform(-.16, .16), .009), (.004,) * 3)
    st = box(glow("q_stk", (1, .56, .10), 2.4), e, (.045, .02, .010), (.085, .008, .004), (0, 0, .5), bevel=0)
    G_ = K.empty("gls", (0, 0, 0))
    ring(R.GOLD(), G_, (0, 0, 0), .105, .012)
    cyl(O.WOOD(1), G_, (.19, -.06, 0), .014, .20, (0, PI / 2, -.32))
    ball(K.pbr("q_gls2", (.7, 1, .9), .03, coat=1., alpha=.10), G_, (0, 0, 0), (.10, .10, .012))
    lp = K.light("SPOT", (-.55, 2.3, 1.55), 60, (1, .74, .36), .05, (.3, 2.15, .75), angle=70)
    lp.visible_glossy = False
    H.copperlamp((-.62, 2.4, .74)) if hasattr(H, "copperlamp") else M.lamp((-.42, 2.45, .745), 1., 5)

    def anim(t, lt, u):
        k = ease(seg(u, .25, .60))
        G_.location = (lerp(-.20, .345, k), lerp(2.0, 2.14, k), lerp(.95, .885, k))
        G_.rotation_euler = (.32, 0, .1 * math.sin(2 * t))
        st.scale.x = (.085 / 2) * (1 + .5 * k * abs(math.sin(5 * t))) if False else st.scale.x
        f.pose(t, look=(-.1, -.7), nod=.24 + .12 * k, lean=.16 + .10 * k, wide=1.0 * k, brow=.8 * k, a=(.20, -.42, .98), b=(-.20, -.40, .98), blink=lt - .8)
        dolly(u, (-.75, -.10, 1.55), (.20, 1.05, 1.32), (.25, 2.6, 1.0), (.33, 2.25, .85), 24, (-.05, .06))
        return {}
    return anim


def s_scratch(S, T):
    """A scratch! I did not touch it! Burghi hides both claws behind his back; a rubber, a cloth and a nail... one claw is honey yellow from the print: he sees it, hides it again."""
    lab(1.1)
    rack(18, 4, 3.6, 1.2, 4.6, 2)
    b = R.burghi()
    q = ball(glow("q_stk", (1, .56, .10), 1.4), bpy.data.objects["b_arm.1"], (0, 0, 0), (.001,) * 3)
    q.location.z = -60

    def anim(t, lt, u):
        s = seg(u, .55, .65)
        bu(T, t, lt, b, .1 * math.sin(1.5 * t), 2.05, .05, z=.02, look=(.8 * math.sin(5 * t) * (1 - s) + .8 * s, .1 - .7 * s), wide=1.2, brow=-.9, tilt=.12 * math.sin(4 * t), nod=.05, arms=(lerp(1.6, .1, seg(u, .1, .25)), lerp(1.6, .1, seg(u, .1, .25)) + 1.3 * s * (1 - seg(u, .85, .95))), shake=.8, blink=9)
        dolly(u, (.45, -.05, 1.30), (-.20, .10, 1.10), (0, 2.1, .98), (0, 2.1, 1.0), 25, (.06, -.03))
        return {}
    return anim


def s_moving(S, T):
    """The line was moving: four great prints stand in a row like doors; in each the line stands a little further on; Ziad walks along them and it runs ahead of his finger."""
    lab(1.)
    z = R.ziad((-1.3, 2.5, 0), .4)
    sk, g = K.pbr("q_nig", (.012, .055, .055), .6), glow("q_stk", (1, .56, .10), 2.4)
    r = random.Random(8)
    L_ = []
    for i in range(4):
        x = -1.55 + 1.05 * i
        box(R.CREAM(), None, (x, 3.25, 1.12), (.98, .03, 1.36), bevel=.006)
        box(sk, None, (x, 3.228, 1.15), (.88, .01, 1.20), bevel=0)
        for k in range(30):
            q = random.Random(100 + k)
            ball(R.glow("q_dtc", (1, .82, .50), 1.5), None, (x + q.uniform(-.40, .40), 3.220, 1.15 + q.uniform(-.55, .55)), (.007 + .006 * q.random(),) * 3)
        L_.append(box(g, None, (x - .27 + .18 * i, 3.212, .78 + .24 * i), (.20, .008, .022), (0, -.62, 0), bevel=0))
    r.random()

    def anim(t, lt, u):
        k = ease(seg(u, .05, .8))
        x = lerp(-1.55, 1.15, k)
        z.location = (x - .20, 2.55, 0)
        for i, o in enumerate(L_):
            q = max(0, 1 - abs(x + .55 - (-1.55 + 1.05 * i)) / .55)
            o.scale = (.10 * (1 + .5 * q), .004, .011 * (1 + 1.1 * q))
        zi(T, t, z, (.52, .06, lerp(1.05, 1.50, k), .2, .1), (-.34, -.2, 1.0, 1.2, 0), 1, yaw=.45, pitch=-.03, brows=.8, blink=lt - .9)
        dolly(u, (-1.2, -.65, 1.20), (.75, -.65, 1.25), (-.85, 3, 1.1), (.45, 3, 1.12), 22, (.03, -.04))
        return {}
    return anim


def s_close(S, T):
    """Close the road! Burghi pulls a barrier over the whole picture, a second, a third; he stands before it with a palm like a wall."""
    road()
    key(1.15)
    Q = Round((0, 9, 0), 1., 300)
    b = R.burghi()
    BR = [R.barrier((0, 0, 0), 1.6) for _ in range(3)]
    s = Siren(BR[1], (0, -.02, .71), 1., 18)

    def anim(t, lt, u):
        Q.set(t)
        s.set(t)
        for i, e in enumerate(BR):
            k = ease(seg(u, .04 + .14 * i, .20 + .14 * i))
            e.location = (lerp((-4, 4, -4)[i], (-.95, .95, 0)[i], k), (3.0, 3.1, 4.0)[i], 0)
            e.rotation_euler.z = .4 * (1 - k)
        k = ease(seg(u, .40, .55))
        bu(T, t, lt, b, .0, 2.3, .05, z=.02, look=(0, .1), wide=1.2, brow=1., arms=(1.0 + .55 * k, .9 + .2 * math.sin(9 * t)), tilt=-.05, nod=-.05, blink=9)
        dolly(u, (.6, -.8, 1.35), (0, -.30, .95), (0, 2.8, .85), (0, 2.6, .95), 22, (-.05, .04))
        return {}
    return anim


def s_forty(S, T):
    """It had passed the sun forty days before: Ziad tears leaf after leaf from a calendar; the leaves fly up and form a bow; behind them the stone goes round the lamp, already small."""
    road()
    key(1.)
    Q = Round((1.4, 9.5, 0), .9, 330)
    z = R.ziad((-.75, 2.35, 0), .25)
    PP = [box(R.CREAM(), None, (0, 0, -60), (.20, .004, .24), bevel=.002) for _ in range(40)]
    E = K.empty("cal", (-.12, 1.98, 1.22))
    box(O.WOOD(0), E, (0, .012, 0), (.30, .02, .36))
    box(R.CREAM(), E, (0, -.004, -.01), (.25, .02, .29))
    m = Mumu("stone", .16)

    def anim(t, lt, u):
        Q.set(t)
        m.set((1.4 + 1.3 * math.cos(2.5 * u + .3) + 1.5 * u, 9.5 - 1.3 * math.sin(2.5 * u + .3), .8 + .5 * u), t, 3)
        n = seg(u, .08, .72) * 40
        for i, o in enumerate(PP):
            q = max(0, n - i) / 9
            if q <= 0:
                o.location.z = -60
                continue
            k = min(1, q)
            a = PI * (.06 + .88 * i / 39)
            g = Vector((.45 - 1.75 * math.cos(a) * -1, 3.6, .55 + 1.75 * math.sin(a)))
            o.location = Vector((-.12, 1.96, 1.22)).lerp(g, ease(k)) + Vector((0, 0, .35 * math.sin(PI * k) + .03 * math.sin(3 * t + i)))
            o.rotation_euler = (6 * (1 - k) + .15 * math.sin(2 * t + i), 5 * (1 - k), (1 - k) * 3)
        zi(T, t, z, (.55, -.40, 1.18 + .05 * math.sin(16 * t) * (u < .7), .3, .1), (-.32, -.22, 1.05, 1., 0), 1, yaw=.15, brows=.5, blink=lt - .8)
        dolly(u, (.25, -.55, 1.30), (.45, -1.0, 1.35), (.05, 3, 1.25), (.30, 3.5, 1.30), 22, (.04, -.04))
        return {}
    return anim


def s_me(S, T):
    """Forty days?! and I am the traffic policeman?! He takes off his cap, looks at the star on it, breathes on it, it falls off: ting."""
    road()
    key(1.15)
    Q = Round((-1.5, 8.5, 0), .95, 280)
    b = R.burghi(hat=False)
    c = R.cap(None, 1.05)
    s = R.star(None, .07, R.GOLD())

    def anim(t, lt, u):
        Q.set(t)
        k = ease(seg(u, .62, .84))
        c.location, c.rotation_euler = (.02, 1.72, .76 + .02 * math.sin(3 * t)), (-.85, .05, .1)
        s.location = (.02 + .25 * k, 1.42 - .12 * k, .72 - .70 * k ** 2 + .10 * math.sin(PI * k)) if k else (0, 0, -60)
        s.rotation_euler = (1.3 * k, 6 * k, 0)
        for o in c.children:
            if o.name.startswith("bdg"):
                o.location.z = .108 if not k else -60
        bu(T, t, lt, b, .0, 2.15, .0, z=.02, look=(.1 * k, -.75), wide=.6, brow=-1., nod=.16, tilt=.05 * math.sin(2 * t), arms=(1.45, 1.45), blink=lt - 1.0)
        dolly(u, (.55, -.10, 1.35), (-.10, .02, 1.05), (0, 2.0, .92), (.03, 1.95, .80), 25, (-.06, .03))
        return {}
    return anim


def s_back(S, T):
    """We saw only its back: the dark stone from behind, big, slow, it turns its rough back to us and leaves over the outermost lane; the lamp and the whole roundabout far below."""
    P.air("blk36", .8)
    ST = O.stars(700, 12, 60, 1.3)
    Q = Round((-2.2, 9, -2.2), .8, 420)
    m = Mumu("stone", .62)
    K.light("AREA", (-3, 5, -1), 260, (1, .60, .22), 1., (0, 2.6, 1)).visible_glossy = False
    K.light("AREA", (3, -1, 3), 60, (.45, 1, .86), 1., (0, 2.6, 1)).visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        Q.set(t)
        k = ease(u) * .6 + .4 * u
        m.set((lerp(-.10, 2.1, k), lerp(2.3, 7.5, k), lerp(.95, 2.3, k)), .35 * t, 1.)
        dolly(u, (-.5, -.4, 1.15), (.1, -.5, 1.25), (0, 3, .75), (.55, 5, .95), 23, (.05, -.05))
        return {}
    return anim
