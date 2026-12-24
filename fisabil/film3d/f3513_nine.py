"""FILM 35, scene 13: nine years.

Lines: 0 Z after nine years he blew one last breath... then he fell silent | 1 B he is asleep. he will wake up in a little while | 2 Z he will not wake, Burghi. this kind erupts once in its life | 3 B once?! and no second time? | 4 Z when the stone cools in its way, the door is shut | 5 B he was little... nine years... | 6 Z and he is four hundred metres tall and more | 7 B I did not even teach him to say: Burghi | 8 Z but he taught us how mountains are born"""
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Phys.org"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_last)), dict(t0=w(1) - .3, f=live(s_asleep)), dict(t0=w(2) - .3, f=live(s_once)), dict(t0=w(3) - .3, f=live(s_second)),
            dict(t0=w(4) - .3, f=live(s_door)), dict(t0=w(5) - .3, f=live(s_little)), dict(t0=w(6) - .3, f=live(s_tall)), dict(t0=w(7) - .3, f=live(s_teach)),
            dict(t0=w(8) - .3, f=live(s_taught))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


def s_last(S, T):
    """After nine years one last breath: the mountain takes air (the whole flank widens), lets go one single round ring of smoke; it rises over the whole sky, grows, thins; the red in the mouth goes out like a coal."""
    M.ground("aft35", .95, M.ASCHE())
    fills()
    cn = M.Cone((0, 11.0, 0), 4, 220, 70, 260, 0, watt=500)
    rg = K.pbr("w_rsm", (.20, .16, .12), .95)
    r = np.random.default_rng(3).random((46, 4))
    B_ = []
    for i in range(46):
        o = K.prim("ico_sphere", "rgb", rg, None, loc=(0, 0, -30), subdivisions=3)
        v = np.array([p.co for p in o.data.vertices])
        A.put(o, v * (1 + .22 * CO.noise(v[:, 0] * 1.7 + i, v[:, 1] * 1.7 + v[:, 2] * 1.7, 3))[:, None])
        B_.append(o)

    def anim(t, lt, u):
        i_ = ease(seg(u, .02, .26))
        o_ = seg(u, .28, .34)
        out = ease(seg(u, .40, .70))
        w = 1 + .05 * i_ - .05 * ease(seg(u, .27, .34))
        cn.set(t, 4.4 * (1 + .03 * i_ - .03 * o_), 4.4 * w, .4 + .8 * i_ - 1.1 * out, smk=0, bs=(1. - out) * .8, fl=max(0, 1 - out))
        cn.lv.scale = tuple(v * (1 - .97 * out) for v in cn.lv.scale)
        q = seg(u, .28, 1.)
        R = .55 + 2.0 * q ** .7
        for j, o in enumerate(B_):
            a = 2 * PI * j / 46
            s = (.30 + .12 * r[j, 0]) * (1 - .55 * q)
            o.location = (R * math.cos(a), 11 + R * math.sin(a) * .9, 4.0 + 2.6 * q ** .8 + .08 * math.sin(3 * a + t))
            o.scale = (s,) * 3 if q > 0 else (1e-4,) * 3
            o.rotation_euler = (t + j, .5 * t, j)
        dolly(u, (-.9, -2.0, .85), (.35, -2.6, 1.25), (.0, 6, 1.85), (.0, 6, 2.35), 21, (-.04, .04))
        return {}
    return anim


def s_asleep(S, T):
    """He is asleep: Burghi tucks the checked blanket of the cradle over a black stone at the foot of the mountain, claw at the mouth to us: psst; goes on the... rolls backwards on tip toe."""
    M.ground("aft35", .8, M.ASCHE())
    fills(1.4)
    cn = M.Cone((.6, 11.0, 0), 4, 200, 60, 0, 0, watt=0)
    b = M.burghi()
    n = 46
    a, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    BK = [K.mesh("blk", np.zeros((n * n, 3)), OK.grid(n, n), None) for _ in range(1)]
    bl = BK[0]
    ms = (U.SAFF(), U.TERRA(), M.Y_G())
    for m in ms:
        bl.data.materials.append(m)
    for i, p in enumerate(bl.data.polygons):
        x_, y_ = (i % (n - 1)) // 8, (i // (n - 1)) // 8
        p.material_index = (x_ + y_) % 3
    rk = K.prim("ico_sphere", "rok", K.pbr("w_blk", (.022, .017, .014), .95, bump=1., bscale=7, col2=(.060, .042, .032), cscale=3), None, loc=(.42, 1.85, .16), scale=(.34, .28, .24), subdivisions=4)        # noqa: F841

    def anim(t, lt, u):
        cn.set(t, 4.6, 4.6, 0, bombs=0, smk=0, fl=0)
        k = ease(seg(u, .02, .30))
        x, y = .42 + .52 * a, 1.80 + .46 * v
        d = np.sqrt(((x - .42) / .40) ** 2 + ((y - 1.85) / .34) ** 2)
        z = .03 + .40 * np.clip(1 - d ** 2.4, 0, 1) ** .55 + .02 * np.sin(9 * a + 3 * v)
        z = z + (1 - k) * (.75 + .10 * np.sin(4 * a + 5 * t)) * np.clip(.5 - v * .5, 0, 1)
        A.put(bl, np.stack([x, y + .1 * (1 - k), z], -1).reshape(-1, 3))
        p = ease(seg(u, .42, .52))
        g = seg(u, .62, 1.)
        st = abs(math.sin(9 * t)) * (g > 0) * (g < 1)
        yw = lerp(.45, -.02, p)
        bu(T, t, lt, b, -.42 - .45 * g, 2.1 + .5 * g, yw, z=.03 + .05 * st, look=(lerp(.5, 0, p), lerp(-.6, .05, p)), wide=.95, brow=.75, nod=.12 * (1 - p), tilt=.05 * math.sin(9 * t) * (g > 0), arms=(lerp(1.4, 2.35, p), lerp(1.7, 1.1, p)), blink=lt - 1.)
        dolly(u, (.55, -.65, 1.05), (-.10, -.65, .95), (.05, 2.2, .72), (-.05, 2.4, .80), 22, (.05, -.04))
        return {}
    return anim


def s_once(S, T):
    """This kind erupts once in its life: Ziad holds one match; strikes it: a flame as big as a hand; it burns down, bends; behind, in the same moment, the same picture small on the dark slope; out; one thread of smoke."""
    M.ground("nit35", .75, M.ASCHE())
    fills(.9)
    z = M.ziad((-.05, 2.35, 0), .05)
    mt = K.empty("mtc", (0, 0, 0))
    wd = K.pbr("w_mtc", (.62, .40, .17), .8)
    bn = mat("w_brn", (.018, .013, .010), .95)
    N = 14
    SG = [box(wd, mt, (0, 0, .024 * i), (.016, .016, .025), bevel=0) for i in range(N)]
    hd = ball(U.TERRA(), mt, (0, 0, .024 * N), (.016, .016, .022))
    fl = [V.lathe("flm", [(0, 0), (.05, .03), (.075, .10), (.055, .21), (.02, .33), (0, .42)], glow("w_fm%d" % i, ((1, .30, 0), (1, .58, .02))[i], (.6, 1.1)[i]), None, n=30) for i in range(2)]
    lp = K.light("POINT", (.2, 1.6, 1.4), 0, (1, .56, .18), .08)
    lp.visible_glossy = False
    SM = M.smoke(18, 3, (.42, .35, .26))

    def anim(t, lt, u):
        on = seg(u, .12, .15)
        bd = seg(u, .20, .74)
        off = seg(u, .74, .78)
        base = Vector((.26, 1.86, 1.20))
        mt.location, mt.rotation_euler = base, (0, .10, 0)
        k = bd * N
        for i, o in enumerate(SG):
            j = N - 1 - i
            b_ = k > j
            o.data.materials[0] = bn if b_ else wd
            q = max(0, k - j) / N
            o.location.x = .06 * q ** 2 * (1 if b_ else 0)
        hd.location.x = SG[-1].location.x
        hd.data.materials[0] = bn if k > .3 else U.TERRA()
        zf = .024 * (N - k)
        f = on * (1 - off)
        w = .06 * math.sin(11 * t) + .03 * math.sin(23 * t)
        for i, o in enumerate(fl):
            s = .72 * f * (1.0, .55)[i] * lerp(1.15, .75, bd)
            o.location = base + Vector((.10 * zf, -.02 * i, zf - .03))
            o.scale, o.rotation_euler = (s * .75 + 1e-5, s * .75 + 1e-5, s * (1 + .10 * math.sin(17 * t)) + 1e-5), (0, w, 0)
        lp.location, lp.data.energy = base + Vector((0, -.22, zf + .15)), 16 * f * (1 + .15 * math.sin(19 * t))
        SM(t, tuple(base + Vector((.05, 0, .06))), .8 * seg(u, .78, .84), .9, .10, .45, .05)
        zi(T, t, z, (.32, -.46, 1.16, .3, .2), RR, 1, yaw=.18, pitch=.12 + .06 * bd, brows=.55, blink=lt - .7)
        dolly(u, (-.50, -.25, 1.28), (.18, .10, 1.32), (.10, 2.2, 1.32), (.14, 2.2, 1.38), 23, (-.04, .03))
        return {}
    return anim


def s_second(S, T):
    """Once?! and no second time? Burghi climbs the slope on all... with the measuring stick, bends over the crater, calls down; the camera is inside, looks up at him: a round sky, a hat, two eyes; grit trickles."""
    P.air("aft35", .7)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 120), np.linspace(0, 1, 70))
    nz = CO.noise(3 * np.cos(a) + 3 * q, 3 * np.sin(a) + 5 * q, 3)
    rr = (.75 + 1.3 * (1 - q) ** 1.3) * (1 + .13 * nz)
    K.mesh("crt", np.stack([rr * np.cos(a), 2.3 + rr * np.sin(a), -2.6 + 2.6 * (1 - q)], -1).reshape(-1, 3), OK.grid(120, 70), K.pbr("w_crt", (.090, .050, .032), .95, bump=1., bscale=8, col2=(.21, .085, .034), cscale=3))
    b = M.burghi()
    D = W.Dots(200, (.16, .105, .070), .05, "grt")
    r = np.random.default_rng(3).random((200, 4))
    K.light("AREA", (-.8, 1.6, -2.2), 34, (1, .78, .45), .7, (0, 3.6, .8)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .0, .24))
        w = math.sin(3 * t)
        bu(T, t, lt, b, .05, lerp(5.2, 4.42, k), .03 * w, z=-.02, look=(.35 * w, -.85), wide=1.45, brow=.95, nod=.42 * k, tilt=.10 * w, arms=(1.9, 1.9), blink=lt - 1.)
        g = (r[:, 0] + .5 * t) % 1
        a_ = 2 * PI * r[:, 1]
        R = lerp(1.7, .7, g ** .5)
        D.set(np.stack([R * np.cos(a_), 2.3 + R * np.sin(a_), -.25 - 2.4 * g ** 1.5], -1), .008 + .020 * r[:, 3])
        cam((lerp(.25, -.20, u), 1.75, lerp(-2.25, -1.75, u)), (.02, 4.1, lerp(.55, .75, u)), 21, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_door(S, T):
    """The stone cools in its way: the ground cut open once more: the glowing finger; from above it goes dark, bit by bit, down and down; the last orange point deep below; a small stone rolls before it like a door."""
    P.air("nit35", .55)
    DP = M.Deep(5., 3., 2, 0, 1.3)
    hc = K.mesh("cnt", [(-1.6, 3.0, 0), (1.6, 3.0, 0), (.24, 3.0, 1.15), (-.24, 3.0, 1.15)], [(0, 1, 2, 3)], K.pbr("w_con", (.030, .022, .018), .95, bump=.9, bscale=18, col2=(.085, .052, .034), cscale=4))        # noqa: F841
    pl = K.mesh("plg", np.zeros((26 * 12, 3)), OK.grid(12, 26), K.pbr("w_plg2", (.075, .052, .040), .9, bump=1., bscale=12, col2=(.13, .080, .050), cscale=5))
    K.light("AREA", (-1.6, -.6, .8), 60, (.75, 1, .78), 1.2, (0, 3, -1)).visible_glossy = False
    rk = K.prim("ico_sphere", "rok", K.pbr("w_blk2", (.11, .075, .052), .95, bump=1., bscale=7), None, loc=(0, 0, -30), scale=(.30, .10, .30), subdivisions=3)

    def anim(t, lt, u):
        k = lerp(1., .22, ease(seg(u, .06, .78)))
        tp = DP.set(t, k, .17)
        s = np.arange(26) / 25
        c = np.linspace(0, 2 * PI, 12)
        r = .19 * np.clip((s - k + .03) * 9, 0, 1) ** .6 * (1.35 - .6 * s)
        Q = np.where((s >= k)[:, None], DP.P, tp)
        A.put(pl, np.stack([Q[:, None, 0] + r[:, None] * np.cos(c), Q[:, None, 1] - .04 + r[:, None] * .6 * np.sin(c), Q[:, None, 2] + 0 * c], -1).reshape(-1, 3))
        g = ease(seg(u, .78, .92))
        rk.location, rk.rotation_euler = (tp[0] + .95 * (1 - g), 2.80, tp[2] + .05), (0, -3.2 * g, 0)
        dolly(ease(seg(u, .05, .85)), (-.35, -1.35, .15), (.10, -.35, -3.0), (.0, 3, -.10), (.05, 3, -3.45), 22, (-.05, .04))
        return {}
    return anim


def s_little(S, T):
    """He was little... nine years: evening; the measuring stick stands beside a cake of black ash with nine candles; Burghi before it; the candles burn; he wants to blow; the wind is quicker: one after the other."""
    M.ground("nit35", .8, M.ASCHE())
    fills(.9)
    cn = M.Cone((-1.3, 11.0, 0), 4, 160, 50, 0, 0, watt=0)
    M.stick((1.05, 2.45, 0), 1.35)
    box(O.WOOD(1), None, (.34, 1.75, .24), (.62, .46, .48), bevel=.02)
    V.lathe("cke", [(0, .22), (.10, .22), (.20, .17), (.24, .02), (.24, 0), (0, 0)], K.pbr("w_grv", (.040, .028, .022), .95, bump=1., bscale=60, col2=(.10, .060, .038), cscale=30), None, n=80).location = (.34, 1.75, .48)
    CD = []
    for i in range(9):
        a = 2 * PI * i / 9
        x, y = .34 + .135 * math.cos(a), 1.75 + .115 * math.sin(a)
        cyl((U.SAFF(), M.CREAM(), U.TERRA())[i % 3], None, (x, y, .72), .011, .14)
        CD.append((V.lathe("cfl", [(0, 0), (.012, .01), (.016, .03), (.006, .06), (0, .075)], glow("w_cfl", (1, .50, .04), 3.), None, n=16), (x, y, .795)))
    lp = K.light("POINT", (.34, 1.62, .98), 0, (1, .60, .20), .1)
    lp.visible_glossy = False
    SM = [M.smoke(5, 20 + i, (.42, .35, .26)) for i in range(3)]
    b = M.burghi()

    def anim(t, lt, u):
        cn.set(t, 4.4, 4.4, 0, bombs=0, smk=0, fl=0)
        n = 0
        for i, (o, p) in enumerate(CD):
            of = seg(u, .50 + .035 * i, .52 + .035 * i)
            n += 1 - of
            w = .25 * math.sin(9 * t + i) + .9 * seg(u, .44, .50)
            o.location = p
            o.scale, o.rotation_euler = ((1 - of) + 1e-5, (1 - of) + 1e-5, (1 - of) * (1 + .15 * math.sin(15 * t + i)) + 1e-5), (0, w, 0)
        lp.data.energy = 1.1 * n * (1 + .08 * math.sin(17 * t))
        for i, s_ in enumerate(SM):
            s_(t, CD[3 * i][1], .8 * seg(u, .56 + .1 * i, .62 + .1 * i), .5, .06, .5, .035)
        k = ease(seg(u, .22, .42))
        e = ease(seg(u, .70, .85))
        bu(T, t, lt, b, -.42, 2.15, .55, z=.0, look=(.45, lerp(-.25, -.55, e)), wide=lerp(1.0, .9, e), brow=.95, nod=.10 * k + .06 * e, tilt=.08 + .06 * e, arms=(1.2, 1.4), blink=lt - 1.2)
        dolly(u, (-.35, -.50, 1.05), (.15, -.20, 1.10), (.02, 2.1, .85), (.05, 2.1, .88), 22, (-.04, .03))
        return {}
    return anim


def s_tall(S, T):
    """Four hundred metres and more: the camera begins at Burghi's wheel and climbs, climbs along the still flank; a bird; the rim; higher; the sun sits exactly on the top like the point on an i."""
    M.ground("aft35", 1., M.ASCHE())
    fills()
    cn = M.Cone((.2, 15.0, 0), 4, 300, 90, 0, 0, watt=0)
    cn.o.data.materials[0] = K.pbr("w_cn3", (.080, .050, .034), .95, bump=1., bscale=18, col2=(.19, .10, .050), cscale=3)
    sn = ball(glow("w_sun35", (1, .60, .12), .8), None, (.2, 34, 14.6), 1.35)                 # noqa: F841
    K.light("AREA", (-6, 6, 9), 1500, (1, .72, .36), 3., (0, 14, 3)).visible_glossy = False
    b = M.burghi()
    z = M.ziad((-.62, 2.7, 0), PI)
    CW = [M.crow(None, (0, 0, 0), 0, 1.4) for _ in range(3)]

    def anim(t, lt, u):
        cn.set(t, 6.4, 6.4, 0, bombs=0, smk=0, fl=0)
        zi(T, t, z, RL, RR, 1, yaw=-.1, pitch=-.25, blink=lt - .8)
        bu(T, t, lt, b, .42, 2.7, PI + .1, z=0, look=(0, .6), wide=1., brow=.7, nod=-.22, arms=(1., 1.), blink=9)
        for i, (e, h) in enumerate(CW):
            a = 1.1 * t + 2.1 * i
            e.location, e.rotation_euler = (.2 + 2.6 * math.cos(a), 11.5 + 1.6 * math.sin(a), 5.6 + .4 * i), (.3 * math.sin(17 * t + i), .6 * math.sin(14 * t + i), a + PI)
        k = ease(seg(u, .04, .92))
        cam((lerp(.35, -.10, k), lerp(-.5, -2.6, k), lerp(.55, 2.6, k)), (lerp(.05, .18, k), 9, lerp(1.0, 4.9, k)), lerp(22, 24, k), roll=lerp(.05, 0, k))
        return {}
    return anim


def s_teach(S, T):
    """I did not even teach him to say Burghi: Burghi lays the ear on the black slope, speaks the word into a crack with a paper horn; waits; ear again; only the wind; the horn sinks."""
    M.ground("nit35", .85, M.ASCHE())
    fills(1.1)
    K.light("AREA", (2.6, 4.6, 2.4), 90, (1, .56, .22), 1.2, (0, 2.2, .9)).visible_glossy = False
    n, m = 90, 60
    a, q = np.meshgrid(np.linspace(1.0, 4.4, n), np.linspace(0, 6, m))
    K.mesh("flk", np.stack([a + .05 * CO.noise(a * 2, q * 2, 3), 1.0 + q, (a - 1.0) * 1.15 + .10 * CO.noise(a * 1.6, q * 1.6, 5) - .05], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("w_flk", (.060, .042, .032), .95, bump=1., bscale=12, col2=(.15, .085, .050), cscale=3))
    b = M.burghi()
    hn = V.lathe("hrn", [(.030, 0), (.036, .10), (.07, .24), (.13, .34), (.135, .34), (.075, .235), (.042, .10), (.036, 0)], M.CREAM(), None, n=60)

    def anim(t, lt, u):
        c = ease(seg(u, .03, .10)) - ease(seg(u, .50, .58))
        e = ease(seg(u, .58, .66)) - .6 * ease(seg(u, .88, .98))
        bu(T, t, lt, b, .30, 2.15, .75, z=.0, look=(.4 * c, lerp(.1, -.35, seg(u, .85, .95))), wide=1.0 + .25 * e, brow=.92, nod=.05, tilt=-.10 - .32 * e, arms=(1.1, lerp(1.2, 1.95, max(c, 0))), blink=lt - 1.)
        k = max(0, c)
        hn.location = (lerp(.78, .74, k), 1.78, lerp(.55, 1.06, k))
        hn.rotation_euler = (.35, lerp(2.2, 1.45, k) + .04 * math.sin(30 * t) * T.amp(t, "B") * k, .35)
        dolly(u, (-.55, -.45, 1.10), (.05, -.25, 1.12), (.42, 2.2, .90), (.50, 2.2, .95), 22, (-.04, .04))
        return {}
    return anim


def s_taught(S, T):
    """But he taught us how mountains are born: the album: the pages turn by themselves, every page a picture that lives in the paper: crack, cone, house, tower, dog; the last page: the mountain and one small robot; the cover shuts."""
    P.air("aft35", .55)
    K.light("AREA", (-1.0, .4, 2.4), 34, (1, .86, .58), .7, (0, 1.7, .7)).visible_glossy = False
    K.light("AREA", (1.8, 3.0, 1.6), 40, (1, .60, .22), .8, (0, 1.7, .7)).visible_glossy = False
    box(O.WOOD(1), None, (0, 1.75, .60), (3.4, 2.2, .06), bevel=.01)
    al, ld = M.album(None, 2.3, 1.)
    al.location = (.02, 1.62, .635)
    dk, rd, gr, gy, sk = mat("w_dd1", (.045, .032, .025), .8), mat("w_dd2", (.80, .22, .012), .7), mat("w_dd3", (.14, .22, .06), .8), mat("w_dd4", (.40, .21, .08), .8), mat("w_dd5", (.05, .26, .22), .8)

    def pic(par, i, sgn=1):
        """Picture i lies flat on a page that spans x 0..2*.385."""
        E = K.empty("pic", (.385 * sgn, 0, .0035), par)

        def f(V_, m, h):
            K.mesh("pfl", [(x, y, .0008 * h) for x, y in V_], [tuple(range(len(V_)))], m, E, smooth=False)
        f([(-.31, -.30), (.31, -.30), (.31, .33), (-.31, .33)], sk, 1)
        f([(-.31, -.30), (.31, -.30), (.31, -.10), (-.31, -.10)], (gr, gr, gy, dk, dk, gr)[i], 2)
        cone = lambda w, h, x=0.: [(x - w, -.12), (x + w, -.12), (x + .04, -.12 + h), (x - .04, -.12 + h)]                    # noqa: E731
        if i == 0:
            f([(-.22, -.22), (-.05, -.17), (.08, -.22), (.24, -.16), (.24, -.19), (.08, -.25), (-.05, -.20), (-.22, -.25)], rd, 3)
        elif i == 1:
            f(cone(.13, .14), dk, 3)
            f([(-.03, .02), (.03, .02), (.05, .12), (0, .20), (-.05, .12)], rd, 4)
        elif i == 2:
            f(cone(.26, .36, .06), dk, 3)
            f([(-.27, -.16), (-.10, -.16), (-.10, -.04), (-.27, -.04)], gy, 4)
            f([(-.30, -.04), (-.07, -.04), (-.185, .05)], rd, 5)
        elif i == 3:
            f([(-.06, -.14), (.06, -.14), (.06, .16), (-.06, .16)], gy, 3)
            f([(-.07, .16), (.07, .16), (0, .27)], rd, 4)
            f([(-.31, -.14), (-.20, -.05), (-.06, -.09), (.08, -.04), (.22, -.08), (.31, -.03), (.31, -.16), (-.31, -.16)], dk, 5)
        elif i == 4:
            f([(.16 * math.cos(q), -.12 + .10 * math.sin(q)) for q in np.linspace(0, PI, 20)], gy, 3)
            f([(-.17 + .07 * math.cos(q), -.09 + .06 * math.sin(q)) for q in np.linspace(0, 2 * PI, 20)[:-1]], gy, 4)
        else:
            f(cone(.27, .36, .03), dk, 3)
            f([(-.20 + .035 * math.cos(q), -.06 + .035 * math.sin(q)) for q in np.linspace(0, 2 * PI, 20)[:-1]], U.SAFF(), 4)
            f([(-.225, -.19), (-.175, -.19), (-.175, -.09), (-.225, -.09)], rd, 5)
        return E
    PG = []
    for i in range(5):
        h = K.empty("pgh", (-.375, 1.62, .752 + .004 * (5 - i)))
        box(M.CREAM(), h, (.385, 0, 0), (.765, 1.0, .003), bevel=0)
        pic(h, i)
        PG.append(h)
    e6 = K.empty("lst", (-.375, 1.62, .752))
    pic(e6, 5)

    def anim(t, lt, u):
        for i, h in enumerate(PG):
            q = ease(seg(u, .06 + .125 * i, .06 + .125 * i + .11))
            h.rotation_euler.y = -PI * q * .985
            h.location.z = lerp(.752 + .004 * (5 - i), .742 + .004 * i, q)
        dolly(u, (.55, .20, 1.95), (.02, .55, 1.72), (.0, 1.66, .74), (.05, 1.66, .74), 23, (.07, -.03))
        return {}
    return anim
