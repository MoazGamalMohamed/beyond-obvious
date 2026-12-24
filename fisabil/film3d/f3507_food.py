"""FILM 35, scene 7: what does he eat?

Lines: 0 B so what does he eat, to grow like this? | 1 Z he does not eat... he builds himself! shake this bottle | 2 B like this? harder? harder? ah! in my eye! | 3 Z in the molten rock gas is locked in. and when it rises, all the gas comes out at once! | 4 B and he sprays his father! a boy without manners! | 5 Z he throws the rock up; it cools and falls round the mouth | 6 Z stone on stone... until it is a mountain! | 7 B so he is a heap! my son is a heap of gravel! | 8 Z a big heap. it covered the whole field, and Dionisio's hole too | 9 B at last... this hole is full (sated)!"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_menu)), dict(t0=w(1) - .3, f=live(s_bottle)), dict(t0=w(2) - .3, f=live(s_shake)), dict(t0=w(3) - .3, f=live(s_gas)),
            dict(t0=w(4) - .3, f=live(s_spray)), dict(t0=w(5) - .3, f=live(s_throw)), dict(t0=w(6) - .3, f=live(s_stone)), dict(t0=w(7) - .3, f=live(s_heap)),
            dict(t0=w(8) - .3, f=live(s_cover)), dict(t0=w(9) - .3, f=live(s_full))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


def bottle(par=None, s=1.):
    """A swing top bottle with orange fizz. Returns (E, cork empty)."""
    E = K.empty("btl", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("btl", [(0, 0), (.095, 0), (.105, .02), (.105, .26), (.085, .33), (.040, .40), (.036, .48), (.046, .485), (.046, .50), (.030, .50), (.030, .40), (.075, .325), (.095, .255), (.095, .02), (0, .012)], K.pbr("w_gls", (.30, .55, .30), .04, coat=1., alpha=.12), E, n=80)
    V.lathe("btl", [(0, .014), (.092, .022), (.092, .25), (.072, .32), (0, .32)], K.pbr("w_fzz", (.95, .34, .015), .15, coat=.5, emit=(1, .24, 0), es=.30), E, n=80)
    c = K.empty("crk", (0, 0, .50), E)
    V.lathe("crk", [(0, -.03), (.027, -.03), (.030, .0), (.042, .005), (.042, .04), (0, .045)], M.CREAM(), c, n=50)
    return E, c


def s_menu(S, T):
    """What does he eat? Burghi in front of the mountain with a tablet of plates on both arms like a waiter: soup, bread, a cob, a boot; offers them up one after the other; from above a lump falls into the soup: splash."""
    M.ground("mrn35", .95)
    fills(1.2)
    cn = M.Cone((-1.7, 9.5, 0), 4, 160, 60, 200, 50, watt=300)
    b = M.burghi()
    tr = K.empty("try", (0, 0, 0))
    cyl(H.COPPER(), tr, (0, 0, 0), .42, .025)
    sE, sf = M.soup((-.14, -.05, .02), .80, tr)                                     # noqa: F841
    for i in range(3):
        ball(K.pbr("w_brd", (.55, .27, .075), .9, bump=.4, bscale=30), tr, (.20, .02 + .10 * (i - 1), .055), (.10, .055, .045))
    ball(U.SAFF(), tr, (.02, .28, .05), (.13, .036, .036))
    st = ball(K.pbr("w_blk", (.022, .017, .014), .95, bump=1., bscale=7, col2=(.060, .042, .032), cscale=3), None, (0, 0, -9), (.07, .06, .06))
    D = W.Dots(60, (.80, .30, .03), .1, "spl")
    r = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        cn.set(t, 3.2, 3.1, .5 + .5 * math.sin(3 * t), smk=.9, sh=3.8, ss=.8, bs=.9)
        w = math.sin(2.6 * t)
        tr.location, tr.rotation_euler = (.58 + .06 * w, 1.72, .92 + .10 * abs(w)), (.05 * w, .07 * w, 0)
        q = seg(u, .60, .70)
        pl = seg(u, .70, .92)
        o = tr.location + Vector((-.14, -.05, .06))
        st.location = (o.x, o.y, o.z + 2.2 * (1 - q * q)) if 0 < q < 1 else ((o.x, o.y, o.z) if q >= 1 else (0, 0, -9))
        sf(t, 1.5 * math.exp(-3 * pl) * (q >= 1))
        a = 2 * PI * r[:, 0]
        D.set(np.stack([o.x + .5 * r[:, 1] * pl * np.cos(a), o.y + .5 * r[:, 1] * pl * np.sin(a), o.z + 1.9 * pl * r[:, 2] - 2.2 * pl ** 2], -1), .018 * r[:, 3] * (0 < pl < 1))
        bu(T, t, lt, b, 0, 2.2, .05, z=.03, look=(lerp(-.5, .55, q), lerp(.35, -.3, q)), wide=1. + .4 * (q >= 1), brow=.5 + .4 * (q >= 1), tilt=-.08, arms=(2.1, 1.75), blink=lt - 1.1)
        dolly(u, (-.65, -.80, 1.05), (.20, -.70, 1.15), (.10, 2.6, 1.0), (.18, 2.4, 1.0), 22, (-.05, .05))
        return {}
    return anim


def s_bottle(S, T):
    """He builds himself: Ziad draws a bottle out of a bucket of water; close: tiny pearls climb along the glass; the hand holds it to us; one tap on the glass: they all jump."""
    M.ground("mrn35", .95)
    fills(1.2)
    K.light("AREA", (.8, 3.2, 1.8), 40, (1, .9, .6), .5, (0, 1.6, 1.2)).visible_glossy = False
    for i in range(16):
        M.maize((-3 + .4 * i, 4.8 + .4 * math.sin(3 * i), 0), 1.7, i)
    z = M.ziad((-.12, 2.4, 0), .10)
    E, c = bottle(None, 1.25)                                                    # noqa: F841
    D = W.Dots(220, (1, .80, .45), .6, "prl")
    r = np.random.default_rng(3).random((220, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .35))
        tp = math.exp(-5 * max(0, u - .62)) * (u > .62)
        p = Vector((lerp(.42, .26, k), lerp(1.9, 1.62, k), lerp(.62, .98, k)))
        E.location, E.rotation_euler = p, (0, .10 * math.sin(2 * t) + .06 * tp * math.sin(40 * t), 0)
        zi(T, t, z, (lerp(.52, .40, k), -.72, lerp(.95, 1.20, k), .1, .2), (lerp(-.42, .02, seg(u, .5, .62)), lerp(-.30, -.76, seg(u, .5, .62)), lerp(.98, 1.32, seg(u, .5, .62)), .4, .2), 1, yaw=.15, pitch=.12, brows=.5, blink=lt - 1.)
        q = (r[:, 0] + (.16 + .5 * tp) * t) % 1
        a = 2 * PI * r[:, 1]
        D.set(np.stack([p.x + .110 * np.cos(a), p.y + .110 * np.sin(a), p.z + .04 + .27 * q], -1), (.0035 + .0035 * r[:, 3]) * (1 + 1.3 * tp))
        dolly(u, (-.55, -.45, 1.15), (.20, .15, 1.18), (.05, 2.2, 1.12), (.12, 2.0, 1.18), 23, (-.05, .05))
        return {}
    return anim


def s_shake(S, T):
    """Like this? harder?: Burghi shakes with both claws, so fast that bottle and arms become a fan; dances; the cork leaves: a jet right in the eye; he goes in a circle, the jet makes a wheel of drops in the sun."""
    M.ground("mrn35", .95)
    fills(1.2)
    for i in range(18):
        M.maize((-3.4 + .4 * i, 5.0 + .4 * math.sin(3 * i), 0), 1.7, i)
    b = M.burghi()
    E, c = bottle(None, 1.0)
    D = W.Dots(700, (1, .50, .06), .5, "jet")
    r = np.random.default_rng(3).random((700, 5))

    def anim(t, lt, u):
        sh = seg(u, .02, .12) * (u < .62) * lerp(.4, 1., seg(u, .1, .6))
        j = seg(u, .62, .66)
        w = math.sin(30 * t) * sh
        rt = 5.5 * max(0, u - .66) * 2.2
        x, y = 0, 2.2
        bu(T, t, lt, b, x, y, lerp(0, rt, j), z=.03 + .05 * abs(math.sin(11 * t)) * sh, look=(0, -.5 + .2 * sh), wide=lerp(1.0, 1.45, sh) * (1 - .6 * j), brow=lerp(.3, .9, max(sh, j)), tilt=.08 * math.sin(7 * t) * sh, nod=-.15 * j, arms=(1.75 + .4 * w, 1.75 + .4 * w), blink=9)
        a0 = rt * j
        dx, dy = .02, -.52
        p = Vector((x + dx * math.cos(a0) - dy * math.sin(a0), y + dx * math.sin(a0) + dy * math.cos(a0), .62 + .13 * w))
        E.location, E.rotation_euler = p, (.10 * w - .25 * j, .10 * w, a0)
        c.location.z = .50 if u < .62 else .50 + 9 * (u - .62)
        q = (r[:, 0] + 2.6 * t) % 1
        aa = a0 - 1.1 * q
        dx2, dy2 = 0, -.50 + .30 * q
        up = p.z + .50 + 2.1 * q - 1.5 * q * q
        s = .02 + .55 * q
        D.set(np.stack([x + dx2 * np.cos(aa) - dy2 * np.sin(aa) + s * (r[:, 1] - .5) * 1.6 + .9 * q * q * np.sin(aa), y + dy2 * np.cos(aa) + s * (r[:, 2] - .5) * 1.4 - .6 * q * q * np.cos(aa), up + s * (r[:, 3] - .5)], -1), j * (.006 + .012 * r[:, 4]))
        dolly(u, (.55, -.85, .85), (-.25, -.95, 1.00), (.0, 2.2, .85), (.0, 2.2, 1.12), 22, (.06, -.05))
        return {}
    return anim


def s_gas(S, T):
    """Gas in the molten rock: the pipe from inside: slow red porridge with small dark pearls; the camera rises with them; they grow, become balloons, squeeze each other, tear the red into rags, all fly up into the light."""
    P.air("blk35", .05)
    n, m = 90, 90
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(-6, 10, m))
    rr = 1.25 + .16 * CO.noise(2.5 * np.cos(a) + .7 * v, 2.5 * np.sin(a) + .5 * v, 3)
    wl = K.mesh("pip", np.stack([rr * np.cos(a), rr * np.sin(a), v], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("w_pip", (.085, .032, .016), .9, bump=1., bscale=6, col2=(.16, .045, .012), cscale=3))      # noqa: F841
    lv = K.pbr("w_mlt", (.60, .10, .008), .3, emit=(1, .15, 0), es=.30, coat=.6, bump=.6, bscale=5)
    lh = K.pbr("w_mlh", (.85, .30, .02), .3, emit=(1, .36, 0), es=.45, coat=.6, bump=.6, bscale=5)
    bb = K.pbr("w_bbl", (.60, .22, .03), .05, coat=1., emit=(1, .22, .0), es=.30, alpha=.45)
    r = np.random.default_rng(6).random((90, 6))
    B = [ball(bb, None, (0, 0, -30), 1) for _ in range(90)]
    r2 = np.random.default_rng(8).random((70, 6))
    G_ = []
    for i in range(70):
        o = K.prim("ico_sphere", "rag", lh if i % 5 == 0 else lv, None, loc=(0, 0, -30), subdivisions=4)
        vv = np.array([p.co for p in o.data.vertices])
        A.put(o, vv * (.8 + .5 * CO.noise(vv[:, 0] * 2 + i, vv[:, 1] * 2 + vv[:, 2] * 2, i))[:, None])
        G_.append(o)
    K.light("AREA", (0, 0, 9), 900, (1, .62, .25), 1.6, (0, 0, 0)).visible_glossy = False
    K.light("POINT", (0, -.3, -2.5), 60, (1, .30, .05), .5).visible_glossy = False

    def anim(t, lt, u):
        for i, o in enumerate(B):
            q = (r[i, 0] + .16 * t + .10 * u) % 1
            z = -3.5 + 10 * q ** 1.5
            s = .025 + .36 * q ** 2.4 * (.5 + r[i, 1])
            d = (.95 - .5 * s) * r[i, 2] ** .5
            a_ = 2 * PI * r[i, 3] + .5 * t * (r[i, 4] - .5)
            o.location, o.scale = (d * math.cos(a_), d * math.sin(a_), z), (s, s, s * (1 + .10 * math.sin(6 * t + i)))
        for i, o in enumerate(G_):
            q = (r2[i, 0] + .12 * t + .08 * u) % 1
            z = -4 + 11 * q ** 1.4
            s = lerp(.46, .10, q ** .8) * (.5 + .6 * r2[i, 1])
            d = lerp(.45, 1.0, r2[i, 2])
            a_ = 2 * PI * r2[i, 3]
            o.location, o.scale = (d * math.cos(a_), d * math.sin(a_), z), (s, s, s * (1.2 + 1.4 * q))
            o.rotation_euler = (3 * r2[i, 4] + t * q, 3 * r2[i, 5], t * .4)
        k = ease(u)
        cam((.35 * math.cos(1.2 * u), .35 * math.sin(1.2 * u) - .3, lerp(-2.6, 2.2, k)), (-.1, .15, lerp(-.8, 7, k)), 17, roll=lerp(-.2, .35, u))
        return {}
    return anim


def s_spray(S, T):
    """And he sprays his father: the mountain sneezes; an ash wave; when it is past Burghi stands there black grey from hat to wheel; the lids open: two clean eyes; he shakes: a cloud; wags the claw at the mountain."""
    M.ground("ash35", .95, M.ASCHE())
    fills(1.5)
    cn = M.Cone((1.2, 9.0, 0), 4, 160, 60, 220, 60, watt=400)
    b = M.burghi()
    gy = K.pbr("w_dsty", (.30, .25, .19), 1., bump=.6, bscale=40)
    cp = V.lathe("dcp", [(0, .222), (.10, .215), (.15, .18), (.20, .09), (.235, .028), (.36, -.002), (.425, .028), (.36, .000)], gy, None, n=80)
    cp.scale = (1.25,) * 3
    SM = M.smoke(46, 3, (.22, .18, .13))
    D = W.Dots(420, (.24, .19, .14), .05, "dst")
    r = np.random.default_rng(3).random((420, 4))
    ep = K.empty("dsh", (0, 0, 0))
    for a_, e_, s_ in ((-.24, .74, .13), (.24, .72, .12), (0, .92, .15), (-.1, .60, .10), (.15, .60, .09)):
        ball(gy, ep, (a_, -.02, e_), (s_, s_ * .8, .035))

    def anim(t, lt, u):
        br = max(0, 1 - 5 * abs(u - .10))
        cn.set(t, 3.4, 3.2, .3 + 1.2 * br, smk=1.1, sh=4, ss=.8, bs=.8 + .8 * br)
        wv = seg(u, .10, .34)
        SM(t, (lerp(1.0, -1.0, wv), lerp(7.0, .8, wv), .2), 1.6 * (0 < wv < 1), 1.8, 1.5, .4, .8)
        on = u > .24
        s = seg(u, .62, .66) * (1 - seg(u, .74, .78))
        w = math.sin(34 * t) * s
        dn = u > .72
        for o in (cp, ep):
            o.location = (0, 0, -9) if (not on or dn) else (w * .05, 2.2, 1.42 if o is cp else 0)
        q = seg(u, .62, .95)
        a = 2 * PI * r[:, 0]
        D.set(np.stack([(.3 + 1.6 * q * r[:, 1]) * np.cos(a), 2.2 + (.3 + 1.2 * q * r[:, 1]) * np.sin(a), 1.3 * r[:, 2] + .5 * q * r[:, 3] - .5 * q * q], -1), .030 * r[:, 3] * (q > 0) * (1 - q))
        wag = math.sin(9 * t) * seg(u, .80, .86)
        bu(T, t, lt, b, .05 * w, 2.2, lerp(0, -.55, seg(u, .78, .86)), z=.03, look=(.0, .05), wide=1.35, brow=lerp(.8, -.75, seg(u, .66, .8)), tilt=.12 * w, arms=(1.1, lerp(1.1, 2.5, seg(u, .78, .86)) + .35 * wag), blink=.05 if .10 < u < .42 else 9)
        dolly(u, (-.55, -.65, 1.05), (.05, -.55, 1.12), (.05, 2.4, .95), (.10, 2.4, 1.0), 22, (-.05, .05))
        return {}
    return anim


def s_throw(S, T):
    """He throws the rock up; it cools and falls: we fly with one bomb: out of the mouth, yellow, orange, red, a dark crust with cracks, it turns over the top of its bow, falls, lands in the grit, rolls, is a stone among stones."""
    P.air("aft35", .8)
    cn = M.Cone((0, 8, -3.6), 4, 420, 70, 260, 50, watt=1500)
    D = W.Dots(300, (1, .24, .02), 3., "sp2")
    r = np.random.default_rng(3).random((300, 5))
    o = K.prim("ico_sphere", "bmb", mat("w_bm0", (.03, .02, .015), .9), None, loc=(0, 0, 0), subdivisions=5)
    v = np.array([p.co for p in o.data.vertices])
    nz = CO.noise(v[:, 0] * 2.2, v[:, 1] * 2.2 + v[:, 2] * 1.7, 3)
    ck = np.exp(-(CO.noise(v[:, 0] * 3.1 + 5, v[:, 1] * 3.1 + v[:, 2] * 3.7, 13) / .10) ** 2)
    base = v * (1 + .20 * nz - .10 * ck)[:, None] * np.array((1.15, .9, .9))
    A.put(o, base)
    cr = K.pbr("w_bm1", (.030, .022, .018), .95, bump=1., bscale=9)
    o.data.materials.clear()
    o.data.materials.append(cr)
    gl = K.prim("ico_sphere", "bmg", glow("w_bmg", (1, .20, .008), 1.3), None, loc=(0, 0, 0), subdivisions=5)
    vg = v * np.array((1.15, .9, .9))
    K.light("AREA", (-3, -2.5, 3), 160, (1, .8, .5), 1.5, (0, 1.5, 0)).visible_glossy = False

    def anim(t, lt, u):
        f = u
        cn.set(t, 3.3, 3.4, .5 + .5 * math.sin(3 * t), smk=.8, sh=3.5, ss=.8, bs=1.)
        q = min(1, f / .84)
        x = lerp(-.55, .55, q)
        c = ease(seg(f, .10, .62))
        o.location = gl.location = (x * .5, 1.6, .15 + .22 * math.sin(PI * q))
        o.scale = gl.scale = (.20,) * 3
        rot = (3.4 * q, 5 * q, 1.2 * q)
        o.rotation_euler = gl.rotation_euler = rot
        A.put(o, base * lerp(.80, 1.0, c))
        A.put(gl, vg * lerp(1.06, .925, c))
        q2 = (r[:, 0] + 1.6 * t) % 1
        D.set(np.stack([x * .5 + .5 * (r[:, 1] - .5) * q2, 1.7 + .5 * (r[:, 2] - .5) * q2, .15 + (.6 - 1.2 * q) * q2 * -1.4 + .2 * (r[:, 3] - .5)], -1), .010 * r[:, 4] * (1 - q2) * (1 - .8 * c))
        cam((lerp(-.35, .30, u), .05, .15 + .1 * math.sin(3 * u)), (x * .5, 1.6, lerp(.42, .02, q)), 23, roll=lerp(-.45, .50, u))
        return {}
    return anim


def s_stone(S, T):
    """Stone on stone until it is a mountain: a glass box cut through the cone: layer after layer, rust, black, ochre, brown, lies down over the first small heap like blankets; the pipe glows in the middle."""
    M.ground("aft35", .95)
    fills()
    C4 = ((.050, .032, .024), (.30, .100, .028), (.14, .075, .040), (.42, .22, .065), (.085, .045, .028), (.36, .13, .035), (.050, .032, .024), (.26, .15, .07))
    N, n, m = 8, 90, 40
    a, q = np.meshgrid(np.linspace(0, PI, n), np.linspace(0, 1, m))
    LY = [K.mesh("lyr", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("w_l%d" % i, C4[i], .95, bump=1., bscale=14, col2=tuple(1.6 * c for c in C4[i]), cscale=6)) for i in range(N)]
    FC = [K.mesh("fcl", np.zeros((60 * 2, 3)), OK.grid(60, 2), K.pbr("w_l%d" % i, C4[i], .95, bump=1., bscale=14)) for i in range(N)]
    pp = K.mesh("pps", [(-.09, 0, 0), (.09, 0, 0), (.09, 0, 1), (-.09, 0, 1)], [(0, 1, 2, 3)], glow("w_pps", (1, .16, .006), .6))
    pp.location = (0, 4.77, -.1)
    D = W.Dots(500, (1, .28, .02), 3., "bmb")
    r = np.random.default_rng(3).random((500, 5))
    SM = M.smoke(30, 3, (.10, .078, .060))
    lp = K.light("POINT", (0, 4.4, 3), 80, (1, .34, .06), .3)
    lp.visible_glossy = False
    z = M.ziad((-1.55, 3.1, 0), .55)
    nz = CO.noise(3 * np.cos(a) + 3 * q, 3 * np.sin(a) + 5 * q, 3)
    xs = np.linspace(-1, 1, 60)

    def anim(t, lt, u):
        k = seg(u, .02, .86) * N
        top = 0
        for i in range(N):
            f = ease(max(0, min(1, k - i)))
            h, R = (.36 + .36 * (i + f - 1)) * (f > 0), (.55 + .36 * (i + f - 1))
            top = max(top, h)
            zz = h * (1 - q) ** 1.05 * (1 + .05 * nz) - .10 * h * np.exp(-(q / .07) ** 2)
            rr = lerp(.12, R, q)
            A.put(LY[i], np.stack([rr * np.cos(a), 4.8 + .01 * i + rr * np.sin(a), zz - (0 if f > 0 else 9)], -1).reshape(-1, 3))
            pr = np.maximum(h * (1 - np.clip((np.abs(xs) * R - .12) / (R - .12), 0, 1)) ** 1.05, 0)
            A.put(FC[i], np.stack([np.stack([xs * R, xs * 0 + 4.80 + .003 * i, xs * 0 - (0 if f > 0 else 9)], -1), np.stack([xs * R, xs * 0 + 4.80 + .003 * i, pr - (0 if f > 0 else 9)], -1)]).reshape(-1, 3))
        pp.scale.z = top * .93 + .1
        g = (r[:, 0] + .9 * t) % 1
        an = 2 * PI * r[:, 1]
        v = (.2 + .9 * r[:, 2]) * (.4 + .36 * k)
        D.set(np.stack([v * g * np.cos(an), 4.8 + v * g * np.sin(an) * .7, np.maximum(.03, top + 3.6 * g * (1 - g) * (.4 + r[:, 3]) - top * g * g)], -1), (.010 + .016 * r[:, 4]) * (1 - .5 * g))
        SM(t, (0, 4.8, top * .9), .8, 2.6, .8, .22, .5)
        lp.location.z = top + .2
        zi(T, t, z, (.42, -.30, lerp(.9, 1.6, u), 1.2, .1), RL, 1, yaw=.40, pitch=-.05 - .1 * u, brows=.5, blink=lt - 1.)
        dolly(u, (-.75, -.95, .90), (.45, -1.0, 1.25), (-.10, 4.6, .85), (-.05, 4.6, 1.45), 21, (-.05, .05))
        return {}
    return anim


def s_heap(S, T):
    """My son is a heap of gravel: Burghi with bucket and spade in a small pit makes heaps like at the beach, puts a flag on it, stands back, compares with the big one behind; one more spoon: it slides; the same slope."""
    M.ground("aft35", .95, M.ASCHE())
    fills(1.3)
    cn = M.Cone((1.3, 11.0, 0), 4, 160, 60, 200, 60, watt=500)
    b = M.burghi()
    n = 90
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 50))
    nz = CO.noise(4 * np.cos(a) + 4 * q, 4 * np.sin(a) + 5 * q, 7)
    H = K.mesh("hpl", np.zeros((n * 50, 3)), OK.grid(n, 50), K.pbr("w_grv", (.040, .028, .022), .95, bump=1., bscale=60, col2=(.10, .060, .038), cscale=30))
    D = W.Dots(500, (.075, .048, .034), .02, "grt")
    r = np.random.default_rng(3).random((500, 5))
    bk = V.lathe("bkt", [(0, 0), (.10, 0), (.14, .22), (.15, .225), (.13, .21), (.09, .015), (0, .012)], U.TERRA(), None, n=60)
    ms = K.mesh("flg", [(0, 0, .30), (.14, 0, .26), (0, 0, .20)], [(0, 1, 2)], U.SAFF(), None, smooth=False)
    pl = cyl(O.WOOD(1), None, (0, 0, 0), .006, .34)

    def anim(t, lt, u):
        cn.set(t, 5.0, 4.8, .5 + .5 * math.sin(3 * t), smk=1., sh=4.5, ss=1., sw=1.5, bs=.8)
        k = ease(seg(u, .0, .62))
        h = .16 + .34 * k
        R = h * 1.12
        A.put(H, np.stack([.52 + R * q * np.cos(a) * (1 + .05 * nz), 1.85 + R * q * np.sin(a) * (1 + .05 * nz), h * (1 - q) ** 1.02 * (1 + .06 * nz)], -1).reshape(-1, 3))
        pr = u < .62
        w = .06 * math.sin(6 * t)
        bk.location, bk.rotation_euler = ((.36 + w, 1.80, h + .30), (0, 2.1, 0)) if pr else ((1.05, 2.0, 0), (0, 0, 0))
        g = (r[:, 0] + 1.6 * t) % 1
        an = 2 * PI * r[:, 1]
        fl = g < .4
        d = np.where(fl, .02, R * (g - .4) / .6)
        D.set(np.stack([.52 + d * np.cos(an) + .03 * (r[:, 2] - .5), 1.85 + d * np.sin(an), np.where(fl, h + .26 * (1 - g / .4), h * (1 - (g - .4) / .6) + .012)], -1), (.006 + .008 * r[:, 3]) * pr)
        f = seg(u, .66, .72)
        pl.location = (.52, 1.85, h + .8 * (1 - f) + .14 if f > 0 else -9)
        ms.location, ms.rotation_euler = (.52, 1.85, pl.location.z - .02), (0, 0, .2 * math.sin(8 * t))
        bu(T, t, lt, b, -.25, 2.3, lerp(-.30, -.55, k), z=.03, look=(.55, lerp(-.55, .35, seg(u, .74, .84))), wide=1.1 + .2 * (u > .74), brow=lerp(.3, .85, seg(u, .72, .84)), tilt=.05 * math.sin(5 * t), arms=(1.3, 1.9 if pr else 1.4), blink=lt - 1.3)
        dolly(u, (-.45, -.55, .85), (.35, -.90, .80), (.20, 2.2, .72), (.25, 2.6, .95), 22, (-.05, .05))
        return {}
    return anim


def s_cover(S, T):
    """It covered the whole field, and Dionisio's hole too: from above, evening: rows of maize, in the middle the old hole; the black foot of the mountain comes over the rows like a tide of grit; the hole takes it, fills... is gone."""
    M.ground("aft35", 1., furrow=.05, pits=((0, 3.0, .62, .5),))
    fills()
    G_ = [(M.maize((-3.2 + .8 * i, 1.9 + .75 * j, 0), 1.0, i + 9 * j), i, j) for i in range(9) for j in range(4) if not (abs(-3.2 + .8 * i) < .9 and j in (1, 2))]
    n, m = 120, 70
    a, b_ = np.meshgrid(np.linspace(-6, 6, n), np.linspace(0, 1, m))
    nz, n2 = CO.noise(a * .8, b_ * 5, 4), CO.noise(a * 4, b_ * 24, 6)
    gm = K.pbr("w_grv", (.040, .028, .022), .95, bump=1., bscale=60, col2=(.10, .060, .038), cscale=30)
    F = K.mesh("tid", np.zeros((n * m, 3)), OK.grid(n, m), gm)
    pl = cyl(gm, None, (0, 3.0, -.9), .64, .02)
    D = W.Dots(900, (.085, .050, .034), .02, "grt")
    r = np.random.default_rng(3).random((900, 5))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .92))
        y0 = lerp(6.8, .9, k)
        yy = y0 + .28 * nz + 9 * b_ + .10 * a ** 2 * .3
        z = 2.9 * b_ ** .95 + .12 * np.clip(b_ * 14, 0, 1) - .02 + .03 * n2 * np.clip(b_ * 30, 0, 1)
        A.put(F, np.stack([a, yy, z], -1).reshape(-1, 3))
        pl.location.z = lerp(-.50, .02, seg(u, .45, .72))
        for e, i, j in G_:
            d = y0 + .03 * e.location.x ** 2 - e.location.y
            q = max(0, min(1, (.35 - d) / .6))
            e.rotation_euler = (1.35 * q, .2 * q * math.sin(i), 0)
            e.location.z = -.25 * q
        g = (r[:, 0] + 1.1 * t) % 1
        x = -4 + 8 * r[:, 1]
        D.set(np.stack([x, y0 + .03 * x * x + 1.6 * (1 - g) * r[:, 2] - .15 * g, .10 + .52 * (1 - g) * r[:, 2] + .05 * np.abs(np.sin(9 * g))], -1), .010 + .024 * r[:, 3] ** 2)
        dolly(u, (.85, -.6, 2.9), (-.35, -1.1, 2.2), (.0, 3.0, .15), (.0, 3.2, .35), 23, (.07, -.05))
        return {}
    return anim


def s_full(S, T):
    """At last this hole is full: night: Burghi pats the black grit where the hole was, presses the ear on it: far below a content burp; one ring of dust jumps up; he nods like a grandmother."""
    M.ground("nit35", 1., M.ASCHE())
    fills(1.1)
    K.light("AREA", (2.4, 6, 2.4), 190, (1, .36, .08), 1.6, (0, 2.4, .6)).visible_glossy = False
    cn = M.Cone((1.8, 13.0, 0), 4, 160, 60, 200, 60, watt=600)
    b = M.burghi()
    sp = P.spoon()
    D = W.Dots(300, (.28, .20, .13), .05, "dst")
    r = np.random.default_rng(3).random((300, 4))

    def anim(t, lt, u):
        cn.set(t, 5.0, 4.8, .5 + .5 * math.sin(3 * t), smk=1., sh=4.5, ss=1., sw=1.5, bs=.9)
        e = ease(seg(u, .30, .44)) * (1 - ease(seg(u, .66, .80)))
        pf = seg(u, .54, .80)
        pt = abs(math.sin(8 * t)) * (u < .3)
        bu(T, t, lt, b, .10, 2.2, .15, z=.03 + .05 * math.sin(PI * min(1, pf * 3)), look=(-.4, -.7 + .7 * e), wide=lerp(.95, 1.4, (0 < pf < 1)), brow=.5, tilt=-.42 * e, nod=.18 * e + .10 * abs(math.sin(6 * t)) * (u > .8), arms=(1.2 + .3 * pt, 1.1 + .4 * pt), blink=lt - .9)
        sp.location, sp.rotation_euler = (-.75, 1.8, .10), (0, -.35, .4)
        a = 2 * PI * r[:, 0]
        R = .25 + 1.2 * pf ** .6
        D.set(np.stack([-.35 + R * np.cos(a), 1.7 + .7 * R * np.sin(a), .04 + .5 * r[:, 1] * math.sin(PI * pf)], -1), .022 * r[:, 2] * (0 < pf < 1) * (1 - pf))
        dolly(u, (-.85, -.55, .85), (.05, -.45, .95), (.0, 2.2, .72), (.05, 2.4, .85), 22, (-.05, .05))
        return {}
    return anim
