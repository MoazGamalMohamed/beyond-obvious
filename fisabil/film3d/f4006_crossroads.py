"""FILM 40, scene 6: the crossroads.

Lines: 0 B and after Jupiter? where to? | 1 Z to Saturn! and there he stood before two roads. | 2 B two roads? I love these games! | 3 Z a road to other planets... and a road to a mysterious moon! | 4 B planets! planets! who would choose a moon?! | 5 Z he! for that moon has a thick sky... like the Earth! | 6 B and what did he see there? | 7 Z fog! then Saturn threw him up... far from all the planets! | 8 B the planets are lost... for a fog?!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    import post as S0
    from post import TOM, Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ride)), dict(t0=w(1) - .3, f=live(s_rings)), dict(t0=w(2) - .3, f=live(s_sign)), dict(t0=w(3) - .3, f=live(s_two)),
            dict(t0=w(4) - .3, f=live(s_vote)), dict(t0=w(5) - .3, f=live(s_choice)), dict(t0=w(6) - .3, f=live(s_fog)), dict(t0=w(7) - .3, f=live(s_throw)),
            dict(t0=w(8) - .3, f=live(s_empty))]


def saturn(r, loc, tilt=(0, 0, 0), n=440, k=1.):
    E = S0.planet("sat", r, loc, n, n // 2, seed=4)
    S0.rings_(E, 1.32 * r, 2.35 * r)
    E.rotation_euler = tilt
    return E


def s_ride(S, T):
    """Burghi sits on the carrier of the bicycle behind the postman, a map as long as a bed sheet flutters over both; Jupiter gets small behind them."""
    st = S0.night(1100, 71)
    S0.sunlight((-.62, .66, -.32))
    J = S0.planet("jup", 2.6, (6, 22, 2.6), 300, 150)
    keylight(1.25, (0, 3.1, 1.1))
    v = Postman(True)
    b = S0.burghi()
    n, m = 20, 10
    MP = K.mesh("map", [(0, 0, 0)] * (n * m), OK.grid(n, m), S0.PAPER(1), None)
    RT = K.tube("rte", [(0, 0, 0)] * 24, .012, S0.TOM(), None)
    DT = [ball((U.SAFF(), S0.TOM(), S0.WALN(1), O.BRASS())[i % 4], None, (0, 0, 0), .040 + .012 * (i % 3)) for i in range(5)]

    def sheet(p, q, t):
        x = -.30 - 1.75 * p
        return (x, 2.86 + .10 * math.sin(4 * p + 5 * t), 2.02 - .70 * q + .12 * p * math.sin(6 * p - 8 * t) + .10 * p)

    def anim(t, lt, u):
        st(t)
        J.location = (6 + 3 * u, 22 + 10 * u, 2.6)
        w_ = .05 * math.sin(3 * t)
        v.E.location, v.E.rotation_euler = (.35, 3.1, .05 + w_), (0, .05 * math.sin(3 * t), 0)
        v.pose(t, go=7 * t, look=(.9, .1), wide=.6, brow=.4, blink=lt - .8, smile=1.3, hum=.4)
        bu(T, t, lt, b, -.46, 2.95, -.35, z=.52 + w_, look=(.4 + .4 * math.sin(3 * t), .3), wide=.8, brow=.5, tilt=.06 * math.sin(5 * t), arms=(2.35, 1.2), blink=lt - 1.2)
        A.put(MP, [sheet(i / (n - 1), j / (m - 1), t) for j in range(m) for i in range(n)])
        A.pts(RT, [tuple(Vector(sheet(.06 + .86 * i / 23, .5 + .28 * math.sin(7 * i / 23), t)) - Vector((0, .02, 0))) for i in range(24)])
        for i, o in enumerate(DT):
            o.location = tuple(Vector(sheet(.10 + .18 * i, .5 + .28 * math.sin(7 * (.10 + .18 * i - .06) / .86), t)) - Vector((0, .02, 0)))
        dolly(u, (.9, -1.9, .8), (-.75, -1.55, 1.45), (-.30, 3, 1.20), (-.30, 3, 1.28), 22, (.08, -.06))
        return {}
    return anim


def s_rings(S, T):
    """The rings close up: a thousand grooves like a disc, the globe rises behind them with a hard shadow; the little cyclist rolls on the outermost ring as on a road and brakes."""
    st = S0.night(1200, 72)
    S0.sunlight((-.80, .42, -.42), 4.2)
    SA = saturn(5., (-3.0, 17, 1.2), (.24, .16, 0), 560)
    g = np.random.default_rng(3)
    IC = W.Dots(700, (.90, .74, .46), .10, "s_ice")
    q = g.random((700, 4))
    keylight(1., (.6, 4.4, .6))
    v = Postman(True, s=.72)
    RD = K.mesh("rod", [(0, 0, 0)] * 160, OK.grid(2, 80), mat("s_rod", (.70, .48, .22), .8, bump=.6, bscale=9), None)
    RE = [K.tube("roe", [(0, 0, 0)] * 80, .018, O.BRASS(), None) for _ in range(2)]

    def road(x):
        return 4.4 + .11 * (x - 1.0) ** 2, -.35 - .02 * x

    A.put(RD, [(lerp(-9, 7, j / 79), road(lerp(-9, 7, j / 79))[0] + s * .38, road(lerp(-9, 7, j / 79))[1]) for j in range(80) for s in (-1, 1)])
    for s, o in zip((-1, 1), RE):
        A.pts(o, [(x, road(x)[0] + s * .38, road(x)[1] + .02) for x in np.linspace(-9, 7, 80)])

    def anim(t, lt, u):
        st(t)
        SA.children[0].rotation_euler.z = .05 * t
        IC.set(np.stack([-6 + 12 * ((q[:, 0] + .02 * t) % 1), 5.2 + 5 * q[:, 1], -.75 + .30 * q[:, 2] + .12 * q[:, 1] * 3], 1), .012 + .035 * q[:, 3] ** 3)
        k = ease(seg(u, -.2, .62))
        x = lerp(-3.4, .75, k)
        y, z = road(x)
        br = math.sin(PI * seg(u, .52, .72))
        v.E.location, v.E.rotation_euler = (x, y, z + .0), (0, .16 * br, .22 * (x - 1) * .5)
        v.pose(t, go=2.9 * x / .4, look=(.3 + .5 * math.sin(3 * t) * (u > .6), .4), wide=.6 + .6 * (u > .55), brow=.8 * (u > .55), blink=lt - 1.0, feet=None if u < .5 else ((-.30, -.24, .03), (-.12, .12, .28)))
        dolly(u, (1.7, .3, .2), (.35, -.7, 1.25), (-.3, 6, .8), (.15, 6, .75), 22, (.09, -.05))
        return {}
    return anim


def s_sign(S, T):
    """A signpost in the middle of space, its two arms spin like a propeller; Burghi hangs on one arm and rides round with it, shouting for joy."""
    st = S0.night(1100, 73)
    S0.sunlight((-.6, .66, -.36), 3.2)
    keylight(1.25, (0, 2.9, 1.3))
    SA = saturn(1.9, (3.6, 14, 2.6), (.34, .30, 0), 300)
    SG, a1, a2 = S0.signpost40(None, (0, 3.0, -.10), 2.35)
    R.rock((0, 3.0, -.52), (1.1, .9, .48), 25, (.46, .34, .18), (.24, .16, .08), None)
    b = S0.burghi()

    def anim(t, lt, u):
        st(t)
        w_ = 1.2 * lt * (1 + 1.2 * u) + .3
        a1.rotation_euler.z = 5.5 * lt
        a2.rotation_euler.z = w_
        x, y = .78 * math.cos(w_), 3.0 + .78 * math.sin(w_)
        lean = .34 + .20 * u
        # he hangs below the lower arm by both claws; his body swings out
        bu(T, t, lt, b, x + .22 * math.cos(w_), y + .22 * math.sin(w_), .35 * math.sin(2.1 * t), z=.30, look=(.4 * math.sin(4 * t), .4), wide=1.2, brow=.9, tilt=-lean * math.cos(w_), arms=(2.85, 2.85), blink=lt - 1.5)
        dolly(u, (-.95, -1.1, .80), (.65, -1.35, 1.75), (0, 3, 1.05), (0, 3, 1.20), 22, (-.09, .06))
        return {}
    return anim


def s_two(S, T):
    """The post stands still, the camera drives round it: to one side a road with three planets like fruit on a string; to the other a narrow road into orange fog, in it one round light."""
    st = S0.night(1100, 74)
    S0.sunlight((-.35, .80, -.40), 3.2)
    keylight(1.2, (0, 3.4, 1.2))
    SG, a1, a2 = S0.signpost40(None, (0, 4.0, -.35), 2.2)
    a1.rotation_euler.z, a2.rotation_euler.z = -.30, .30
    RO_ = []
    for s, col in ((-1, (.62, .46, .24)), (1, (.52, .20, .012))):
        p = [Vector((s * (.15 + 5.2 * (q ** 1.2)), 4.0 + 9 * q, -.35 + .8 * q * q + .15 * math.sin(6 * q))) for q in np.linspace(0, 1, 60)]
        v_ = []
        for i, c in enumerate(p):
            w_ = .42 - .22 * i / 59
            v_ += [tuple(c + Vector((-w_, 0, 0))), tuple(c + Vector((w_, 0, 0)))]
        K.mesh("rod", v_, OK.grid(2, 60), mat("s_ro%d" % (s + 1), col, .8, bump=.6, bscale=7), None)
        RO_.append(p)
    ND = K.prim("cube", "ndm", S0.WALN(0), None, loc=(0, 4.0, -.55), scale=(1.4, 1.0, .38), size=1, bevel=.08)
    PL_ = []
    for i, (r_, c, c2, q) in enumerate(((.62, (.12, .34, .22), (.30, .52, .34), .42), (.50, (.10, .22, .30), (.16, .34, .38), .68), (.20, (.62, .44, .26), (.36, .22, .12), .93))):
        o = ball(mat("s_pn%d" % i, c, .7, bump=.15, bscale=3, col2=c2, cscale=1.4), None, (0, 0, 0), r_)
        PL_.append((o, RO_[0][int(59 * q)] + Vector((-.1, 0, r_ + .35))))
    TT = S0.planet("tit", 1.05, (4.3, 12.5, 1.75), 260, 130)
    hz = K.prim("uv_sphere", "hzz", glow("s_hzz", (1, .46, .10), .22), None, loc=(4.3, 12.9, 1.75), segments=60, ring_count=30, radius=1.22)
    fog = S0.Smoke(26, (.62, .27, .018), 5, "s_tfg")
    g = np.random.default_rng(8).random((26, 4))
    v = Postman(True, s=.62)

    def anim(t, lt, u):
        st(t)
        for i, (o, p) in enumerate(PL_):
            o.location = p + Vector((0, 0, .08 * math.sin(2 * t + 1.7 * i)))
            o.rotation_euler = (.2, .2, .5 * t)
        TT.rotation_euler.z = .15 * t
        fog.set(np.stack([2.6 + 3.4 * g[:, 0] + .2 * np.sin(t + 6 * g[:, 1]), 9.0 + 3.5 * g[:, 1], -.35 + .9 * g[:, 2]], 1), .18 + .34 * g[:, 3])
        v.E.location, v.E.rotation_euler = (.0, 3.0, -.18), (0, 0, PI / 2 + .10 * math.sin(2 * t))
        a = -.35 if u < .5 else .35
        v.pose(t, go=0, look=(-.9 if u < .5 else .9, .2), wide=.8, brow=.7, blink=lt - .9 if u < .6 else lt - 4.2, feet=((-.12, -.26, .04), (-.12, .28, .04)))
        dolly(u, (-1.2, -1.2, 1.35), (1.05, -1.15, 1.55), (-.9, 7, .75), (1.1, 7, .85), 20, (-.05, .05))
        return {}
    return anim


def s_vote(S, T):
    """Burghi as a fan: a drum, a foam hand, three planet balloons at his cap; he beats and jumps and points at the planets."""
    st = S0.night(1000, 75)
    S0.sunlight((-.5, .72, -.42), 3.2)
    keylight(1.35, (0, 2.6, 1.1))
    SA = saturn(1.6, (-4.2, 13, 2.2), (.34, -.30, 0), 300)
    b = S0.burghi()
    HD = b.get("head") if hasattr(b, "get") and b.get("head") else None
    DM = K.empty("drm", (0, 2.02, .62))
    cyl(S0.TOM(), DM, (0, 0, 0), .30, .26, (0, 0, 0), 70, .01)
    for z in (-.13, .13):
        ring(GOLD(), DM, (0, 0, z), .305, .016)
    cyl(S0.CREAM(), DM, (0, 0, .132), .285, .012, (0, 0, 0), 60, .003)
    BL_ = []
    for i, (c, r_) in enumerate((((.12, .34, .20), .24), ((.80, .46, .08), .28), ((.62, .16, .045), .21))):
        o = ball(mat("s_bl%d" % i, c, .25, coat=1.), None, (0, 0, 0), r_)
        if i == 1:
            ring(U.SAFF(), o, (0, 0, 0), 1.45, .10, (.3, .2, 0))
        BL_.append((o, K.tube("bst", [(0, 0, 0)] * 8, .006, S0.CREAM(), None)))
    SK = [K.empty("stk", (0, 0, 0)) for _ in range(2)]
    for e in SK:
        cyl(S0.WALN(2), e, (0, 0, .16), .014, .34)
        ball(S0.CREAM(), e, (0, 0, .34), .042)

    def anim(t, lt, u):
        st(t)
        j = .16 * abs(math.sin(6.5 * t))
        a, c = max(0, math.sin(13 * t)), max(0, -math.sin(13 * t))
        bu(T, t, lt, b, 0, 2.55, .15 * math.sin(6.5 * t), z=.16 + j, look=(-.4 * math.sin(3 * t), .3), wide=1.2, brow=.9, tilt=.09 * math.sin(6.5 * t), arms=(1.25 + .7 * a, 1.25 + .7 * c), blink=lt - 1.0)
        DM.location, DM.rotation_euler = (0, 2.08, .58 + j), (.35, 0, .1 * math.sin(6.5 * t))
        for s, e, q in ((-1, SK[0], a), (1, SK[1], c)):
            e.location, e.rotation_euler = (s * (.44 - .04 * q), 2.30, .88 + j + .20 * q), (1.0 - .8 * q, -s * .5, 0)
        for i, (o, st_) in enumerate(BL_):
            p = Vector(((i - 1) * .52 + .06 * math.sin(3 * t + i), 2.75, 2.16 + .12 * (i == 1) + .5 * j + .05 * math.sin(4 * t + 2 * i)))
            o.location, o.rotation_euler = p, (0, .15 * math.sin(3 * t + i), 0)
            A.pts(st_, [S0._bez((.02, 2.55, 1.56 + j), ((i - 1) * .4, 2.65, 1.62 + j), p - Vector((0, 0, .22)), k_ / 7) for k_ in range(8)])
        dolly(u, (.85, -.85, .75), (-.45, -1.0, 1.35), (0, 2.5, 1.15), (0, 2.5, 1.28), 22, (.08, -.06))
        return {}
    return anim


def s_choice(S, T):
    """He rings the bell and turns the handlebar toward the fog; before him the orange moon with its double thin skin of air; he smells it like fresh bread."""
    st = S0.night(1200, 76)
    S0.sunlight((-.86, .40, -.30), 4.4, (1, .80, .50))
    TT = S0.planet("tit", 3.0, (2.3, 11, 1.5), 460, 230)
    SK = []
    for i, (r_, e_) in enumerate(((3.14, .30), (3.26, .16))):
        o = K.prim("uv_sphere", "air", glow("s_air%d" % i, (1, .50 + .1 * i, .12), e_), None, loc=(2.3, 11, 1.5), segments=120, ring_count=60, radius=r_)
        m = o.data.materials[0].copy()
        m.use_nodes = True
        nt = m.node_tree
        out = next(n_ for n_ in nt.nodes if n_.type == "OUTPUT_MATERIAL")
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs[0].default_value, em.inputs[1].default_value = (1, .42 + .1 * i, .10, 1), 1.3 - .5 * i
        tr, mx, lw = nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeLayerWeight")
        mp = nt.nodes.new("ShaderNodeMath")
        mp.operation = "POWER"
        lw.inputs[0].default_value = .5
        nt.links.new(lw.outputs[1], mp.inputs[0])
        mp.inputs[1].default_value = 5
        nt.links.new(mp.outputs[0], mx.inputs[0])
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(em.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs[0])
        o.data.materials[0] = m
        o.visible_shadow = False
        SK.append(o)
    keylight(1.1, (-.9, 3.6, .9))
    v = Postman(True)

    def anim(t, lt, u):
        st(t)
        TT.rotation_euler.z = .10 * t
        k = ease(seg(u, .05, .30))
        v.E.location, v.E.rotation_euler = (-1.15 + .55 * ease(seg(u, .3, 1)), 3.6, .05 + .05 * math.sin(2 * t)), (0, .05 * math.sin(2 * t), lerp(-.7, .45, k))
        sn = math.sin(PI * seg(u, .45, .75))
        v.pose(t, go=4 * t * k, look=(.8, .4), wide=.9 - .9 * sn, lids=.55 * sn, brow=.6 + .3 * sn, blink=lt - .5, smile=1.6, dish=(0, .12 * sn), hands=((.32, -.22, .99 + .04 * abs(math.sin(16 * t)) * (u < .25)), (.32, .26, .99)))
        dolly(u, (.55, -1.6, .55), (-.65, -.9, 1.25), (.3, 6, 1.2), (.15, 6, 1.32), 23, (-.08, .06))
        return {}
    return anim


def s_fog(S, T):
    """Orange fog everywhere: Burghi walks with a lantern and outstretched claw, bumps on something soft: it is the postman; both scream, both apologise; nothing else to see."""
    P.air("nit40", .3)
    W0 = K.mesh("fgw", [(-9, 9, -3), (9, 9, -3), (9, 9, 8), (-9, 9, 8)], [(0, 1, 2, 3)], glow("s_fgw", (.90, .38, .070), .55), None)
    K.mesh("fgf", [(-9, -3, 0), (9, -3, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], mat("s_fgf", (.40, .18, .015), .9, bump=.4, bscale=2), None)
    fg = S0.Smoke(190, (.62, .27, .018), 5, "s_tf2")
    g = np.random.default_rng(12).random((190, 4))
    K.light("AREA", (0, 1.5, 5), 200, (1, .78, .36), 4., (0, 3.5, .8))
    keylight(.7, (0, 2.8, 1.1))
    b = S0.burghi()
    LN = K.empty("ltn", (0, 0, 0))
    cyl(O.BRASS(), LN, (0, 0, -.10), .075, .03, bevel=.008)
    cyl(O.BRASS(), LN, (0, 0, .10), .075, .03, bevel=.008)
    ball(glow("s_ltn", (1, .80, .40), 3.), LN, (0, 0, 0), .050)
    for i in range(4):
        cyl(O.BRASS(), LN, (.065 * math.cos(i * PI / 2), .065 * math.sin(i * PI / 2), 0), .006, .2)
    ring(O.BRASS(), LN, (0, 0, .17), .05, .008, (PI / 2, 0, 0))
    ll = K.light("POINT", (0, 0, 0), 30, (1, .76, .40), .08)
    v = Postman(False, bag=True, s=.86)

    def anim(t, lt, u):
        fg.set(np.stack([-4.5 + 9 * ((g[:, 0] + .012 * t) % 1), 3.5 + 3.6 * g[:, 1], .05 + 3.0 * g[:, 2] ** 1.6], 1), .18 + .42 * g[:, 3])
        x = lerp(-1.7, -.34, ease(seg(u, 0, .55)))
        hit = u > .56
        bk = .22 * ease(seg(u, .56, .62))
        bu(T, t, lt, b, x - bk, 2.55, .65 if not hit else .5, z=.12 + .10 * math.sin(PI * seg(u, .56, .66)), look=(.6 * math.sin(3 * t) if not hit else .9, .1), wide=.4 + 1.1 * hit, brow=.4 + .6 * hit, tilt=.05 * math.sin(5 * t) - .15 * hit * (1 - seg(u, .66, .8)), arms=(1.75, 1.6 + .9 * hit), blink=lt - .7)
        LN.location = (x - bk - .46, 2.32, 1.02 + .02 * math.sin(5 * t))
        LN.rotation_euler.y = .2 * math.sin(4 * t)
        ll.location = (x - bk - .40, 2.10, 1.05)
        v.E.location = (.58 + .10 * ease(seg(u, .56, .62)), 2.62, .02 + .10 * math.sin(PI * seg(u, .56, .66)))
        v.E.rotation_euler = (0, 0, lerp(PI * .8, -.45, ease(seg(u, .52, .60))))
        v.pose(t, look=(-.9, 0), wide=.7 + .7 * hit, brow=.5 + .5 * hit, blink=lt - 2.3, hum=.9 * hit * (u < .8), smile=-.4, hands=((-.40, -.30, 1.45), (.40, -.30, 1.45)) if hit and u < .8 else None)
        dolly(u, (.55, -.95, 1.10), (-.40, -.65, 1.35), (.0, 2.7, 1.05), (.10, 2.7, 1.15), 24, (.06, -.05))
        return {}
    return anim


def s_throw(S, T):
    """The planets lie like beads on one flat plate of light; the small light comes to Saturn, swings round, and is thrown up, steeply, out of the plate; the camera rises with it; the plate below becomes small."""
    st = S0.night(1400, 77)
    SN = ball(glow("s_snn", (1, .78, .34), 2.2), None, (0, 0, 0), .42)
    K.light("POINT", (0, 0, 0), 900, (1, .84, .54), .4)
    keylight(.6, (0, 0, 0))
    OB = []
    for i, (r_, s, c, w0) in enumerate(((1.3, .07, (.60, .46, .28), .9), (1.9, .10, (.10, .30, .20), 2.0), (2.5, .08, (.62, .20, .06), 3.0), (3.6, .30, (.72, .46, .22), 4.35), (5.2, .25, (.78, .60, .30), 5.2), (6.6, .18, (.12, .34, .26), .4), (7.8, .17, (.08, .22, .30), 1.4))):
        K.tube("orb", [(r_ * math.cos(a), r_ * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 160)], .011, glow("s_orb", (.62, .74, .36), .35), None)
        o = ball(mat("s_ob%d" % i, c, .6, bump=.2, bscale=6), None, (0, 0, 0), s)
        if i == 4:
            for q in (1.5, 1.8, 2.1):
                ring(mat("s_obr", (.80, .62, .32), .6), o, (0, 0, 0), q, .10, (.4, .2, 0))
        OB.append((o, r_, w0))
    V.lathe("plt", [(.5, -.03), (8.6, -.05), (8.7, -.04), (8.6, -.03), (.5, -.025)], mat("s_plt", (.020, .070, .050), .35, coat=.4), None, n=160)
    a4 = 5.2
    P4 = Vector((5.2 * math.cos(a4), 5.2 * math.sin(a4), 0))
    v = Postman(True, s=.34)
    TL = K.tube("trl", [(0, 0, 0)] * 60, .022, glow("s_trl", (1, .70, .26), 1.8), None, [.1] + [1] * 59)
    P1 = Vector((3.6 * math.cos(4.35), 3.6 * math.sin(4.35), 0))

    def path(q):
        """0..1 in the plate from Jupiter to Saturn, 1..2 half a turn, 2..4 up and away."""
        if q < 1:
            a, c = P1 + Vector((-.1, -.4, 0)), P4 + Vector((-.15, -.55, 0))
            return a.lerp(c, q) + Vector((.0, -.5 * math.sin(PI * q), .02))
        if q < 1.6:
            f = (q - 1) / .6
            a = -PI / 2 - .27 + 2.4 * f
            return P4 + Vector((.57 * math.cos(a), .57 * math.sin(a), .25 * f * f))
        f = q - 1.6
        a = -PI / 2 - .27 + 2.4
        return P4 + Vector((.57 * math.cos(a), .57 * math.sin(a), .25)) + Vector((.25 * f, .55 * f, 1.05 * f + .6 * f * f))

    def anim(t, lt, u):
        st(t)
        for o, r_, w0 in OB:
            o.location = (r_ * math.cos(w0), r_ * math.sin(w0), 0)
        q = lerp(.05, 1, ease(seg(u, 0, .30))) + .6 * seg(u, .30, .46) + 2.3 * seg(u, .46, 1.) ** 1.3
        p = path(q)
        A.pts(TL, [tuple(path(q * i / 59)) for i in range(60)])
        v.E.location, v.E.rotation_euler = tuple(p - Vector((0, 0, .28))), (0, -.9 * ease(seg(u, .44, .56)) + (2 * PI) * ease(seg(u, .46, .72)), .1)
        v.pose(t, go=6 * t, look=(.3, .5), wide=1.2 if u > .44 else .6, brow=.9, blink=lt - 1.1, smile=-.6 if .44 < u < .75 else 1.)
        k = ease(seg(u, .36, 1))
        dolly(u, (4.3, -10.2, 1.5), (4.6, -11.0, 4.9), tuple(Vector((2.2, -4.4, .1)).lerp(p, .35 * k)), tuple(Vector((2.2, -4.4, .1)).lerp(p, .72 * k)), 30, (-.06, .12))
        return {}
    return anim


def s_empty(S, T):
    """Burghi with a flat album: four empty windows with torn corners where the planets should be, in the fifth only an orange fog; he shows it to Ziad, his lip trembles, he hugs the empty page."""
    st, LS = S0.office(1.2, seed=59, window=(-1.7, .6))
    b = S0.burghi()
    z = S0.ziad((.78, 2.75, 0), -.35)
    AL = K.empty("alb", (0, 0, 0))
    hb(S0.LEATHER(), AL, (0, .02, 0), (.50, .018, .36), bevel=.02)
    hb(S0.PAPER(1), AL, (0, -.004, 0), (.47, .010, .33), bevel=.004)
    for i in range(6):
        c = (-.30 + .30 * (i % 3), -.018, .155 - .31 * (i // 3))
        hb(mat("s_abk", (.055, .040, .022), .9), AL, c, (.125, .004, .125), bevel=.002)
        if i == 4:
            K.mesh("fgp", [(c[0] - .115, -.026, c[2] - .115), (c[0] + .115, -.026, c[2] - .115), (c[0] + .115, -.026, c[2] + .115), (c[0] - .115, -.026, c[2] + .115)], [(0, 1, 2, 3)], glow("s_fgp", (.95, .42, .08), .5), AL)
        for sx in (-1, 1):
            for sz in (-1, 1):
                K.mesh("cnr", [(c[0] + sx * .13, -.030, c[2] + sz * .13), (c[0] + sx * .085, -.030, c[2] + sz * .13), (c[0] + sx * .13, -.030, c[2] + sz * .085)], [(0, 1, 2) if sx * sz < 0 else (0, 2, 1)], GOLD(), AL, smooth=False)

    def anim(t, lt, u):
        st(t)
        hg = ease(seg(u, .66, .80))
        tr = .012 * math.sin(38 * t)
        bu(T, t, lt, b, -.32, 2.45, .10, z=.14, look=(lerp(.0, .7, seg(u, .4, .5)) * (1 - hg), -.4 + .5 * seg(u, .4, .5)), wide=.9, brow=.9, tilt=.12 * hg + tr, nod=.14 * hg, arms=(1.12 + .15 * hg, 1.12 + .15 * hg), blink=lt - 1.0)
        AL.location, AL.rotation_euler = (-.30, 2.02 + .06 * hg, .82 + .06 * hg + tr), (-.22 + .20 * hg, .10 * math.sin(2 * t) * (1 - hg), .12 * (1 - hg))
        zi(T, t, z, (.36, -.20, .92, .3, .2), (-.40 - .15 * hg, -.34, 1.02 + .14 * hg, .4, .2), ease(seg(lt, .2, .7)), yaw=.30, pitch=.10, tilt=-.10 * hg, brows=.3 + .5 * hg, blink=lt - 1.7)
        dolly(u, (-.65, -.40, 1.45), (.35, -.55, 1.25), (.05, 2.4, 1.0), (.15, 2.4, 1.18), 25, (.05, -.05))
        return {}
    return anim
