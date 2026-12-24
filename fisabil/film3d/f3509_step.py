"""FILM 35, scene 9: the first step.

Lines: 0 B Ziad! Ziad! my son has walked! he made his first step! | 1 Z this is not a step. this is lava | 2 B and where is he going? | 3 Z to the houses of the village | 4 B no! Pariku! stop at once! I told you: stop! | 5 Z it was slow... so the people loaded their houses on carts and all got out safe | 6 B did they carry the doors too? | 7 Z they carried what they could. then their village vanished under the stone | 8 B he did not mean it... he does not know | 9 Z he means nothing, Burghi. he is a mountain"""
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_walked)), dict(t0=w(1) - .3, f=live(s_lava)), dict(t0=w(2) - .3, f=live(s_where)), dict(t0=w(3) - .3, f=live(s_houses)),
            dict(t0=w(4) - .3, f=live(s_stop)), dict(t0=w(5) - .3, f=live(s_carts)), dict(t0=w(6) - .3, f=live(s_doors)), dict(t0=w(7) - .4, f=live(s_gone)),
            dict(t0=w(8) - .3, f=live(s_mean)), dict(t0=w(9) - .3, f=live(s_mountain))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


def s_walked(S, T):
    """My son has walked! Burghi rides backwards before a black crackling front, arms wide like before a child that takes the first step; block after block tips over its own edge; he claps."""
    M.ground("aft35", .9, M.ASCHE())
    fills(1.3)
    lv = M.Lava(6.5, 5, 1.05, 4, 700)
    b = M.burghi()

    def anim(t, lt, u):
        lv.set(t, lerp(3.4, 2.75, u), 1.2)
        x = .12 * math.sin(3 * t)
        w = abs(math.sin(8 * t))
        bu(T, t, lt, b, x, lerp(2.35, 1.95, u), .30, z=.03 + .06 * w, look=(-.2, .3), wide=1.3, brow=.7, tilt=.10 * math.sin(5 * t), arms=(1.9 + .5 * w, 1.9 + .5 * w), blink=lt - 1.5)
        dolly(u, (-.75, -1.05, .75), (.35, -.95, 1.05), (.05, 2.6, .75), (.0, 2.6, .85), 22, (-.06, .05))
        return {}
    return anim


def s_lava(S, T):
    """This is lava: Ziad, a wet cloth before the face, pushes an iron hook into a joint of the front, turns, pulls out: on the hook hangs honey of fire, long, slow; it goes dark while he holds it."""
    M.ground("aft35", .8, M.ASCHE())
    fills(1.2)
    lv = M.Lava(7, 5, 1.25, 7, 760, x=.8)
    z = M.ziad((-.80, 2.35, 0), .75)
    hk = K.empty("hok", (0, 0, 0))
    K.tube("hok", [(0, 0, 0), (0, 0, -1.0), (.05, 0, -1.08), (.11, 0, -1.02)], .013, M.IRON(), hk)
    dr = K.mesh("drp", np.zeros((16 * 24, 3)), OK.grid(16, 24), glow("w_drp", (1, .20, .0), 1.0))
    lp = K.light("POINT", (.3, 1.9, .6), 20, (1, .32, .04), .1)
    lp.visible_glossy = False
    c = np.linspace(0, 2 * PI, 16)

    def anim(t, lt, u):
        lv.set(t, 3.0, .8)
        k = ease(seg(u, .12, .30)) - ease(seg(u, .42, .70))
        gx = lerp(-.28, -.12, k)
        g = Vector((gx, 1.92, 1.08))
        hk.location, hk.rotation_euler = g, (-.75 * max(k, 0) - .15, -.85, 0)
        zi(T, t, z, (gx + .78, -.42, 1.08, .2, 0), RR, 1, yaw=.55, pitch=.22, lean=.08 * k, brows=.5, blink=lt - .8)
        q = seg(u, .44, .95)
        tp = g + Vector((.72, -.02 + .6 * max(k, 0), -.66))
        L_ = .05 + .62 * q
        s = np.linspace(0, 1, 24)
        r = np.where(q > 0, .040 * (1 - .75 * np.sin(PI * np.minimum(1, s * 1.25)) ** 1.5 * q) + .030 * np.exp(-((s - .92) / .10) ** 2) * q, 0) * np.clip((1.02 - s) * 9, 0, 1) * (q > 0)
        zz = np.maximum(tp.z - L_ * s, .015)
        A.put(dr, np.stack([tp.x + r[:, None] * np.cos(c) + .01 * np.sin(5 * t + 4 * s)[:, None], tp.y + r[:, None] * np.sin(c), zz[:, None] + 0 * c], -1).reshape(-1, 3))
        lp.location, lp.data.energy = (tp.x, tp.y - .25, tp.z - .3), 26 * (q > 0) * (1 - .5 * q)
        dolly(u, (.65, -.75, 1.05), (-.05, -.55, .95), (-.05, 2.2, .95), (.10, 2.2, .85), 23, (.05, -.05))
        return {}
    return anim


def s_where(S, T):
    """Where is he going? from above: the black tongue on the brown land; Burghi, tiny, lays himself... stands before the tip with a compass, turns the needle; it points past him: small roofs."""
    M.ground("aft35", 1., M.ASCHE())
    fills()
    lv = M.Lava(3.6, 9, .95, 5, 700, x=-.6)
    for i, (x, y) in enumerate(((1.1, -.55), (2.1, .15), (-1.6, -.65), (3.0, -.7))):
        M.house((x, y, 0), .42, .3 * math.sin(3 * i), i, .5)
    b = M.burghi()
    nd = K.empty("ndl", (0, 0, 0))
    cyl(H.COPPER(), nd, (0, 0, 0), .17, .04)
    cyl(M.CREAM(), nd, (0, 0, .022), .145, .006)
    n2 = K.empty("nd2", (0, 0, .034), nd)
    box(U.TERRA(), n2, (0, .055, 0), (.028, .11, .008))
    box(O.INK(), n2, (0, -.055, 0), (.028, .11, .008))

    def anim(t, lt, u):
        lv.set(t, lerp(3.35, 3.0, u), 1.)
        bu(T, t, lt, b, .15, 2.35, .25, z=.03, look=(-.2, lerp(-.6, .1, seg(u, .5, .7))), wide=1.0 + .4 * seg(u, .55, .7), brow=.6 + .3 * seg(u, .55, .7), tilt=.06 * math.sin(3 * t), arms=(1.75, 1.75), blink=lt - .9)
        nd.location, nd.rotation_euler = (.27, 1.88, .82), (.55, 0, .1)
        n2.rotation_euler.z = (2.6 + 1.4 * math.exp(-3 * u * 2) * math.sin(15 * u))
        dolly(u, (-.75, -1.2, 3.1), (.55, -2.4, 2.45), (.0, 2.4, .45), (.15, 1.6, .35), 23, (-.08, .06))
        return {}
    return anim


def s_houses(S, T):
    """To the houses: a clothes line in the village, one pair of small trousers; between the trouser legs, at the end of the lane, a low black wall with fire in its cracks; a hen looks at it with the head askew."""
    M.ground("aft35", .9)
    fills(1.2)
    M.house((-2.2, 5.0, 0), 1.0, .55, 0, .4)
    M.house((2.4, 5.4, 0), 1.0, -.5, 2, .4)
    lv = M.Lava(5.0, 5, 1.25, 5, 640)
    K.tube("cln", [(-2.4, 2.3, 1.75), (0, 2.3, 1.60), (2.4, 2.3, 1.75)], .010, M.CREAM())
    P_ = []
    for i, (x, m, w, h) in enumerate(((-.95, U.TERRA(), .50, .55), (.85, M.Y_G(), .46, .42), (1.45, U.SAFF(), .36, .60))):
        a, c = np.meshgrid(np.linspace(-w / 2, w / 2, 24), np.linspace(0, -h, 24))
        P_.append((K.mesh("clt", np.zeros((576, 3)), OK.grid(24, 24), m), a, c, x))
    tr = K.empty("trs", (0, 2.3, 1.60))
    bl = K.pbr("w_blu", (.030, .16, .15), .9, bump=.5, bscale=60)
    box(bl, tr, (0, 0, -.07), (.36, .05, .14), bevel=.02)
    LG = []
    for q in (-1, 1):
        e = K.empty("leg", (q * .09, 0, -.12), tr)
        box(bl, e, (0, 0, -.22), (.16, .05, .46), bevel=.02)
        LG.append(e)
    hn = L.hen((.15, 3.0, 0), 2.6, .9)

    def anim(t, lt, u):
        lv.set(t, lerp(7.4, 6.2, u), 1.2)
        g = math.sin(2.4 * t)
        for o, a, c, x in P_:
            z = 1.62 + .012 * (abs(x) / 2.4 * 10)
            A.put(o, np.stack([x + a, 2.3 + (.10 * g + .05 * np.sin(5 * a + 3 * t)) * (-c) * 2, z + c], -1).reshape(-1, 3))
        tr.rotation_euler = (-.14 * g, 0, 0)
        for i, e in enumerate(LG):
            e.rotation_euler = (-.10 * math.sin(2.4 * t + 1 + i), (i - .5) * .5 + .05 * g, 0)
        hn.rotation_euler = (0, .18 * seg(u, .4, .5), 2.8 + .2 * math.sin(3 * t))
        dolly(u, (-.35, -.5, .95), (.05, .75, 1.08), (.0, 4, 1.08), (.02, 5, .90), 21, (-.04, .03))
        return {}
    return anim


def s_stop(S, T):
    """Stop at once! Burghi with a traffic board... with the wooden spoon like a policeman before the black wall, claw up; one hot block rolls down the face, over the toe, stops exactly at the wheel; he goes one step back; it follows."""
    M.ground("aft35", .8, M.ASCHE())
    fills(1.2)
    lv = M.Lava(7, 5, 1.55, 8, 800)
    b = M.burghi()
    bk = K.prim("ico_sphere", "rlb", bpy.data.materials.get("w_blk"), None, loc=(0, 0, 0), subdivisions=4)
    v = np.array([p.co for p in bk.data.vertices])
    A.put(bk, v * (.85 + .42 * CO.noise(v[:, 0] * 1.9, v[:, 1] * 1.9 + v[:, 2] * 2.3, 3))[:, None])
    g2 = K.prim("ico_sphere", "rlg", glow("w_rlg", (1, .18, 0), .7), None, loc=(0, 0, 0), subdivisions=4)
    P_ = [(0, 4.2, 1.5), (.25, 3.7, 1.05), (.38, 3.2, .45), (.30, 2.6, .20), (.22, 2.25, .19), (.18, 1.95, .19)]

    def anim(t, lt, u):
        lv.set(t, lerp(3.6, 3.35, u), .8)
        k = 3.9 * ease(seg(u, .30, .62)) + 1.1 * ease(seg(u, .74, .90))
        i = min(4, int(k))
        p = l3(P_[i], P_[i + 1], k - i)
        bk.location = g2.location = p
        bk.scale = (.20, .19, .18)
        g2.scale = (.172, .165, .16)
        bk.rotation_euler = g2.rotation_euler = (3.2 * k, .4 * k, 0)
        s = ease(seg(u, .76, .90))
        a = seg(u, .06, .14)
        bu(T, t, lt, b, .05, lerp(1.95, 1.55, s), lerp(PI - .9, .5, seg(u, .60, .70)), z=.03, look=(lerp(0, .4, seg(u, .60, .7)), lerp(.2, -.7, seg(u, .6, .7))), wide=1.1 + .3 * seg(u, .6, .7), brow=lerp(-.7, .9, seg(u, .60, .70)), nod=.05, arms=(1.2, lerp(1.2, 2.7, a) - .8 * seg(u, .62, .7)), blink=9)
        dolly(u, (-1.25, -.80, .75), (-.55, -1.25, .95), (.05, 2.4, .75), (.10, 2.2, .70), 22, (-.05, .05))
        return {}
    return anim


def s_carts(S, T):
    """People loaded their houses on carts: a long line on the evening road, carts with beds, jars, doors, a clock... children on top, hens behind; Paula pulls, the men push; at the back the red line comes no faster than a tortoise."""
    M.ground("aft35", .85)
    fills(1.2)
    K.light("AREA", (4, 8, 2.2), 260, (1, .40, .10), 2., (0, 3, .8)).visible_glossy = False
    lv = M.Lava(12, 5, 1.3, 5, 760)
    C_ = [M.cart((0, 3.0, 0), .85, 0), M.cart((0, 3.5, 0), .85, 0), M.cart((0, 3.2, 0), .85, 0)]
    F = [M.paula((0, 3.0, 0), .9), M.man((0, 3.5, 0), .9), M.farmer((0, 3.2, 0), .9)]
    B_ = [M.man((0, 3.1, 0), .9, .92), M.boy((0, 3.55, 0), .9, .62)]
    HN = [L.hen((0, 2.35, 0), 0, .75) for _ in range(3)]

    def anim(t, lt, u):
        lv.set(t, 8.0, 1.2)
        x0 = lerp(2.9, .5, u)
        for i, ((E, wh), f) in enumerate(zip(C_, F)):
            x = x0 + 2.75 * i - 2.2
            y = E.location.y
            E.location = (x, y, .02 * abs(math.sin(9 * t + i)))
            E.rotation_euler = (.02 * math.sin(7 * t + i), .015 * math.sin(6 * t + 2 * i), 0)
            for w_ in wh:
                w_.rotation_euler.y = -x / (.38 * .85)
            s = math.sin(8 * t + 2 * i)
            f.R.location = (x - 1.45, y - .05, .05 * abs(s))
            f.R.rotation_euler.z = -PI / 2 + .55
            f.pose(t, look=(.1, -.1), yaw=.1, lean=.16, tilt=.04 * s, wide=.4, brow=.7, a=(.34, -.10, .70), b=(-.34, -.10, .70), blink=lt - .8 - .7 * i)
        B_[0].R.location, B_[0].R.rotation_euler.z = (x0 - 2.2 + 1.05, 3.05, .04 * abs(math.sin(8 * t + 1))), -PI / 2 + .3
        B_[0].pose(t, look=(0, 0), lean=.22, brow=.6, a=(.24, -.52, 1.0), b=(-.24, -.52, 1.0), blink=lt - 1.9)
        c = C_[1][0].location
        B_[1].R.location, B_[1].R.rotation_euler.z = (c.x + .32, c.y - .1, c.z + .66), .3
        B_[1].pose(t, look=(.4, .1), yaw=.3, wide=.8, brow=.7, a=(.5, -.2, 1.4 + .15 * math.sin(6 * t)), b=(-.4, -.3, .9), blink=lt - 1.2)
        for i, h in enumerate(HN):
            h.location = (x0 - 1.2 + .55 * i + .1 * math.sin(3 * t + i), 2.35 + .15 * (i % 2), .05 * abs(math.sin(12 * t + i)))
            h.rotation_euler.z = -PI / 2
        dolly(u, (.55, -1.4, .85), (-.45, -1.7, 1.30), (.30, 3.2, .85), (.0, 3.4, .88), 22, (.05, -.05))
        return {}
    return anim


def s_doors(S, T):
    """The doors too? a green door walks down the road on two short legs; it stops, turns: behind it the farmer, with a door on the back, the handle at the ear; Burghi knocks on it; the farmer opens a small window in it."""
    M.ground("aft35", .9)
    fills(1.4)
    f = M.farmer((.35, 2.6, 0), 0)
    D_ = K.empty("dor", (0, 0, 0))
    box(M.Y_G(), D_, (0, 0, .82), (.72, .06, 1.55), bevel=.012)
    for z in (.45, .82, 1.20):
        box(K.pbr("w_gr2", (.020, .15, .09), .8), D_, (0, -.035, z), (.60, .012, .28), bevel=.008)
    ball(H.COPPER(), D_, (.28, -.06, .82), .032)
    hd = K.empty("hdr", (-.13, -.04, 1.20), D_)
    box(K.pbr("w_gr3", (.045, .30, .18), .8), hd, (.13, 0, 0), (.26, .016, .24), bevel=.006)
    hl = box(mat("w_hol", (.030, .018, .010), .95), D_, (0, -.040, 1.20), (.245, .012, .225))                            # noqa: F841
    ey = [ball(M.CREAM(), D_, (.055 * q, -.050, 1.21), (.042, .012, .048)) for q in (-1, 1)]
    pu = [ball(O.INK(), D_, (.055 * q, -.062, 1.21), (.018, .006, .022)) for q in (-1, 1)]
    b = M.burghi()
    lv = M.Lava(10, 4, 1.0, 5, 420)

    def anim(t, lt, u):
        lv.set(t, 9.5, 1.)
        k = seg(u, .0, .42)
        s = math.sin(13 * t) * (k < 1)
        x = lerp(1.7, .42, k)
        f.R.location = (x, 2.62, .04 * abs(s))
        f.pose(t, look=(0, 0), lean=0, a=(.30, -.18, 1.0), b=(-.30, -.18, 1.0), blink=9)
        D_.location, D_.rotation_euler = (x, 2.18, .22 + .05 * abs(s)), (.05, .05 * s, 0)
        o = ease(seg(u, .64, .74))
        hd.rotation_euler.z = -2.4 * o
        for i, (e, p) in enumerate(zip(ey, pu)):
            e.location.y = -.050 if o > .15 else .02
            p.location.y = -.062 if o > .15 else .02
            p.location.x = .055 * (2 * i - 1) - .014 * math.sin(3 * t)
        n = abs(math.sin(14 * t)) * (.46 < u < .60)
        bu(T, t, lt, b, -.62, 2.2, .55, z=.03, look=(.65, .05), wide=1.15 + .25 * o, brow=.6 + .3 * o, tilt=.08, arms=(1.2, 1.9 + .25 * n), blink=lt - .7)
        dolly(u, (-.45, -.75, 1.05), (.20, -.55, 1.12), (.10, 2.3, .95), (.05, 2.3, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_gone(S, T):
    """What they could. then their village vanished: one house, empty, a lamp still in the window; the black wall leans on its back; the light in the window goes from yellow to red; roof tiles slide; it bows, sinks; silence, only stone."""
    M.ground("nit35", .95, M.ASCHE())
    fills(1.)
    K.light("AREA", (3, 9, 2.2), 220, (1, .32, .06), 2., (0, 4, .8)).visible_glossy = False
    E, d = M.house((0, 4.2, 0), 1.15, .22, 0, .6)
    lv = M.Lava(9, 6, 1.9, 6, 900)
    r = random.Random(3)
    TL = [K.tube("tlx", [(0, -.16, 0), (0, .16, 0)], .06, U.TERRA()) for _ in range(14)]
    Q = [(r.uniform(-.9, .9), r.random(), r.random()) for _ in range(14)]
    SM = M.smoke(30, 5, (.16, .12, .09))
    wl = K.light("POINT", (.55, 3.2, .9), 14, (1, .5, .12), .2)
    wl.visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .12, .80)
        lv.set(t, lerp(5.2, 2.3, ease(k)), 1.3)
        q = ease(seg(u, .32, .66))
        E.rotation_euler = (.62 * q, .10 * q, .22)
        E.location = (0, lerp(4.2, 3.9, q), -2.1 * ease(seg(u, .42, .76)))
        d.rotation_euler.z = -1.2 * seg(u, .30, .40)
        wl.data.energy = 14 * (1 - seg(u, .45, .62)) * (1 + .2 * math.sin(20 * t))
        for i, (o, (x, a, c)) in enumerate(zip(TL, Q)):
            g = seg(u, .30 + .22 * a, .44 + .22 * a)
            o.location = (x, 3.4 - 1.0 * g, 1.75 - 1.65 * g * g) if g > 0 else (0, 0, -9)
            o.rotation_euler = (4 * g * c, 0, 3 * a)
        SM(t, (0, 3.6, .2), .7 * seg(u, .4, .6), 2.4, 1.4, .16, .55)
        dolly(u, (-.75, -.85, 1.05), (.25, -1.25, 1.30), (.0, 4, 1.0), (.0, 4, .95), 22, (-.04, .04))
        return {}
    return anim


def s_mean(S, T):
    """He did not mean it... he does not know: in the red shine Burghi holds the photo album closed against the belly with both claws; behind him in the black sea one last lamp goes out."""
    M.ground("nit35", .8, M.ASCHE())
    K.light("AREA", (2.4, 4.6, 1.6), 150, (1, .36, .07), 1.2, (0, 2, .9)).visible_glossy = False
    fills(.9)
    lv = M.Lava(9, 7, .9, 6, 800)
    al, _ = M.album(None, 1.15)
    b = M.burghi()

    def anim(t, lt, u):
        lv.set(t, 4.4, .4, .04)
        s = .02 * math.sin(2 * t)
        bu(T, t, lt, b, 0, 2.1, .12, z=.0, look=(-.25 + .3 * math.sin(1.4 * t), -.45), wide=.95, brow=.98, nod=.16, tilt=.12 + s, arms=(1.35, 1.35), blink=lt - 1.3)
        al.location, al.rotation_euler = (.04, 1.62, .66 + .01 * math.sin(2 * t)), (1.35, .08, .10)
        dolly(u, (.40, -.45, 1.0), (.0, .02, 1.08), (.0, 2.1, .88), (.02, 2.1, .96), 22, (.04, -.03))
        return {}
    return anim


def s_mountain(S, T):
    """He means nothing. he is a mountain: Ziad kneels... stands beside Burghi, hand on the hat; both small from behind, before them the whole black land and the burning cone at the end; the camera draws back and up."""
    M.ground("nit35", .95, M.ASCHE())
    fills(1.1)
    K.light("AREA", (.5, 8, 3.0), 300, (1, .34, .07), 2., (0, 2.4, 1.0)).visible_glossy = False
    cn = M.Cone((.6, 17.0, 0), 4, 260, 70, 320, 60, watt=900)
    z = M.ziad((-.42, 2.7, 0), PI)
    b = M.burghi()
    M.blocks(lambda x, y: .10 + .25 * math.exp(-((y - 7) / 4) ** 2), 420, 6, (.12, .40), ((-9, 9), (4.2, 15)))

    def anim(t, lt, u):
        cn.set(t, 5.2, 5.4, .5 + .5 * math.sin(2 * t), smk=1.1, sh=5.5, ss=1.1, sw=1.8, bs=.9)
        k = ease(seg(u, .15, .40))
        zi(T, t, z, RL, (lerp(-.44, -.72, k), lerp(-.30, -.05, k), lerp(.98, 1.30, k), .4, .1), 1, yaw=-.35 * (1 - .6 * u), pitch=.10, brows=.2, blink=lt - 1.)
        bu(T, t, lt, b, .42, 2.62, PI + .15, z=.0, look=(0, .1), wide=.9, brow=.9, nod=.10, tilt=-.10 * k, arms=(1., 1.), blink=9)
        dolly(u, (.20, .35, 1.25), (-.25, -1.6, 2.3), (.10, 5, 1.20), (.15, 9, 1.75), 22, (.04, -.05))
        return {}
    return anim
