"""FILM 40, scene 9: the house of the Sun.

Lines: 0 B and where is he now? in which street? | 1 Z he has left the house of the Sun! | 2 B the Sun has a house? with a door? | 3 Z a bubble of its wind... it holds all the planets! | 4 B and how did they know he was out? did he shut the door? | 5 Z the Sun got angry one day... and pushed a big wave! | 6 B and the wave hit him?! | 7 Z after about a year! space rang like a bell... and said: you are outside! | 8 B the first postman... to leave the house of the Sun!"""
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
SOURCES = [(1, 1, "NASA"), (3, 3, "NASA"), (5, 5, "NASA JPL"), (7, 7, "NASA JPL")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_street)), dict(t0=w(1) - .3, f=live(s_through)), dict(t0=w(2) - .3, f=live(s_house)), dict(t0=w(3) - .3, f=live(s_bubble)),
            dict(t0=w(4) - .3, f=live(s_tiptoe)), dict(t0=w(5) - .3, f=live(s_angry)), dict(t0=w(6) - .3, f=live(s_surf)), dict(t0=w(7) - .3, f=live(s_bell)),
            dict(t0=w(8) - .3, f=live(s_carpet))]


def film(name, col, k=1., p=3., base=.02):
    """A soap skin: clear in the middle, bright at the rim."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    out = next(n_ for n_ in nt.nodes if n_.type == "OUTPUT_MATERIAL")
    em, tr, mx, lw = (nt.nodes.new("ShaderNode" + n_) for n_ in ("Emission", "BsdfTransparent", "MixShader", "LayerWeight"))
    em.inputs[0].default_value, em.inputs[1].default_value = (*col, 1), k
    pw, ad = nt.nodes.new("ShaderNodeMath"), nt.nodes.new("ShaderNodeMath")
    pw.operation, ad.operation = "POWER", "ADD"
    lw.inputs[0].default_value = .5
    nt.links.new(lw.outputs[1], pw.inputs[0])
    pw.inputs[1].default_value = p
    nt.links.new(pw.outputs[0], ad.inputs[0])
    ad.inputs[1].default_value = base
    ad.use_clamp = True
    nt.links.new(ad.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    return m


def skin(loc, r, name="s_skn", col=(1, .56, .14), k=1.1, p=3., base=.02, par=None):
    o = K.prim("uv_sphere", "skn", film(name, col, k, p, base), par, loc=loc, segments=160, ring_count=80, radius=r)
    o.visible_shadow = False
    return o


def sunny(par=None, loc=(0, 0, 0), r=.5):
    """The Sun as a person: (root, body, eyes, brows, mouth, rays)."""
    import sea5 as Z5
    E = K.empty("sny", loc, par)
    m = mat("s_sun", (.95, .50, .055), .6, bump=.4, bscale=5, col2=(.95, .33, .030), cscale=2)
    bd = ball(m, E, (0, 0, 0), r)
    K.light("POINT", (0, 0, 0), 0, (1, .7, .3), .1)
    RY = []
    for i in range(14):
        a = 2 * PI * i / 14
        RY.append((K.tube("ryy", [(0, 0, 0)] * 5, r * .13, m, E, [1.1, 1, .8, .5, .1]), a))
    ey = Z5.eyes(E, r * .20, r * .27, -r * .90, r * .20)
    BR = [K.tube("sbr", [(0, 0, 0)] * 4, r * .045, S0.WALN(0), E, [.5, 1.2, 1.2, .5]) for _ in range(2)]
    MO = K.tube("smo", [(0, 0, 0)] * 7, r * .035, S0.WALN(0), E, [.4, 1, 1, 1, 1, 1, .4])

    def pose(t, look=(0, 0), wide=.5, anger=0., blink=9., puff=0.):
        bd.scale = (r * (1 + .10 * puff), r, r * (1 - .02 * puff))
        for i, (o, a) in enumerate(RY):
            l_ = r * (.34 + .10 * math.sin(4 * t + 2 * i) + .22 * anger * abs(math.sin(11 * t + i)))
            w_ = .10 * math.sin(5 * t + i)
            A.pts(o, [((r * .93 + l_ * q) * math.cos(a + w_ * q * q), .02, (r * .93 + l_ * q) * math.sin(a + w_ * q * q)) for q in (0, .25, .5, .75, 1)])
        Z5.look(ey, look[0], look[1], r * .20, blink, wide)
        for i, o in enumerate(BR):
            s = -1 if i == 0 else 1
            A.pts(o, [(s * r * .27 + q * r * .20, -r * 1.05, r * (.50 - .10 * anger) + s * q * r * .15 * anger + r * .05 * (1 - q * q)) for q in (-1, -.4, .4, 1)])
        A.pts(MO, [(r * .26 * (1 - .45 * puff) * q, -r * (1.0 - .10 * q * q), r * (-.28 - (.10 - .24 * anger) * (1 - q * q))) for q in (-1, -.66, -.33, 0, .33, .66, 1)])
    return E, pose


def s_street(S, T):
    """A crossing in the middle of nothing: a street lamp, a street sign without letters; Burghi with a folded city map larger than he, turns it, turns it, looks behind it."""
    st = S0.night(1200, 101)
    keylight(1.2, (0, 2.7, 1.1))
    S0.sunlight((-.5, .7, -.45), 1.6)
    U.planks(1.3, 4.2, 1.7, 0)
    K.tube("lps", [(-1.05, 3.1, 0), (-1.05, 3.1, 2.25), (-.98, 3.1, 2.42), (-.78, 3.1, 2.46)], .030, S0.INK(), None)
    V.lathe("lpb", [(0, 0), (.16, .03), (.17, .05), (.11, .13), (0, .17)], mat("s_shd", (.040, .16, .080), .3, coat=.9), None, n=50).location = (-.74, 3.1, 2.36)
    ball(glow("s_blb", (1, .78, .42), 6), None, (-.74, 3.1, 2.35), .07)
    K.light("SPOT", (-.74, 3.1, 2.3), 130, (1, .76, .42), .08, (-.6, 2.8, 0)).data.spot_size = 1.5
    cyl(S0.INK(), None, (1.05, 3.2, .95), .024, 1.9)
    hb(mat("s_sgg", (.050, .18, .085), .4, coat=.6), None, (1.05, 3.17, 1.78), (.42, .016, .11), bevel=.012)
    for i in range(3):
        ball(S0.CREAM(), None, (.85 + .20 * i, 3.145, 1.78), (.022, .008, .022))
    b = S0.burghi()
    n, m = 13, 9
    MP = K.mesh("map", [(0, 0, 0)] * (n * m), OK.grid(n, m), S0.PAPER(1), None, smooth=False)
    RD = [K.tube("rds", [(0, 0, 0)] * 20, .009, (S0.TOM(), S0.WALN(1), mat("s_rd3", (.09, .26, .12), .6))[i % 3], None) for i in range(5)]

    def pt(p, q, t, a, dn):
        x, z = (p - .5) * 1.25, (.5 - q) * .82
        x, z = x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a)
        fo = .045 * (1 if int(p * 12 + .5) % 2 else -1)
        return Vector((x, 2.02 + fo + .02 * math.sin(3 * t + 5 * p), 1.04 + z - dn))

    def anim(t, lt, u):
        st(t)
        a = .5 * PI * ease(seg(u, .20, .34)) + .5 * PI * ease(seg(u, .48, .62))
        dn = .42 * ease(seg(u, .72, .84))
        bu(T, t, lt, b, .0, 2.55, .06, z=.24, look=(.7 * math.sin(3 * t), -.3 + .5 * (dn > .2)), wide=.5 + .5 * (dn > .2), brow=.6, tilt=.12 * math.sin(2.1 * t), arms=(1.5 - .4 * dn, 1.5 - .4 * dn), blink=lt - 1.0)
        A.put(MP, [tuple(pt(i / (n - 1), j / (m - 1), t, a, dn)) for j in range(m) for i in range(n)])
        for k, o in enumerate(RD):
            A.pts(o, [tuple(pt(.05 + .9 * i / 19, .15 + .17 * k + .09 * math.sin(6 * i / 19 + 2 * k), t, a, dn) - Vector((0, .055, 0))) if k < 3 else tuple(pt(.2 + .4 * (k - 3) + .08 * math.sin(5 * i / 19 + k), .05 + .9 * i / 19, t, a, dn) - Vector((0, .055, 0))) for i in range(20)])
        dolly(u, (.75, -1.1, 1.0), (-.45, -1.0, 1.45), (0, 2.6, 1.2), (0, 2.6, 1.28), 22, (.06, -.05))
        return {}
    return anim


def s_through(S, T):
    """He cycles against a wall of gold skin: it stretches over his dish like a soap film, stretches... and snaps back behind him in rings; on the other side the sky is another colour."""
    st = S0.night(1200, 102)
    S0.sunlight((.85, .40, -.25), 3.2)
    keylight(1.3, (0, 3.3, 1.1))
    v = Postman(True)
    n, m = 90, 70
    FM = film("s_wal", (1, .56, .13), 1.0, 1.6, .20)
    WL = K.mesh("wal", [(0, 0, 0)] * (n * m), OK.grid(n, m), FM, None)
    WL.visible_shadow = False
    RG = [ring(glow("s_wrg%d" % i, (1, .60, .16), 1.2), None, (0, 0, 0), 1., .010, (0, PI / 2, 0)) for i in range(4)]

    def anim(t, lt, u):
        st(t)
        x = lerp(-1.9, .95, seg(u, 0, .95) ** 1.1)
        sn = seg(u, .60, .64)
        v.E.location, v.E.rotation_euler = (x, 3.4, .06 + .03 * math.sin(3 * t)), (0, .10 * math.sin(PI * seg(u, .3, .62)), 0)
        v.pose(t, go=2.6 * x + 3 * t, look=(.9, .2), wide=.6 + .7 * math.sin(PI * seg(u, .3, .75)), brow=.8, blink=lt - .8, smile=1.2 if u > .62 else .1, hum=.8 * (.3 < u < .6))
        fr = x + 1.35
        P_ = []
        amp = max(0, fr) * (1 - sn)
        wb = .42 * math.exp(-5 * max(0, u - .62) * 3) * math.cos(26 * (u - .62) * 3) * (u > .62)
        for j in range(m):
            for i in range(n):
                y, z = -1.5 + 9.5 * i / (n - 1), -2.4 + 6.8 * j / (m - 1)
                d = math.hypot(y - 3.3, (z - 1.25) * 1.0)
                P_.append((amp * math.exp(-(d / .62) ** 1.6) - wb * math.exp(-(d / 1.1) ** 2) * math.cos(2.2 * d) + .05 * math.sin(2 * t + 1.1 * y + 1.7 * z), y, z))
        A.put(WL, P_)
        for i, o in enumerate(RG):
            f = seg(u, .62 + .05 * i, .92 + .03 * i)
            o.location, o.scale = (.02, 3.3, 1.25), (.3 + 3.4 * f,) * 3
            o.hide_render = not 0 < f < 1
            OK.ES(o.data.materials[0], 1.2 * (1 - f))
        dolly(u, (-1.9, -1.35, 1.6), (.35, -1.65, 1.15), (-.35, 3.4, 1.05), (.25, 3.4, 1.15), 22, (-.08, .05))
        return {}
    return anim


def s_house(S, T):
    """What Burghi imagines: a round orange house on a rock in space, the Sun at the open door in slippers and with a cup of tea; it sees us and pulls the bath towel tighter."""
    st = S0.night(1100, 103)
    keylight(1.2, (0, 3.2, 1.1))
    S0.sunlight((-.45, .72, -.45), 2.2)
    R.rock((0, 4.2, -.62), (2.5, 1.7, .62), 28, (.40, .32, .16), (.20, .15, .07), None)
    HO = K.empty("hou", (0, 4.5, -.05))
    wl = mat("s_hwa", (.68, .40, .12), .8, bump=.4, bscale=7)
    V.lathe("hou", [(0, 0), (1.12, 0), (1.18, .5), (1.12, 1.25), (1.05, 1.35)], wl, HO, n=90)
    V.lathe("hrf", [(1.36, 1.28), (1.40, 1.33), (.95, 1.75), (.40, 2.15), (0, 2.30)], S0.TOM(), HO, n=90)
    cyl(wl, HO, (.62, .2, 2.05), .12, .55)
    dk = mat("s_drk", (.045, .024, .010), .9)
    ball(dk, HO, (0, -1.02, .62), (.50, .16, .66))
    ring(S0.WALN(1), HO, (0, -1.16, .64), .54, .045, (PI / 2, 0, 0)).scale.y *= 1.22
    DR = K.empty("dor", (-.52, -1.18, .64), HO)
    ball(mat("s_dgr", (.055, .22, .10), .4, coat=.6), DR, (.50, 0, 0), (.50, .035, .64))
    ball(GOLD(), DR, (.86, -.05, 0), .045)
    for s in (-1, 1):
        ball(glow("s_hwd", (1, .70, .28), 1.4), HO, (s * .82, -.83, .78), (.13, .04, .15))
        hb(S0.WALN(1), HO, (s * .82, -.87, .60), (.18, .05, .022), bevel=.006)
    SN, ps = sunny(None, (0, 3.2, .62), .40)
    lg = K.light("POINT", (0, 2.6, .9), 16, (1, .66, .25), .15)
    lm = mat("s_sun", (.95, .50, .055), .6)
    for s in (-1, 1):
        K.tube("slg", [(s * .13, 0, -.36), (s * .14, 0, -.55)], .035, lm, SN)
        ball(S0.TOM(), SN, (s * .14, -.06, -.58), (.075, .12, .045))
    ar = [K.tube("sar", [(0, 0, 0)] * 6, .032, lm, SN) for _ in range(2)]
    CPS = K.empty("cup", (0, 0, 0), SN)
    V.lathe("cup", [(0, 0), (.05, 0), (.075, .05), (.08, .11), (.07, .11), (.06, .05), (0, .02)], S0.CREAM(), CPS, n=40)
    TW = V.lathe("twl", [(.400, -.05), (.425, -.06), (.432, -.20), (.39, -.33), (.34, -.34)], S0.CREAM(), SN, n=70)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .10, .36))
        DR.rotation_euler.z = -2.0 * k
        SN.location = (0, lerp(3.75, 3.0, k), .60 + .03 * abs(math.sin(5 * t)) * (k < 1))
        sp = seg(u, .55, .60)
        ps(t, look=(-.3 + .3 * sp, -.1 + .1 * sp), wide=.15 + 1.1 * sp, blink=lt - 1.6)
        for o in O.under(SN):
            o.hide_render = k < .10
        cu = (.44, -.22, -.02 + .10 * math.sin(PI * seg(u, .36, .54)))
        A.pts(ar[1], [S0._bez((.38, -.05, -.05), (.52, -.15, -.20), cu, i / 5) for i in range(6)])
        CPS.location, CPS.rotation_euler = cu, (0, -.25 * math.sin(PI * seg(u, .36, .54)) + .10 * math.sin(30 * t) * sp, 0)
        A.pts(ar[0], [S0._bez((-.38, -.05, -.05), (-.55, -.2, -.15), (lerp(-.42, -.15, sp), lerp(-.15, -.43, sp), -.12), i / 5) for i in range(6)])
        lg.data.energy = 16 * k
        dolly(u, (1.05, -1.55, .55), (-.55, -1.1, 1.05), (.05, 4, .85), (.0, 3.6, .74), 23, (.08, -.05))
        return {}
    return anim


def s_bubble(S, T):
    """From inside to outside: the Sun, the planets on their tracks... the camera backs away through a gold skin, and all of it lies like a lamp in a bubble; the postman a spark outside."""
    st = S0.night(1500, 104)
    E = K.empty("hel", (0, 14, 1.2))
    ball(glow("s_snn", (1, .78, .34), 2.4), E, (0, 0, 0), .16)
    K.light("POINT", (0, 14, 1.2), 420, (1, .84, .54), .2)
    OB = []
    for i, (r_, s, c, w0) in enumerate(((.42, .025, (.60, .46, .28), .9), (.62, .035, (.10, .30, .20), 2.0), (.84, .03, (.62, .20, .06), 3.0), (1.25, .095, (.72, .46, .22), 4.35), (1.75, .08, (.78, .60, .30), 5.2), (2.2, .055, (.12, .34, .26), .4), (2.6, .055, (.08, .22, .30), 1.4))):
        K.tube("orb", [(r_ * math.cos(a), r_ * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 160)], .006, glow("s_orb", (.62, .74, .36), .35), E)
        o = ball(mat("s_ob%d" % i, c, .6, bump=.2, bscale=6), E, (0, 0, 0), s)
        if i == 4:
            ring(mat("s_obr", (.80, .62, .32), .6), o, (0, 0, 0), 1.7, .22, (.4, .2, 0))
        OB.append((o, r_, w0))
    B1 = skin((0, 14, 1.2), 4.1, "s_bb1", (1, .52, .12), 1.0, 2.6, .025)
    g = np.random.default_rng(6)
    WN = W.Dots(900, (1, .64, .22), .6, "s_wnd")
    d = g.normal(size=(900, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    f0 = g.random(900)
    v = Postman(True, s=.26)
    keylight(.35, (3.6, 11, 3.6))
    lp = K.light("POINT", (3.6, 9.6, 4.0), 24, (1, .84, .5), .1)

    def anim(t, lt, u):
        st(t)
        E.rotation_euler = (.42, .16, .10 * t)
        for o, r_, w0 in OB:
            a = w0 + .5 * t / r_
            o.location = (r_ * math.cos(a), r_ * math.sin(a), 0)
        B1.scale = (1 + .012 * math.sin(2.2 * t), 1 + .012 * math.sin(2.2 * t + 2), 1 + .012 * math.sin(2.2 * t + 4))
        f = (f0 + .16 * t) % 1
        WN.set(np.array((0, 14, 1.2)) + d * (.2 + 3.75 * f)[:, None], .010 * (.5 + f0) * np.sin(PI * f))
        v.E.location, v.E.rotation_euler = (3.55 + .25 * u, 11.4, 3.35 + .15 * u), (0, -.35, .2)
        v.pose(t, go=5 * t, look=(.6, .2), wide=.6, brow=.4, blink=lt - 2.0, smile=1.2)
        k = ease(seg(u, .02, .80))
        dolly(u, (.1, lerp(11.6, -3.6, k), 1.75), (.5, lerp(11.6, -3.6, k), 1.75), (.0, 14, 1.2), (.55, 14, 1.45), 24, (-.06, .05))
        return {}
    return anim


def s_tiptoe(S, T):
    """A door stands alone among the stars; the postman tiptoes out, his shoes in his hand, pulls it shut without a sound... it squeaks; he freezes."""
    st = S0.night(1200, 105)
    keylight(1.25, (0, 2.9, 1.1))
    S0.sunlight((-.5, .7, -.42), 2.)
    U.planks(1.9, 4.6, 1.6, 0)
    FR = K.empty("dfr", (-.55, 3.45, 0))
    for s in (-1, 1):
        hb(S0.WALN(1), FR, (s * .60, 0, 1.10), (.07, .09, 1.12), bevel=.012)
    hb(S0.WALN(1), FR, (0, 0, 2.27), (.72, .11, .09), bevel=.015)
    ball(GOLD(), FR, (0, -.08, 2.42), (.15, .05, .12))
    HG = K.empty("dhg", (-.52, 0, 0), FR)
    gr = mat("s_dgr", (.055, .22, .10), .4, coat=.6)
    hb(gr, HG, (.52, 0, 1.08), (.52, .035, 1.07), bevel=.010)
    for z_ in (.60, 1.55):
        hb(mat("s_dg2", (.085, .29, .14), .4, coat=.6), HG, (.52, -.036, z_), (.36, .012, .36 if z_ < 1 else .40), bevel=.02)
    ball(GOLD(), HG, (.95, -.075, 1.05), .042)
    GLW = K.mesh("dgl", [(-1.08, 3.50, .02), (-.02, 3.50, .02), (-.02, 3.50, 2.16), (-1.08, 3.50, 2.16)], [(0, 1, 2, 3)], glow("s_dgl", (1, .58, .14), .9), None)
    lg = K.light("AREA", (-.55, 3.35, 1.2), 40, (1, .66, .26), .9, (.4, 2.4, .6))
    v = Postman(False)
    SH = [ball(Q.RUBBER(), None, (0, 0, 0), (.085, .05, .04)) for _ in range(2)]

    def anim(t, lt, u):
        st(t)
        c = ease(seg(u, .46, .74))
        HG.rotation_euler.z = -1.75 * (1 - c)
        GLW.hide_render = False
        lg.data.energy = 40 * (1 - c)
        fz = u > .76
        x = lerp(-.60, .55, ease(seg(u, 0, .45)))
        ph = 7 * t if u < .45 else 0
        st_ = u < .45
        v.E.location, v.E.rotation_euler = (x, lerp(3.55, 2.75, ease(seg(u, 0, .22))), .06 + .05 * abs(math.sin(ph)) * st_), (0, .12 * st_, .15 if u < .45 else -.45 * c)
        up = lambda q: max(0, math.sin(q)) * .16 * st_
        v.pose(t, look=(.5, 0) if u < .45 else (-.9, .1) if not fz else (0, 0), wide=.5 + .9 * fz, brow=.7 + .3 * fz, blink=9 if fz else lt - .9, smile=-.5, dish=(0, .02 * math.sin(40 * t) * fz), feet=((-.13, -.04, .04 + up(ph)), (.13, -.04, .04 + up(ph + PI))), hands=((lerp(-.46, -.66, c), -.05, lerp(1.0, 1.06, c)), (.50, -.12, 1.20)))
        p = v.E.matrix_basis @ Vector((.50, -.14, 1.10))
        for i, o in enumerate(SH):
            o.location = p + Vector((-.05 + .10 * i, 0, -.03 * i))
            o.rotation_euler = (0, 1.2 + .3 * i, 0)
        dolly(u, (1.05, -1.0, .75), (-.40, -1.15, 1.35), (-.1, 3, 1.18), (.05, 3, 1.22), 23, (.09, -.06))
        return {}
    return anim


def s_angry(S, T):
    """The Sun, red with anger, cheeks full, stamps; it blows: a wall of gold rolls out over the tracks of the planets, the small balls bob like boats."""
    st = S0.night(1100, 106)
    keylight(.9, (0, 3.6, 1.1))
    SN, ps = sunny(None, (0, 4.6, 1.1), .92)
    lg = K.light("POINT", (0, 3.0, 1.2), 60, (1, .52, .14), .3)
    n, m = 140, 46
    FL = K.mesh("flr", [(0, 0, 0)] * (n * m), OK.grid(n, m), mat("s_flw", (.70, .36, .055), .30, metal=.3, coat=.7), None)
    OB = [ball(mat("s_ob%d" % i, c, .6, bump=.2, bscale=6), None, (0, 0, 0), s) for i, (s, c) in enumerate(((.10, (.60, .46, .28)), (.14, (.10, .30, .20)), (.11, (.62, .20, .06)), (.26, (.72, .46, .22)), (.20, (.12, .34, .26))))]

    def h(r_, t, w):
        return .55 * math.exp(-((r_ - w) / .42) ** 2) * min(1, w / 1.2) + .05 * math.sin(4 * r_ - 3 * t)

    def anim(t, lt, u):
        st(t)
        pf = ease(seg(u, .10, .40)) * (1 - ease(seg(u, .42, .50)))
        an = ease(seg(u, .05, .25))
        q = .05 * math.sin(31 * t) * pf
        SN.location = (q, 4.6, 1.15 + .10 * abs(math.sin(8 * t)) * (u < .4))
        SN.scale = (1 + .12 * pf, 1 + .06 * pf, 1 - .03 * pf)
        ps(t, look=(0, -.3), wide=.4 + .6 * (u > .45), anger=an, blink=lt - 9, puff=pf)
        lg.data.energy = 60 + 160 * math.exp(-((u - .47) / .06) ** 2)
        w = -1 + 8.5 * seg(u, .43, 1.)
        P_ = []
        for j in range(m):
            for i in range(n):
                x, y = -7 + 14 * i / (n - 1), 0 + 8.5 * j / (m - 1)
                r_ = math.hypot(x, y - 4.6)
                P_.append((x, y, -.55 + h(r_, t, w)))
        A.put(FL, P_)
        for i, o in enumerate(OB):
            a = -PI / 2 + (-1.0, .75, -.35, 1.15, -1.35)[i] + .1 * t
            r_ = (1.7, 1.9, 2.5, 2.7, 3.2)[i]
            x, y = r_ * math.cos(a), 4.6 + r_ * math.sin(a)
            o.location = (x, y, -.42 + h(r_, t, w) + .02 * i)
            o.rotation_euler = (0, .6 * math.sin(3 * t + i), t)
        dolly(u, (-1.1, -1.6, 1.25), (.55, -2.1, 1.75), (0, 4.4, .85), (0, 4.0, .60), 22, (-.07, .06))
        return {}
    return anim


def s_surf(S, T):
    """The gold wave with a rolling lip; on a surfboard Burghi, knees... wheel bent, goggles down; ahead the postman looks over his shoulder and pedals for his life."""
    st = S0.night(1100, 107)
    S0.sunlight((.55, .62, -.42), 3.)
    keylight(1.2, (0, 3.4, 1.4))
    n, m = 190, 60
    WV = K.mesh("wvv", [(0, 0, 0)] * (n * m), OK.grid(n, m), mat("s_wvv", (.78, .42, .060), .25, metal=.25, coat=.8), None)
    b = S0.burghi()
    BR = K.empty("brd", (0, 0, 0))
    ball(S0.TOM(), BR, (0, 0, 0), (.85, .20, .035))
    ball(S0.CREAM(), BR, (0, 0, .012), (.80, .045, .032))
    v = Postman(True, s=.72)
    dr = W.Dots(500, (1, .66, .22), .4, "s_srd")
    g = np.random.default_rng(5).random((500, 4))

    def wave(p, q, t):
        """p along the wave (x), q 0..1 from the trough in front up and over the lip."""
        x = -9 + 18 * p
        a = -.35 + 3.5 * q ** 1.25
        r_ = 1.30 * (1 + .10 * math.sin(.9 * x + 1.4 * t))
        return Vector((x, 4.9 - .55 * r_ + r_ * math.sin(a) * .95 - 1.7 * max(0, .30 - q) * 3, .85 - r_ * math.cos(a) + .04 * math.sin(3 * x + 8 * q - 5 * t)))

    def anim(t, lt, u):
        st(t)
        A.put(WV, [tuple(wave(i / (n - 1), j / (m - 1), t)) for j in range(m) for i in range(n)])
        x = lerp(-1.15, -.35, u) + .12 * math.sin(2 * t)
        p = Vector((x, 3.35, .10 + .10 * math.sin(3.1 * t)))
        ro = .16 * math.sin(2.3 * t)
        BR.location, BR.rotation_euler = p, (.22, -.16 + ro, .10)
        bu(T, t, lt, b, x, 3.35, .55, z=p.z + .02, look=(.8, .1), wide=1.3, brow=.95, tilt=-ro + .10 * math.sin(5 * t), nod=.05, arms=(2.0 + .5 * math.sin(5 * t), 2.0 - .5 * math.sin(5 * t)), blink=lt - 1.0)
        v.E.location, v.E.rotation_euler = (x + 1.75, 3.2, .05 + .06 * math.sin(4 * t)), (0, .08, 0)
        v.pose(t, go=13 * t, look=(-.95, .3), wide=1.3, brow=1., blink=9, hum=.9, smile=-.8, dish=(0, -.12 + .04 * math.sin(17 * t)))
        f = (g[:, 0] + 1.1 * t) % 1
        dr.set(np.stack([-4 + 8 * g[:, 1] - 1.2 * f, 3.9 - 1.1 * f + .5 * g[:, 2], 2.15 + .35 * f - 2.4 * f * f], 1), .022 * (.4 + g[:, 3]) * (1 - .6 * f))
        dolly(u, (.95, -1.65, .55), (-.55, -1.35, 1.05), (.25, 3.6, 1.0), (.45, 3.6, 1.05), 21, (.11, -.07))
        return {}
    return anim


def s_bell(S, T):
    """The postman floats before a bell of dark bronze as tall as the sky; the wave arrives, the bell swings, rings of light run through the stars, his whole body hums; then he understands and beams."""
    st = S0.night(1500, 108)
    S0.sunlight((-.6, .62, -.42), 2.8)
    keylight(1.2, (0, 3.2, 1.1))
    BL = K.empty("bel", (1.7, 9.5, 4.3))
    V.lathe("bel", [(0, 0), (.42, -.03), (.72, -.25), (.90, -.80), (1.02, -1.7), (1.25, -2.35), (1.62, -2.85), (1.66, -2.95), (1.52, -2.96), (1.15, -2.35), (0, -2.2)], mat("s_blz", (.46, .27, .070), .26, metal=.8, bump=.25, bscale=8, coat=.4), BL, n=140)
    for z_, r_ in ((-.85, .915), (-.98, .935), (-2.50, 1.36), (-2.62, 1.45)):
        ring(GOLD(), BL, (0, 0, z_), r_, .022)
    CL = K.empty("clp", (0, 0, -1.4), BL)
    K.tube("clp", [(0, 0, 0), (0, 0, -1.45)], .05, IRON(), CL)
    ball(IRON(), CL, (0, 0, -1.55), .24)
    hb(S0.WALN(1), None, (1.7, 9.5, 4.55), (1.9, .16, .16), bevel=.03)
    RG = [ring(glow("s_brg%d" % i, (1, .62, .18), 1.), None, (1.7, 9.3, 2.0), 1., .009, (PI / 2, 0, 0)) for i in range(9)]
    v = Postman(True)

    def anim(t, lt, u):
        st(t)
        hit = seg(u, .22, 1.)
        dm = math.exp(-1.6 * hit) * (hit > 0)
        BL.rotation_euler.y = .34 * math.sin(5.2 * (lt - 0)) * dm
        CL.rotation_euler.y = -.55 * math.sin(5.2 * lt - .7) * dm
        for i, o in enumerate(RG):
            f = seg(u, .22 + .075 * i, .52 + .075 * i)
            o.scale = (1.4 + 7 * f,) * 3
            o.hide_render = not 0 < f < 1
            OK.ES(o.data.materials[0], 1.1 * (1 - f) ** 1.2)
        vb = .022 * math.sin(60 * t) * dm * (hit > .06)
        ok = u > .74
        v.E.location, v.E.rotation_euler = (-.75 + vb, 3.4, .12 + .05 * math.sin(2 * t) + (.16 * abs(math.sin(8 * t)) if ok else 0)), (0, vb, .15)
        v.pose(t, go=1.5 * t, look=(.7 * (not ok), .3), wide=.6 + .7 * (hit > .05), brow=.8, blink=lt - .7, hum=dm * 1.2, smile=1.7 if ok else -.1, dish=(3 * vb, 4 * vb), hands=((-.45, -.2, 1.55), (.45, -.2, 1.55)) if ok else None)
        dolly(u, (-1.5, -1.6, .75), (.10, -1.35, 1.25), (.0, 4.6, 1.35), (-.05, 4.6, 1.38), 23, (-.08, .05))
        return {}
    return anim


def s_carpet(S, T):
    """Burghi rolls out a red carpet through space, blows a paper horn, throws letters as confetti; the postman rides in over the carpet and lifts his dish."""
    st = S0.night(1300, 109)
    keylight(1.35, (0, 3.2, 1.1))
    S0.sunlight((-.5, .7, -.42), 2.4)
    n = 60
    CP_ = K.mesh("cpt", [(0, 0, 0)] * (2 * n), OK.grid(2, n), mat("s_cpt", (.60, .10, .030), .9, bump=.5, bscale=24), None)
    ED = [K.tube("ced", [(0, 0, 0)] * n, .014, GOLD(), None) for _ in range(2)]
    RL_ = cyl(mat("s_cpt", (.60, .10, .030), .9), None, (0, 0, 0), .16, .92, (0, 0, 0), 60)
    v = Postman(True)
    b = S0.burghi()
    PH_ = K.tube("phn", [(0, 0, 0)] * 8, .030, U.SAFF(), None, [.4, .6, .8, 1, 1.1, 1.1, 1.0, .9])
    CF = [hb((S0.PAPER(0), S0.TOM(), U.SAFF(), mat("s_cfg", (.09, .30, .12), .6))[i % 4], None, (0, 0, 0), (.028, .003, .018), bevel=0) for i in range(110)]
    g = np.random.default_rng(3).random((110, 5))

    def pth(q):
        return Vector((lerp(-3.6, 1.0, q), lerp(9., 2.75, q ** .8), -.05 + .30 * math.sin(3 * q) * (1 - q)))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, -.15, .38))
        P_ = []
        for i in range(n):
            q = k * i / (n - 1)
            p, d = pth(q), (pth(q + .01) - pth(q)).normalized()
            s = Vector((-d.y, d.x, 0)) * .46
            P_ += [tuple(p - s), tuple(p + s)]
        A.put(CP_, P_)
        for i in (0, 1):
            A.pts(ED[i], P_[i::2])
        e = pth(k)
        d = (pth(k + .01) - pth(k)).normalized()
        RL_.location = e + Vector((0, 0, .16))
        RL_.rotation_euler = (PI / 2, 0, math.atan2(d.y, d.x))
        w_ = ease(seg(u, .20, .80))
        p, d = pth(.05 + .72 * w_), pth(.06 + .72 * w_ + .02) - pth(.05 + .72 * w_)
        v.E.location, v.E.rotation_euler = p + Vector((0, 0, .02)), (0, 0, math.atan2(d.y, d.x) * .75)
        lf = ease(seg(u, .72, .84))
        v.pose(t, go=9 * w_, look=(.2, .1), wide=.7, brow=.6, blink=lt - 1.4, smile=1.8, dish=(-.25 * lf, .15 * lf), hands=((.30, -.20, .99), (.34, -.12, lerp(.99, 1.62, lf))))
        tt = abs(math.sin(5 * t))
        bu(T, t, lt, b, -1.50, 2.25, .45, z=.10 + .10 * abs(math.sin(6 * t)), look=(.6, .2), wide=1., brow=.9, tilt=.08 * math.sin(6 * t), arms=(2.5 + .3 * math.sin(9 * t), 1.6), blink=lt - 1.0)
        c = Vector((-1.40, 1.98, 1.22 + .10 * abs(math.sin(6 * t))))
        A.pts(PH_, [tuple(c + Vector((.05 * i * (.5 + .5 * tt), -.045 * i * (.5 + .5 * tt), .02 * math.sin(i)))) for i in range(8)])
        for i, o in enumerate(CF):
            f = (g[i, 0] + .33 * t) % 1
            o.location = (-2.6 + 5.2 * g[i, 1] + .15 * math.sin(4 * t + i), 1.7 + 2.4 * g[i, 2], 2.9 - 3.3 * f)
            o.rotation_euler = (6 * t * (.5 + g[i, 3]) + i, 5 * t * g[i, 4], i)
        dolly(u, (.65, -1.45, 1.85), (-.45, -1.35, 1.15), (-.15, 3.2, .95), (.0, 3.0, 1.12), 22, (.09, -.06))
        return {}
    return anim
