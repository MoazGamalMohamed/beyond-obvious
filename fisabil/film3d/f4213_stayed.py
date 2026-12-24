"""FILM 42, scene 13: and she stayed.

Lines: 0 B and in Mongolia... what happened to Rishe? | 1 Z perhaps the sand covered her... before she understood. | 2 B she could have run away! | 3 Z yes... she could. | 4 B but she opened her wings... | 5 Z and stayed over the eggs. | 6 B and we wrote: thief... | 7 Z that is the worst news story in history, Burghi. | 8 B give me the pen! I shall write the correction with my own hand!"""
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
    import marac as L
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
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import rishe as S0
    from rishe import FEA, TEAL, TOM, Chick, Nest, Rishe, egg, hb, keylight, page
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Arizona State University")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_wind)), dict(t0=w(1) - .3, f=live(s_wall)), dict(t0=w(2) - .3, f=live(s_road)), dict(t0=w(3) - .3, f=live(s_look)),
            dict(t0=w(4) - .3, f=live(s_wings)), dict(t0=w(5) - .3, f=live(s_cover)), dict(t0=w(6) - .3, f=live(s_word)), dict(t0=w(7) - .3, f=live(s_page)),
            dict(t0=w(8) - .3, f=live(s_pen))]


def _storm(k=1., n=700, seed=3):
    """Air full of sand: streaks that fly past. f(t, strength)."""
    D = W.Dots(n, (.80, .40, .14), .10, "e_stm")
    q = np.random.default_rng(seed).random((n, 4))

    def f(t, s=1., v=3.2):
        x = -4.5 + 9 * ((t * v * (.6 + .6 * q[:, 0]) / 9 + q[:, 1]) % 1)
        y = 1.4 + 7 * q[:, 2]
        z = 3.0 * q[:, 3] + .12 * np.sin(4 * t + 9 * q[:, 0])
        D.set(np.stack([x, y, z], 1), (.0022 + .0050 * q[:, 0]) * k * (q[:, 1] < s))
    return f


def s_wind(S, T):
    """Red evening in Mongolia, seventy-five million years ago; the wind turns over the first feather; she sits on her ring and lifts her head; far away stands something brown, as high as the sky, that was not there before."""
    S0.gobi(.95, "dus42", flat=9)
    a, c = np.meshgrid(np.linspace(-30, 30, 120), np.linspace(0, 1, 30))
    WL = K.mesh("wll", np.zeros((3600, 3)), OK.grid(120, 30), K.pbr("e_wll", (.34, .135, .045), 1., bump=1.2, bscale=1.5, col2=(.24, .090, .032), cscale=.4), None)
    v = Rishe(False, 1.15)
    S0.Nest((.35, 3.3, 0), 18, .60, 1.15, 1, 1.75)
    st = _storm(1., n=260)
    FE = ball(S0.FEA(2), None, (0, 0, 0), (.035, .008, .13))
    keylight(1.0, (0, 3, 1.0))

    def anim(t, lt, u):
        h = lerp(4.0, 10.5, ease(u))
        A.put(WL, np.stack([a, 27 + .8 * np.sin(.7 * a + .5 * t) + 1.2 * c, -1 + h * c * (1 + .12 * np.sin(.55 * a + .3 * t) + .06 * np.sin(1.7 * a - .5 * t))], -1).reshape(-1, 3))
        st(t, .3 + .7 * u, 2.2)
        k = ease(seg(u, .30, .48))
        v.put(t, (.35, 3.45, .04), 0, crouch=1., look=(-.7 * k, lerp(-.6, .2, k)), wide=lerp(.55, 1.0, k), blink=lt - 1., brow=lerp(.2, .9, k), wing=.75, lift=.05 * math.sin(7 * t) * u, turn=-.55 * k, nod=lerp(.3, -.05, k))
        f = seg(u, .12, .75)
        FE.location = (lerp(-.5, 3.4, f ** 1.5), 2.7, .10 + 1.3 * f + .15 * math.sin(9 * f))
        FE.rotation_euler = (3 * f, 1.2 + 9 * f, 2 * f)
        dolly(u, (.55, -.85, .95), (-.15, -.45, 1.15), (-.05, 3.1, 1.05), (.05, 3.1, 1.12), 24, (.03, -.02))
        return {}
    return anim


def s_wall(S, T):
    """The wall of sand comes over the cliffs, one after the other goes out; the light turns copper; the first grains run in little rivers between the eggs; she bends over and blows them away with her beak; more come."""
    S0.gobi(.85, "dus42", flat=9)
    a, c = np.meshgrid(np.linspace(-14, 14, 110), np.linspace(0, 1, 40))
    WL = K.mesh("wll", np.zeros((4400, 3)), OK.grid(110, 40), K.pbr("e_wll", (.34, .135, .045), 1., bump=1.2, bscale=1.5, col2=(.24, .090, .032), cscale=.4), None)
    v = Rishe(False, 1.15)
    S0.Nest((.20, 3.2, 0), 18, .62, 1.15, 1, 1.75)
    st = _storm(1.1, n=800)
    n = 110
    p, q = np.meshgrid(np.linspace(-1.9, 2.3, n), np.linspace(1.9, 4.6, n))
    SN = K.mesh("drf", np.zeros((n * n, 3)), OK.grid(n, n), bpy.data.objects["san"].data.materials[0], None)
    keylight(.95, (0, 3, 1.0))

    def anim(t, lt, u):
        y0 = lerp(27, 9.5, ease(u))
        A.put(WL, np.stack([a * (1 + .02 * y0), y0 + .9 * np.sin(.8 * a + .6 * t) - 1.6 * np.sin(PI * c) + 1.5 * c, -1 + 8.5 * c * (1 + .08 * np.sin(.7 * a + .4 * t))], -1).reshape(-1, 3))
        st(t, .35 + .65 * u, 3.4)
        d = np.hypot((p - .20), (q - 3.2) * 1.1)
        z = -.03 + .20 * u * np.exp(-((d - .95) / .30) ** 2) * (.75 + .25 * np.sin(4 * np.arctan2(q - 3.2, p - .2) + 1.5 * t)) + .012 * np.sin(16 * p - 6 * t + 3 * q)
        A.put(SN, np.stack([p, q, z], -1).reshape(-1, 3))
        bl = max(0, math.sin(2.6 * t)) ** 2 * seg(u, .25, .35)
        sd = math.sin(.85 * t)
        v.put(t, (.20, 3.35, .04), 0, crouch=1., look=(-.5 * sd, -.8), wide=.8, blink=lt - 1., brow=1.0, wing=.80, lift=.04 * math.sin(9 * t), turn=.55 * sd, nod=.45, head=(.12 * sd, -.16 - .06 * bl, -.20 - .05 * bl), jaw=.55 * bl)
        dolly(u, (-.55, -.45, 1.25), (.20, -.65, 1.05), (.05, 3.1, .85), (.08, 3.1, .90), 24, (-.03, .03))
        return {}
    return anim


def s_road(S, T):
    """The way out: between two rocks the sky is still bright, a green valley, her own footprints lead to it from an earlier day; the wind is in her back; only a few steps; Burghi stands there, waves with both arms: come!"""
    S0.gobi(1.0, "dus42", flat=8, cliffs=False)
    rk = K.pbr("e_rck", (.36, .135, .045), .95, bump=1.1, bscale=4, col2=(.25, .090, .032))
    r = random.Random(3)
    for s in (-1, 1):
        for i in range(7):
            ball(rk, None, (s * (1.85 + .55 * i) + .15, 6.6 + r.uniform(-.4, .8), .9 + .20 * i), (.75, .8, 1.6 + .30 * i), (0, r.uniform(-.15, .15), r.uniform(0, 3)))
    hb(glow("e_sky", (1, .56, .17), .75), None, (0, 26, 6), (32, .05, 12), bevel=0)
    a, c = np.meshgrid(np.linspace(-8, 8, 60), np.linspace(9, 25, 50))
    K.mesh("val", np.stack([a, c, .10 + .35 * np.sin(.6 * a + .3 * c) + .05 * (c - 9)], -1).reshape(-1, 3), OK.grid(60, 50), K.pbr("e_val", (.080, .20, .055), .95, bump=.9, bscale=6, col2=(.12, .26, .070), cscale=.8), None)
    K.light("AREA", (0, 12, 4.5), 700, (1, .78, .42), 4., (0, 3, 0)).visible_glossy = False
    dk = K.pbr("e_prt", (.22, .080, .028), .95)
    for i in range(9):
        q = i / 8
        x, y = .18 * (-1) ** i + .55 * (1 - q) ** 2, 2.35 + 4.8 * q
        for g in (-.5, 0, .5):
            ball(dk, None, (x + .085 * math.sin(g), y + .085 * math.cos(g), .012), (.024, .080, .006), (0, 0, -g))
    b, v = S0.burghi(visor=False), Rishe(False, 1.25)
    S0.Nest((.95, 2.9, 0), 18, .55, 1.15, 1, 1.75)
    st = _storm(1., n=420)
    keylight(.80, (0, 3, 1.0))

    def anim(t, lt, u):
        st(t, .6, 3.4)
        w = math.sin(9 * t)
        bu(T, t, lt, b, -.45, 4.3, .10, z=.12 * abs(math.sin(5 * t)), look=(.5, -.1), wide=1.2, brow=1.25, tilt=.12 * w, arms=(1.7 + .35 * w, 1.7 - .35 * w), blink=lt - 1.2)
        lk = ease(seg(u, .25, .45))
        v.put(t, (.95, 3.05, .04), lerp(-.25, -.55, lk), crouch=1., look=(-.8 * lk, .1), wide=.8, blink=lt - 1., brow=.8, wing=.70, lift=.05 * math.sin(10 * t), turn=-.75 * lk, nod=.05)
        dolly(u, (.55, -.85, 1.25), (.10, -.55, 1.40), (.10, 4.0, 1.05), (.0, 4.0, 1.12), 24, (.03, -.03))
        return {}
    return anim


def s_look(S, T):
    """Her face, very near: in one eye the bright gap between the rocks, in the other the eggs; the sand draws lines over her cheek; she blinks once; she turns her head away from the light, down."""
    P.air("dus42", .85)
    hb(glow("e_sky", (1, .70, .32), .55), None, (-7.5, 9, 2.2), (2.2, .05, 1.7), bevel=0)
    v = Rishe(False, 2.2)
    a, c = np.meshgrid(np.linspace(-14, 14, 90), np.linspace(0, 1, 30))
    WL = K.mesh("wll", np.zeros((2700, 3)), OK.grid(90, 30), K.pbr("e_wll", (.34, .135, .045), 1., bump=1.2, bscale=1.5, col2=(.24, .090, .032), cscale=.4), None)
    st = _storm(1.25, n=800)
    KL = K.light("AREA", (-2.6, 1.2, 2.2), 95, (1, .80, .46), 1.0, (0, 3, 1.4))
    KL.visible_glossy = False
    WK = [ball(glow("e_ref%d" % i, ((1, .74, .34), (.35, 1, .62))[i], 1.6), None, (0, 0, -9), .02) for i in range(2)]
    keylight(.75, (0, 3, 1.4))

    def anim(t, lt, u):
        A.put(WL, np.stack([a, 11 + .9 * np.sin(.8 * a + .6 * t), -2 + 9 * c * (1 + .05 * np.sin(.7 * a + .4 * t))], -1).reshape(-1, 3))
        st(t, 1., 4.2)
        dn = ease(seg(u, .56, .80))
        v.put(t, (.10, 3.6, -1.52), 0, look=(lerp(-.8, .3, dn), lerp(.05, -.9, dn)), wide=lerp(.75, .55, dn), blink=lt - .42 * (lt / max(u, 1e-6)), brow=.9, turn=lerp(-.38, .22, dn), nod=.42 * dn, head=(0, -.02 * dn, -.06 * dn), wing=.3)
        for i, (o, (_s, w, p, g, li, br)) in enumerate(zip(WK, v.ey)):
            m = p.matrix_world
            e = Vector((.35, -.80, .55)) if i == 0 else Vector((.30, -.80, .55))
            o.location = m @ e if dn < .5 or i == 1 else (0, 0, -9)
            o.scale = (.026, .010, .034) if i == 0 else (.022, .010, .016)
        dolly(u, (-.35, .55, 1.62), (.10, .75, 1.55), (.0, 3.2, 1.60), (.05, 3.2, 1.45), 32, (-.03, .03))
        return {}
    return anim


def s_wings(S, T):
    """Slowly she opens her wings: one, the other, feather by feather like a fan, until they lie over every egg like a roof; the storm tears at the ends; under the wings it is quiet and golden."""
    S0.gobi(.80, "dus42", flat=9)
    v = Rishe(False, 1.25)
    NS = S0.Nest((.05, 3.25, 0), 20, .72, 1.12, 1, 1.75)
    L = _egglight(NS)
    st = _storm(1.15, n=900)
    KL = K.light("POINT", (.05, 2.75, .40), 0, (1, .62, .24), .3)
    KL.visible_glossy = False
    keylight(.90, (0, 3, 1.0))

    def anim(t, lt, u):
        st(t, 1., 4.0)
        k1, k2 = ease(seg(u, .12, .46)), ease(seg(u, .36, .70))
        fl = .05 * math.sin(12 * t) + .03 * math.sin(19 * t)
        v.put(t, (.05, 3.42, .04), 0, crouch=1., look=(.25 * math.sin(1.1 * t), -.7), wide=.55, blink=lt - 1.1, brow=.8, wing=lerp(.10, 1.12, k1), wing2=lerp(.10, 1.12, k2), lift=.55 * math.sin(PI * (k1 + k2) / 2) + fl * .6 - .04, nod=.28, turn=lerp(-.35, .35, seg(u, .2, .6)) * (1 - seg(u, .7, .85)), head=(0, -.05, -.05))
        q = ease(seg(u, .55, .9))
        for s in L:
            s.default_value = .30 * q * (.85 + .15 * math.sin(3 * t))
        KL.data.energy = 22 * q
        dolly(u, (.45, -.75, 1.45), (-.10, -.75, 1.10), (.02, 3.1, .98), (.05, 3.1, .88), 23, (.03, -.02))
        return {}
    return anim


def _egglight(NS, es=0.):
    """Gives every egg of a nest a skin that can glow from inside; returns the inputs."""
    L = []
    for i, e in enumerate(NS.eggs):
        m = K.pbr("e_lte%d" % i, ((.060, .24, .165), (.045, .20, .15))[i % 2], .45, bump=.35, bscale=34, coat=.35, emit=(1, .50, .13), es=es)
        o = e.children[0] if e.children else e
        o.data.materials.clear()
        o.data.materials.append(m)
        L.append(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
    return L


def s_cover(S, T):
    """The sand rises, soft as snow: first the feet of the hill, the wings, the back; she draws in her head and lays it down on the ring; the last thing is the crest; then only a round dune, the wind stops, one star."""
    P.air("ngt42", .62)
    O.stars(300, 6, 62., 1.5)
    v = Rishe(False, 1.25)
    S0.Nest((.05, 3.6, 0), 20, .72, 1.12, 1, 1.75)
    n = 190
    a, c = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-1, 15, n))
    SN = K.mesh("drf", np.zeros((n * n, 3)), OK.grid(n, n), K.pbr("v_san", (.46, .175, .055), .95, bump=.5, bscale=18, col2=(.58, .27, .085), cscale=.8), None)
    q = np.random.default_rng(3).random((520, 4))
    FL = W.Dots(520, (.80, .42, .15), .14, "e_flk")
    ST = ball(glow("e_one", (1, .88, .55), 6.), None, (3.2, 30, 9.5), .10)
    K.light("AREA", (-3.5, 2, 5), 190, (1, .80, .48), 2.5, (0, 3.4, 0)).visible_glossy = False
    keylight(.70, (0, 3.2, 1.0))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .80))
        d = np.hypot((a - .05) / 1.55, (c - 3.6) / 1.10)
        hill = lerp(.0, 1.02, k) * np.exp(-(d / 1.0) ** 2)
        z = lerp(-.05, .16, k) + hill + .012 * np.sin(11 * c + 2.2 * np.sin(1.3 * a)) + .15 * np.sin(.5 * a + .3 * c) * np.clip((c - 7) / 4, 0, 1)
        A.put(SN, np.stack([a, c, z], -1).reshape(-1, 3))
        dn = ease(seg(u, .10, .48))
        v.put(t, (.05, 3.75, .02), 0, crouch=1., look=(0, -.8), wide=lerp(.50, .02, ease(seg(u, .30, .50))), blink=99, brow=.7, wing=1.12, lift=-.06, nod=.25 + .30 * dn, head=(-.10 * dn, -.08 * dn, -.46 * dn), tilt=.35 * dn)
        f = (t * .42 + q[:, 0]) % 1
        FL.set(np.stack([-3 + 6 * q[:, 1] + .5 * np.sin(1.2 * t + 9 * q[:, 3]), 1.6 + 5 * q[:, 2], 3.3 * (1 - f)], 1), (.004 + .006 * q[:, 3]) * (1 - seg(u, .74, .92)))
        ST.scale = (.10 * ease(seg(u, .82, .94)) * (1 + .1 * math.sin(5 * t)) + .0001,) * 3
        dolly(u, (.25, -.85, 1.35), (-.05, -1.75, 1.75), (.05, 3.3, .85), (.10, 4.0, 1.25), 24, (.02, 0))
        return {}
    return anim


def s_word(S, T):
    """The old front page lies on the dune, half covered, the masked thief upwards; Burghi stands in front of it, eyeshade in his claws; he wipes the sand off the mask with the edge of his claw: under the mask is her face."""
    P.air("ngt42", .85)
    O.stars(300, 6, 62., 1.5)
    n = 120
    a, c = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-1, 15, n))
    d = np.hypot((a - .75) / 1.7, (c - 4.2) / 1.2)
    K.mesh("drf", np.stack([a, c, .90 * np.exp(-d ** 2) + .012 * np.sin(11 * c + 2.2 * np.sin(1.3 * a))], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("v_san", (.46, .175, .055), .95, bump=.5, bscale=18, col2=(.58, .27, .085), cscale=.8), None)
    PG_ = S0.page(None, (.62, 2.85, .74), 1.55, (-.42, 0, -.10), kind="thief")
    sd = bpy.data.objects["drf"].data.materials[0]
    for x, y, z, s in ((.15, 2.62, .16, (.42, .22, .10)), (1.05, 2.70, .20, (.50, .22, .12)), (.62, 2.58, .10, (.60, .2, .10))):
        ball(sd, None, (x, y, z), s)
    # the mask is a small bar of its own that can be wiped off
    dk = [o for o in PG_.children_recursive if abs(o.location.x + .075) < 1e-4 and abs(o.location.z - .172) < 1e-4]
    EY = [ball(S0.CREAM(), PG_, (-.075 + q * .013, -.0155, .172), (.0105, .002, .0120)) for q in (-1, 1)]
    EI = [ball(S0.INK(), PG_, (-.075 + q * .013, -.0180, .171), (.0045, .002, .0055)) for q in (-1, 1)]
    b = S0.burghi(visor=False)
    VS = K.empty("hat", (0, 0, 0))
    V.lathe("hat", [(.12, .06), (.26, .0), (.255, -.006), (.115, .05)], K.pbr("e_vis", (.030, .20, .085), .2, coat=1.), VS, n=50)
    ring(O.BRASS(), VS, (0, 0, .06), .125, .014)
    K.light("AREA", (-3.0, 1.5, 4.5), 170, (1, .82, .50), 1.6, (.4, 3, .6)).visible_glossy = False
    keylight(.85, (0, 2.9, 1.0))
    s0 = [tuple(o.scale) for o in dk]

    def anim(t, lt, u):
        k = ease(seg(u, .44, .68))
        for o, s in zip(dk, s0):
            o.scale = (s[0] * max(.0001, 1 - k), s[1], s[2])
        for o in EY + EI:
            o.scale.z = max(.0001, (.0120 if o in EY else .0055) * k)
        ap = ease(seg(u, .04, .36))
        bu(T, t, lt, b, lerp(-1.35, -.62, ap), 2.62, .72, z=0, look=(.6, -.35), wide=1.0, brow=1.3, nod=.14, tilt=-.10, arms=(.9, lerp(1.0, 1.50, ap) + .08 * math.sin(8 * t) * (0 < k < 1)), blink=lt - 1.3)
        VS.location, VS.rotation_euler = (lerp(-1.35, -.62, ap) - .34, 2.36, .62), (PI / 2 - .2, 0, .5)
        dolly(u, (-.35, -.55, 1.35), (.20, .15, 1.25), (-.05, 3.0, .92), (.18, 2.9, .88), 25, (-.02, .02))
        return {}
    return anim


def s_page(S, T):
    """The printing house, all lamps out but one; the press is silent; the hanging pages with the thief turn slowly in the draught; Ziad takes one down, folds it once, twice, lays it in a drawer and pushes the drawer shut."""
    PR = S0.newsroom(.50)
    PR.set(1.2, .6, pages=False)
    z, b = S0.ziad(), S0.burghi()
    HP = [S0.page(None, (-1.9 + .62 * i, 4.4 + .25 * (i % 2), 2.02), .62, old=True) for i in range(7)]
    K.tube("lin", [(-3, 4.45, 2.30), (0, 4.5, 2.27), (3, 4.45, 2.30)], .008, S0.INK(), None)
    DK_ = K.empty("drw", (.62, 2.95, 0))
    hb(S0.WALN(0), DK_, (0, .12, .45), (.50, .34, .45), bevel=.02)
    for i in range(3):
        if i < 2:
            hb(S0.WALN(2), DK_, (0, -.225, .16 + .27 * i), (.44, .012, .12), bevel=.008)
            ball(O.BRASS(), DK_, (0, -.25, .16 + .27 * i), .024)
    DR = K.empty("dra", (0, 0, .75), DK_)
    hb(S0.WALN(2), DR, (0, -.225, 0), (.44, .012, .115), bevel=.008)
    hb(S0.WALN(1), DR, (0, 0, -.10), (.42, .22, .008), bevel=0)
    for s in (-1, 1):
        hb(S0.WALN(1), DR, (s * .42, 0, -.02), (.008, .22, .09), bevel=0)
    ball(O.BRASS(), DR, (0, -.25, 0), .024)
    FP = S0.page(None, (0, 0, 0), .60, old=True)
    F2 = hb(mat("v_old", (.56, .42, .18), .95), None, (0, 0, -9), (.18, .008, .12), bevel=.002)
    K.light("SPOT", (.4, 2.2, 3.0), 420, (1, .76, .42), .12, (.2, 3.0, .8), angle=50, blend=.6).visible_glossy = False
    keylight(.80, (0, 2.9, 1.1))

    def anim(t, lt, u):
        for i, p in enumerate(HP):
            p.rotation_euler = (.05 * math.sin(1.1 * t + i), 0, .30 * math.sin(.7 * t + 1.3 * i))
        op = ease(seg(u, .10, .26)) * (1 - ease(seg(u, .76, .92)))
        DR.location.y = -.34 * op
        z.location = (-.28, 2.85, 0)
        f1, f2, dn = ease(seg(u, .26, .38)), ease(seg(u, .42, .52)), ease(seg(u, .56, .70))
        zi(T, t, z, (lerp(.40, .74, dn), -.36, lerp(1.16, .98, dn), .3, .4), (lerp(-.02, .40, dn), -.42, lerp(1.16, .98, dn), .2, .4) if u < .76 else (-.24, -.30, 1.0, -.1, .1), 1, yaw=.30, pitch=.22, brows=.2, tilt=-.04, blink=lt - .8)
        c = Vector((-.28 + .19, 2.38, 1.24)).lerp(Vector((.62, 2.52, .74)), dn)
        FP.location = c if f2 < .5 else (0, 0, -9)
        FP.scale = (.60 * (1 - .5 * f2), .60, .60 * (1 - .5 * f1))
        F2.location = c if f2 >= .5 else (0, 0, -9)
        F2.location.y += (-.34 * op + .34) if (f2 >= .5 and dn >= 1) else 0
        F2.rotation_euler = (lerp(-.1, PI / 2, dn), 0, .1)
        F2.scale = F20
        bu(T, t, lt, b, 1.62, 2.95, -.62, z=0, look=(-.6, -.2), wide=.6, brow=1.15, nod=.16, tilt=.05, arms=(.85, .85), blink=lt - 1.2)
        dolly(u, (-.45, -.55, 1.35), (.20, -.25, 1.25), (.05, 3.0, 1.10), (.15, 3.0, 1.05), 24, (-.02, .02))
        return {}
    F20 = tuple(F2.scale)
    return anim


def s_pen(S, T):
    """Burghi slams the eyeshade on his head, takes a pen as long as himself out of the inkwell like a sword; ink flies; he writes over the whole width of the paper on the floor, rides on the pen; behind him the lamps go on, one after the other."""
    S0.newsroom(.55, press=False)
    b, z, v = S0.burghi(), S0.ziad(), Rishe(True, 1.0)
    hb(S0.CREAM(), None, (0, 2.6, .004), (2.4, .95, .004), bevel=0)
    PN = K.empty("pen", (0, 0, 0))
    V.lathe("pen", [(0, 0), (.022, .06), (.050, .16), (.045, .22)], O.BRASS(), PN, n=24)
    V.lathe("pnh", [(.045, .22), (.055, .55), (.035, 1.05), (.012, 1.35), (0, 1.36)], S0.TEAL(0), PN, n=24)
    for i in range(9):
        for s in (-1, 1):
            ball(S0.FEA(i), PN, (s * .10, 0, .80 + .075 * i), (.13, .010, .040), (0, s * -.75, 0))
    s = np.linspace(0, 1, 160)
    X_ = -1.95 + 3.7 * s
    Y_ = 2.30 + .20 * np.sin(34 * s) * (.6 + .4 * np.sin(9 * s)) + .10 * np.sin(13 * s)
    IK_ = K.tube("inl", [(0, 0, 0)] * 160, .026, K.pbr("e_ink", (.020, .040, .030), .15, coat=1.), None)
    SP = S0.Splash(50, (.030, .060, .045), .0, 5, .014)
    LP = [K.light("SPOT", (x, 3.6, 2.7), 0, (1, .76, .42), .15, (x, 3.6, 0), angle=120, blend=.8) for x in (-2.2, 0, 2.2)]
    for l in LP:
        l.visible_glossy = False
    keylight(.9, (0, 2.8, 1.0))

    def anim(t, lt, u):
        for i, l in enumerate(LP):
            l.data.energy = 330 * ease(seg(u, .10 + .12 * i, .15 + .12 * i))
        k = seg(u, .16, .96)
        m = max(1, int(k * 159))
        x, y = np.interp(k, s, X_), np.interp(k, s, Y_)
        P_ = np.stack([X_, Y_, np.full(160, .012)], 1)
        P_[m:] = (x, y, .012)
        A.pts(IK_, [tuple(p) for p in P_])
        on = k > 0
        PN.location = (x, y, .010) if on else (-1.62, 2.35, .30 + .5 * ease(seg(u, .04, .12)))
        PN.rotation_euler = (-.42, -.22 + .10 * math.sin(20 * t) * on, 0)
        SP.set(lt, int(lt / .55) * .55, (x, y, .05), .55) if on else SP.set(0, 1, (0, 0, -9), .1)
        ry = .07 * abs(math.sin(9 * t)) * on
        bu(T, t, lt, b, x - .30, y + .50, .15 + .15 * math.sin(8 * t), z=ry + .08, look=(.4, -.5), wide=.9, brow=-.75, nod=.05, tilt=.12 * math.sin(9 * t), arms=(1.35, 1.65), blink=lt - 1.3)
        z.location = (-1.75, 3.85, 0)
        zi(T, t, z, (.40, -.40, 1.15, .4, .4), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.35, brows=.8, tilt=.05, blink=lt - .7)
        v.put(t, (1.75, 3.95, 0), -.35, look=(-.5, -.3), wide=.75, blink=lt - .9, brow=.8, head=(0, 0, .02), tilt=.08 * math.sin(1.4 * t))
        dolly(u, (-.95, -.75, 1.75), (.55, -.65, 1.55), (-.45, 3.0, .85), (.35, 3.0, .85), 23, (-.05, .05))
        return {}
    return anim
