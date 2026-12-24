"""FILM 40, scene 7: the last photo.

Lines: 0 Z and after six billion kilometres... they told him: look behind you! | 1 B a souvenir photo! did the Earth smile? | 2 Z this is the Earth. | 3 B where? I see nothing but dust! | 4 Z this dust... is us. | 5 B all of us? and the seas? and my grandmother? | 6 Z all who ever lived... in one ray. | 7 B and what did he do after the photo? | 8 Z he closed his eyes... for ever."""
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
SOURCES = [(0, 0, "Planetary Society"), (6, 6, "Planetary Society"), (8, 8, "Planetary Society")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_far)), dict(t0=w(1) - .3, f=live(s_album)), dict(t0=w(2) - .3, f=live(s_ray)), dict(t0=w(3) - .3, f=live(s_wipe)),
            dict(t0=w(4) - .3, f=live(s_us)), dict(t0=w(5) - .3, f=live(s_granny)), dict(t0=w(6) - .3, f=live(s_all)), dict(t0=w(7) - .3, f=live(s_ask)),
            dict(t0=w(8) - .3, f=live(s_close))]


def beam(par, a, b, w0, w1, col=(1, .66, .26), k=.5, name="s_ray"):
    """A soft ray: a flat strip whose light fades to its edges, faces -y."""
    m = K.pbr(name, (1, 1, 1), 1.).copy()
    m.use_nodes = True
    nt = m.node_tree
    out = next(n_ for n_ in nt.nodes if n_.type == "OUTPUT_MATERIAL")
    at = nt.nodes.new("ShaderNodeVertexColor")
    at.layer_name = "Col"
    em, tr, mx = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
    em.inputs[0].default_value, em.inputs[1].default_value = (*col, 1), 1.
    sp = nt.nodes.new("ShaderNodeSeparateColor")
    nt.links.new(at.outputs[0], sp.inputs[0])
    nt.links.new(sp.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    n, h = 25, 30
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    sd = d.cross(Vector((0, 1, 0))).normalized()
    v_, c_ = [], []
    for j in range(h):
        f = j / (h - 1)
        for i in range(n):
            q = -1 + 2 * i / (n - 1)
            v_.append(tuple(a.lerp(b, f) + sd * q * lerp(w0, w1, f)))
            c_.append((k * math.exp(-4.5 * q * q) * (1 - abs(q) ** 6) * (.55 + .45 * math.sin(PI * min(1, f * 1.1 + .1))),) * 3 + (1,))
    o = K.mesh("ray", v_, OK.grid(n, h), m, par)
    at_ = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    at_.data.foreach_set("color", np.array(c_, dtype=float).ravel())
    o.data.materials.clear()
    o.data.materials.append(m)
    o.visible_shadow = False
    return o


def s_far(S, T):
    """Very far out: the postman small and alone, the Sun only a bright star; the bicycle stops; slowly he turns his head back over the whole way he has come."""
    st = S0.night(1500, 81, look="drk40")
    SN = ball(glow("s_far", (1, .84, .50), 5.), None, (3.4, 20, 2.6), .085)
    ha = [K.prim("uv_sphere", "hlo", glow("s_hl%d" % i, (1, .66, .28), (.10, .05)[i]), None, loc=(3.4, 20.3 + i, 2.6), segments=40, ring_count=20, radius=(.24, .5)[i]) for i in range(0)]
    K.light("SUN", (0, 0, 0), 2.6, (1, .80, .52), .01, (-.45, -.62, -.30))
    keylight(.75, (-.4, 4.2, 1.))
    v = Postman(True, s=.9)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .40, .72))
        x = -.9 + .7 * ease(seg(u, 0, .40))
        v.E.location, v.E.rotation_euler = (x, 4.6, .10 + .03 * math.sin(1.4 * t)), (0, .02 * math.sin(1.4 * t), lerp(-.25, .85, k))
        v.pose(t, go=3 * x, look=(lerp(.5, 1., k), .2 + .5 * k), wide=.35 + .35 * k, brow=.3 + .5 * k, blink=lt - 1.2, smile=.6 * k, dish=(-.12 * k, .10 * k))
        dolly(u, (-1.35, -1.9, 1.15), (.10, -1.2, 1.45), (.5, 5, 1.35), (.45, 5, 1.45), 22, (-.05, .03))
        return {}
    return anim


def s_album(S, T):
    """Burghi has set up a garden backdrop in the office: he combs his spring, holds a frame round his own face, smiles with his one tooth and pops a flash."""
    st, LS = S0.office(1.2, seed=61, window=(-1.6, 1.4))
    keylight(.9, (0, 2.4, 1.2))
    b = S0.burghi()
    hb(mat("s_bdr", (.66, .50, .22), .9, bump=.2, bscale=5), None, (0, 3.02, 1.15), (1.15, .02, .95), bevel=0)
    ball(mat("s_bhl", (.13, .30, .10), .9), None, (-.55, 3.00, .32), (.75, .015, .42))
    ball(mat("s_bh2", (.18, .36, .11), .9), None, (.55, 2.99, .28), (.80, .012, .34))
    ball(U.SAFF(), None, (.62, 2.99, 1.62), (.17, .010, .17))
    cyl(S0.WALN(1), None, (0, 2.99, 2.12), .030, 2.45, (0, PI / 2, 0))
    FR = K.empty("frm", (0, 0, 0))
    for p, h in (((0, 0, .36), (.44, .03, .045)), ((0, 0, -.36), (.44, .03, .045)), ((.40, 0, 0), (.045, .03, .32)), ((-.40, 0, 0), (.045, .03, .32))):
        hb(GOLD(), FR, p, h, bevel=.014)
    fl = K.light("POINT", (.2, .6, 1.8), 1, (1, .93, .74), .15)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .05, .30))
        q = (lt * 1.05) % 1
        f = max(0, 1 - 9 * q) * (lt > 1.)
        fl.data.energy = 150 * f
        bu(T, t, lt, b, 0, 2.55, .08 * math.sin(2 * t), z=.12, look=(.1, .1), wide=.7 + .5 * k, brow=.6, tilt=.12 * math.sin(2.4 * t) * k, arms=(1.62 + .12 * k, 1.62 + .12 * k), blink=9 if f < .1 else 0.)
        FR.location, FR.rotation_euler = (.0 + .05 * math.sin(2.4 * t), 2.02, lerp(.75, 1.40, k)), (0, .10 * math.sin(2.4 * t), 0)
        dolly(u, (.65, -.65, 1.10), (-.30, -.35, 1.45), (0, 2.4, 1.18), (0, 2.4, 1.32), 25, (.06, -.04))
        return {}
    return anim


def s_ray(S, T):
    """The real picture: dark, three soft slanting rays; in the brightest one, halfway up, a single green-white grain. Nothing moves but the camera, very slowly."""
    P.air("drk40", .5)
    g = np.random.default_rng(31)
    gr = W.Dots(500, (.30, .22, .10), .10, "s_gra")
    gr.set(np.stack([g.uniform(-4, 4, 500), np.full(500, 6.3), g.uniform(-1.4, 3.8, 500)], 1), g.uniform(.002, .006, 500))
    beam(None, (-2.3, 6.2, -2.), (-1.0, 6.2, 5.), .30, .42, (.62, .52, .20), .22)
    beam(None, (.2, 6.1, -2.), (1.5, 6.1, 5.), .34, .46, (.95, .52, .16), .50, "s_ra2")
    beam(None, (2.1, 6.2, -2.), (3.3, 6.2, 5.), .22, .34, (.40, .46, .20), .16, "s_ra3")
    e = ball(glow("s_ert", (.62, 1, .74), 3.4), None, (.86, 6.0, 1.55), .017)
    K.light("AREA", (0, 0, 3), 6, (1, .8, .5), 2., (0, 6, 1))

    def anim(t, lt, u):
        s = 1 + .22 * math.sin(3 * t)
        e.scale = (s,) * 3
        dolly(u, (.10, -1.6, 1.35), (.62, .6, 1.52), (.45, 6, 1.42), (.80, 6, 1.54), 25, (-.03, .03))
        return {}
    return anim


def s_wipe(S, T):
    """The print on the counter; Burghi blows, breathes on it, wipes it with his sleeve, once more; the speck stays; his eye comes down to the paper."""
    st, LS = S0.office(1.1, seed=62, window=(-1.6, 1.6))
    keylight(.8, (0, 2.3, 1.2))
    C_, bl = S0.counter((0, 2.0, 0), 2.2)
    PH = K.empty("pho", (0, 1.86, .915))
    PH.rotation_euler = (.14, 0, 0)
    hb(S0.CREAM(), PH, (0, 0, -.006), (.44, .33, .004), bevel=.002)
    hb(mat("s_phb", (.012, .022, .018), .30), PH, (0, .015, 0), (.40, .28, .004), bevel=0)
    for x, w_, c in ((-.16, .030, (.10, .085, .03)), (.09, .042, (.36, .20, .055)), (.27, .022, (.07, .08, .035))):
        K.mesh("pry", [(x - .06 - w_, -.262, .006), (x - .06 + w_, -.262, .006), (x + .06 + w_, .292, .006), (x + .06 - w_, .292, .006)], [(0, 1, 2, 3)], glow("s_pr%d" % int(100 * w_ * 10), c, .7), PH)
    ball(glow("s_ert", (.62, 1, .74), 3.4), PH, (.095, .03, .010), .0075)
    CL = K.mesh("clt", [(0, 0, 0)] * 81, OK.grid(9, 9), S0.TOM(), None)
    b = S0.burghi()

    def anim(t, lt, u):
        st(t)
        k = seg(u, .12, .62)
        a = 16 * k
        cx, cy = .16 * math.cos(a) * (k > 0) + .02, 1.88 + .12 * math.sin(a)
        off = ease(seg(u, .64, .74))
        dn = ease(seg(u, .66, .80))
        cx, cz = lerp(cx, -.62, off), .955 + .25 * off
        A.put(CL, [(cx - .11 + .0275 * i + .01 * math.sin(3 * j + a), cy - .11 + .0275 * j, cz + .018 + .016 * math.sin(2.1 * i + a) * math.cos(1.7 * j) + (.0 if off < .1 else -.10 * off * math.sin(PI * i / 8))) for j in range(9) for i in range(9)])
        bu(T, t, lt, b, .02 + .05 * math.sin(a) * (1 - off), 2.42, 0, z=.30 - .03 * dn, look=(.2 * math.sin(a) * (1 - dn), -.9), wide=.5 + .8 * dn, brow=.5 + .4 * dn, nod=.26 * dn + .08, tilt=.08 * math.sin(a), arms=(1.05 + .20 * math.sin(a) * (1 - off), 1.15), blink=lt - 2.4)
        dolly(u, (.75, .05, 1.95), (-.42, .25, 1.72), (.02, 2.05, 1.05), (.03, 2.1, 1.10), 25, (.06, -.05))
        return {}
    return anim


def s_us(S, T):
    """Fly into the grain: from a dot in the ray it grows... and is a whole, living, turning globe; then the camera lets it become small again."""
    P.air("drk40", .6)
    st = O.stars(500, 83, 70., .7)
    beam(None, (-1.7, 10.0, -5.), (1.4, 10.0, 8.), .75, 1.05, (.95, .52, .16), .42, "s_ra2")
    E_ = G.earth((0, 9, 1.2), 1., air=True)
    K.light("SUN", (0, 0, 0), 3.4, (1, .86, .62), .01, (.62, .70, -.25))
    K.light("AREA", (2.5, 4, 3), 50, (.62, 1, .74), 2., (0, 9, 1.2))

    def anim(t, lt, u):
        st(t)
        k = seg(u, .0, .58)
        s = .012 + .90 * ease(k) ** 2.2 - .28 * ease(seg(u, .72, 1))
        R_ = E_[0] if isinstance(E_, (tuple, list)) else E_
        R_.scale = (s,) * 3
        R_.rotation_euler.z = .35 * t
        dolly(u, (.45, -.4, 1.5), (-.25, 1.2, 1.15), (.08, 9, 1.25), (0, 9, 1.2), 25, (-.05, .04))
        return {}
    return anim


def s_granny(S, T):
    """On a tiny green globe under one ray: a palm-high sea with a boat, a house; granny Burghi in a rocking chair knits a scarf that goes once round the globe; she waves."""
    P.air("drk40", .9)
    st = O.stars(500, 84, 70., .8)
    beam(None, (-2.4, 6.5, -3.), (1.3, 6.5, 7.), .9, 1.3, (.95, .52, .16), .34, "s_ra2")
    keylight(1.3, (0, 3.2, 1.0))
    G0 = K.empty("glb", (0, 3.4, -.85))
    K.prim("uv_sphere", "glb", mat("s_gbg", (.13, .32, .10), .9, bump=.6, bscale=9, col2=(.24, .42, .12), cscale=2), G0, segments=120, ring_count=60, radius=1.5)
    sea_ = K.prim("uv_sphere", "gsa", mat("s_gbs", (.020, .17, .17), .18, coat=1., bump=.3, bscale=11), G0, loc=(.62, -.18, .22), segments=90, ring_count=45, radius=1.13)

    def on(a, b_, r_=1.5):
        return Vector((r_ * math.sin(a) * math.cos(b_), r_ * math.sin(a) * math.sin(b_), r_ * math.cos(a)))
    BT = K.empty("bot", (0, 0, 0), G0)
    V.lathe("bot", [(0, 0), (.10, .015), (.15, .07), (.14, .072), (.09, .03), (0, .02)], S0.WALN(1), BT, n=40, sy=.5)
    cyl(S0.WALN(0), BT, (0, 0, .18), .008, .28)
    K.mesh("sal", [(.01, 0, .08), (.15, 0, .10), (.01, 0, .31)], [(0, 1, 2), (2, 1, 0)], S0.CREAM(), BT, smooth=False)
    HO = K.empty("hou", tuple(on(-.52, .25, 1.49)), G0)
    HO.rotation_euler = (0, -.52, 0)
    hb(S0.CREAM(), HO, (0, 0, .14), (.15, .12, .15), bevel=.01)
    K.mesh("rof", [(-.19, -.16, .28), (.19, -.16, .28), (.19, .16, .28), (-.19, .16, .28), (0, -.16, .44), (0, .16, .44)], [(0, 1, 4), (2, 3, 5), (1, 2, 5, 4), (3, 0, 4, 5)], S0.TOM(), HO, smooth=False)
    hb(glow("s_hwn", (1, .72, .30), 1.4), HO, (.05, -.122, .16), (.035, .004, .045), bevel=0)
    hb(S0.WALN(0), HO, (-.06, -.122, .08), (.035, .004, .08), bevel=0)
    CH = K.empty("chr", (0, 3.3, .66))
    b = S0.burghi(cap_=False, tie=False)
    h_ = b.children[0]
    # granny things: a bun, round glasses, a shawl
    HD = [o for o in O.under(b)]
    BN = K.empty("bun", (0, 0, 0))
    ball(mat("s_bun", (.62, .58, .46), .8, bump=.8, bscale=20), BN, (0, .03, .10), (.17, .15, .13))
    ball(mat("s_bun", (.62, .58, .46), .8, bump=.8, bscale=20), BN, (0, .03, .24), .075)
    for s in (-1, 1):
        K.tube("rck", [(s * .22, .30 * math.sin(a), .34 - .36 * math.cos(a)) for a in np.linspace(-.95, .95, 14)], .016, S0.WALN(1), CH)
        for y in (-.16, .16):
            cyl(S0.WALN(1), CH, (s * .22, y, .12), .014, .26)
    hb(S0.WALN(1), CH, (0, 0, .25), (.26, .22, .018), bevel=.008)
    for i in range(5):
        cyl(S0.WALN(1), CH, (-.18 + .09 * i, .22, .56), .012, .62, (-.12, 0, 0))
    hb(S0.WALN(2), CH, (0, .26, .88), (.25, .016, .05), bevel=.012)
    SC = K.mesh("scf", [(0, 0, 0)] * 160, OK.grid(2, 80), mat("s_scf", (.70, .30, .040), .95, bump=1., bscale=30, col2=(.80, .52, .10), cscale=9), None)
    ND = [cyl(O.BRASS(), None, (0, 0, 0), .007, .34) for _ in range(2)]

    def anim(t, lt, u):
        st(t)
        ro = .13 * math.sin(2.4 * t)
        G0.rotation_euler = (0, 0, 0)
        w_ = .55 + .12 * math.sin(.9 * t)
        p = Vector((.62, -.18, .22)) + Vector((1.15 * math.sin(w_), -.40, 1.06 * math.cos(w_)))
        BT.location, BT.rotation_euler = p, (0, w_ * .8 + .10 * math.sin(3 * t), 0)
        CH.rotation_euler.x = ro
        wv = seg(u, .62, .70)
        bu(T, t, lt, b, 0, 3.27 + .3 * ro, .0, z=.60, look=(.1, -.5 + .7 * wv), wide=.2 + .5 * wv, brow=.4, tilt=.05 * math.sin(2 * t), nod=.10 - .1 * wv, arms=(1.0 + .10 * math.sin(11 * t) + 1.5 * wv + .25 * wv * math.sin(9 * t), 1.0 - .10 * math.sin(11 * t)), blink=lt - 1.0)
        BN.location = (0, 3.24 + .3 * ro, 2.02 + .02 * ro)
        for i, o in enumerate(ND):
            s = -1 if i == 0 else 1
            o.location, o.rotation_euler = (s * .10, 2.86, 1.16 + .02 * math.sin(11 * t + PI * i)), (.3, s * (.95 + .15 * math.sin(11 * t + PI * i)), 0)
        L_ = []
        for j in range(80):
            f = j / 79
            a = .05 + 5.4 * max(0, f - .12) / .88
            if f < .12:
                c = Vector((0, 2.84, 1.14)).lerp(Vector((0.0, 2.55, .75)), f / .12)
                d = Vector((1, 0, 0))
            else:
                c = Vector((0, 3.4, -.85)) + Vector((1.56 * math.sin(a) * .25, -1.56 * math.cos(1.22 - .12 * a) * 1.0 if False else -1.56 * math.sin(.42 + .33 * a), 1.56 * math.cos(.42 + .33 * a)))
                d = Vector((1, 0, 0))
            L_ += [tuple(c - d * .085), tuple(c + d * .085)]
        A.put(SC, L_)
        dolly(u, (.95, -1.2, 1.05), (-.55, -1.35, 1.35), (.05, 3.2, .72), (.05, 3.2, .98), 23, (.07, -.05))
        return {}
    return anim


def s_all(S, T):
    """The dust in the ray wakes: every grain is a tiny lamp, and round the one grain everybody we have met this evening stands as small lights holding hands; Ziad stretches out his hand under the ray, the grain rests over his palm."""
    P.air("drk40", .8)
    st = O.stars(400, 85, 70., .7)
    beam(None, (-1.05, 3.5, -2.), (1.25, 3.5, 5.5), .42, .62, (.95, .52, .16), .42, "s_ra2")
    z = S0.ziad((-.62, 2.70, 0), .45)
    K.light("SPOT", (1.0, 2.0, 4.6), 260, (1, .78, .46), .3, (-.35, 2.5, 1.25)).data.spot_size = .55
    keylight(.55, (-.4, 2.6, 1.3))
    D_ = W.Dots(420, (1, .74, .36), 1.0, "s_dst")
    g = np.random.default_rng(14).random((420, 5))
    e = ball(glow("s_ert", (.62, 1, .74), 3.6), None, (0, 0, 0), .020)
    lg = K.light("POINT", (0, 0, 0), 3, (.80, 1, .74), .02)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, 0, .7))
        f = (g[:, 0] + .02 * t) % 1
        x0 = -1.05 + 2.3 * f + (g[:, 1] - .5) * .75
        D_.set(np.stack([x0 + .03 * np.sin(1.3 * t + 6 * g[:, 2]), 2.2 + 1.2 * g[:, 3], -2 + 7.5 * f + .03 * np.sin(t + 9 * g[:, 4])], 1), .0055 * (.4 + g[:, 4]) * (.35 + .65 * k) * (.7 + .3 * np.sin(3 * t + 30 * g[:, 2])))
        p = (-.02, 2.16, 1.47 + .015 * math.sin(1.6 * t))
        e.location, lg.location = p, (p[0], p[1] - .02, p[2] + .05)
        zi(T, t, z, (.42, -.46, 1.20, 1.4, .95), (-.32, -.12, .88, .2, .3), ease(seg(lt, 0, .7)), yaw=.10, pitch=-.02, brows=.35, blink=lt - 1.9)
        dolly(u, (.75, -.30, 1.25), (-.10, .10, 1.52), (-.10, 2.5, 1.42), (-.15, 2.5, 1.50), 28, (.04, -.03))
        return {}
    return anim


def s_ask(S, T):
    """Burghi, quiet for once: he has taken off his cap and holds it before his chest; one small grain of light sits on his claw; he looks up from it to us."""
    P.air("drk40", 1.)
    st = O.stars(500, 86, 70., .8)
    beam(None, (.0, 4.4, -2.), (1.9, 4.4, 5.5), .55, .8, (.95, .52, .16), .30, "s_ra2")
    keylight(.85, (0, 2.4, 1.2))
    b = S0.burghi(cap_=False)
    CP = S0.cap(None, (0, 0, 0), .9)
    e = ball(glow("s_ert", (.62, 1, .74), 3.6), None, (0, 0, 0), .018)
    CPE = CP[0] if isinstance(CP, (tuple, list)) else CP

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .38, .60))
        bu(T, t, lt, b, 0, 2.55, .12, z=.14 + .01 * math.sin(1.5 * t), look=(.35 * (1 - k), -.5 * (1 - k) + .15 * k), wide=.3 + .3 * k, brow=.6, tilt=.09 - .05 * k, nod=.08 * (1 - k), arms=(1.0, 1.55), blink=lt - 1.4)
        CPE.location, CPE.rotation_euler = (-.18, 2.16, .74 + .01 * math.sin(1.5 * t)), (1.15, .15, 0)
        e.location = (.60, 2.20, 1.16 + .015 * math.sin(2 * t))
        dolly(u, (-.75, -.45, 1.25), (.20, -.35, 1.38), (.02, 2.4, 1.10), (.05, 2.4, 1.22), 26, (-.04, .03))
        return {}
    return anim


def s_close(S, T):
    """He puts the camera into his bag, draws the lids down, slowly, like a shutter; the lamp on his arm stays on; he cycles on, blind, into the dark, smaller and smaller."""
    st = S0.night(1500, 87, look="drk40")
    K.light("SUN", (0, 0, 0), 2.2, (1, .80, .52), .01, (.55, .62, -.30))
    KL = keylight(.8, (0, 3.4, 1.2))
    v = Postman(True)
    lp = K.light("POINT", (0, 0, 0), 5, (1, .72, .34), .03)

    def anim(t, lt, u):
        st(t)
        c = ease(seg(u, .08, .42))
        go = ease(seg(u, .50, 1.))
        x, y = lerp(-.12, 1.9, go), lerp(3.2, 9.5, go)
        v.E.location, v.E.rotation_euler = (x, y, .04 + .02 * math.sin(1.6 * t) + .5 * go), (0, .02 * math.sin(1.6 * t), .35 * go)
        v.pose(t, go=4.5 * go * 3, look=(-.1, -.1), wide=.3, lids=c, brow=-.2, blink=9, smile=.9, k=1.2)
        q = v.E.matrix_basis @ Vector((1.18, -.12, 1.28))
        lp.location = q
        dolly(u, (.45, .55, 1.28), (-.45, -.85, 1.35), (.0, 3.4, 1.30), (.55, 5.5, 1.40), 27, (.04, -.03))
        return {}
    return anim
