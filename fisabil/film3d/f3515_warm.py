"""FILM 35, scene 15: still warm.

Lines: 0 B Ziad! put your hand here! it is still warm! | 1 Z yes. after eighty years the ground of the top has not gone cold! | 2 B this is a hug! he is hugging me! | 3 Z and you... if a volcano came out in the garden of your house, what would you name it? | 4 B write us its name! and do not forget the size of the hat! | 5 Z follow us. in the next film... something from another star visited us, and left before we knew what it was! | 6 B a guest from another star?! and left without tea?!"""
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
SOURCES = [(1, 1, "Phys.org")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_warm)), dict(t0=w(1) - .3, f=live(s_eighty)), dict(t0=w(2) - .3, f=live(s_hug)), dict(t0=w(3) - .3, f=live(s_garden)),
            dict(t0=w(4) - .3, f=live(s_write)), dict(t0=w(5) - .3, f=live(s_star)), dict(t0=w(6) - .3, f=live(s_tea))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


def rim(look="mrn35", k=1., grass=True):
    """On the old crater: a ring of black and rust grit falls away before us, the green land far below; a few brave plants."""
    P.air(look, k)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 220), np.linspace(0, 1, 90))
    nz = CO.noise(3 * np.cos(a) + 5 * q, 3 * np.sin(a) + 5 * q, 3)
    R = .6 + 9.5 * q
    z = -2.0 * np.exp(-(R / 2.3) ** 4) + .55 * np.exp(-((R - 3.6) / 1.5) ** 2) - .55 - np.where(R > 4.2, .62 * (R - 4.2), 0) + .10 * nz
    K.mesh("rim", np.stack([R * np.cos(a), 5.3 + R * np.sin(a), z], -1).reshape(-1, 3), OK.grid(220, 90), K.pbr("w_rim", (.105, .058, .036), .95, bump=1., bscale=8, col2=(.26, .105, .040), cscale=1.6))
    x, y = np.meshgrid(np.linspace(-60, 60, 120), np.linspace(-6, 110, 120))
    K.mesh("lnd", np.stack([x, y, -6 + .9 * CO.noise(x * .09, y * .09, 4)], -1).reshape(-1, 3), OK.grid(120, 120), K.pbr("w_lng", (.070, .17, .045), .95, bump=.6, bscale=1., col2=(.23, .16, .05), cscale=.25))
    r = random.Random(5)
    cm = K.pbr("w_kc0", (.075, .055, .036), .95, bump=.8, bscale=6, col2=(.14, .15, .055), cscale=2)
    for i in range(46):
        px, py, s = r.uniform(-32, 32), r.uniform(24, 85), r.uniform(.8, 2.6)
        K.prim("cone", "kcn", cm, None, loc=(px, py, -6 + .8 * s), radius1=1.7 * s, radius2=.3 * s, depth=1.7 * s, vertices=40)
    if grass:
        for i in range(34):
            an, d = r.uniform(PI, 2 * PI), r.uniform(3.0, 4.2)
            px, py = d * math.cos(an), 5.3 + d * math.sin(an)
            if abs(px) < .95:
                continue
            pz = .55 * math.exp(-((d - 3.6) / 1.5) ** 2) - .55
            for j in range(5):
                K.tube("grs", [(px + .02 * j, py, pz - .06), (px + r.uniform(-.06, .06), py, pz + .14), (px + r.uniform(-.18, .18), py, pz + .22)], .009, mat("w_gr%d" % (j % 2), ((.06, .24, .05), (.16, .32, .045))[j % 2], .6), None, [1.4, 1, .2])


def steam(n=14, seed=3):
    return M.smoke(n, seed, (.60, .54, .42))


def s_warm(S, T):
    """Put your hand here! on the old rim in morning light: Burghi has a claw flat on the ground, waves with the other to Ziad, who comes up the last steps with a stick; a thin thread of warm air between the stones."""
    rim()
    fills(1.5)
    z = M.ziad((1.8, 2.7, -.05), -.75)
    b = M.burghi()
    S1 = steam()
    st = cyl(O.WOOD(0), None, (0, 0, 0), .018, 1.15)

    def anim(t, lt, u):
        S1(t, (-.62, 1.9, -.05), .6, 1.0, .2, .3, .055)
        k = ease(seg(u, .05, .62))
        s = math.sin(6.5 * t) * (0 < k < 1)
        x = lerp(2.0, .72, k)
        z.location = (x, 2.7, lerp(-.45, -.02, k) + .03 * abs(s))
        zi(T, t, z, RL, (-.42, -.40, 1.0 + .04 * s, .3, .2), 1, yaw=-.45, pitch=.15, tilt=.03 * s, lean=.08, brows=.5, blink=lt - 1.)
        c, sn = math.cos(-.75), math.sin(-.75)
        st.location, st.rotation_euler = (x - .42 * c + .40 * sn, 2.7 - .42 * sn - .40 * c, lerp(.05, .48, k)), (.05, .10 * s, 0)
        w = math.sin(9 * t)
        bu(T, t, lt, b, -.42, 2.2, .15, z=-.16 + .03 * abs(w) * (u < .6), look=(.55, -.1 + .3 * (u < .5)), wide=1.35, brow=.85, tilt=-.14, nod=.05, arms=(.55, 2.35 + .35 * w * (u < .65)), blink=lt - 1.6)
        dolly(u, (-.65, -.75, 1.15), (.20, -.90, 1.20), (.05, 2.4, .78), (.10, 2.4, .85), 22, (-.05, .05))
        return {}
    return anim


def s_eighty(S, T):
    """After eighty years not gone cold: Ziad's hand flat over the grit; round it eighty small stones lie in a ring, one lights up after the other; under the hand the ground glows for a breath; steam between the fingers."""
    rim(k=.95)
    fills(1.5)
    z = M.ziad((-.38, 2.45, -.05), .45)
    r = random.Random(4)
    SM_ = []
    for i in range(80):
        a = 2 * PI * i / 80
        o = K.prim("ico_sphere", "eig", K.pbr("w_e%d" % (i % 3), ((.16, .085, .045), (.30, .13, .045), (.10, .065, .045))[i % 3], .9, bump=.8, bscale=30), None, loc=(.55 + .62 * math.cos(a), 1.75 + .46 * math.sin(a), .02), scale=(.030 + .008 * r.random(),) * 3, subdivisions=2)
        SM_.append((o, o.location.z, i / 80))
    D = W.Dots(80, (1, .30, .02), 1.2, "e80")
    P0 = np.array([(.55 + .62 * math.cos(2 * PI * i / 80), 1.75 + .46 * math.sin(2 * PI * i / 80), .062) for i in range(80)])
    gl = ball(mat("w_wrm", (.38, .12, .030), .9), None, (.55, 1.75, -.02), (.46, .33, .045))                              # noqa: F841
    lp = K.light("POINT", (.55, 1.72, .22), 0, (1, .44, .10), .15)
    lp.visible_glossy = False
    S1 = steam(18, 5)

    def anim(t, lt, u):
        k = ease(seg(u, .02, .16))
        for o, z0, p in SM_:
            o.location.z = z0 + .05 * math.sin(PI * seg(u, .15 + .5 * p, .19 + .5 * p))
        on = np.clip((seg(u, .15, .67) - np.arange(80) / 80) * 30, 0, 1)
        D.set(P0, on * .014)
        lp.data.energy = 9 * k * (.6 + .4 * math.sin(2.2 * t))
        z.location.z = lerp(-.05, -.30, k)
        zi(T, t, z, (lerp(.45, .60, k), lerp(-.35, -.80, k), lerp(1.0, .50, k), .1, .2), RR, 1, yaw=.30, pitch=lerp(.15, .32, k) - .28 * seg(u, .72, .82), lean=.24 * k, brows=.5, blink=lt - .9)
        S1(t, (.55, 1.70, .02), .7 * k, .9, .5, .3, .06)
        dolly(u, (.35, -.55, 1.45), (.85, -.20, 1.25), (.20, 2.1, .58), (.20, 2.1, .62), 22, (.05, -.05))
        return {}
    return anim


def s_hug(S, T):
    """This is a hug! Burghi lies flat... leans with arms wide on the warm rim, the cheek on the ground, eyes shut, blissful; a warm breath lifts the brim of the hat: flap, flap; behind him the whole green land."""
    rim("mrn35", 1.05)
    fills(1.6)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 120), np.linspace(0, 1, 50))
    K.mesh("hmp", np.stack([.10 + 1.15 * q * np.cos(a), 2.35 + .70 * q * np.sin(a), -.10 + .62 * (1 - q ** 2) ** .8 * (1 + .06 * CO.noise(4 * q * np.cos(a), 4 * q * np.sin(a), 4))], -1).reshape(-1, 3), OK.grid(120, 50), K.pbr("w_rim", (.105, .058, .036), .95, bump=1., bscale=8, col2=(.26, .105, .040), cscale=1.6))
    b = M.burghi()
    h = bpy.data.objects["stw"]
    r0 = tuple(h.rotation_euler)
    S1 = steam(22, 7)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .22))
        s = .5 + .5 * math.sin(2.2 * t)
        bu(T, t, lt, b, .05, 2.72, .0, z=lerp(.25, -.16, k) + .012 * s, look=(0, 0), wide=.85, brow=.7, nod=.10, tilt=.36 * k + .02 * s, arms=(1.75, 1.75), blink=.05 if .18 < u < .86 else 9)
        f = max(0, math.sin(4.4 * t)) ** 2
        h.rotation_euler = (r0[0] - .16 * f, r0[1] + .06 * f, r0[2])
        S1(t, (.15, 2.0, .30), .7, 1.1, .8, .25, .07)
        dolly(u, (.55, -.55, 1.05), (-.30, -.45, .98), (.0, 2.5, .72), (.0, 2.5, .78), 22, (.05, -.05))
        return {}
    return anim


def s_garden(S, T):
    """And you... if a volcano came out in the garden of your house: a small house, a lawn, a swing, a sprinkler; in the middle of the lawn the grass lifts: puff; a small volcano; the garden chair slides away; Ziad leans on the fence and looks at us."""
    P.air("mrn35", 1.05)
    x, y = np.meshgrid(np.linspace(-14, 14, 160), np.linspace(-4, 40, 160))
    gr = K.pbr("w_lwn", (.075, .23, .040), .95, bump=1., bscale=26, col2=(.15, .30, .055), cscale=6)
    gd = K.mesh("lwn", np.stack([x, y, 0 * x], -1).reshape(-1, 3), OK.grid(160, 160), gr)
    fills(1.4)
    M.house((-1.7, 6.2, 0), 1.25, .15, 1, .3)
    for i in range(20):
        px = -4.6 + .48 * i
        box(M.CREAM(), None, (px, 7.6, .35), (.10, .04, .70), bevel=.01)
    box(M.CREAM(), None, (0, 7.62, .45), (9.6, .03, .07), bevel=.005)
    for i in range(16):
        px, py = (2.2 + .30 * (i % 5), 5.9 + .3 * (i // 5))
        K.tube("stm", [(px, py, 0), (px + .02, py, .38)], .012, mat("w_stg", (.05, .22, .05), .6))
        ball((U.SAFF(), U.TERRA(), M.CREAM())[i % 3], None, (px + .02, py - .02, .42), (.075, .06, .075))
    ch = K.empty("chr", (0, 0, 0))
    for q in (-1, 1):
        for w_ in (-1, 1):
            cyl(O.WOOD(1), ch, (.17 * q, .15 * w_, .16), .018, .32)
    box(U.TERRA(), ch, (0, 0, .34), (.42, .38, .04), bevel=.01)
    box(U.TERRA(), ch, (0, .19, .58), (.42, .035, .44), (-.18, 0, 0), bevel=.01)
    cn = M.Cone((.55, 4.0, -.02), 4, 120, 40, 160, 34, watt=60)
    z = M.ziad((-.62, 2.55, 0), .15)

    def anim(t, lt, u):
        k = ease(seg(u, .34, .80))
        pf = max(math.exp(-6 * max(0, u - x_)) * (u > x_) for x_ in (.46, .62, .80))
        d = np.sqrt((x - .55) ** 2 + (y - 4.0) ** 2)
        A.put(gd, np.stack([x, y, .30 * seg(u, .26, .42) * np.exp(-(d / .75) ** 2) + .012 * CO.noise(x, y, 3)], -1).reshape(-1, 3))
        on = u > .40
        cn.set(t, .06 + .95 * k, .10 + .95 * k, .3 + pf, bombs=1. if on else 0, smk=(.6 + .5 * pf) * on, sh=1.9, ss=.32, sw=.4, bs=1.6, fl=1. * on)
        ch.location, ch.rotation_euler = (.95 + .75 * k, 3.75 - .30 * k, .10 * math.sin(PI * seg(u, .28, .5)) + .02 * abs(math.sin(20 * t)) * (0 < k < 1)), (0, .12 * math.sin(16 * t) * (0 < k < 1), -.4 - 1.2 * k)
        sh = ease(seg(u, .55, .70))
        zi(T, t, z, (.46, -.40, lerp(1.0, 1.22, sh), .6, .1), (-.44, -.38, lerp(.98, 1.20, sh), .6, .1), 1, yaw=.10 + .35 * math.sin(PI * seg(u, .40, .58)), pitch=.02, tilt=.06 * sh, brows=.65, blink=lt - 1.4)
        dolly(u, (.55, -.85, 1.15), (-.15, -.95, 1.25), (.05, 3, .92), (.05, 3, .98), 21, (.04, -.04))
        return {}
    return anim


def s_write(S, T):
    """Write us its name! Burghi pushes the empty birth card towards us, pencil after it, then a rack with hats, from thimble to umbrella; tries one on the little garden volcano: too large: it swallows it whole."""
    P.air("mrn35", 1.)
    x, y = np.meshgrid(np.linspace(-14, 14, 90), np.linspace(-4, 40, 90))
    K.mesh("lwn", np.stack([x, y, .012 * CO.noise(x, y, 3)], -1).reshape(-1, 3), OK.grid(90, 90), K.pbr("w_lwn", (.075, .23, .040), .95, bump=1., bscale=26, col2=(.15, .30, .055), cscale=6))
    fills(1.5)
    cn = M.Cone((.72, 2.25, 0), 4, 110, 40, 90, 22, watt=20)
    b = M.burghi()
    H_ = [M.straw(None, s, K.pbr("w_bk%d" % (i % 3), ((.36, .10, .02), (.020, .16, .085), (.30, .20, .06))[i % 3], .7)) for i, s in enumerate((.25, .42, .65, .95, 1.35))]
    cd = box(M.CREAM(), None, (0, 0, 0), (.62, .42, .02), bevel=.004)
    box(M.Y_G(), cd, (0, 0, .62), (1.9, 1.86, .1), bevel=0).hide_render = True
    K.tube("rck", [(-1.55, 2.9, 0), (-1.55, 2.9, 1.9)], .028, O.WOOD(0))
    for i in range(4):
        K.tube("rck", [(-1.55, 2.9, .55 + .40 * i), (-1.30, 2.78, .62 + .40 * i)], .016, O.WOOD(0))
    pn = cyl(U.SAFF(), None, (0, 0, 0), .018, .34, (0, PI / 2, .35))

    def anim(t, lt, u):
        f = seg(u, .66, .80)
        cn.set(t, .55, .42, .5 + .5 * math.sin(5 * t), bombs=1. - .9 * (f >= 1), smk=.7 * (1 - f), sh=1.2, ss=.16, sw=.2, bs=1.6)
        k = ease(seg(u, .02, .24))
        cd.location, cd.rotation_euler = (lerp(-.35, .02, k), lerp(1.7, 1.02, k), lerp(.62, .62, k)), (lerp(.2, .75, k), 0, .06)
        q = ease(seg(u, .20, .34))
        pn.location = (lerp(-.6, .06, q), lerp(1.6, .86, q), lerp(.7, .62, q) + .12 * math.sin(PI * q))
        for i, h in enumerate(H_[:4]):
            h.location, h.rotation_euler = (-1.29, 2.72 - .02 * i, .66 + .40 * i), (.35, .10 * math.sin(2 * t + i), .5)
        g = ease(seg(u, .46, .62))
        H_[4].location = (lerp(-.30, .72, g), lerp(1.75, 2.25, g), lerp(lerp(.8, 1.35, math.sin(PI * g / 2)), .10, f * f))
        H_[4].rotation_euler = (0, .3 * (1 - g) + .06 * math.sin(20 * t) * (f >= 1), 0)
        bu(T, t, lt, b, -.22, 2.2, lerp(.0, .42, seg(u, .42, .5)), z=.03 + .04 * abs(math.sin(7 * t)) * (f >= 1), look=(lerp(.05, .6, seg(u, .42, .5)), lerp(.0, -.4, seg(u, .42, .5))), wide=1.2 + .2 * (f >= 1), brow=.7 + .25 * (f >= 1), tilt=.06 * math.sin(4 * t), arms=(lerp(1.7, 1.2, k), lerp(1.7, 2.2, seg(u, .44, .52)) - .7 * f), blink=lt - 1.3)
        dolly(u, (-.45, -.95, 1.15), (.20, -.85, 1.20), (.0, 2.1, .85), (.10, 2.1, .85), 22, (-.05, .05))
        return {}
    return anim


def s_star(S, T):
    """Something from another star visited us: night; on the rim both small under a huge sky; a long dark thing, like a cigar of stone, turns end over end across the stars, catches the sun light once along its edge, and is already going."""
    rim("nit35", .8, False)
    fills(.9)
    O.stars(900, big=1.1)(0)
    z = M.ziad((-.62, 2.6, -.08), PI - .15)
    b = M.burghi()
    o = K.prim("ico_sphere", "omu", K.pbr("w_omu", (.16, .070, .040), .8, bump=1., bscale=5, col2=(.080, .040, .028), cscale=2), None, loc=(0, 0, 0), subdivisions=5)
    v = np.array([p.co for p in o.data.vertices])
    A.put(o, v * (1 + .16 * CO.noise(v[:, 0] * 2 + 3, v[:, 1] * 1.5 + v[:, 2] * 1.5, 5))[:, None] * np.array((2.3, .34, .30)))
    l_ = K.light("AREA", (-14, 4, 12), 5200, (1, .80, .48), 3., (0, 16, 7))
    l_.visible_glossy = False
    D = W.Dots(120, (1, .82, .50), 1.2, "omt")
    r = np.random.default_rng(3).random((120, 4))

    def anim(t, lt, u):
        k = seg(u, .10, 1.)
        p = Vector((lerp(-5.4, 6.4, k), lerp(13, 21, k), lerp(4.6, 9.4, k)))
        s = lerp(1.0, .55, k)
        o.location, o.rotation_euler, o.scale = p, (.3, 1.4 * t + .4, .35 * t), (s,) * 3
        q = (r[:, 0] + .4 * t) % 1
        D.set(np.stack([p.x - 3.2 * q * .75 + .3 * (r[:, 1] - .5), p.y - 1.5 * q, p.z - 1.2 * q + .3 * (r[:, 2] - .5)], -1), .022 * r[:, 3] * (1 - q))
        a = seg(u, .22, .34)
        zi(T, t, z, RL, (lerp(-.36, -.42, a), lerp(-.10, -.34, a), lerp(.95, 1.75, a), 2.4, .1), 1, yaw=lerp(-.2, .3, k), pitch=-.32, brows=.7, blink=9)
        bu(T, t, lt, b, .42, 2.55, PI - .2, z=-.05, look=(0, .8), wide=1.3, brow=.9, nod=-.30, tilt=.10 * (k - .5), arms=(1.2, 1.2), blink=9)
        dolly(u, (-.35, -1.0, .72), (.30, -.75, .60), (.0, 4, 1.55), (.10, 4, 1.75), 20, (.04, -.05))
        return {}
    return anim


def s_tea(S, T):
    """A guest from another star, and left without tea?! Burghi with a tray, kettle and a third cup, holds it up to the sky; far away a small dark splinter turns; the steam of the third cup bends after it; he pours it out... drinks it himself; the hat steams; the thing blinks once."""
    rim("nit35", .85, False)
    fills(1.3)
    O.stars(700, big=1.1)(0)
    K.light("AREA", (2.6, 5.0, 2.4), 130, (1, .60, .24), 1.2, (0, 2.2, .9)).visible_glossy = False
    b = M.burghi()
    tr = K.empty("try", (0, 0, 0))
    cyl(H.COPPER(), tr, (0, 0, 0), .34, .022)
    from gobi import kettle
    kettle(tr, (-.12, .06, .011), .62)
    TC = [V.lathe("tcp", [(0, 0), (.040, 0), (.060, .05), (.066, .10), (.060, .10), (.052, .05), (0, .012)], (U.TERRA(), M.Y_G(), U.SAFF())[i], tr if i < 2 else None, n=40) for i in range(3)]
    TC[0].location, TC[1].location = (.10, -.16, .011), (-.12, -.20, .011)
    S1 = steam(16, 5)
    S2 = steam(16, 8)
    o = K.prim("ico_sphere", "omu", K.pbr("w_omu", (.16, .070, .040), .8, bump=1., bscale=5, col2=(.080, .040, .028), cscale=2), None, loc=(0, 0, 0), subdivisions=4)
    v = np.array([p.co for p in o.data.vertices])
    A.put(o, v * (1 + .16 * CO.noise(v[:, 0] * 2 + 3, v[:, 1] * 1.5 + v[:, 2] * 1.5, 5))[:, None] * np.array((1.0, .16, .14)))
    K.light("AREA", (-12, 4, 12), 4200, (1, .80, .48), 3., (4, 20, 7)).visible_glossy = False
    bl = ball(glow("w_bln", (1, .72, .26), 6.), None, (0, 0, -30), .10)

    def anim(t, lt, u):
        p = Vector((lerp(2.4, 3.6, u), 20, lerp(6.4, 7.6, u)))
        s = lerp(1., .5, u)
        o.location, o.rotation_euler, o.scale = p, (.3, 1.4 * t, .35 * t), (s,) * 3
        f = seg(u, .86, .89) * (1 - seg(u, .92, .95))
        bl.location = p + Vector((0, -.6, 0)) if f > 0 else (0, 0, -30)
        bl.scale = (max(.001, f) * .16,) * 3
        k = ease(seg(u, .10, .26))
        d = ease(seg(u, .56, .68))
        w = .03 * math.sin(5 * t)
        tr.location, tr.rotation_euler = (-.52, 1.95, .80 + w), (0, .05 * math.sin(3 * t), 0)
        c = Vector((lerp(lerp(-.40, .46, k), .12, d), lerp(1.75, 1.62, d), lerp(lerp(.82, 1.34, k), 1.02, d)))
        TC[2].location, TC[2].rotation_euler = c, (-.9 * ease(seg(u, .66, .74)), 0, 0)
        S1(t, tuple(c + Vector((0, 0, .10))), .6 * (1 - d), .8, .10, .45, .05)
        S2(t, (-.02, 2.25, 1.52), .9 * seg(u, .76, .84), 1.0, .22, .6, .08)
        bu(T, t, lt, b, -.05, 2.25, lerp(.12, -.02, d), z=-.08, look=(lerp(.45, .0, d), lerp(.65, -.1, d)), wide=lerp(1.4, 1.0, d) + .3 * seg(u, .76, .82), brow=lerp(.9, .3, d), tilt=.08 * (1 - d), nod=-.10 * (1 - d) - .16 * math.sin(PI * seg(u, .66, .80)), arms=(1.75, lerp(lerp(1.2, 2.55, k), 1.85, d)), blink=lt - 1.2)
        dolly(u, (-.35, -.75, 1.00), (.25, -.60, 1.05), (.10, 2.4, 1.12), (.20, 2.4, 1.15), 21, (-.04, .04))
        return {}
    return anim
