"""FILM 34, scene 13: the missing leg.

Lines: 0 B something is missing in the file! where is Proto's front leg? | 1 Z clever! somebody pulled it off with force, after the burial | 2 B and who did it? | 3 Z maybe a hungry animal that smelled the meat under the sand | 4 B maybe? do you have another story? | 5 Z yes, a strange one, and a sad one | 6 Z maybe Proto's friends came back and tried to pull Proto out from under the sand! | 7 B I believe this story! | 8 Z but its evidence is weaker, Burghi | 9 B I know. but I love it"""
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
SOURCES = [(1, 1, "Wikipedia"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_count)), dict(t0=w(1) - .3, f=live(s_tug)), dict(t0=w(2) - .3, f=live(s_tracks)), dict(t0=w(3) - .3, f=live(s_sniff)),
            dict(t0=w(4) - .4, f=live(s_other)), dict(t0=w(5) - .3, f=live(s_yes)), dict(t0=w(6) - .4, f=live(s_friends)), dict(t0=g(6, .50), f=live(s_pull)),
            dict(t0=w(7) - .7, f=live(s_believe)), dict(t0=w(8) - .3, f=live(s_scales)), dict(t0=w(9) - .3, f=live(s_love))]


def gone(Q, i=0):
    """Takes one front leg off (0 = the one towards us when Proto looks to the right)."""
    Q.LG[i][0].scale = (.0001,) * 3
    return Q.LG[i][0]


def legbone(par=None, s=1.):
    """The lost front leg alone: hangs from its shoulder at the origin along -z, .50 long."""
    E = K.empty("lgb", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = Y.BONE()
    Y.bn(E, (0, 0, 0), (0, .06, -.25), .024, m)
    Y.bn(E, (0, .06, -.25), (0, -.02, -.43), .018, m)
    for a in (-.6, 0, .6):
        Y.bn(E, (.03 * math.sin(a), -.02, -.44), (.09 * math.sin(a), -.02 - .11 * math.cos(a), -.485), .010, m)
    return E


def s_count(S, T):
    """Something is missing! Where is the front leg? Burghi in the tent before Proto's bones counts legs with a stick: one, two, three...; puts a chair leg under the empty shoulder; it falls over."""
    d = Y.inside()
    b = Y.burghi()
    Q = Y.Proto((-.45, 2.45, .02), PI / 2 - .12, .95, "bone")
    gone(Q)
    K.light("AREA", (-1.2, .3, 2.0), 30, (1, .80, .5), .6, (-.3, 2.3, .4)).visible_glossy = False
    cl = V.lathe("chl", [(0, .44), (.045, .44), (.050, .41), (.026, .38), (.032, .30), (.044, .24), (.030, .16), (.022, .06), (.030, .02), (.024, 0), (0, 0)], Y.ORANGE(), None, n=40)

    def anim(t, lt, u):
        d["st"].data.energy = 34 * (1 + .3 * math.sin(9 * t))
        Q.set(t, look=(.05, .02), jaw=.10, breathe=0)
        k = ease(seg(u, .42, .56))
        f = seg(u, .74, .86) ** 2
        p = Q.LG[0][0].matrix_world.translation
        a_ = np.array((.55, 1.55, .72)) + (np.array((p.x + .01, p.y - .02, .025)) - np.array((.55, 1.55, .72))) * k
        cl.location, cl.rotation_euler = tuple(a_), (0, .0 + 1.45 * f - .6 * (1 - k), .2)
        bu(T, t, lt, b, .92, 1.85, -.62, z=.03, look=(-.6, -.25 - .1 * k), wide=1.1 + .2 * (f > .1), brow=lerp(-.7, .8, seg(u, .7, .8)), tilt=-.08, nod=.10, arms=(1.5 + .5 * (1 - k) + .2 * math.sin(6 * t) * (u < .4), 1.3), blink=lt - 2.1)
        dolly(u, (.85, -1.05, .85), (.15, -.85, .85), (.1, 2.1, .68), (.15, 2.1, .70), 22, (-.05, .05))
        return {}
    return anim


def s_tug(S, T):
    """Somebody pulled it off with force, after the burial: night, smooth sand, only a leg of bone sticks out; tug, tug, tug: pop: the leg flies up out of the picture; a hole stays, sand runs into it."""
    P.air("nit34", 1.)
    O.stars(300, big=.35)(0)
    a, q = np.meshgrid(np.linspace(-7, 7, 170), np.linspace(0, 1, 150))
    y = -1.5 + 12 * q ** 1.3
    z0 = .10 * np.sin(.6 * a + .4 * y) * np.clip(np.hypot(a, y - 2.1) - .6, 0, 1) + .010 * np.sin(9 * y + 2 * a) + 1.4 * np.clip((y - 4) / 7, 0, 1) ** 1.6
    o = K.mesh("smo", np.zeros((170 * 150, 3)), OK.grid(170, 150), Y.SANDM(1))
    K.light("AREA", (-2.0, -.6, 1.8), 72, (1, .74, .42), .7, (0, 2.1, .3)).visible_glossy = False
    K.light("AREA", (2.2, 3.4, 1.6), 50, (.42, 1, .74), .7, (0, 2.1, .3)).visible_glossy = False
    L_ = legbone(None, 1.5)
    D = W.Dots(300, (.80, .56, .30), .1, "tug")
    r = np.random.default_rng(3).random((300, 4))
    rr = np.hypot(a, y - 2.1)

    def anim(t, lt, u):
        j = sum(math.sin(PI * seg(u, c, c + .11)) for c in (.12, .27, .42))
        k = seg(u, .56, .68)
        L_.location = (0, 2.1, .02 + .12 * j + 3.2 * k ** 1.5)
        L_.rotation_euler = (PI + .10 * j, .30 + .25 * j + 2.5 * k, .3)
        h = z0 + (.10 * j + .02) * np.exp(-(rr / .34) ** 2) - (.20 * k * (1 - .6 * seg(u, .7, 1.))) * np.exp(-(rr / .26) ** 2) + .07 * k * np.exp(-((rr - .42) / .12) ** 2)
        A.put(o, np.stack([a, y, h], -1).reshape(-1, 3))
        f = np.clip((u - .56) / .35 * (.6 + .6 * r[:, 3]), 0, 1)
        an = 2 * PI * r[:, 0]
        D.set(np.stack([.75 * f * np.cos(an) * r[:, 1], 2.1 + .55 * f * np.sin(an) * r[:, 1], .05 + 2.4 * f * (1 - f) * (.4 + r[:, 2])], -1), (.008 + .016 * r[:, 3]) * (f > 0) * (f < 1))
        dolly(u, (-.65, -.25, .42), (.05, -.45, .55), (.0, 2.1, .42), (.0, 2.1, .55), 24, (.05, -.05))
        return {}
    return anim


def s_tracks(S, T):
    """And who did it? Burghi with the big glass goes backwards along a row of three toed prints in the moonlight; the row ends: at two shining eyes behind a bush."""
    Y.dunes("nit34", 1., 7)
    O.stars(300, big=.35)(0)
    K.light("AREA", (-1.8, -.6, 2.0), 80, (1, .74, .42), .8, (0, 2.1, .7)).visible_glossy = False
    b = Y.burghi()
    dk = mat("w_prt", (.055, .036, .016), .95)
    for i in range(7):
        x, y = -1.5 + .38 * i, 1.72 + .10 * (-1) ** i
        for q in (-.5, 0, .5):
            ball(dk, None, (x + .075 * math.cos(q), y + .075 * math.sin(q), .022), (.052, .017, .010), (0, 0, q))
        ball(dk, None, (x, y, .022), (.035, .030, .010))
    gl = K.empty("mgl", (0, 0, 0))
    ring(U.GOLD(), gl, (0, 0, 0), .16, .018, (PI / 2, 0, 0))
    cyl(mat("w_lns", (.8, 1, .9), .02, coat=1., alpha=.12), gl, (0, 0, 0), .155, .008, (PI / 2, 0, 0), n=60)
    cyl(O.WOOD(0), gl, (0, 0, -.28), .018, .26)
    for i in range(26):
        a = 2.4 * i
        K.tube("bsh", [(1.45, 2.5, 0), (1.45 + .16 * math.cos(a), 2.5 + .16 * math.sin(a), .28), (1.45 + .38 * math.cos(a), 2.5 + .38 * math.sin(a), .52 + .10 * math.sin(3 * i))], .016, mat("l_rd%d" % (i % 2), ((.055, .150, .035), (.13, .20, .040))[i % 2], .7), None, [1.2, 1.6, .3])
    ey = [ball(glow("w_ney", (1, .58, .06), 2.6), None, (1.37 + .15 * q, 2.22, .44), .026) for q in (0, 1)]
    pp = [ball(mat("w_pp", (.004, .003, .002), .05, coat=1.), None, (1.37 + .15 * q, 2.196, .44), (.008, .008, .020)) for q in (0, 1)]

    def anim(t, lt, u):
        x = lerp(-1.0, .55, u)
        bu(T, t, lt, b, x, 2.35, -.15, z=.02, look=(.25, -.55), wide=1.1, brow=-.5, tilt=.10, nod=.28, arms=(1.1, 1.75), blink=lt - .4)
        gl.location, gl.rotation_euler = (x + .30, 1.90, .72), (-.6, .3, 0)
        k = .0 if math.sin(5 * t) > .93 else 1.
        for o in ey:
            o.scale = (.026, .026, .026 * k + .001)
        for o in pp:
            o.scale = (.008, .008, .020 * k + .0001)
        dolly(u, (-.35, -.75, 1.15), (.45, -.85, .85), (-.35, 2.0, .60), (.55, 2.0, .58), 22, (.04, -.04))
        return {}
    return anim


def s_sniff(S, T):
    """Maybe a hungry animal that smelled the meat under the sand: a lean stranger with the nose on the ground; honey coloured smell comes curling out of the sand; it stops, digs with both hands like a dog, sand flies backwards."""
    Y.dunes("nit34", .9, 7)
    O.stars(300, big=.35)(0)
    ball(glow("w_moo", (1, .84, .52), 1.1), None, (-7, 34, 9), 2.0)
    K.light("AREA", (-1.8, -.4, 2.2), 84, (1, .72, .38), .8, (0, 2.1, .4)).visible_glossy = False
    K.light("AREA", (2.4, 3.6, 1.8), 60, (.42, 1, .74), .8, (0, 2.1, .4)).visible_glossy = False
    R = Y.Raptor((-1.2, 2.15, .015), PI / 2, 1.1)
    Y.hue(R, ((.42, .50, .42), (.03, .06, .035)))
    SM = [K.tube("sml", [(0, 0, 0)] * 9, .016, mat("w_sml", (1, .56, .12), .5, emit=(1, .50, .10), es=.5, alpha=.55), None, [.2, .6, 1, 1.2, 1.1, .9, .7, .4, .1]) for _ in range(3)]
    D = W.Dots(420, (.74, .50, .26), .06, "dig")
    r = np.random.default_rng(3).random((420, 4))

    def anim(t, lt, u):
        k = seg(u, .55, .62)
        x = lerp(-1.75, -.55, min(1, u / .58))
        R.E.location.x = x
        s = math.sin(20 * t)
        R.set(t, walk=1.2 * x if k <= 0 else None, look=(.15 * math.sin(7 * t) * (1 - k), .42 + .1 * k), jaw=.08, pitch=lerp(.30, .42, k), crouch=lerp(.06, .16, k), arms=((lerp(-.6, -1.1 + .8 * s, k), -.5, .15), (lerp(-.6, -1.1 - .8 * s, k), -.5, .15)), lid=.05, tail=(.2 * math.sin(6 * t), .15))
        for i, o in enumerate(SM):
            f = seg(u, .05, .3) * (1 - k)
            pts = []
            for j in range(9):
                v = j / 8
                pts.append((.62 + .16 * (i - 1) - .55 * v * v * f + .10 * v * math.sin(5 * t + 7 * v + 2 * i), 2.10 + .08 * (i - 1), .01 + .72 * v * f))
            A.pts(o, pts)
            o.hide_render = f <= .02
        f = (r[:, 0] + 2.2 * t) % 1
        D.set(np.stack([.35 - 1.5 * f * (.5 + r[:, 1]), 2.1 + .5 * (r[:, 2] - .5) * (.3 + f), .03 + 2.6 * f * (1 - f) * (.3 + r[:, 3])], -1), (.006 + .018 * r[:, 3]) * k)
        dolly(u, (-.35, -.85, .62), (.35, -.70, .55), (-.35, 2.1, .42), (.0, 2.1, .38), 22, (.05, -.05))
        return {}
    return anim


def s_other(S, T):
    """Maybe? do you have another story? In the tent, by the stove: Burghi on a cushion under a blanket, the chin on both hands, eyes big like plates."""
    d = Y.inside(1.2)
    b = Y.burghi(hat=False)
    n = 90
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 40))
    rr = .17 + .42 * q ** 1.2 * (1 + .10 * np.sin(9 * a) * q)
    K.mesh("blk", np.stack([rr * np.cos(a), 2.0 + rr * np.sin(a), .80 - .78 * q ** .9], -1).reshape(-1, 3), OK.grid(n, 40), K.pbr("w_blk5", (.46, .12, .020), .95, bump=.7, bscale=40, col2=(.62, .24, .04), cscale=5)).modifiers.new("t", "SOLIDIFY").thickness = .02
    K.light("AREA", (-1.3, .7, .9), 26, (1, .52, .16), .5, (0, 2, 1)).visible_glossy = False

    def anim(t, lt, u):
        d["st"].data.energy = 46 * (1 + .3 * math.sin(9 * t))
        bu(T, t, lt, b, 0, 2.0, -.15 + .1 * math.sin(2 * t), z=.02 + .03 * seg(u, .4, .5), look=(-.2, .25), wide=1.4, brow=.8, tilt=.12 * math.sin(2.4 * t), nod=-.05, arms=(.3, .3), blink=lt - 1.)
        dolly(u, (-.45, -.55, .95), (.10, -.25, 1.02), (.0, 2.0, 1.0), (.0, 2.0, 1.02), 24, (.05, -.05))
        return {}
    return anim


def s_yes(S, T):
    """Yes. A strange one, and a sad one: Ziad by the stove, light and shadow on the face, turns a small bone between two fingers; the sparks go up to the crown of the tent and become stars."""
    d = Y.inside(1.2)
    z = Y.ziad((-.15, 2.05, 0), .20)
    K.light("AREA", (-1.4, .5, .8), 30, (1, .50, .15), .5, (-.1, 2, 1.3)).visible_glossy = False
    bn = K.empty("sbn", (0, 0, 0))
    Y.bn(bn, (-.07, 0, 0), (.07, 0, 0), .014, Y.BONE())
    D = W.Dots(90, (1, .52, .12), 3., "spk")
    r = np.random.default_rng(3).random((90, 4))

    def anim(t, lt, u):
        d["st"].data.energy = 46 * (1 + .3 * math.sin(9 * t))
        zi(T, t, z, (.26, -.40, 1.12, 1.2, .95), RR, 1, yaw=-.12, pitch=lerp(.28, .02, seg(u, .4, .6)), brows=.5, blink=lt - .8)
        c, s = math.cos(.2), math.sin(.2)
        bn.location, bn.rotation_euler = (-.15 + .26 * c + .46 * s, 2.05 + .26 * s - .46 * c, 1.23), (0, .3 * math.sin(3 * t), 2 * t)
        f = (r[:, 0] + .22 * t) % 1
        D.set(np.stack([-1.35 + 1.3 * f + .25 * np.sin(5 * f + 9 * r[:, 1]), 2.3 + .5 * (r[:, 2] - .5), .85 + 1.7 * f], -1), .005 * (.4 + r[:, 3]) * (1 - f))
        dolly(u, (.65, -.40, 1.30), (.10, -.15, 1.32), (-.10, 2.0, 1.30), (-.10, 2.0, 1.32), 25, (-.05, .04))
        return {}
    return anim


def herd3():
    P.air("dwn34", .55)
    Y.dunes("dwn34", .55, 8)
    K.light("AREA", (2.6, 5.4, 2.6), 200, (1, .60, .22), 1.4, (0, 2.6, .5)).visible_glossy = False
    K.light("AREA", (-2.4, -.8, 2.2), 52, (.60, 1, .76), 1., (0, 2.4, .5)).visible_glossy = False
    return [Y.Proto((0, 0, 0), 0, s) for s in (1.05, .95, .78)]


def s_friends(S, T):
    """Maybe Proto's friends came back: first light; three of them come slowly over the smooth sand, one behind the other, noses low; the first stops, scratches, looks round to the others."""
    QS = herd3()

    def anim(t, lt, u):
        for i, Q in enumerate(QS):
            k = ease(min(1, u / .72))
            x = -2.5 + 2.55 * k - 1.15 * i * (1 - .12 * k)
            Q.E.location, Q.E.rotation_euler = (x, 2.5 + .35 * i, 0), (0, 0, PI / 2 - .15)
            Q.set(t + i, walk=x if u < .72 else None, look=((-.65 if i == 0 else 0) * ease(seg(u, .78, .92)), .40 - .45 * (i == 0) * seg(u, .78, .92)), jaw=.05, lid=.35, breathe=1.2)
        dolly(u, (.75, -1.1, .42), (.10, -1.0, .75), (-.55, 2.6, .62), (-.55, 2.6, .55), 21, (-.06, .05))
        return {}
    return anim


def s_pull(S, T):
    """They tried to pull Proto out from under the sand: all three hold on to the leg that looks out of the sand and pull together: feet slip; it comes a little... and slides back; one lifts the head and calls to the empty sky."""
    QS = herd3()
    bowl_ = [ball(Y.SANDM(0), None, (.95, 2.35, -.10), (.75, .55, .24))]     # noqa: F841
    B = Y.Proto((1.35, 2.45, -.62), -PI / 2 + .2, 1.05)
    B.set(0, look=(0, .1), breathe=0)

    def anim(t, lt, u):
        s = max(0, math.sin(6.2 * t)) * (u < .74)
        c = ease(seg(u, .76, .88))
        for i, Q in enumerate(QS):
            x, y, a = ((.10, 2.30, PI / 2), (.30, 3.15, PI / 2 + .75), (.42, 1.62, PI / 2 - .8))[i]
            Q.E.location, Q.E.rotation_euler = (x - .10 * s * (1 if i != 2 else .6), y, 0), (0, 0, a)
            q = c if i == 2 else 0
            Q.set(t + .1 * i, look=(0, lerp(.22 - .12 * s, -.62, q)), jaw=lerp(.10, .45, q), lid=lerp(.55, .2, q), crouch=.10 * s, pitch=.10 * s, legs=(-.35 * s, -.25 * s, -.45 * s, -.35 * s), breathe=1.4)
        B.E.location.x = 1.35 - .08 * s
        dolly(u, (-.75, -1.25, .75), (.05, -1.45, 1.05), (.35, 2.4, .48), (.40, 2.5, .62), 22, (.06, -.05))
        return {}
    return anim


def s_believe(S, T):
    """I believe this story! Burghi in the blanket wipes the eyes with the end of the sash, blows: trumpet; the lamp swings."""
    d = Y.inside(1.2)
    b = Y.burghi()
    K.light("AREA", (-1.3, .7, 1.2), 26, (1, .62, .26), .5, (0, 2, 1)).visible_glossy = False
    nk = K.prim("ico_sphere", "npk", K.pbr("w_npk2", (.70, .33, .04), .9, bump=.6, bscale=30), None, loc=(0, 0, 0), scale=(.13, .045, .11), subdivisions=4)
    v = np.array([p.co for p in nk.data.vertices])
    TR = [ball(K.pbr("w_tr", (.55, .85, .80), .03, coat=1., alpha=.55), None, (0, 0, -3), .02) for _ in range(6)]

    def anim(t, lt, u):
        d["st"].data.energy = 46 * (1 + .3 * math.sin(9 * t))
        s = math.sin(9 * t)
        k = seg(u, .55, .62)
        bu(T, t, lt, b, .02, 2.0, .05, z=.03, look=(.0, .1 - .3 * k), wide=lerp(1.2, .45, k), brow=.95, tilt=.06 * s, nod=.10 * k, arms=(2.55, 2.0 + .7 * k), blink=lt - .8)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world.translation
        nk.location, nk.rotation_euler = (h.x - .20 + .20 * k + .03 * s, h.y - .36, h.z + lerp(.10, -.05, k)), (0, .3 * s, 0)
        A.put(nk, v * (1 + .18 * np.array([math.sin(9 * p[0] + 7 * p[2] + 12 * t * k) for p in v]))[:, None])
        for i, o in enumerate(TR):
            f = (1.3 * t + i / 6) % 1
            q = -1 if i % 2 else 1
            o.location = (h.x + q * (.13 + .22 * f), h.y - .30, h.z + .12 + .9 * f * (1 - f) - .6 * f * f)
            o.scale = (.014, .014, .020) if u < .55 else (.0001,) * 3
        dolly(u, (.45, -.55, 1.05), (.05, -.30, 1.08), (.02, 2.0, 1.05), (.02, 2.0, 1.05), 25, (.05, -.04))
        return {}
    return anim


def s_scales(S, T):
    """But its evidence is weaker: Ziad with a brass balance: on the left a heavy heap of bones, on the right one feather: it goes down on the left with a clack."""
    Y.dunes("eve34", 1., 6)
    Y.key(1.2, (0, 2, 1))
    z = Y.ziad((-.75, 2.25, 0), .45)
    B = K.empty("bal", (.42, 1.95, 0))
    g = U.GOLD()
    V.lathe("bal", [(0, .06), (.05, .055), (.20, .03), (.22, 0)], g, B, n=60)
    cyl(g, B, (0, 0, .62), .018, 1.2)
    ball(g, B, (0, 0, 1.24), .035)
    bm = K.empty("bem", (0, 0, 1.17), B)
    K.tube("bem", [(-.48, 0, -.02), (-.2, 0, .03), (0, 0, .0), (.2, 0, .03), (.48, 0, -.02)], .016, g, bm)
    PN = []
    for q in (-1, 1):
        e = K.empty("pan", (0, 0, 0), B)
        for a in (.5, 2.6, 4.7):
            K.tube("pan", [(0, 0, 0), (.19 * math.cos(a), .19 * math.sin(a), -.42)], .004, g, e)
        V.lathe("pan", [(0, -.46), (.12, -.452), (.20, -.42), (.205, -.415), (.12, -.44), (0, -.448)], g, e, n=50)
        PN.append((e, q))
    for i in range(6):
        Y.bn(PN[0][0], (-.11, .05 * math.sin(3 * i), -.43 + .028 * i), (.11, .05 * math.cos(2 * i), -.42 + .03 * i), .016, Y.BONE())
    P.feather(.24, .05, "dark", PN[1][0], (-.10, 0, -.41), (.25, 0, -PI / 2))

    def anim(t, lt, u):
        a = lerp(0, -.30, ease(seg(u, .12, .42))) + .04 * math.sin(6 * t) * math.exp(-3 * u)
        bm.rotation_euler.y = a
        for e, q in PN:
            e.location = (q * .48 * math.cos(a), 0, 1.15 - q * .48 * math.sin(a))
        zi(T, t, z, (.42, -.36, 1.18, .3, .9), RR, 1, yaw=.35, pitch=.12, brows=.45, blink=lt - 1.)
        dolly(u, (.55, -1.0, 1.0), (.10, -.80, 1.1), (.05, 2.0, .95), (.08, 2.0, .95), 22, (-.05, .05))
        return {}
    return anim


def s_love(S, T):
    """I know. But I love it: Burghi has a small Proto made of rust felt with button eyes in the arms, rocks it, puts the blanket over."""
    d = Y.inside(1.2)
    b = Y.burghi(hat=False)
    K.light("AREA", (-1.3, .7, 1.2), 30, (1, .62, .26), .5, (0, 2, .9)).visible_glossy = False
    F = Y.Proto((0, 0, 0), .35, .36)
    Y.hue(F, ((.45, .42, .28), (.24, .105, .008)))
    for q in (-1, 1):
        cyl(O.INK(), F.H, (q * .150, -.225, .060), .055, .02, (0, PI / 2, q * .45))

    def anim(t, lt, u):
        d["st"].data.energy = 40 * (1 + .3 * math.sin(9 * t))
        w = math.sin(3.2 * t)
        bu(T, t, lt, b, .04 * w, 2.0, .08 * w, z=.03, look=(.0, -.45), wide=.8, brow=.9, tilt=.10 * w, nod=.15, arms=(1.55, 1.55), blink=lt - .8)
        F.E.location, F.E.rotation_euler = (.04 * w + .02, 1.60, .66 + .015 * abs(w)), (0, .16 * w, .35)
        F.set(0, look=(0, .05), jaw=.0, lid=1., crouch=.12, breathe=0)
        dolly(u, (-.35, -.45, 1.05), (.05, -.20, 1.0), (.02, 1.95, .98), (.02, 1.95, .95), 25, (-.04, .03))
        return {}
    return anim
