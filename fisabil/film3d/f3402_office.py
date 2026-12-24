"""FILM 34, scene 2: the office for peace, a round tent in the dunes; how the two were found.

Lines: 0 B welcome to Burghi's office for peace! we solve every quarrel! | 1 Z this is the oldest quarrel we know | 2 B excellent! I love old customers! who brought the file? | 3 Z a team from Poland and Mongolia; they saw a piece of bone on the sand | 4 Z they dug for one dinosaur and found a guest with it | 5 B a guest? what was he doing? | 6 Z he drove his claw into the host | 7 B a rude guest! I shall write that in the file! | 8 Z today both are a national treasure in Mongolia | 9 B let us begin! the first party, please!"""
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
SOURCES = [(3, 3, "Wikipedia"), (8, 8, "AMNH")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tent)), dict(t0=g(0, .52), f=live(s_welcome)), dict(t0=w(1) - .3, f=live(s_oldest)), dict(t0=w(2) - .3, f=live(s_tea)),
            dict(t0=w(3) - .3, f=live(s_team)), dict(t0=w(4) - .3, f=live(s_dig)), dict(t0=w(5) - .3, f=live(s_guest)), dict(t0=w(6) - .3, f=live(s_host)),
            dict(t0=w(7) - .3, f=live(s_write)), dict(t0=w(8) - .3, f=live(s_treasure)), dict(t0=w(9) - .3, f=live(s_begin))]


def office(k=1., look="nit34", tea=True, desk=True):
    """The office inside: the tent, the desk with the file, tea bowls, the stamp. Returns dict."""
    d = Y.inside(k, look=look)
    if desk:
        e = d["e"] = L.desk(None, (0, 1.75, 0))
        d["f"] = Y.file_(e, (-.05, -.04, .742), .85, .06, "s34_file.png")
        if tea:
            Y.bowl(e, (.42, -.08, .742), 1.1)
            Y.bowl(e, (-.44, .02, .742), 1.1)
        d["s"] = A.stamp(e, .62)
        d["s"].location = (.36, .14, .742)
    return d


def live_(d, t):
    """The fire in the stove flickers, the lamp swings a little."""
    d["st"].data.energy = 30 * (1 + .25 * math.sin(9 * t) + .15 * math.sin(23 * t))
    d["lan"].rotation_euler = (.05 * math.sin(1.7 * t), .06 * math.sin(1.3 * t), 0)


def s_tent(S, T):
    """Morning in the dunes: a round felt tent with an orange door, smoke from its crown; a board is nailed over the door: bam, bam: «office for peace»; Burghi hangs head down from the roof with a hammer."""
    Y.dunes("dwn34", 1., 4)
    E, hg = Y.tent((0, 5.4, 0), 1., .05)
    bd = OK.sign("s34_office.png", 1.36, .43, E, (0, -2.47, 1.93), Y.ORANGE())
    b = Y.burghi(hat=False)
    hm = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, 0), (0, 0, .34)], .014, O.WOOD(1), hm)
    box(U.IRON(), hm, (0, 0, .34), (.055, .15, .055))
    sm = [ball(mat("w_smk", (.62, .56, .44), 1.), E, (0, 0, -3), .1) for _ in range(20)]
    Y.key(1.2, (0, 3.2, 1.5))

    def anim(t, lt, u):
        h = [.9, 1.55]
        k = max(math.exp(-((lt - x) / .06) ** 2) for x in h)
        a = -1.0 + 1.0 * max(max(0, 1 - abs(lt - x) / .22) for x in h)
        bd.rotation_euler = (0, .10 * (lt < .9) + .035 * math.sin(20 * lt) * math.exp(-3 * abs(lt - .9)), 0)
        bu(T, t, lt, b, .62, 2.72, 0, z=3.52, look=(.4, .3), wide=1.1, brow=-.3, tilt=.05 * math.sin(3 * t), arms=(2.0, 2.2 + .6 * k), blink=lt - 2.)
        b.rotation_euler = (0, PI, .08 * math.sin(2 * t))
        hm.location, hm.rotation_euler = (.33, 2.62, 2.35 - .05 * k), (0, -1.1 + .55 * a, 0)
        for i, o in enumerate(sm):
            v = (.22 * t + i / 20) % 1
            o.location, o.scale = (.9 * v ** 1.5 + .1 * math.sin(4 * v + i), .1, 2.6 + 1.9 * v), (.09 + .24 * v,) * 3
            if v > .9:
                o.scale = (.33 * (1 - v) * 10,) * 3
        dolly(u, (-2.3, -3.1, .9), (-.35, -1.6, 1.55), (0, 5, 1.55), (.12, 3.2, 1.75), 22, (-.05, .04))
        return {}
    return anim


def s_welcome(S, T):
    """Welcome! The camera goes through the orange door into the warm tent: Burghi behind the desk with the olive twig on his hat, tea steams, the lamp swings, he spreads his arms and stamps on nothing: bam."""
    d = office()
    b = Y.burghi()

    def anim(t, lt, u):
        live_(d, t)
        k = max(0, math.sin(PI * seg(u, .62, .80)))
        bu(T, t, lt, b, .05, 2.28, 0, z=.04, look=(.3 * math.sin(2 * t), -.1), wide=1.1, brow=.3, tilt=.05 * math.sin(3 * t), nod=.16 * k, arms=(2.1 - .5 * k, 2.1 - .9 * k), blink=lt - 1.)
        d["s"].location = (.36 - .10 * k, .14 - .12 * k, .742 + .45 * k * (1 if u < .72 else .0) + .02)
        dolly(u, (.15, -1.30, 1.70), (-.15, -.10, 1.40), (0, 2.2, 1.15), (0, 2.2, 1.10), 19, (.04, -.03), f2=22)
        return {}
    return anim


def s_oldest(S, T):
    """The oldest quarrel we know: Ziad lets a file as thick as a mattress fall on the desk: a cloud of sand; the tea bowls jump; sand runs out of its side."""
    d = office()
    z, b = Y.ziad((-.92, 1.62, 0), .55), Y.burghi()
    f = Y.file_(None, (0, 1.68, .745), 1.05, .34, "s34_file.png")
    d["f"].scale = (.001,) * 3
    D = W.Dots(320, (.80, .54, .24), .2, "dst")
    r = np.random.default_rng(3).random((320, 4))

    def anim(t, lt, u):
        live_(d, t)
        k = seg(u, .16, .30) ** 2
        f.location.z = lerp(1.32, .748, k)
        f.rotation_euler = (.12 * (1 - k), -.10 * (1 - k), .12)
        v = max(0, lt - T.dur * 0 - (.30 * (T.w(2) - T.w(1))))
        q = min(1, v / 1.6)
        P_ = np.stack([(r[:, 0] - .5) * (.5 + 1.9 * q), 1.62 + (r[:, 1] - .6) * (.5 + 1.3 * q), .78 + .5 * r[:, 2] * q * (1.6 - q) * 1.5 - .5 * q * q], -1)
        D.set(P_, .010 * (.4 + r[:, 3]) * (q > 0) * (1 - q))
        h = lerp(1.42, .92, k)
        zi(T, t, z, (.62, -.42, h, .1, .4), (.10, -.55, h, .1, .4), 1 - .8 * seg(u, .45, .7), yaw=-.35, pitch=.08, brows=.3, blink=lt - 1.2)
        j = max(0, math.sin(PI * seg(u, .30, .42)))
        bu(T, t, lt, b, .45, 2.32, 0, z=.04 + .12 * j, look=(-.4, -.4 + .3 * j), wide=1.0 + .4 * j, brow=.8 * j, arms=(1.4 + j, 1.4 + j), blink=lt - 1.6)
        dolly(u, (.95, -.55, 1.45), (.45, -.30, 1.30), (-.15, 1.8, 1.10), (0, 1.8, 1.10), 21, (.05, -.04))
        return {}
    return anim


def s_tea(S, T):
    """I love old customers! Burghi pours tea for them: a long thin stream from high above into a small bowl, without looking; it stops at the last drop on the rim. Steam curls."""
    d = office(tea=False)
    b = Y.burghi()
    bo = Y.bowl(None, (.18, 1.52, .745), 1.4)
    kt = Y.kettle(None, (0, 0, 0), .8)
    d["pot"].scale = (.001,) * 3
    st = K.tube("str", [(0, 0, 1 - .1 * i) for i in range(11)], .009, mat("w_tea", (.32, .13, .025), .08, coat=1.))
    sm = [ball(K.pbr("w_stm", (.90, .84, .70), 1., alpha=.30), None, (0, 0, -3), .02) for _ in range(12)]

    def anim(t, lt, u):
        live_(d, t)
        k = ease(seg(u, .05, .25)) * (1 - ease(seg(u, .80, .92)))
        kt.location, kt.rotation_euler = (.42, 1.62, lerp(.92, 1.62, k)), (0, -.55 * k, 0)
        x0, z0 = kt.location.x - .20, kt.location.z + .02
        on = .25 < u < .82
        A.pts(st, [(lerp(x0, .18, min(1, 1.6 * q) ** .6), 1.60 - .08 * q, lerp(z0, .80, q ** 1.6)) if on else (0, 0, -4) for q in np.linspace(0, 1, 11)])
        for i, o in enumerate(sm):
            v = (.45 * t + i / 12) % 1
            o.location = (.18 + .05 * math.sin(6 * v + i), 1.50, .86 + .42 * v)
            o.scale = (.005 + .017 * v * (1 - v) * 3,) * 3 if u > .4 else (.0001,) * 3
        bu(T, t, lt, b, .72, 2.20, -.10, z=.04, look=(-.7 + .5 * (u > .45), .1), wide=.85, brow=.4, tilt=-.10, arms=(lerp(1.4, 2.5, k), 1.1), blink=lt - 1.1)
        dolly(u, (-.75, -.20, 1.05), (-.10, .15, 1.15), (.28, 1.7, 1.05), (.32, 1.8, 1.16), 23, (-.05, .04))
        return {}
    return anim


def s_team(S, T):
    """A team from Poland and Mongolia: noon, 1971: a green truck crawls over the dunes, six people with hats and brushes walk in a row; the first one stops: at the tip of the boot a piece of white bone looks out of the sand."""
    h = Y.dunes("noon34", 1., 6)
    Y.key(.9, (0, 3, .9))
    FO = [folk(k, (0, 0, 0), 0, 1.) for k in ("expert1", "mason", "clerk1", "captain", "clerk2", "sailor")]
    sk = J_skull(None, (.55, 1.55, .02), .95)

    def anim(t, lt, u):
        for i, F in enumerate(FO):
            x0 = .95 + .95 * i
            k = ease(min(1, u * 1.7))
            x = x0 + 4.2 * (1 - k)
            y = 2.35 + .45 * i + .15 * math.sin(2 * i)
            F.R.location, F.R.rotation_euler = (x, y, h(x, y) + .03 * abs(math.sin(5 * x + i)) * (k < 1)), (0, 0, -1.35 + .35 * (i % 2) * k)
            F.pose(t, a=OK.hd(1, .5 + .3 * (i == 0) * k), b=OK.hd(-1, .3)) if hasattr(F, "pose") else None
        dolly(u, (-1.5, -.55, .30), (.35, .35, .42), (2.6, 2.8, 1.0), (.95, 1.95, .40), 22, (.05, -.05))
        return {}
    return anim


def J_skull(par, loc, s=1., rot=(0, 0, 0)):
    """The skull of a Protoceratops alone, sunk into the sand."""
    import court as J
    E = K.empty("skl0", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    J.beast("p34_skull", J.skin("w_sku", .62, .3, 60., 0., .05), E, (0, 0, -.12))
    return E


def s_dig(S, T):
    """They dug for one dinosaur and found a guest: from above: brushes sweep, the sand flows away from the ribs of the first... and under its beak a second skull appears, with sharp teeth: hello."""
    Y.dunes("noon34", 1., 6, flat=6)
    Y.key(1., (0, 1.9, .4))
    R, Q = Y.skel_pair((-.45, 1.9, -.03))
    n = 130
    a, q = np.meshgrid(np.linspace(-3.4, 3.0, n), np.linspace(.2, 4.4, n))
    o = K.mesh("lid", np.stack([a, q, 0 * a - 1], -1).reshape(-1, 3), OK.grid(n, n), Y.SANDM(0))
    ns = CO.noise(a * 1.5, q * 1.5, 3)
    br = []
    for i in range(3):
        e = K.empty("bsh", (0, 0, 0))
        K.tube("bsh", [(0, 0, .10), (.02, .05, .42)], .016, Y.ORANGE(), e)
        cyl(U.GOLD(), e, (0, 0, .11), .030, .05)
        K.tube("bsh", [(0, 0, .10), (0, -.02, .0)], .036, mat("w_brs", (.32, .19, .07), .95), e, [.8, 1.2])
        br.append(e)
    D = W.Dots(260, (.86, .60, .28), .2, "dg")
    r = np.random.default_rng(6).random((260, 4))

    def anim(t, lt, u):
        f = lerp(-2.6, 1.5, ease(min(1, u * 1.35)))                          # the front of the brushing runs along the bones
        k = np.clip((a - f + .35 * ns) / .55, 0, 1)
        z = .62 * np.exp(-((a + .3) / 2.0) ** 4 - ((q - 1.9) / .85) ** 4) * (1 + .15 * ns) * ease(1) * k - .05 * (1 - k)
        A.put(o, np.stack([a, q, z], -1).reshape(-1, 3))
        for i, e in enumerate(br):
            s = math.sin(11 * t + 2 * i)
            e.location = (f + .15 + .10 * i + .12 * s, 1.45 + .42 * i, .42 + .05 * abs(s))
            e.rotation_euler = (.2, .45 * s, .3 * i)
        v = (r[:, 0] + 1.3 * t) % 1
        D.set(np.stack([f + .2 + .8 * v * r[:, 1], 1.2 + 1.5 * r[:, 2] - .5 * v, .45 + .7 * v * (1 - v)], -1), .012 * r[:, 3] * (u < .75))
        dolly(u, (-2.0, -.9, 2.5), (.95, -.55, 1.55), (-1.6, 1.9, .3), (.42, 1.8, .22), 22, (-.08, .06))
        return {}
    return anim


def s_guest(S, T):
    """A guest? Burghi has put a tea bowl in front of the small skull with the teeth, tucks a napkin under its chin and leans in: and what was he doing there?"""
    d = office(desk=False)
    e = L.desk(None, (0, 1.55, 0))
    import court as J
    H_ = K.empty("vsk", (-.05, 1.42, .85))
    H_.scale = (1.7,) * 3
    J.beast("v34_skull", J.skin("w_sku", .62, .3, 60., 0., .05), H_)
    jw = J.beast("v34_jaw", Y.BONE(), H_)
    Y.bowl(e, (-.30, -.20, .742), 1.4)
    np_ = K.mesh("nap", [(-.12, 0, 0), (.12, 0, 0), (0, -.03, -.17)], [(0, 1, 2)], mat("w_npk", (.70, .22, .03), .9), None, loc=(-.05, 1.36, .815))
    b = Y.burghi()

    def anim(t, lt, u):
        live_(d, t)
        k = ease(seg(u, .1, .45))
        H_.rotation_euler = (.04 * math.sin(2 * t), 0, .50 + .06 * math.sin(1.3 * t))
        jw.rotation_euler.x = .12 + .10 * abs(math.sin(5 * t)) * (u > .55)
        np_.rotation_euler = (.10 * math.sin(2 * t), 0, .1)
        bu(T, t, lt, b, lerp(.95, .58, k), 2.0, -.35 - .25 * k, z=.05, look=(-.8, -.1), wide=1.15, brow=lerp(.1, .9, k), tilt=.16 * k, arms=(1.55, 1.3), blink=lt - .9)
        dolly(u, (-.70, .05, 1.10), (-.35, .30, 1.08), (.15, 1.7, 1.02), (.18, 1.7, 1.00), 23, (.05, -.04))
        return {}
    return anim


def s_host(S, T):
    """He drove his claw into the host: the living guest sits on the back of the poor fat host, very polite, and puts the claw to his neck; both look into the camera, caught; freeze."""
    Y.dunes("eve34", 1., 3)
    Y.key(1., (0, 2.2, .7))
    Q, R = Y.Proto((-.25, 2.3, 0), 1.2), Y.Raptor(s=1.)
    gr = Y.grains(200, 3)

    def anim(t, lt, u):
        gr(t, .7, 1.2)
        k = seg(u, .45, .55)                                                 # they notice us
        Q.set(t, look=(lerp(.35, -.75, ease(k)), -.05), lid=lerp(.35, 0, k), jaw=.12 * k, eye=(-.4 * k, 0), chew=1 - k)
        c, s = math.cos(1.2), math.sin(1.2)
        R.E.location = (-.25 - .28 * s, 2.3 + .28 * c, .93 - .62 + .30 + .02 * math.sin(3 * t))
        R.E.rotation_euler.z = 1.2
        w = .25 * math.sin(6 * t) * (1 - k)
        R.set(t, look=(lerp(.15, -.75, ease(k)), .20 * (1 - k)), jaw=.10 + .20 * k, lid=.25 * (1 - k), arms=((-.7, -.3, .2), (-.6, -.2, .2)), legs=((-1.05, 1.35), (-1.45 + w, .95)), claw=(0, -.5 + w), tail=(0, 0))
        R.B.location.z = .62
        dolly(u, (1.35, -.55, 1.05), (.80, -.10, 1.15), (.10, 2.2, .85), (.10, 2.1, .95), 25, (.05, -.04))
        return {}
    return anim


def s_write(S, T):
    """A rude guest! Into the file with that: Burghi writes with a feather that is longer than he, so hard that the paper smokes; full stop: the pen goes through the desk."""
    d = office()
    b = Y.burghi()
    pn, _ = Y.P.feather(.62, .055, "dark")
    d["f"].scale = (.001,) * 3
    pg = box(U.CREAM(), None, (.05, 1.62, .752), (.44, .32, .010), (0, 0, .05), bevel=.002)            # noqa: F841
    n = 70
    X = [(-.13 + .30 * ((i % 24) / 23), .10 - .085 * (i // 24) + .012 * math.sin(2.4 * i)) for i in range(n)]
    ln = K.tube("ink", [(.05 + x, 1.62 + y, .760) for x, y in X], .0035, O.INK())
    sm = [ball(mat("w_smk", (.62, .56, .44), 1.), None, (0, 0, -3), .02) for _ in range(8)]

    def anim(t, lt, u):
        live_(d, t)
        k = min(1, u / .72)
        i = int(k * (n - 1))
        x, y = X[i]
        A.pts(ln, [(.05 + a_, 1.62 + b_, .760) if j <= i else (.05 + x, 1.62 + y, .760) for j, (a_, b_) in enumerate(X)])
        q = seg(u, .78, .84)
        pn.location, pn.rotation_euler = (.05 + x + .02, 1.60 + y, .80 - .10 * q + .22 * math.sin(PI * seg(u, .72, .82))), (.95, .10 * math.sin(30 * k), -.5)
        for j, o in enumerate(sm):
            v = (.8 * t + j / 8) % 1
            o.location, o.scale = (.05 + x + .03 * math.sin(5 * v + j), 1.62 + y, .78 + .32 * v), ((.010 + .030 * v) * min(1, 4 * (1 - v)) * (u > .3),) * 3
        bu(T, t, lt, b, .22, 2.25, 0, z=.05, look=(-.1, -.7), wide=.95, brow=-1., tilt=.05 * math.sin(16 * t), nod=.12, arms=(1.65 + .1 * math.sin(20 * t), 1.55), blink=lt - 1.4)
        dolly(u, (-.65, .35, 1.55), (-.15, .20, 1.45), (.10, 1.75, .92), (.15, 1.9, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_treasure(S, T):
    """A national treasure in Mongolia: the block with the two under a glass hood on a golden stand, a warm beam falls on it; people walk by slowly, a child on somebody's shoulders."""
    import court as J                                                         # noqa: F401
    P.air("nit34", .5)
    K.terrain("hfl", K.pbr("w_hfl", (.12, .055, .020), .18, coat=.6, bump=.05, bscale=6), (30, 30), 10, lambda x, y: 0).location = (0, 6, 0)
    box(K.pbr("w_hwl", (.020, .10, .070), .9, bump=.3, bscale=20), None, (0, 9, 3), (30, .2, 8))
    for x in (-5.4, -2.7, 0, 2.7, 5.4):
        box(Y.ORANGE(), None, (x, 8.85, 3), (.14, .12, 8))
    box(O.WOOD(1), None, (0, 3.6, .30), (3.9, 2.2, .60), bevel=.02)
    box(U.GOLD(), None, (0, 3.6, .59), (3.94, 2.24, .03), bevel=.005)
    box(Y.SANDM(2), None, (0, 3.6, .66), (3.6, 1.95, .14), bevel=.05)
    R, Q = Y.skel_pair((-.5, 3.62, .72), 1.35, .92)
    gl = K.pbr("w_gls", (.75, .95, .85), .02, coat=1., alpha=.06)
    box(gl, None, (0, 3.6, 1.40), (3.75, 2.05, 1.50), bevel=.01)
    for a in (-1, 1):
        for c in (-1, 1):
            box(U.GOLD(), None, (a * 1.88, 3.6 + c * 1.03, 1.40), (.03, .03, 1.52), bevel=0)
    K.light("SPOT", (0, 2.4, 5.6), 900, (1, .84, .56), .3, (0, 3.6, .8), angle=48)
    K.light("AREA", (-3, -1, 3), 60, (1, .82, .56), 1.5, (0, 3, 1)).visible_glossy = False
    K.light("AREA", (4, 2, 3), 90, (.45, 1, .80), 1.5, (0, 5, 1)).visible_glossy = False
    FO = [folk(k, (0, 0, 0), 0, 1.) for k in ("captain", "clerk2", "expert1", "clerk1")]
    X = [(-3.4, 5.6, .5), (-1.5, 6.2, .35), (2.2, 5.8, -.3), (3.3, 4.2, -1.2)]

    def anim(t, lt, u):
        for i, (F, (x, y, r)) in enumerate(zip(FO, X)):
            F.R.location, F.R.rotation_euler = (x + .8 * u * (1 if i < 2 else -1), y, .02 * abs(math.sin(4 * t + i))), (0, 0, r + .15 * math.sin(.8 * t + i))
            F.pose(t, a=OK.hd(1, .4 + .5 * (i == 2)), b=OK.hd(-1, .2))
        dolly(u, (-2.5, -1.7, 1.45), (.9, -1.0, 1.85), (-.2, 3.8, 1.15), (.1, 3.6, 1.05), 22, (-.04, .04))
        return {}
    return anim


def s_begin(S, T):
    """Let us begin! Burghi strikes the stamp down: bam; the lamp shakes; he points at the door with the olive twig: the first party, please. The floor trembles; tea makes rings."""
    d = office()
    b, z = Y.burghi(), Y.ziad((-1.05, 2.35, 0), .35)

    def anim(t, lt, u):
        live_(d, t)
        k = seg(u, .10, .22)
        v = math.exp(-((u - .25) / .03) ** 2)
        d["s"].location = (.26, .02, .742 + .5 * math.sin(PI * min(1, k + .0)) * (1 - seg(u, .22, .25)))
        tr = .5 + .5 * math.sin(30 * t) if u > .72 else 0
        d["lan"].rotation_euler.y += .16 * v * math.sin(20 * t) + .02 * tr
        q = ease(seg(u, .42, .6))
        bu(T, t, lt, b, .15, 2.30, -.15 * q, z=.04 + .012 * tr, look=(lerp(.2, -.1, q), lerp(-.4, .0, q)), wide=1.05 + .3 * (u > .75), brow=lerp(-.6, .5, q), tilt=.05, arms=(1.5, lerp(1.5, 2.5, q)), blink=lt - 1.6)
        zi(T, t, z, RL, RR, 1, yaw=.35 - .5 * (u > .75), pitch=.05, brows=.2 + .5 * (u > .75), blink=lt - 1.)
        dolly(u, (1.0, -.60, 1.10), (.55, -.95, 1.35), (-.1, 2.1, 1.05), (-.15, 2.1, 1.10), 20, (.05, -.04))
        return {}
    return anim
