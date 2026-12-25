"""FILM 35, scene 14: one thousand four hundred brothers.

Lines: 0 B so my son was alone | 1 Z he is not alone. come, let us go up... and look down! | 2 B what are all these hills? | 3 Z these are his brothers! more than 1,400 vents in this place! | 4 B how big this family is! and I wrote one card! | 5 Z and scientists say: one more will be born here | 6 B when?! where?! I shall bring the bed! | 7 Z nobody knows. so they put devices that listen to the earth night and day | 8 B a whistle! I heard a whistle! he is born! | 9 Z this is the tea kettle"""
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
SOURCES = [(3, 3, "Smithsonian GVP"), (5, 5, "Phys.org"), (7, 7, "Phys.org")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_alone)), dict(t0=w(1) - .3, f=live(s_up)), dict(t0=w(2) - .3, f=live(s_hills)), dict(t0=w(3) - .3, f=live(s_brothers)),
            dict(t0=w(4) - .3, f=live(s_cards)), dict(t0=w(5) - .3, f=live(s_next)), dict(t0=w(6) - .3, f=live(s_when)), dict(t0=w(7) - .3, f=live(s_listen)),
            dict(t0=w(8) - .3, f=live(s_whistle)), dict(t0=w(9) - .3, f=live(s_kettle))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


class Kin:
    """The land of the 1,400: a wide green and ochre country full of small cones. pos = their places."""

    def __init__(self, n=1400, seed=4, look="mrn35", s=1., gap=(1.8, 9)):
        P.air(look, s)
        r = np.random.default_rng(seed)
        x, y = np.meshgrid(np.linspace(-46, 46, 260), np.linspace(-6, 96, 260))
        pos = []
        while len(pos) < n:
            q = r.random(3)
            px, py = -40 + 80 * q[0], 0 + 88 * q[1]
            if abs(px) < gap[0] and py < gap[1]:
                continue
            pos.append((px, py, .16 + .55 * q[2] ** 2.2))
        self.pos = np.array(pos)
        gr = K.pbr("w_kgr", (.075, .16, .040), .95, bump=.8, bscale=2.5, col2=(.24, .15, .045), cscale=.7)
        z = .22 * CO.noise(x * .22, y * .22, 4) + .10 * CO.noise(x * .7, y * .7, 5) - .1
        K.mesh("kld", np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(260, 260), gr)
        ms = [K.pbr("w_kc%d" % i, c, .95, bump=.8, bscale=12, col2=tuple(1.7 * q for q in c), cscale=4) for i, c in enumerate(((.075, .048, .034), (.17, .072, .028), (.070, .125, .040), (.21, .125, .050)))]
        n_, m_ = 26, 12
        a, q = np.meshgrid(np.linspace(0, 2 * PI, n_), np.linspace(0, 1, m_))
        V0 = np.stack([(.18 + .82 * q) * np.cos(a), (.18 + .82 * q) * np.sin(a), .62 * (1 - q) ** 1.08 - .16 * np.exp(-(q / .10) ** 2)], -1).reshape(-1, 3)
        F0 = OK.grid(n_, m_)
        for i in range(4):
            I_ = np.arange(n)[np.arange(n) % 4 == i]
            VV = np.concatenate([V0 * p[2] * 1.7 + np.array((p[0], p[1], -.10)) for p in self.pos[I_]])
            K.mesh("knc", VV, [tuple(v + j * n_ * m_ for v in f) for j in range(len(I_)) for f in F0], ms[i])
        K.light("AREA", (-26, 6, 26), 26000, (1, .78, .44), 9., (0, 26, 0)).visible_glossy = False


def s_alone(S, T):
    """So my son was alone: the still mountain far off, small; Burghi with the back to us on a stone, the cradle's one left board in the claw; one cricket; Ziad's shadow comes into the picture from the side and stops beside his."""
    M.ground("nit35", .95, M.ASCHE())
    fills(.8)
    K.light("AREA", (2.8, -2.2, 2.4), 150, (1, .72, .36), .5, (0, 4, .4)).visible_glossy = False
    cn = M.Cone((.5, 17.0, 0), 4, 240, 60, 0, 0, watt=0)
    O.stars(260, big=.9)(0)
    b = M.burghi()
    z = M.ziad((-2.2, 2.6, 0), PI)
    bd = box(O.WOOD(1), None, (0, 0, 0), (.11, .02, .52), bevel=.01)

    def anim(t, lt, u):
        cn.set(t, 5.2, 5.4, 0, bombs=0, smk=0, fl=0)
        k = ease(seg(u, .30, .78))
        s = math.sin(6 * t) * (0 < k < 1)
        z.location = (lerp(-2.3, -.62, k), 2.6, .03 * abs(s))
        zi(T, t, z, RL, RR, 1, yaw=-.35 * seg(u, .7, .9), tilt=.02 * s, pitch=.12, blink=9)
        bu(T, t, lt, b, .35, 2.6, PI + .1 + .35 * seg(u, .80, .95), z=.0, look=(.2, .1), wide=.9, brow=.95, nod=.14, tilt=.05, arms=(1., 1.), blink=9)
        bd.location, bd.rotation_euler = (.84, 2.42, .55), (.1, .35 + .08 * math.sin(3 * t), 0)
        dolly(u, (.45, -.55, 1.15), (-.10, -.15, 1.30), (.10, 4, .98), (.05, 4, 1.08), 22, (.03, -.03))
        return {}
    return anim


def s_up(S, T):
    """Come, let us go up: a big balloon of maize sacks lifts a basket; both in it; a knock with the rope: up; the cone sinks below; higher; the camera tips over the edge of the basket and looks down."""
    KN = Kin(900, 4)                                                            # noqa: F841
    fills(1.4)
    E = K.empty("bln", (0, 0, 0))
    wk = K.pbr("w_wck", (.42, .22, .07), .9, bump=1., bscale=26, col2=(.26, .12, .035), cscale=12)
    box(wk, E, (0, 0, .34), (1.5, .9, .68), bevel=.05)
    box(U.TERRA(), E, (0, 0, .69), (1.56, .96, .07), bevel=.03)
    n = 12
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 121), np.linspace(0, 1, 40))
    R = 1.55 * np.sin(PI * (q * .86 + .14)) ** .72 * (1 - .035 * np.abs(np.sin(a * n / 2)) ** 8)
    R[0], z_ = .30, 2.75 + 1.75 * (1 - np.cos(PI * q))
    R = np.where(q < .02, .34, R)
    sk = K.mesh("bls", np.stack([R * np.cos(a), R * np.sin(a), z_], -1).reshape(-1, 3), OK.grid(121, 40), None, E)
    for m in (U.SAFF(), U.TERRA(), M.CREAM(), M.Y_G()):
        sk.data.materials.append(m)
    for i, p in enumerate(sk.data.polygons):
        p.material_index = ((i % 120) // 10) % 4
    for x in (-.7, .7):
        for y in (-.42, .42):
            K.tube("rps", [(x, y, .7), (x * .6, y * .8, 2.0), (x * .45, y * .7, 2.8)], .012, M.CREAM(), E)
    z = M.ziad((0, 0, 0), 0)
    b = M.burghi()

    def anim(t, lt, u):
        k = seg(u, .16, 1.) ** 1.7
        y0, h = 3.6, 6.5 * k
        sw = .04 * math.sin(1.8 * t)
        E.location, E.rotation_euler = (.15 * math.sin(t) * k, y0, h), (0, sw, 0)
        z.location = (E.location.x - .36, y0 + .04, h + .02)
        zi(T, t, z, (.46, -.42, 1.35 + .10 * math.sin(3 * t), 1.2, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, pitch=lerp(-.05, .25, k), brows=.5, blink=lt - 1.)
        bu(T, t, lt, b, E.location.x + .38, y0, -.15, z=h + .10, look=(-.2, lerp(.2, -.8, seg(u, .4, .6))), wide=lerp(1.0, 1.45, seg(u, .35, .5)), brow=.9, tilt=sw * 2, arms=(1.8, 1.8), blink=9)
        cam((lerp(-.7, .8, u), lerp(-1.6, -.9, u), h * .92 + lerp(1.0, 3.2, k)), (lerp(.0, .1, u), y0, h + lerp(1.35, .75, k)), lerp(21, 20, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hills(S, T):
    """What are all these hills? Burghi's face hangs upside down over the edge of the basket, enormous; behind him, below... above: a land full of holes; he counts; the hat falls, small, smaller."""
    KN = Kin(1400, 4)                                                           # noqa: F841
    fills(1.4)
    wk = K.pbr("w_wck", (.42, .22, .07), .9, bump=1., bscale=26, col2=(.26, .12, .035), cscale=12)
    box(wk, None, (0, 3.0, 7.0), (2.6, .9, 1.0), bevel=.05)
    box(U.TERRA(), None, (0, 3.0, 7.52), (2.7, 1.0, .09), bevel=.03)
    b = M.burghi(hat=False)
    h = M.straw(None, 1.22, K.pbr("w_bnd", (.020, .20, .10), .7))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .22))
        f = seg(u, .55, 1.)
        s = math.sin(2.4 * t)
        bu(T, t, lt, b, .05, lerp(3.1, 2.72, k), .16 * s, z=6.72 + .3 * k, look=(.5 * s, -.95), wide=1.5, brow=.95, nod=.30 * k, tilt=.08 * s, arms=(2.0, 2.0 + .25 * abs(math.sin(9 * t))), blink=lt - 1.)
        if f > 0:
            h.location, h.rotation_euler = (.05 + .8 * f, 2.5 + 2.6 * f, 8.05 - 7.6 * f * f), (1.2 + 5 * f, 4 * f, 0)
        else:
            h.location, h.rotation_euler = (.05 + .16 * s * k, lerp(3.1, 2.72, k) - .20 * k, 8.38 + .02), (.30 * k - .10, .08, 0)
        dolly(u, (-1.0, -1.4, 9.3), (.8, -1.0, 9.9), (.10, 4.4, 6.6), (.0, 5.4, 6.0), 20, (-.06, .06))
        return {}
    return anim


def s_brothers(S, T):
    """These are his brothers! more than 1,400: evening flight low over the land: one after the other, like lights in a city, a small orange lamp goes on in every crater, up to the horizon; one of them, in front, has a tiny straw hat."""
    KN = Kin(1400, 4, "nit35", 1.15)
    D = W.Dots(1400, (1, .24, .02), 1.1, "lts")
    h = M.straw(None, .55, K.pbr("w_bnd", (.020, .20, .10), .7))
    p = KN.pos
    P0 = np.stack([p[:, 0], p[:, 1], -.10 + p[:, 2] * 1.7 * .50], -1)
    i0 = int(np.argmin((p[:, 0] - 2.3) ** 2 + (p[:, 1] - 8.5) ** 2 - .8 * p[:, 2]))
    h.location, h.rotation_euler = (p[i0, 0], p[i0, 1], -.10 + p[i0, 2] * 1.7 * .60), (0, .12, 0)
    od = np.argsort(p[:, 1] + 3 * np.random.default_rng(2).random(1400))
    rk = np.empty(1400)
    rk[od] = np.arange(1400) / 1400
    K.light("AREA", (20, 40, 16), 9000, (1, .34, .08), 8., (0, 20, 0)).visible_glossy = False

    def anim(t, lt, u):
        on = np.clip((seg(u, .06, .72) * 1.05 - rk ** .7) * 14, 0, 1)
        D.set(P0, on * p[:, 2] * .19 * (1 + .15 * np.sin(5 * t + 9 * rk * 50)))
        k = ease(u)
        cam((lerp(-2.2, 1.2, k), lerp(-3.5, 2.5, k), lerp(1.6, 4.6, k)), (lerp(.6, .2, k), lerp(10, 22, k), lerp(.4, .2, k)), lerp(21, 19, k), roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_cards(S, T):
    """How big this family is! and I wrote one card! Burghi at a desk in the grass writes birth cards; the pile grows to left and right over his head; the claw smokes; one card: «بطاقة باريكو» on the front."""
    M.ground("mrn35", .95)
    fills(1.5)
    K.light("AREA", (1.6, 4.6, 2.0), 90, (1, .74, .40), .9, (0, 2.2, .9)).visible_glossy = False
    box(O.WOOD(1), None, (0, 1.85, .55), (1.7, .62, .05), bevel=.01)
    for x in (-.78, .78):
        box(O.WOOD(0), None, (x, 1.95, .27), (.06, .40, .54), bevel=.005)
    OK.sign("s35_card.png", .46, .33, None, (.42, 1.52, .77), O.WOOD(1))
    r = random.Random(5)
    CD = [(box(M.CREAM() if i % 3 else K.pbr("w_crd2", (.62, .40, .16), .9), None, (0, 0, -9), (.24, .17, .014), (0, 0, r.uniform(-.25, .25)), bevel=0), -1 if i % 2 else 1, i // 2) for i in range(110)]
    b = M.burghi()
    pn = cyl(U.SAFF(), None, (0, 0, 0), .012, .20)
    SM = M.smoke(9, 3, (.34, .28, .20))

    def anim(t, lt, u):
        n = u * 112
        w = math.sin(34 * t)
        for i, (o, q, j) in enumerate(CD):
            f = max(0, min(1, (n - i) / 3))
            zz = .585 + .0165 * j
            o.location = (lerp(-.05, .62 * q + .02 * math.sin(3 * j) - (.12 if q > 0 else 0), f), lerp(1.75, 1.98, f), zz + .30 * math.sin(PI * f)) if f > 0 else (0, 0, -9)
        s = math.sin(2.2 * t)
        bu(T, t, lt, b, 0, 2.45, .30 * s * seg(u, .5, .6), z=.05, look=(.5 * s * seg(u, .5, .6), lerp(-.6, .5, seg(u, .5, .7))), wide=lerp(1.0, 1.4, seg(u, .5, .65)), brow=lerp(.4, .95, seg(u, .5, .65)), nod=.12 * (1 - seg(u, .5, .6)), tilt=.04 * w, arms=(1.5, 1.6 + .12 * w), blink=9)
        pn.location, pn.rotation_euler = (.12 + .05 * w, 1.72, .70), (.3, .3 + .2 * w, 0)
        SM(t, (.14, 1.74, .74), .7, .6, .2, .5, .045)
        dolly(u, (-.45, -.55, 1.05), (.20, -.75, 1.20), (.05, 2.0, .86), (.05, 2.0, 1.02), 22, (-.05, .05))
        return {}
    return anim


def s_next(S, T):
    """One more will be born here: Ziad walks over a floor that is the map of the land, small cones knee high; between them stands an empty place with a small wooden stake and a question... a lantern; it blinks; he moves it: here? there?"""
    KN = Kin(1400, 9, "aft35", 1., (.95, 3.6))
    fills(1.6)
    z = M.ziad((0, 2.6, -.05), 0)
    lm, lf = M.lamp((0, 0, 0), 1., 12)
    del KN

    def anim(t, lt, u):
        lf(1, t)
        a = ease(seg(u, .10, .30)) - 2 * ease(seg(u, .45, .66)) + ease(seg(u, .82, .96))
        h = math.sin(PI * seg(u, .10, .30)) + math.sin(PI * seg(u, .45, .66))
        x = .62 * a if a > 0 else .56 * a
        p = Vector((x, 1.98, .62 + .25 * h))
        lm.location, lm.rotation_euler = p, (.10 * math.sin(4 * t), .15 * math.sin(3.4 * t), 0)
        L_ = (x, -.62, .95 + .25 * h, .2, .0) if x > 0 else RL
        R_ = (x, -.62, .95 + .25 * h, .2, .0) if x <= 0 else RR
        zi(T, t, z, L_, R_, 1, yaw=.55 * a, pitch=.22, brows=.5, blink=lt - .9)
        dolly(u, (.80, -.95, 1.45), (-.45, -1.15, 1.25), (.05, 2.4, .85), (.0, 2.4, .88), 22, (.05, -.05))
        return {}
    return anim


def s_when(S, T):
    """When?! where?! I shall bring the bed! a whole tower of cradles on Burghi's back, ropes, bottles, a rattle; he races between the cones, brakes, listens at one, races on; the top cradle follows a little late."""
    KN = Kin(700, 6, "mrn35", 1.)
    del KN
    fills(1.4)
    b = M.burghi()
    CR = [M.cradle(None, .62) for _ in range(5)]
    D = W.Dots(200, (.30, .19, .09), .08, "dst")
    r = np.random.default_rng(5).random((200, 4))

    def anim(t, lt, u):
        X = lambda v: lerp(-1.5, .55, ease(seg(v, .0, .36))) + lerp(0, -1.0, ease(seg(v, .56, .92)))                # noqa: E731
        x = X(u)
        v_ = (X(min(1, u + .02)) - X(max(0, u - .02))) / .04
        s = abs(math.sin(12 * t)) * min(1, abs(v_) * .4)
        ls = seg(u, .38, .44) - seg(u, .54, .58)
        bu(T, t, lt, b, x, 2.5, lerp(.55, -.55, seg(u, .50, .58)), z=.03 + .05 * s, look=(.3 * (1 if u < .5 else -1), -.5 * ls), wide=1.35, brow=.9, tilt=-.05 * v_ * .5 + .25 * ls, arms=(2.2, 2.2), blink=9)
        for i, c in enumerate(CR):
            xx = X(u - .010 * (i + 1))
            c.location = (xx, 2.78, 1.36 + .27 * i + .05 * abs(math.sin(12 * t - .8 * i)) * min(1, abs(v_) * .4))
            c.rotation_euler = (0, .05 * math.sin(7 * t - i) + .08 * (x - xx) * (i + 1), .15 * math.sin(3 * i))
        q = (r[:, 0] + 1.6 * t) % 1
        D.set(np.stack([x - math.copysign(1, v_ if v_ else 1) * (.1 + 1.0 * q), 2.5 + .5 * (r[:, 1] - .5), .03 + .5 * r[:, 2] * q], -1), .035 * r[:, 3] * (1 - q) * min(1, abs(v_) * .4))
        dolly(u, (-.55, -1.05, .90), (.35, -1.25, 1.25), (-.15, 2.5, 1.15), (-.05, 2.5, 1.30), 21, (-.05, .05))
        return {}
    return anim


def s_listen(S, T):
    """Nobody knows. so they put devices that listen night and day: a small box between the grass; a needle; the sun goes, the moon comes, the needle writes on and on; a beetle runs over the line: it writes the steps of the beetle."""
    P.air("aft35", .75)
    a, q = np.meshgrid(np.linspace(-9, 9, 120), np.linspace(0, 20, 120))
    K.mesh("fld", np.stack([a, q, .12 * CO.noise(a * .5, q * .5, 3) - .08], -1).reshape(-1, 3), OK.grid(120, 120), K.pbr("w_kgr", (.075, .16, .040), .95, bump=.8, bscale=2.5, col2=(.24, .15, .045), cscale=.7))
    cn = M.Cone((-2.4, 14, 0), 4, 160, 50, 0, 0, watt=0)
    r = random.Random(3)
    for i in range(130):
        x, y = r.uniform(-2.6, 2.6), r.uniform(1.2, 5.5)
        if abs(x) < .62 and y < 2.4:
            continue
        for j in range(3):
            K.tube("grs", [(x + .03 * j, y, -.05), (x + .03 * j + r.uniform(-.04, .04), y, .16), (x + .03 * j + r.uniform(-.14, .14), y, .26 + .12 * r.random())], .009, mat("w_gr%d" % (j % 2), ((.06, .24, .05), (.16, .32, .045))[j % 2], .6), None, [1.3, 1, .2])
    bx = K.pbr("w_bx", (.030, .20, .13), .5, bump=.2, bscale=40, coat=.4)
    box(bx, None, (0, 1.75, .20), (.92, .62, .36), bevel=.03)
    box(H.COPPER(), None, (0, 1.75, .39), (.96, .66, .03), bevel=.01)
    dr = K.empty("drm", (0, 1.62, .54))
    cyl(M.CREAM(), dr, (0, 0, 0), .15, .74, (0, PI / 2, 0), 80)
    for x in (-.40, .40):
        cyl(H.COPPER(), None, (x, 1.62, .54), .165, .03, (0, PI / 2, 0))
    ln = K.tube("lin", [(0, 0, 0)] * 90, .0035, O.INK())
    nd = K.empty("ned", (0, 2.0, .74))
    K.tube("ned", [(0, 0, 0), (0, -.20, .03), (0, -.38, -.04)], .008, H.COPPER(), nd, [1.4, 1, .4])
    cyl(H.COPPER(), None, (0, 2.0, .56), .018, .36)
    BT = K.empty("btl", (0, 0, 0))
    ball(K.pbr("w_btl", (.020, .10, .060), .15, coat=1.), BT, (0, 0, .035), (.055, .038, .032))
    ball(O.INK(), BT, (-.058, 0, .028), (.020, .022, .017))
    LG = [K.tube("blg", [(.03 * (j % 3 - 1), .02 * q, .02), (.035 * (j % 3 - 1), .06 * q, .04), (.045 * (j % 3 - 1), .085 * q, 0)], .004, O.INK(), BT) for j in range(3) for q in (-1, 1)]
    sn = K.light("AREA", (-3, 0, 4), 300, (1, .80, .46), .8, (0, 1.8, .4))
    sn.visible_glossy = False

    def anim(t, lt, u):
        cn.set(t, 3.4, 3.6, 0, bombs=0, smk=0, fl=0)
        a = 2 * PI * 2 * u + .7
        d = max(0, math.sin(a))
        sn.location = (4 * math.cos(a), .2, 1.4 + 3 * abs(math.sin(a)))
        sn.rotation_euler = (Vector((0, 1.8, .4)) - sn.location).to_track_quat("-Z", "Y").to_euler()
        sn.data.energy, sn.data.color = 60 + 240 * d, (lerp(.45, 1, min(1, 3 * d)), lerp(.9, .80, min(1, 3 * d)), lerp(.75, .46, min(1, 3 * d)))
        bk = seg(u, .50, .86)
        f = lambda s: .010 * math.sin(31 * s) * math.sin(3.1 * s) + .006 * math.sin(47 * s)                 # noqa: E731
        amp = 1 + 5 * (0 < bk < 1)
        y0 = amp * f(t)
        nd.rotation_euler.z = y0 * 2.2
        P_ = []
        for i in range(90):
            s = i / 89
            th = PI / 2 + .15 - 2.0 * s
            am = 1 + 5 * (.50 < u - .10 * s < .86)
            P_.append((am * f(t - .9 * s) + .0, 1.62 - .153 * math.cos(th) * 1., .54 + .153 * math.sin(th)))
        A.pts(ln, P_)
        dr.rotation_euler.x = .9 * t
        BT.location = (lerp(.62, -.62, bk), 1.50, .405) if 0 < bk < 1 else ((.62, 1.5, -9))
        for j, o in enumerate(LG):
            o.location.x = .012 * math.sin(26 * t + 2.1 * j)
        dolly(u, (.55, .25, 1.05), (-.30, .10, .92), (.0, 1.8, .50), (.0, 1.8, .52), 24, (.05, -.05))
        return {}
    return anim


def s_whistle(S, T):
    """A whistle! I heard a whistle! he is born! Burghi flies through the maize, arms high, blanket behind him like a cape; stalks bend, corn rains; straight at us."""
    PL = M.field(.95, "aft35", 5, 1.0)
    fills(1.5)
    b = M.burghi()
    n = 30
    a, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, n))
    bl = K.mesh("cap", np.zeros((n * n, 3)), OK.grid(n, n), None)
    for m in (U.SAFF(), U.TERRA(), M.Y_G()):
        bl.data.materials.append(m)
    for i, p in enumerate(bl.data.polygons):
        p.material_index = ((i % (n - 1)) // 6 + (i // (n - 1)) // 6) % 3
    D = W.Dots(180, (.86, .55, .05), .15, "crn")
    r = np.random.default_rng(5).random((180, 5))

    def anim(t, lt, u):
        y = lerp(8.5, 1.75, ease(seg(u, 0, .92)) * .4 + .6 * seg(u, 0, .92))
        s = math.sin(13 * t)
        x = .16 * math.sin(3.2 * t)
        for e, p in PL:
            d = (e.location - Vector((x, y, 0))).length
            e.rotation_euler = (.03 * math.sin(1.7 * t + 9 * p), .55 * math.exp(-d * d / .5) * (1 if e.location.x > x else -1), 0)
        bu(T, t, lt, b, x, y, .08 * s, z=.03 + .10 * abs(s), look=(0, .15), wide=1.45, brow=.85, tilt=.10 * s, nod=-.06, arms=(2.8 + .2 * s, 2.8 - .2 * s), blink=9)
        A.put(bl, np.stack([x + a * (.22 + .30 * v), y + .22 + 1.15 * v, 1.02 + .10 * abs(s) - .10 * v + .10 * v * np.sin(7 * v - 12 * t + a)], -1).reshape(-1, 3))
        q = (r[:, 0] + 1.3 * t) % 1
        D.set(np.stack([x + (1.6 * (r[:, 1] - .5)) * (.4 + q), y + .4 + 1.2 * r[:, 2], 1.0 + 1.3 * q - 2.0 * q * q + .5 * r[:, 3]], -1), .020 * (.5 + .5 * r[:, 4]))
        dolly(u, (.25, -.75, .55), (-.15, -1.05, .75), (.0, 3, .90), (.0, 2, 1.02), 21, (.06, -.05))
        return {}
    return anim


def s_kettle(S, T):
    """This is the tea kettle: on three stones over a small fire a copper kettle screams, lid hops; Ziad with two cups beside it; Burghi comes to a stop before it with the open blanket; looks; wraps the kettle in all the same."""
    M.ground("aft35", .95)
    fills(1.5)
    corn = [M.maize((-3 + .42 * i, 4.8 + .4 * math.sin(3 * i), 0), 1.8, i) for i in range(15)]        # noqa: F841
    fr = M.fire((.18, 1.95, 0), .55, sticks=True)
    for i in range(3):
        a = 2.1 * i + .4
        K.prim("ico_sphere", "stn", K.pbr("w_blk", (.022, .017, .014), .95, bump=1., bscale=7, col2=(.060, .042, .032), cscale=3), None, loc=(.18 + .19 * math.cos(a), 1.95 + .19 * math.sin(a), .08), scale=(.10, .09, .13), subdivisions=3)
    from gobi import kettle
    kt = kettle()
    SM = M.smoke(26, 4, (.58, .50, .38))
    z = M.ziad((-.72, 2.45, 0), .45)
    CP = [V.lathe("tcp", [(0, 0), (.040, 0), (.060, .05), (.066, .10), (.060, .10), (.052, .05), (0, .012)], (U.TERRA(), M.Y_G())[i], None, n=40) for i in range(2)]
    b = M.burghi()
    n = 30
    aa, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    bl = K.mesh("cap", np.zeros((n * n, 3)), OK.grid(n, n), None)
    for m in (U.SAFF(), U.TERRA(), M.Y_G()):
        bl.data.materials.append(m)
    for i, p in enumerate(bl.data.polygons):
        p.material_index = ((i % (n - 1)) // 6 + (i // (n - 1)) // 6) % 3

    def anim(t, lt, u):
        fr(t, 1.)
        j = 1 - seg(u, .74, .80)
        kt.location, kt.rotation_euler = (.18 + .008 * math.sin(50 * t) * j, 1.95, .24 + .010 * abs(math.sin(38 * t)) * j), (0, 0, 0)
        SM(t, (-.10, 1.93, .54), .9 * j, 1.2, .25, .8, .10)
        zi(T, t, z, (.40, -.42, 1.10, .2, .2), (-.36, -.42, 1.06, .2, .2), 1, yaw=.55, pitch=.12, brows=lerp(.3, .75, seg(u, .7, .8)), blink=lt - .9)
        y0 = .45
        for i, (c, (x, y, h)) in enumerate(zip(CP, ((.40, -.42, 1.10), (-.36, -.42, 1.06)))):
            c.location = (-.72 + x * math.cos(y0) - y * math.sin(y0), 2.45 + x * math.sin(y0) + y * math.cos(y0) - .05, h + .02)
        k = ease(seg(u, .02, .16))
        w = ease(seg(u, .66, .80))
        bu(T, t, lt, b, lerp(1.9, .82, k), 2.2, -.62, z=.03 + .04 * abs(math.sin(9 * t)) * (k < 1), look=(-.5, lerp(-.35, -.55, w)), wide=lerp(1.4, 1.0, seg(u, .25, .5)), brow=lerp(.9, .5, w), tilt=-.10 * w, arms=(1.75, 1.75), blink=lt - 1.9)
        cx, cy, cz = lerp(lerp(1.4, .52, k), .20, w), lerp(1.72, 1.80, w), lerp(.82, .56, w)
        th = 1.15 * w
        X = cx + .30 * np.sin(aa * (1 + th)) / (1 + .25 * th)
        Y_ = cy - .06 * np.sin(5 * aa + 3 * t) * (1 - w) + .26 * w * (1 - np.cos(aa * (1 + th))) - .16 * w
        A.put(bl, np.stack([X, Y_, cz + v * .22 - .02 * np.cos(4 * aa)], -1).reshape(-1, 3))
        dolly(u, (-.20, -.75, 1.05), (.25, -.55, .98), (.05, 2.1, .82), (.10, 2.1, .78), 22, (-.05, .05))
        return {}
    return anim
