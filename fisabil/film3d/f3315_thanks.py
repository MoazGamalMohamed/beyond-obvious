"""FILM 33, scene 15: thank you, lighthouse.

Lines: 0 B Ziad, I am leaving this job | 1 Z why? you were a wonderful keeper! | 2 B because my lighthouse needs no keeper | 3 Z it needs Sun, and sea, and mountains, and night | 4 B and someone who says to it: thank you! | 5 Z and you: if you could give one thing in nature a day off, what would you choose? | 6 B I choose the mosquitoes! write to us what you choose! | 7 Z follow us. in the next film: two rivals died in the middle of the fight and are still locked together! | 8 B and who won?! | 9 Z that is what we will find out | 10 B wait, who signed in the register?!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_leave)), dict(t0=w(1) - .3, f=live(s_why)), dict(t0=w(2) - .3, f=live(s_needs)), dict(t0=w(3) - .3, f=live(s_four)),
            dict(t0=g(3, .5), f=live(s_four2)), dict(t0=w(4) - .3, f=live(s_thank)), dict(t0=w(5) - .3, f=live(s_you)), dict(t0=w(6) - .3, f=live(s_mosq)),
            dict(t0=g(6, .5), f=live(s_write)), dict(t0=w(7) - .3, f=live(s_next)), dict(t0=g(7, .5), f=live(s_locked)), dict(t0=w(8) - .3, f=live(s_whowon)),
            dict(t0=w(9) - .3, f=live(s_see)), dict(t0=w(10) - .3, f=live(s_signed)), dict(t0=e(10) + .1, f=live(s_burnt))]


def dawn(k=1., vil=True, cl=.55):
    """Dawn: lemon and jade sky, still water, the rest of the cloud far off, gold at its edge."""
    oc = L.lake(k, "dwn33")
    if vil:
        L.village(1., False)
    s = K.light("SUN", (0, 0, 20), 1.7, (1, .80, .48), .06, None)
    s.rotation_euler = (1.05, .5, 0)
    st = None
    if cl:
        st = L.Storm(c=(-9, 46), s=cl, h=13, seed=6, base=5., light=False, n=70)
    ball(glow("l_dsn", (1, .72, .22), 5.), None, (8.5, 60, 3.0), 2.1)
    return oc, st


def birds(n=9, seed=2):
    q = random.Random(seed)
    m = mat("l_brd", (.03, .055, .045), .9)
    B_ = []
    for i in range(n):
        o = K.mesh("brd", [(0, 0, 0)] * 6, [(0, 1, 2), (0, 2, 3), (0, 1, 4), (0, 4, 5)], m, None)
        B_.append((o, q.uniform(-6, 6), q.uniform(9, 20), q.uniform(3.2, 6), q.uniform(0, 6), q.uniform(.6, 1.1)))

    def set_(t):
        for o, x, y, z, a, s in B_:
            f = .5 * math.sin(7 * s * t + a)
            v = [(0, .10, 0), (0, -.12, 0), (.34, -.02, .30 * f), (.20, .10, .16 * f), (-.34, -.02, .30 * f), (-.20, .10, .16 * f)]
            o.data.vertices.foreach_set("co", np.array(v, "f").reshape(-1))
            o.data.update()
            o.location = ((x + 1.1 * s * t + 8) % 16 - 8, y, z + .2 * math.sin(.8 * t + a))
            o.rotation_euler.z = -PI / 2
            o.scale = (1.2,) * 3
    return set_


def cap_loose(par=None, s=1.):
    c = L.capsule(par, s)
    return c


def s_leave(S, T):
    """I am leaving this job: dawn: on the raft with the desk Burghi takes off the cap, lays it and the bunch of keys on the table; his head is bare."""
    oc, st = dawn()
    bi = birds()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    D = L.desk(None, (.35, 3.35, .08), 1.15)
    b = L.burghi(cap=False)
    c = cap_loose(None, .85)
    ky = K.empty("kys", (0, 0, 0))
    ring(U.GOLD(), ky, (0, 0, 0), .06, .007, (PI / 2, 0, 0))
    for i in range(3):
        a = -.5 + .5 * i
        K.tube("kys", [(0, 0, -.06), (.13 * math.sin(a), .01 * i, -.06 - .13 * math.cos(a))], .010, (U.GOLD(), U.IRON(), U.TERRA())[i], ky)
    L.key(1.0, (0, 3, 1.2))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .3, (), lt, rate=.3)
        bi(t)
        k = ease(seg(u, .12, .50))
        bu(T, t, lt, b, -.62, 3.0, .55, z=.08, look=(.5, -.5), wide=.85, brow=.9, tilt=.06, nod=.10, arms=(1.0, lerp(2.4, 1.6, k)), blink=lt - 1.)
        c.location = l3((-.48, 2.86, 1.72), (.22, 3.22, .90), k)
        c.rotation_euler = (.1, .15 * (1 - k), .3)
        h = seg(u, .55, .75) ** 2
        ky.location = (.68, 3.10, lerp(1.55, .96, h)) if u > .5 else (0, 0, -5)
        ky.rotation_euler = (1.35 * (h >= 1), .3 * math.sin(9 * t) * (h < 1), .2)
        dolly(u, (.75, -.6, 1.75), (.20, -.10, 1.50), (.0, 3.2, 1.0), (-.05, 3.2, 1.05), 20, (.05, -.05))
        return {}
    return anim


def s_why(S, T):
    """Why? You were a wonderful keeper! Ziad lifts the cap, blows a feather off it, holds it out to him again."""
    oc, st = dawn()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    z = L.ziad((-.15, 3.1, .08), .25)
    c = cap_loose(None, .85)
    fe = ball(U.CREAM(), None, (0, 0, -5), (.05, .008, .018))
    L.key(1.0, (0, 3, 1.4))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .3, (), lt, rate=.3)
        k = ease(seg(u, .50, .75))
        h = np.array(l3((.20, -.44, 1.28), (.46, -.52, 1.18), k))
        g = np.array(l3((-.16, -.44, 1.26), (.14, -.56, 1.16), k))
        zi(T, t, z, (*h, .2, .1), (*g, .2, .1), 1, yaw=lerp(-.05, .30, k), pitch=.12 * (1 - k), brows=lerp(-.2, .8, k), blink=lt - .9)
        w = (h + g) / 2
        a = .25
        c.location = (-.15 + w[0] * math.cos(a) - w[1] * math.sin(a), 3.1 + w[0] * math.sin(a) + w[1] * math.cos(a), .08 + w[2] + .04)
        c.rotation_euler = (.15, .04 * math.sin(2 * t), .2)
        v = max(0, lt - .5)
        fe.location = (.05 + .5 * v, 2.5 - .1 * v, 1.52 + .22 * math.sin(2.4 * v) - .05 * v)
        fe.rotation_euler = (.4, 1.2 * math.sin(4 * v), .5)
        dolly(u, (-.45, .25, 1.55), (.0, .6, 1.52), (.02, 3, 1.36), (.05, 3, 1.38), 20, (-.05, .05))
        return {}
    return anim


def s_needs(S, T):
    """My lighthouse needs no keeper: Burghi rides to the edge of the raft, looks out over the gold water; the last lightning of the night blinks once in the far cloud, as if it winked."""
    oc, st = dawn(1., True, .62)
    bi = birds(7, 5)
    L.raft((0, 3.4, .05), 3.8, 2.6)
    b = L.burghi(cap=False)
    L.key(1.0, (0, 3.2, 1.1))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .5, [(.62 * D_, 0), (.70 * D_, 1)], lt, rate=.3)
        bi(t)
        k = ease(seg(u, 0, .35))
        bu(T, t, lt, b, lerp(.7, .32, k), lerp(3.0, 3.6, k), lerp(.3, PI - .7, k), z=.08, look=(.3, .2), wide=.95, brow=.6, tilt=.05, arms=(.8, .9), blink=lt - 1.4)
        dolly(u, (.9, .0, 1.35), (.35, .75, 1.45), (.0, 4, 1.1), (-.10, 5, 1.35), 20, (.06, -.05))
        return {}
    D_ = max(1.5, T.we(2) - T.w(2) + .3)
    return anim


def medal(i, par=None):
    """Four carved wooden discs: Sun, sea, mountains, night."""
    e = K.empty("mdl", (0, 0, 0), par)
    cyl(O.WOOD(i % 3), e, (0, 0, 0), .36, .08, (PI / 2, 0, 0))
    ring(U.GOLD(), e, (0, -.035, 0), .345, .018, (PI / 2, 0, 0))
    if i == 0:
        ball(K.pbr("l_md0", (1, .56, .06), .4, coat=.6, emit=(1, .5, .05), es=.3), e, (0, -.05, 0), (.14, .05, .14))
        for j in range(12):
            a = 2 * PI * j / 12
            K.tube("mdr", [(.18 * math.cos(a), -.055, .18 * math.sin(a)), (.27 * math.cos(a), -.055, .27 * math.sin(a))], .017, U.SAFF(), e, [1.2, .3])
    elif i == 1:
        for j in range(4):
            w = .30 * math.cos((j - 1.5) * .45)
            K.tube("mdw", [(-w + 2 * w * v, -.055, .15 - .10 * j + .028 * math.sin(14 * v + j)) for v in np.linspace(0, 1, 24)], .020, K.pbr("l_md1", (.012, .26, .22), .2, coat=1.), e)
    elif i == 2:
        for x, h, w, c in ((-.10, .30, .17, (.30, .13, .04)), (.12, .22, .15, (.42, .20, .06))):
            K.mesh("mdm", [(x + a, y, z) for y in (-.075 - .02 * (x > 0), -.03) for a, z in ((-w, -.17), (w, -.17), (0, -.17 + h))], [(2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], K.pbr("l_md2%d" % (x > 0), c, .8), e)
            K.mesh("mds", [(x + a, y, z) for y in (-.080 - .02 * (x > 0), -.03) for a, z in ((-w * .30, -.17 + h * .70), (w * .30, -.17 + h * .70), (0, -.165 + h))], [(2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], U.CREAM(), e)
    else:
        cyl(K.pbr("l_md3", (.006, .045, .042), .5), e, (0, -.008, 0), .325, .08, (PI / 2, 0, 0))
        n = 24
        p = [(.17 * math.cos(a), .17 * math.sin(a)) for a in np.linspace(.9, 2 * PI - .9, n)] + [(.075 + .125 * math.cos(a), .150 * math.sin(a)) for a in np.linspace(2 * PI - 1.15, 1.15, n)]
        K.mesh("mdn", [(x - .02, y, z) for y in (-.075, -.03) for x, z in p], [tuple(range(2 * n - 1, -1, -1)), tuple(range(2 * n, 4 * n))] + [(q, (q + 1) % (2 * n), 2 * n + (q + 1) % (2 * n), 2 * n + q) for q in range(2 * n)], glow("l_mdg", (1, .82, .40), 1.2), e)
        for x, z in ((.14, .16), (.20, -.02), (.10, -.18), (.04, .02)):
            ball(glow("l_mdg", (1, .82, .40), 1.2), e, (x, -.055, z), .014)
    return e


def s_four(S, T):
    """It needs Sun, and sea...: Ziad hangs one carved disc after the other on a line: the Sun, the wave; each rings like a bell when it is named."""
    oc, st = dawn()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    z = L.ziad((-.92, 3.15, .08), .35)
    MM = [medal(i) for i in range(4)]
    K.tube("mln", [(-2.0, 3.5, 2.15), (-.4, 3.4, 1.98), (.6, 3.35, 1.95), (1.4, 3.4, 2.02), (2.2, 3.5, 2.2)], .009, U.CREAM())
    L.key(1.0, (0, 3, 1.4))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .3, (), lt, rate=.3)
        for i, e in enumerate(MM):
            k = ease(seg(u, .05 + .42 * i, .28 + .42 * i))
            x = -.25 + .82 * i
            e.location = l3((-.45, 2.72, 1.2), (x, 3.32, 1.52), k) if k > 0 else (0, 0, -5)
            a = max(0, u - .30 - .42 * i) * 6
            e.rotation_euler = (0, .22 * math.exp(-1.1 * a) * math.sin(9 * a), .3 * (1 - k))
        zi(T, t, z, (.52, lerp(-.30, .0, seg(u, .1, .3)), 1.42 + .08 * math.sin(4 * t), .2, .6), RR, 1, yaw=.45, brows=.6, blink=lt - .8)
        dolly(u, (-.55, .2, 1.50), (.15, .3, 1.50), (-.45, 3.3, 1.42), (-.05, 3.3, 1.46), 21, (-.05, .05))
        return {}
    return anim


def s_four2(S, T):
    """...and mountains, and night: nearer along the line: the peak and the Moon swing in; behind them the real things: the ring of mountains in the dawn."""
    oc = L.ridgeland("dwn33", 1.0, .75, (0, 17), n=(210, 180))
    s_ = K.light("SUN", (0, 0, 20), 1.8, (1, .80, .48), .06, None)
    s_.rotation_euler = (1.05, .5, 0)
    MM = [medal(i) for i in range(4)]
    K.tube("mln", [(-2.4, 3.5, 2.10), (-.8, 3.4, 1.98), (.6, 3.35, 1.95), (1.4, 3.4, 2.02), (2.4, 3.5, 2.2)], .009, U.CREAM())
    L.key(1.2, (0, 3.3, 1.5))

    def anim(t, lt, u):
        oc.set(t, .02)
        for i, e in enumerate(MM):
            x = -1.35 + .86 * i
            k = 1 if i < 2 else ease(seg(u, .02 + .40 * (i - 2), .22 + .40 * (i - 2)))
            e.location = (x, 3.32, lerp(3.4, 1.52, k))
            a = max(0, u - .22 - .40 * (i - 2)) * 6 if i > 1 else 2 + 3 * u
            e.rotation_euler = (0, .25 * math.exp(-1.0 * a) * math.sin(9 * a) + .02 * math.sin(2 * t + i), 0)
        dolly(u, (-.55, .75, 1.45), (.65, .95, 1.52), (-.35, 3.3, 1.52), (.55, 3.3, 1.52), 21, (-.05, .05))
        return {}
    return anim


def s_thank(S, T):
    """And someone who says to it: thank you! Burghi stands up tall on the desk, bare head, bows deeply to the far cloud; it glows warm once from the inside, like a blush; all the hens bow too."""
    oc, st = dawn(1., True, .70)
    L.raft((0, 3.4, .05), 3.8, 2.6)
    b = L.burghi(cap=False)
    HN = [L.hen((-1.25 + .42 * i, 3.75, .08), PI - .3, .85) for i in range(3)]
    L.key(1.0, (0, 3.2, 1.2))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, lerp(.2, 1.6, math.sin(PI * seg(u, .55, .95))), (), lt, rate=.0, base=.012 + .9 * math.sin(PI * seg(u, .55, .95)))
        w = math.sin(PI * seg(u, .28, .72))
        bu(T, t, lt, b, .45, 3.0, 1.15, z=.08, look=(.5, .2 - .8 * w), wide=1., brow=.8, nod=.60 * w, tilt=0, arms=(lerp(1.0, 1.7, w), 1.0), blink=lt - .7)
        for i, h in enumerate(HN):
            o = h if hasattr(h, "location") else h[0]
            o.rotation_euler.x = .45 * math.sin(PI * seg(u, .38 + .06 * i, .78 + .06 * i))
        dolly(u, (.95, -.6, 1.3), (.35, -.15, 1.35), (.05, 3.4, 1.15), (-.05, 3.8, 1.30), 20, (.05, -.05))
        return {}
    return anim


def s_you(S, T):
    """And you: Ziad turns to the camera, comes nearer, the holiday note in the hand: held to us with an empty line for a name."""
    oc, st = dawn()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    z = L.ziad((0, 3.4, .08), .1)
    n = L.note("s33_hol.png", .44, .31)
    L.key(1.15, (0, 3, 1.4))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .3, (), lt, rate=.3)
        k = ease(seg(u, .0, .22))
        z.location = (-.05, lerp(3.6, 2.95, k), .08 + .02 * abs(math.sin(7 * lt)) * (k < 1))
        q = ease(seg(u, .30, .48))
        h = l3((.26, -.20, .95), (.36, -.46, 1.36), q)
        zi(T, t, z, (*h, .3, .2), RR, 1, yaw=.02 + .06 * math.sin(1.1 * t), brows=lerp(.3, .9, q), blink=(lt - 1.1) % 3.1)
        a = .1
        n.location = (z.location.x + h[0] * math.cos(a) - (h[1] - .06) * math.sin(a), z.location.y + h[0] * math.sin(a) + (h[1] - .06) * math.cos(a), .08 + h[2] + .13)
        n.rotation_euler = (PI / 2 * 0 + .05, .06 * math.sin(2 * t), .1)
        dolly(u, (-.45, .15, 1.50), (.10, .55, 1.52), (.02, 3, 1.38), (.08, 3, 1.44), 20, (-.05, .05))
        return {}
    return anim


def mosq(s=1.):
    """A fat mosquito with a suitcase and a straw hat: ready for the holiday."""
    e = K.empty("msq", (0, 0, 0))
    e.scale = (s,) * 3
    b = K.pbr("l_msq", (.10, .075, .035), .5, coat=.4)
    ball(b, e, (0, .06, 0), (.07, .13, .07))
    for i in range(3):
        ring(U.CREAM(), e, (0, .06 + .045 * i, 0), .068 - .010 * i, .008, (PI / 2, 0, 0))
    h = ball(b, e, (0, -.10, .03), .068)
    K.tube("msp", [(0, -.16, .02), (0, -.26, -.03), (0, -.33, -.09)], .008, b, e, [1.3, 1, .3])
    for q in (-1, 1):
        ball(U.CREAM(), e, (q * .040, -.145, .060), .036)
        ball(O.INK(), e, (q * .040, -.176, .060), .017)
        for i in range(3):
            K.tube("msl", [(q * .05, .02 + .05 * i, -.03), (q * .16, .02 + .07 * i, .03), (q * .20, .04 + .08 * i, -.16)], .007, b, e, [1, .8, .5])
    W_ = [ball(K.pbr("l_mwg", (.80, .92, .70), .1, coat=1., alpha=.45), e, (q * .13, .04, .07), (.13, .055, .008)) for q in (-1, 1)]
    st_ = K.pbr("l_str", (.72, .47, .13), .8, bump=1., bscale=40)
    V.lathe("msh", [(.10, 0), (.05, .008), (.045, .045), (0, .05)], st_, e, n=40).location = (0, -.10, .085)
    c = box(U.TERRA(), e, (.20, .10, -.24), (.11, .05, .08), bevel=.01)
    return e, W_


def s_mosq(S, T):
    """I choose the mosquitoes! A column of fat mosquitoes with straw hats and suitcases marches... flies past Burghi, who waves them goodbye with the cap."""
    oc, st = dawn()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    b = L.burghi(cap=False)
    MQ = [mosq(1.0) for _ in range(8)]
    c = cap_loose(None, .80)
    L.key(1.1, (0, 3, 1.2))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .3, (), lt, rate=.3)
        w = math.sin(8 * t)
        bu(T, t, lt, b, -.72, 3.0, .45, z=.08, look=(.8, .3), wide=1.2, brow=.4, tilt=.08 * math.sin(3 * t), arms=(2.4 + .25 * w, 1.6), blink=lt - 1.)
        c.location, c.rotation_euler = (-1.17 + .07 * w, 2.75, 1.72), (.2, .4 * w, .2)
        for i, (e, W_) in enumerate(MQ):
            v = lt * .42 - .16 * i + .55
            e.location = (lerp(-.15, 2.1, v) if v > 0 else -9, 2.55 + .7 * v + .08 * math.sin(3 * t + i), 1.12 + .55 * v + .07 * math.sin(5 * t + 1.7 * i))
            e.rotation_euler = (0, .10 * math.sin(6 * t + i), 1.15)
            for o, q in zip(W_, (-1, 1)):
                o.rotation_euler.y = q * .8 * math.sin(60 * t + i)
        dolly(u, (-.35, -.35, 1.35), (.20, .0, 1.40), (.05, 3, 1.20), (.10, 3, 1.28), 20, (-.05, .05))
        return {}
    return anim


def s_write(S, T):
    """Write to us what you choose! Close: Burghi's quill writes on an empty paper; a mosquito sits on the feather's tip and looks at us; he points at us."""
    oc, st = dawn()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    L.desk(None, (.25, 2.95, .08), 1.15)
    b = L.burghi(cap=False)
    q_ = K.empty("qul", (0, 0, 0))
    K.tube("qul", [(0, 0, 0), (.02, 0, .22), (.09, 0, .44)], .008, U.CREAM(), q_)
    for i in range(14):
        v = i / 13
        for s in (-1, 1):
            K.tube("qub", [(.02 + .07 * v, 0, .18 + .26 * v), (.02 + .07 * v + s * .06, 0, .23 + .26 * v)], .011, U.SAFF(), q_, [1, .3])
    e, W_ = mosq(.75)
    box(U.CREAM(), None, (.22, 2.72, .905), (.46, .34, .012), (0, 0, .06), bevel=.002)
    ln = K.tube("wln", [(0, 0, 0)] * 40, .006, O.INK(), None)
    L.key(1.1, (0, 2.9, 1.2))

    def pt(v):
        x = v * 3 % 1
        r = int(min(2, v * 3))
        return np.array((.04 + .34 * x, 2.82 - .08 * r + .012 * math.sin(40 * x), .915))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .3, (), lt, rate=.3)
        k = min(.999, seg(u, .0, .55))
        p = pt(k)
        A.pts(ln, [tuple(pt(k * i / 39) if int(3 * k * i / 39) == int(3 * k) else p) for i in range(40)])
        q_.location, q_.rotation_euler = tuple(p + np.array((0, 0, .0))), (-.25, .15 * math.sin(16 * t) * (u < .55), .1)
        f = seg(u, .58, .72)
        bu(T, t, lt, b, -.02, 3.28, .0, z=.35, look=(.1 * (1 - f), lerp(-.8, .1, f)), wide=1.1, brow=.6, tilt=.05, arms=(1.2, lerp(1.45, 1.95, f)), blink=lt - 1.5)
        e.location = (p[0] + .13, p[1] - .10, p[2] + .60)
        e.rotation_euler = (0, .05 * math.sin(5 * t), -.2)
        for o, s in zip(W_, (-1, 1)):
            o.rotation_euler.y = s * (.9 + .1 * math.sin(20 * t))
        dolly(u, (.55, .75, 1.65), (.10, .65, 1.50), (.10, 2.9, 1.10), (.08, 2.9, 1.25), 21, (.05, -.05))
        return {}
    return anim


def dune(col=((.42, .19, .05), (.58, .30, .09))):
    """Red sand hills at the evening, ripples."""
    P.air("dsk33", 1.0)
    x, y = np.meshgrid(np.linspace(-8, 8, 230), np.linspace(.3, 20, 200))
    h = .30 * CO.noise(.35 * x, .30 * y, 3) + .05 * (y - 5) * (y > 5) + .014 * np.sin(24 * y + 5 * np.sin(.7 * x) + 1.3 * x) * np.exp(-.12 * y)
    h = h * np.clip((np.hypot(x, y - 3.6) - .8) / 1.6, .06, 1)
    K.mesh("dun", np.stack([x, y, h], -1).reshape(-1, 3), OK.grid(230, 200), K.pbr("l_dun", col[0], .95, bump=.5, bscale=60, col2=col[1], cscale=.8), None)
    K.light("AREA", (-2.6, .4, 2.6), 130, (1, .76, .44), 1., (0, 3.6, .3)).visible_glossy = False


def bones_():
    """Two small skeletons from red sandstone, locked: a curved spine with ribs and a long tail (the hunter), a round frilled skull with beak (the other), an arm in the beak, a sickle claw at the neck."""
    m = K.pbr("l_bon", (.80, .66, .42), .7, bump=.5, bscale=14, col2=(.62, .44, .22), cscale=5)
    E = K.empty("bon", (0, 3.6, .05))
    # the hunter, on its side: tail left, neck to the right
    sp = [(-1.25 + 1.75 * v, .30 * math.sin(2.8 * v + .4) - .05, .05 + .05 * math.sin(3 * v)) for v in np.linspace(0, 1, 34)]
    for i, p in enumerate(sp):
        ball(m, E, p, (.030, .024 + .012 * math.sin(PI * i / 33), .030))
    for i in range(20, 31):
        x, y, z = sp[i]
        r = .20 * math.sin(PI * (i - 18) / 14)
        for q in (-1, 1):
            K.tube("rib", [(x, y, z), (x + .02, y + q * r * .7, z + .10), (x + .04, y + q * r, z + .02)], .009, m, E)
    sk = K.empty("vsk", (.62, -.02, .13), E)
    sk.rotation_euler = (0, .15, -.35)
    ball(m, sk, (0, 0, 0), (.10, .070, .070))
    K.tube("vsn", [(.05, 0, .01), (.18, 0, .0), (.30, 0, -.02)], .042, m, sk, [1.2, .9, .45])
    ball(O.INK(), sk, (.03, -.062, .02), .024)
    for i in range(7):
        K.tube("vst", [(.13 + .025 * i, -.022, -.03), (.13 + .025 * i, -.024, -.058)], .006, U.CREAM(), sk, [1, .2])
    # the other: a stout body right, a skull with frill, turned to the hunter
    for i in range(16):
        v = i / 15
        ball(m, E, (1.05 + .85 * v, .20 + .22 * v, .10 - .04 * v), (.036, .032, .040 * (1.2 - .6 * v)))
    for i in range(2, 10):
        x, y = 1.05 + .85 * i / 15, .20 + .22 * i / 15
        r = .24 * math.sin(PI * (i - .5) / 10)
        for q in (-1, 1):
            K.tube("rib", [(x, y, .11), (x + .02, y + q * r * .75, .20), (x + .03, y + q * r, .05)], .011, m, E)
    ps = K.empty("psk", (.92, .02, .14), E)
    ps.rotation_euler = (0, .1, .35)
    ball(m, ps, (0, 0, 0), (.15, .11, .11))
    ball(m, ps, (.17, 0, .10), (.05, .19, .16), (0, .5, 0))
    for q in (-1, 1):
        ball(O.INK(), ps, (.19, q * .09, .13), (.035, .045, .05), (0, .5, 0))
        ball(m, ps, (.08, q * .12, -.05), (.06, .03, .05))
    ball(O.INK(), ps, (-.03, -.10, .03), .030)
    K.tube("bek", [(-.10, 0, .0), (-.22, 0, -.05), (-.26, 0, -.12)], .050, m, ps, [1.2, .8, .2])
    # the arm in the beak, the foot with the sickle claw at the neck
    K.tube("arm", [(.38, .02, .08), (.52, -.14, .14), (.68, -.06, .08)], .018, m, E)
    for a in (-.3, 0, .3):
        K.tube("fin", [(.68, -.06, .08), (.76, -.06 + .10 * a, .09), (.82, -.06 + .22 * a, .05)], .010, m, E, [1, .8, .2])
    K.tube("leg", [(.10, -.10, .08), (.45, -.40, .16), (.85, -.32, .10), (1.02, -.16, .16)], .024, m, E, [1.2, 1, .9, .8])
    K.tube("sic", [(1.02, -.16, .16), (1.10, -.10, .24), (1.17, -.06, .18), (1.17, -.05, .12)], .020, U.CREAM(), E, [1.2, 1, .7, .1])
    return E


def s_next(S, T):
    """In the next film: red desert: wind blows sand away from a dune: first a claw, then a rib, then a skull comes out; Ziad's boots and the hem of his trousers at the edge."""
    dune()
    E = bones_()
    n = 420
    D = W.Dots(n, (.72, .36, .10), .03, "snd")
    q = np.random.default_rng(3).random((n, 4))

    x, y = np.meshgrid(np.linspace(-1.9, 2.4, 90), np.linspace(2.7, 4.5, 50))
    co = K.mesh("cov", np.stack([x, y, 0 * x], -1).reshape(-1, 3), OK.grid(90, 50), bpy.data.materials["l_dun"], None)
    base = .26 * np.exp(-((x - .2) / 1.35) ** 4 - ((y - 3.6) / .62) ** 4) + .02 * np.sin(24 * y + 1.3 * x)

    def anim(t, lt, u):
        k = lerp(-1.2, 1.35, ease(seg(u, .05, .95)))
        z = base * np.clip((x * .45 - k + .8) * 1.6, 0, 1) - .06 * (1 - np.clip((x * .45 - k + .8) * 1.6, 0, 1)) - .03
        co.data.vertices.foreach_set("co", np.stack([x, y, z], -1).reshape(-1).astype("f"))
        co.data.update()
        v = (q[:, 0] + 1.1 * t) % 1
        x0 = (k - .8) / .45
        D.set(np.stack([x0 + .4 + 2.4 * v, 2.9 + 1.5 * q[:, 1], .10 + .6 * v * q[:, 2] + .05 * np.sin(9 * t + 20 * q[:, 3])], -1), .010 * (1 - v))
        dolly(u, (-.9, 1.1, 1.15), (.55, 1.25, 1.15), (-.35, 3.6, .15), (.45, 3.6, .12), 22, (-.06, .05))
        return {}
    return anim


def s_locked(S, T):
    """Died in the middle of the fight and still locked together: straight down: both skeletons whole: beak closed on the arm, claw at the neck; the camera turns slowly round them; their long evening shadows fight on."""
    dune()
    E = bones_()
    sn = K.light("SUN", (0, 0, 20), 2.2, (1, .66, .30), .02, None)
    sn.rotation_euler = (1.15, .5, 0)

    def anim(t, lt, u):
        sn.rotation_euler = (1.15 + .12 * math.sin(6 * t) * (u > .5), .5 + .10 * math.sin(4.7 * t) * (u > .5), 0)
        dolly(u, (.95, 2.0, 2.2), (.30, 1.95, 1.75), (.40, 3.6, .1), (.50, 3.6, .1), 22, (.12, -.14))
        return {}
    return anim


def s_whowon(S, T):
    """And who won?! Burghi jumps up between dunes, two flags... boxing bell in his claw, strikes it: ding."""
    dune()
    b = L.burghi(cap=False)
    be = K.empty("bel", (0, 0, 0))
    V.lathe("bel", [(.17, 0), (.165, .02), (.12, .09), (.10, .17), (.05, .22), (0, .225)], U.GOLD(), be, n=60)
    K.tube("bel", [(0, 0, .22), (0, 0, .34)], .012, U.IRON(), be)
    ha = K.empty("ham", (0, 0, 0))
    K.tube("ham", [(0, 0, 0), (0, 0, .24)], .014, O.WOOD(1), ha)
    ball(U.TERRA(), ha, (0, 0, .25), .042)

    def anim(t, lt, u):
        j = .30 * abs(math.sin(PI * min(1, lt / .45))) * (lt < .45)
        s = max(0, math.sin(9 * lt)) ** 3
        bu(T, t, lt, b, 0, 3.0, .05, z=.02 + j, look=(0, .1), wide=1.4, brow=.9, tilt=.10 * math.sin(5 * t), arms=(2.2, 1.9 + .3 * s), blink=lt - 1.2)
        be.location, be.rotation_euler = (-.46, 2.72, 1.24 + j), (0, .25 * math.sin(18 * lt) * math.exp(-.8 * lt), 0)
        ha.location, ha.rotation_euler = (.40, 2.70, 1.10 + j), (0, -.9 - .5 * s, 0)
        dolly(u, (.45, .45, 1.15), (.0, .85, 1.25), (0, 3, 1.05), (0, 3, 1.15), 20, (.06, -.05))
        return {}
    return anim


def s_see(S, T):
    """That is what we will find out: Ziad back on the raft at dawn, winks, closes the register... the big book: puff, a little sand comes out of it."""
    oc, st = dawn()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    L.desk(None, (.0, 2.75, .08), 1.15)
    z = L.ziad((-.02, 3.25, .08), .05)
    lk = K.empty("bok", (0, 2.68, .90))
    c = K.pbr("l_lth", (.20, .035, .012), .5, bump=.4, bscale=30, coat=.3)
    lf = K.empty("bkl", (0, 0, .03), lk)
    for e, s in ((lk, 1), (lf, -1)):
        box(c, e, (s * .21, 0, .010), (.42, .56, .018), bevel=.005)
        box(K.pbr("l_pgs", (.80, .68, .42), .85), e, (s * .20, 0, .030), (.385, .52, .030), bevel=.004)
    n = 90
    D = W.Dots(n, (.72, .40, .13), .05, "snb")
    q = np.random.default_rng(3).random((n, 4))
    L.key(1.15, (0, 3, 1.4))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .3, (), lt, rate=.3)
        k = seg(u, .40, .60) ** 1.6
        lf.rotation_euler.y = PI * k
        a = PI * (1 - k)
        hz = .04 + .40 * math.sin(a)
        hx = .38 * math.cos(a) if k < 1 else .30
        zi(T, t, z, (.26, -.48, .92, .1, .8), (hx if k > 0 else -.38, -.48, .88 + hz, .1, .8), 1, yaw=.0, pitch=lerp(.02, .14, math.sin(PI * seg(u, .35, .65))), brows=.8, blink=lt - .82 * D_)
        v = max(0, u - .60) * D_
        X = np.stack([(q[:, 0] - .5) * (.8 + 2.4 * v), 2.42 - .6 * v * q[:, 1], .95 + .5 * v * q[:, 2] - .3 * v * v], -1)
        D.set(X, .010 * (v > 0) * np.maximum(0, 1 - v / 1.4) * (.5 + q[:, 3]))
        dolly(u, (-.35, .15, 1.60), (.05, .55, 1.55), (.0, 3, 1.25), (.0, 3, 1.35), 20, (-.05, .05))
        return {}
    D_ = max(1.2, T.we(9) - T.w(9) + .3)
    return anim


def s_signed(S, T):
    """Wait: who signed in the register?! Burghi opens the book once more, magnifier over the page; the eyes behind the glass grow; Ziad bends in from the side."""
    oc, st = dawn()
    L.raft((0, 3.4, .05), 3.8, 2.6)
    L.desk(None, (.12, 2.75, .08), 1.15)
    L.lamp(None, (.58, 2.86, .88))
    R_ = L.Register(None, (.10, 2.66, .90), .85, .0)
    R_.set(9)
    b = L.burghi(cap=False)
    z = L.ziad((.95, 3.35, .08), -.55)
    g = OK.glass_(None, 1.1)
    L.key(1.1, (0, 3, 1.3))

    def anim(t, lt, u):
        oc.set(t, .025)
        st.set(t, .5, [(.85 * D_, 0)], lt, rate=.3)
        k = ease(seg(u, .1, .4))
        bu(T, t, lt, b, .02, 3.15, .05, z=.30, look=(.0, -.8), wide=lerp(.9, 1.5, k), brow=lerp(-.5, .9, k), nod=.22, tilt=.06, arms=(1.2, 1.75), blink=lt - .5)
        g.location, g.rotation_euler = (lerp(.42, .16, k), 2.48, 1.30), (-.65, .1, 0)
        zi(T, t, z, (.10, -.38, 1.0, .1, .5), (-.42, -.42, 1.02, .1, .5), 1, yaw=-.35, pitch=.22, lean=.16, brows=.8, blink=lt - 1.2)
        dolly(u, (-.45, .1, 1.95), (.10, .55, 1.75), (.12, 2.9, 1.12), (.15, 2.9, 1.18), 21, (-.06, .05))
        return {}
    D_ = max(1.2, T.we(10) - T.w(10) + .3)
    return anim


def s_burnt(S, T):
    """The page fills the picture: neat little zigzags, and under them, fresh, large: one black burnt zigzag right across the paper, its edges still glowing, a thread of smoke; a last tiny spark runs along it: tsk."""
    oc, st = dawn(.8, False, .4)
    L.desk(None, (0, 3.0, .0), 1.6)
    R_ = L.Register(None, (0, 2.95, .84), 1.5, .0, tilt=0.)
    R_.set(12)
    pg = 1.5
    zz = [(.12, .02), (.21, -.10), (.19, -.03), (.30, -.17), (.27, -.08), (.35, -.24)]
    P_ = [np.array((pg * x, 2.95 + pg * (y + .0), .84 + pg * .064)) for x, y in zz]
    s_ = np.linspace(0, 1, len(P_))

    def at(v):
        return np.array([np.interp(v, s_, [p[k] for p in P_]) for k in range(3)])
    bk = K.tube("brn", [tuple(at(i / 59)) for i in range(60)], .020, mat("l_bk", (.010, .006, .004), 1.), None, [1.2, 1, .8, .5])
    br = K.tube("bre", [tuple(at(i / 59) - np.array((0, 0, .004))) for i in range(60)], .027, K.pbr("l_bre", (.14, .05, .012), 1., emit=(1, .28, .02), es=2.2), None, [1.2, 1, .8, .5])
    bk.scale.z = br.scale.z = 1
    sp = ball(glow("l_spk", (1, .88, .50), 14), None, (0, 0, -5), .018)
    pl = K.light("POINT", (0, 0, 2), 0, (1, .70, .25), .02)
    pl.visible_glossy = False
    ry = W.Dots(40, (1, .80, .36), 9., "rsp")
    q = np.random.default_rng(3).random((40, 4))
    sm = K.tube("smk", [(0, 0, 0)] * 24, .010, K.pbr("l_smk", (.62, .58, .46), 1., alpha=.45), None, [.4, 1, 1.6, .2])
    K.light("AREA", (-1.2, 1.4, 2.4), 48, (1, .84, .58), .8, (.2, 2.9, .9)).visible_glossy = False

    def anim(t, lt, u):
        H.power(bpy.data.materials["l_bre"], 2.2 * (.6 + .4 * math.sin(7 * t)) * (1 - .8 * u))
        v = seg(u, .38, .62)
        on = 0 < v < 1
        p = at(v)
        sp.location = tuple(p + np.array((0, 0, .02))) if on else (0, 0, -5)
        pl.location, pl.data.energy = tuple(p + np.array((0, -.02, .12))), 3.5 * on
        a = (q[:, 0] + 6 * t) % 1
        ry.set(p + np.stack([(q[:, 1] - .5) * .5 * a, (q[:, 2] - .5) * .5 * a, .22 * a * q[:, 3] + .02], -1), .0055 * (1 - a) * on)
        e = P_[-1]
        A.pts(sm, [tuple(e + np.array((.030 * math.sin(9 * i / 23 - 3 * t) * i / 23, .02 * i / 23, .55 * i / 23))) for i in range(24)])
        dolly(u, (.05, 2.0, 1.95), (.30, 2.25, 1.60), (.12, 2.93, .9), (.34, 2.80, .92), 22, (.05, -.06))
        return {}
    return anim
