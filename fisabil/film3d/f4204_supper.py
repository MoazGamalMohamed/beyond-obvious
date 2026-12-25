"""FILM 42, scene 4: what did you eat?

Lines: 0 B a frank question, Lady Rishe: what did you eat on the last day? | 1 Z she is looking at the ceiling! | 2 B in her belly are bones! I have found the proof! | 3 Z true! but they are the bones of a lizard! | 4 B a lizard?! and where are the eggs?! | 5 Z they did not write about a single egg! | 6 B and this strong beak? what do you need it for? | 7 Z perhaps for seeds... or leaves... or clams! they did not agree! | 8 B a thief who stole nothing! this case is shaky!"""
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
SOURCES = [(3, 3, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lamp)), dict(t0=w(1) - .3, f=live(s_ceiling)), dict(t0=w(2) - .3, f=live(s_screen)), dict(t0=w(3) - .3, f=live(s_lizard)),
            dict(t0=w(4) - .3, f=live(s_pockets)), dict(t0=w(5) - .3, f=live(s_archive)), dict(t0=w(6) - .3, f=live(s_beak)), dict(t0=w(7) - .3, f=live(s_buffet)),
            dict(t0=w(8) - .3, f=live(s_shaky))]


def _cellar(k=1., look="ngt42"):
    """A cellar of round stones with one lamp."""
    P.air(look, .55 * k)
    r = random.Random(3)
    for j in range(9):
        for i in range(17):
            hb(K.pbr("e_cs%d" % r.randrange(3), ((.19, .145, .070), (.15, .115, .058), (.22, .165, .080))[r.randrange(3)], .95, bump=.9, bscale=7), None, (-5.0 + .64 * i + .32 * (j % 2), 5.0, .18 + .36 * j), (.31, .20, .172), bevel=.05)
    hb(K.pbr("e_cfl", (.12, .085, .045), .7, bump=.6, bscale=5, coat=.2), None, (0, 2.5, -.05), (6, 4.5, .05), bevel=0)


def _hang(L=1.0):
    """A lamp on a long flex that can swing: returns (pivot, spot)."""
    E = K.empty("hng", (0, 2.6, 3.9))
    cyl(S0.INK(), E, (0, 0, -L / 2), .008, L)
    V.lathe("hng", [(.03, .16), (.07, .14), (.30, .0), (.285, .0), (.06, .12)], K.pbr("v_ena", (.030, .16, .070), .25, coat=1.), E, n=50).location = (0, 0, -L - .10)
    ball(glow("v_blb", (1, .66, .26), 5.), E, (0, 0, -L - .06), .055)
    li = K.light("SPOT", (0, 0, -L - .12), 400, (1, .78, .44), .10, None, parent=E, angle=95, blend=.6)
    li.visible_glossy = False
    return E, li


def s_lamp(S, T):
    """A cellar, one lamp, one stool: she sits on it upright, bag on her knees; Burghi rolls round her with his claws behind his back; he bends the lamp down into her face, burns his claw, blows on it."""
    _cellar()
    H, li = _hang(1.35)
    v, b = Rishe(True, 1.05), S0.burghi()
    V.lathe("stl", [(0, .42), (.24, .42), (.25, .38), (.23, .36), (0, .36)], S0.WALN(1), None, n=40).location = (.35, 3.12, 0)
    for g in range(3):
        a = 2.1 * g + .5
        K.tube("stl", [(.35 + .16 * math.cos(a), 3.12 + .16 * math.sin(a), .37), (.35 + .24 * math.cos(a), 3.12 + .24 * math.sin(a), 0)], .022, S0.WALN(0), None)
    keylight(.65, (0, 3, 1.1))
    DS = S0.dust(120, box_=((-2, 2), (1.6, 4), (.2, 2.8)))

    def anim(t, lt, u):
        DS(t)
        k = ease(seg(u, .42, .56)) - ease(seg(u, .72, .80))
        H.location = (lerp(.1, .15, k), 2.55, lerp(3.75, 3.30, k))
        H.rotation_euler = (.10 * math.sin(1.8 * t), .28 * math.sin(2.1 * t) * (1 - k) - .10 * k, 0)
        v.put(t, (.35, 3.12, .40), -.12, crouch=.62, look=(.75 * math.cos(2.4 * t) * (1 - k), .1), wide=lerp(.8, .25, k), blink=lt - .9, brow=.7, turn=.4 * math.sin(1.3 * t) * (1 - k), nod=.05 - .15 * k, wing=.02)
        a = lerp(-1.9, -.65, ease(seg(u, 0, .42)))
        x, y = .35 + 1.45 * math.sin(a), 3.0 - .95 * math.cos(a)
        ou = seg(u, .74, .78)
        bu(T, t, lt, b, x, y, -a * .75, z=.05 * abs(math.sin(5 * t)) * ou, look=(-.6 * math.sin(a), .0), wide=lerp(.45, 1.2, ou), brow=lerp(-.7, 1.1, ou), tilt=.05 * math.sin(3 * t), nod=.06, arms=(1.0 + .4 * ou, lerp(.7, 1.9, k)), blink=lt - 1.5)
        dolly(u, (.75, -.75, 1.15), (-.55, -.45, 1.45), (.0, 3.0, 1.15), (.05, 3.0, 1.18), 24, (.05, -.05))
        return {}
    return anim


def s_ceiling(S, T):
    """From above, from the ceiling she looks at: her two round eyes stare straight up at us; Ziad's and Burghi's faces turn up too, one after the other; a spider lets itself down on a thread and also looks up."""
    _cellar(1.1)
    v, b, z = Rishe(True, 1.0), S0.burghi(visor=False), S0.ziad()
    K.light("AREA", (.3, 1.6, 3.6), 210, (1, .80, .48), 1.2, (0, 3.0, 1.)).visible_glossy = False
    SP = K.empty("spi", (0, 0, 0))
    ball(S0.INK(), SP, (0, 0, 0), (.055, .065, .045))
    ball(S0.INK(), SP, (0, -.06, .02), .035)
    for s in (-1, 1):
        ball(S0.CREAM(), SP, (s * .018, -.075, .045), .017)
        for i in range(4):
            a = -.7 + .45 * i
            K.tube("spi", [(s * .03, .02 * i - .02, .01), (s * .10, .06 * math.sin(a), .05), (s * .15, .11 * math.sin(a), -.02)], .006, S0.INK(), SP)
    TH = K.tube("thr", [(0, 0, 0), (0, 0, 1)], .0025, S0.CREAM(), None)

    def anim(t, lt, u):
        v.put(t, (.0, 3.1, 0), 0, look=(.25 * math.sin(1.2 * t), .5), wide=1.1, blink=lt - 1., brow=.9, nod=-1.05, head=(0, -.02, .02), tilt=.08 * math.sin(1.5 * t))
        k1, k2 = ease(seg(u, .18, .30)), ease(seg(u, .40, .52))
        z.location = (-1.02, 3.0, 0)
        zi(T, t, z, (.24, -.30, 1.0, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.12, pitch=-.55 * k1, brows=.8, tilt=.05, blink=lt - .7)
        bu(T, t, lt, b, 1.02, 2.95, -.12, z=0, look=(-.1, lerp(-.2, .9, k2)), wide=1.1, brow=1., nod=-.42 * k2, tilt=.05, arms=(1.1, 1.1), blink=lt - 1.2)
        b.rotation_euler.x = -.30 * k2
        zs = lerp(2.75, 2.12, ease(seg(u, .48, .8))) + .02 * math.sin(3 * t)
        SP.location, SP.rotation_euler = (.42 + .02 * math.sin(2 * t), 2.45, zs), (-.9, 0, .15 * math.sin(2 * t))
        A.pts(TH, [(SP.location.x, 2.45, zs), (.42, 2.45, 4.5)])
        dolly(u, (-.35, 1.35, 3.35), (.25, 1.15, 3.25), (.0, 2.95, 1.35), (.02, 2.95, 1.35), 24, (-.12, .10))
        return {}
    return anim


def s_screen(S, T):
    """Burghi slides a glowing screen in front of her: behind it she is a shadow of feathers, and in the middle lies a small tidy heap of bones; he leaps so high that his eyeshade stays in the air."""
    P.air("grn42", .55)
    _floor()
    v, b = Rishe(False, 1.1), S0.burghi()
    SC = K.empty("scr", (0, 0, 0))
    hb(S0.WALN(0), SC, (0, 0, .0), (.62, .03, .88), bevel=.02)
    hb(glow("e_scg", (.36, .52, .16), .75), SC, (0, -.035, 0), (.55, .005, .80), bevel=0)
    dk = mat("e_scd", (.028, .055, .018), 1.)
    for p, s, a in (((0, .02), (.23, .24), 0), ((0, -.42), (.045, .22), 0), ((-.13, -.52), (.035, .22), .1), ((.13, -.52), (.035, .22), -.1), ((-.30, -.08), (.12, .28), .35), ((.30, -.08), (.12, .28), -.35)):
        ball(dk, SC, (p[0], -.044, p[1]), (s[0], .004, s[1]), (0, a, 0))
    bo = K.pbr("e_xbo", (.95, .95, .62), .5, emit=(.95, .95, .55), es=.55)
    LZ = K.empty("lzb", (0, -.052, .02), SC)
    _lizbones(LZ, bo)
    for s in (-1, 1):
        for j in range(4):
            K.tube("rib", [(0, -.049, .20 - .055 * j), (s * .12, -.049, .18 - .055 * j), (s * .19, -.049, .10 - .055 * j)], .008, mat("e_xri", (.22, .32, .10), .8), SC)
    KL = K.light("AREA", (0, 2.2, 1.2), 0, (.80, 1, .45), .9, (0, 1.2, 1.1))
    KL.visible_glossy = False
    keylight(.9, (0, 3.0, 1.1))
    RG = ring(TOM(), None, (0, 0, 0), .20, .010, (PI / 2, 0, 0))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .24))
        x = lerp(-2.2, .25, k)
        SC.location = (x, 2.72, .98)
        KL.location.x, KL.data.energy = x, 22 * k
        v.put(t, (.25, 3.25, 0), 0, look=(-.4 + .4 * k, -.4), wide=.9, blink=lt - .9, brow=.8, wing=.10, head=(0, 0, .02))
        LZ.scale = (1.35 + .05 * math.sin(3 * t),) * 3
        j = seg(u, .40, .95)
        h = .34 * abs(math.sin(PI * 2.5 * j)) * (j < 1)
        bu(T, t, lt, b, lerp(-2.9, -.98, k), 2.55, .45, z=h, look=(.7, .0), wide=1.2, brow=1.1, tilt=.12 * math.sin(6 * t), arms=(1.8, 1.5 + .2 * math.sin(9 * t)), blink=lt - 1.3)
        RG.location, RG.scale = (.25, 2.63, 1.0), (max(.0001, 1.15 * ease(seg(u, .44, .54)) * (1 + .05 * math.sin(7 * t))),) * 3
        dolly(u, (-.65, -.95, 1.30), (.25, -.35, 1.20), (-.20, 3.0, 1.08), (-.05, 3.0, 1.05), 25, (-.05, .05))
        return {}
    return anim


def _floor():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def _lizbones(E, m):
    """A small lizard of bones, drawn flat, curled like an s."""
    s = np.linspace(0, 1, 26)
    C = np.stack([-.15 + .30 * s, 0 * s, .045 * np.sin(2.2 * PI * s)], 1)
    K.tube("liz", [tuple(p) for p in C], .0075, m, E, [1.4] * 10 + [1.] * 8 + [.6] * 8)
    ball(m, E, (-.172, 0, .004), (.030, .006, .019))
    for i in range(3, 13):
        p = C[i]
        K.tube("liz", [(p[0], 0, p[2] - .026), (p[0] + .004, -.002, p[2]), (p[0], 0, p[2] + .026)], .0032, m, E)
    for i, sg in ((4, 1), (4, -1), (13, 1), (13, -1)):
        p = C[i]
        K.tube("liz", [tuple(p), (p[0] - .010, 0, p[2] + sg * .040), (p[0] - .035, 0, p[2] + sg * .052)], .0045, m, E, [1.1, 1., .7])


def _lizard(name="lzd", s=1.):
    """The lizard itself: put(t, points along its back). Returns (put, E)."""
    E = K.empty(name, (0, 0, 0))
    m = K.pbr("e_lzm", (.16, .26, .065), .6, bump=.7, bscale=40, coat=.3, col2=(.50, .40, .10), cscale=9.)
    B = K.tube(name, [(0, 0, 0)] * 14, .070 * s, m, E, [.8, .9, 1., 1.1, 1.15, 1.1, 1., .85, .65, .5, .38, .26, .16, .08])
    H_ = K.empty(name + "h", (0, 0, 0), E)
    ball(m, H_, (-.06 * s, 0, .01 * s), (.115 * s, .080 * s, .065 * s))
    EY = []
    for y in (-1, 1):
        ball(S0.CREAM(), H_, (-.05 * s, y * .060 * s, .055 * s), .045 * s)
        EY.append((y, ball(S0.INK(), H_, (0, 0, 0), (.020 * s, .016 * s, .024 * s))))
    LG = [K.tube(name, [(0, 0, 0)] * 3, .024 * s, m, E, [1.2, 1., .8]) for _ in range(4)]

    def put(t, P_, run=0., look=(0, 0)):
        P_ = [Vector(p) for p in P_]
        A.pts(B, [tuple(p) for p in P_])
        d = (P_[0] - P_[2]).normalized()
        H_.location = P_[0]
        H_.rotation_euler = (0, math.asin(max(-1, min(1, d.z))), math.atan2(-d.y, -d.x))
        for y, p in EY:
            p.location = ((-.075 + .012 * look[0]) * s, y * .092 * s, (.060 + .012 * look[1]) * s)
        n = Vector((-d.y, d.x, 0)).normalized() if abs(d.x) + abs(d.y) > .01 else Vector((0, 1, 0))
        for i, o in enumerate(LG):
            q = P_[2 if i < 2 else 7]
            sg = -1 if i % 2 else 1
            w = math.sin(18 * t + (0, PI, PI, 0)[i]) * run
            A.pts(o, [tuple(q), tuple(q + n * sg * .11 * s + d * .06 * w * s + Vector((0, 0, .02 * s))), tuple(q + n * sg * .15 * s + d * .11 * w * s + Vector((0, 0, -.075 * s)))])
    return put, E


def s_lizard(S, T):
    """The last supper, seventy-five million years ago: a flat stone in the evening sun, a lizard lies on it with its arms behind its head; a crest rises behind the stone, a beak; the lizard turns round, very slowly."""
    S0.gobi(1.05, "dus42", flat=9, tgt=(0, 3, .8))
    v = Rishe(False, 1.15)
    ball(K.pbr("e_rck", (.40, .17, .060), .95, bump=1., bscale=5, col2=(.30, .12, .045)), None, (-.25, 2.75, .14), (1.05, .52, .40))
    put, E = _lizard(s=1.25)
    fl = GR.fireflies(16, 3, ((-3, 3), (2.4, 7), (.3, 1.8)), (1, .78, .30))
    keylight(1.05, (0, 3, .8))

    def anim(t, lt, u):
        fl(t) if callable(fl) else None
        k = ease(seg(u, .12, .46))
        lk = ease(seg(u, .52, .66))
        go = seg(u, .74, .98)
        x0 = -.62 - 2.6 * go
        Q_ = [(x0 + .085 * i, 2.68 + .03 * math.sin(.7 * i + 2 * t + 20 * go), (.60 - .06 * max(0, (-.75 - x0 - .085 * i)) * 4 if x0 + .085 * i < -.9 else .60) - .012 * max(0, i - 7) + (.05 if i == 0 else 0)) for i in range(14)]
        put(t, Q_, run=1. * (go > 0), look=(-.4 + 1.2 * lk, lerp(.0, 1., lk)))
        sn = ease(seg(u, .70, .76)) - ease(seg(u, .82, .92))
        v.put(t, (.10, 3.45, lerp(-1.05, .10, k)), -.05, look=(-.5, -.75), wide=.8, blink=lt - .9, brow=-.5, head=(-.18 - .25 * sn, -.10 - .18 * sn, -.08 - .22 * sn), nod=.40, jaw=1.1 * sn + .25 * (math.sin(7 * t) > .3) * (k > .9), wing=.15)
        dolly(u, (.55, -.35, .72), (-.35, -.25, .98), (-.10, 3.0, .85), (-.25, 3.0, .88), 27, (.05, -.05))
        return {}
    return anim


def s_pockets(S, T):
    """Burghi turns out her handbag over the table: a comb, a fan, spare glasses, a ball of wool with needles, a small stone, a photograph turned face down; she snatches the bag back with both wings and hugs it."""
    _cellar(1.15, "dus42")
    b, v = S0.burghi(), Rishe(False, 1.05)
    hb(S0.WALN(0), None, (0, 2.5, .70), (1.05, .42, .035), bevel=.012)
    for x in (-.9, .9):
        for y in (2.2, 2.8):
            hb(S0.WALN(1), None, (x, y, .34), (.05, .05, .34), bevel=.01)
    BG = K.empty("bg0", (0, 0, 0))
    S0.handbag(BG, s=1.15)
    TH = []
    E = K.empty("cmb", (0, 0, 0))
    hb(U.SAFF(), E, (0, 0, .03), (.13, .010, .018), bevel=.004)
    for i in range(12):
        hb(U.SAFF(), E, (-.12 + .022 * i, 0, -.02), (.006, .007, .035), bevel=.001)
    TH.append((E, (-.55, 2.42, .775), (PI / 2, 0, .3)))
    E = K.empty("fan", (0, 0, 0))
    for i in range(9):
        a = -.9 + .225 * i
        hb(FEA(i), E, (.10 * math.sin(a), 0, .10 * math.cos(a)), (.020, .003, .10), (0, a, 0), .002)
    TH.append((E, (-.20, 2.30, .76), (.9, 0, -.2)))
    E = K.empty("wol", (0, 0, 0))
    ball(K.pbr("e_wol", (.46, .10, .035), .95, bump=1.6, bscale=16), E, (0, 0, 0), .095)
    for s in (-1, 1):
        cyl(O.BRASS(), E, (.03 * s, -.02, .07), .008, .30, (.3, .6 * s, 0))
    TH.append((E, (.22, 2.34, .835), (0, 0, 0)))
    E = K.empty("gls", (0, 0, 0))
    for s in (-1, 1):
        ring(S0.INK(), E, (s * .060, 0, 0), .048, .009, (PI / 2, 0, 0))
    hb(S0.INK(), E, (0, 0, .01), (.018, .006, .006), bevel=.002)
    TH.append((E, (.60, 2.36, .79), (1.2, 0, .2)))
    E = K.empty("pic", (0, 0, 0))
    hb(S0.CREAM(), E, (0, 0, 0), (.10, .004, .075), bevel=.001)
    TH.append((E, (.42, 2.62, .742), (PI / 2, 0, .5)))
    E = K.empty("peb", (0, 0, 0))
    ball(K.pbr("e_pbl", (.30, .21, .10), .6, bump=.4, bscale=9), E, (0, 0, 0), (.05, .04, .032))
    TH.append((E, (-.38, 2.66, .768), (0, 0, 0)))
    keylight(1.05, (0, 2.6, 1.0))

    def anim(t, lt, u):
        sn = ease(seg(u, .66, .78))
        sh = math.sin(16 * t) * (u < .55)
        bp = Vector((lerp(.02, .55, sn), lerp(2.42, 2.72, sn), lerp(1.55, 1.18, sn) + .04 * sh))
        BG.location, BG.rotation_euler = bp, (0, lerp(2.7, 0, sn) + .15 * sh, 0)
        for i, (E, p, r) in enumerate(TH):
            f = seg(u, .08 + .075 * i, .20 + .075 * i)
            q = ease(f)
            E.location = Vector((0, 2.42, 1.35)).lerp(Vector(p), q) + Vector((0, 0, .18 * math.sin(PI * f) + .10 * abs(math.sin(2 * PI * f)) * (1 - f)))
            E.rotation_euler = tuple(a + 5 * (1 - q) for a in r)
            E.scale = (1.15 * min(1, 8 * f) + .0001,) * 3
        bu(T, t, lt, b, -.70, 3.02, .28, z=.05 * abs(math.sin(8 * t)) * (u < .55), look=(.5, lerp(-.4, .2, sn)), wide=1.1, brow=lerp(.4, 1.2, sn), tilt=.08 * sh, arms=(1.15, lerp(1.95, 1.2, sn)), blink=lt - 1.1)
        v.put(t, (.72, 3.15, 0), -.25, look=(-.6, lerp(-.5, .1, sn)), wide=lerp(1.1, .4, sn), blink=lt - .9, brow=lerp(.8, -1., sn), wing=lerp(.65, .35, sn), lift=.25 * (1 - sn), jaw=.9 * (1 - sn) * (math.sin(18 * t) > 0) * (u > .3), nod=.1, head=(-.05, 0, 0))
        dolly(u, (-.45, -.40, 1.45), (.30, -.10, 1.55), (.0, 2.7, 1.10), (.05, 2.7, 1.08), 25, (-.05, .05))
        return {}
    return anim


def s_archive(S, T):
    """An archive like a canyon, drawers up to the clouds; Ziad stands on a ladder on wheels, flies past drawer after drawer, papers whirl behind him like gulls; all empty; one drawer has a moth, and the moth shrugs."""
    P.air("bak42", .85)
    r = random.Random(4)
    _floor()
    for i in range(22):
        for j in range(9):
            x, z_ = -5.6 + .56 * i, .26 + .44 * j
            o = (r.random() < .16) * r.uniform(.12, .34)
            hb(S0.WALN((i * 2 + j) % 3), None, (x, 4.55 - o, z_), (.265, .25, .205), bevel=.012)
            hb(S0.CREAM(), None, (x, 4.292 - o, z_ + .06), (.11, .004, .045), bevel=.001)
            ring(O.BRASS(), None, (x, 4.285 - o, z_ - .08), .035, .007, (PI / 2, 0, 0))
    LA = K.empty("lad", (0, 0, 0))
    for s in (-1, 1):
        hb(S0.WALN(0), LA, (s * .25, .10, 1.7), (.028, .03, 1.75), (-.14, 0, 0), .004)
        ring(S0.INK(), LA, (s * .25, -.16, .06), .055, .018, (PI / 2, 0, 0))
    for i in range(11):
        hb(S0.WALN(1), LA, (0, -.12 + .044 * i, .22 + .31 * i), (.25, .035, .014), bevel=.004)
    z = S0.ziad()
    PA = [hb(S0.CREAM(), None, (0, 0, -9), (.10, .002, .14), bevel=0) for _ in range(34)]
    q = np.random.default_rng(6).random((34, 5))
    MO = K.empty("mth", (0, 0, 0))
    ball(K.pbr("e_mtb", (.42, .30, .13), .95, bump=1., bscale=30), MO, (0, 0, 0), (.028, .030, .062))
    WI = []
    for s in (-1, 1):
        W_ = K.empty("mtw", (0, 0, .02), MO)
        ball(mat("e_mtw", (.60, .42, .18), .95), W_, (s * .085, 0, .02), (.085, .005, .060), (0, s * -.3, 0))
        WI.append((s, W_))
        ball(S0.CREAM(), MO, (s * .020, -.026, .055), .019)
        ball(S0.INK(), MO, (s * .021, -.043, .055), .009)
        K.tube("mta", [(s * .010, -.01, .075), (s * .035, -.02, .12)], .0035, S0.INK(), MO)
    keylight(1., (0, 3.6, 1.6))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .62))
        x = lerp(2.4, -.55, k)
        LA.location = (x, 3.75, 0)
        zi_ = 1.02
        z.location = (x, 3.62, zi_)
        zi(T, t, z, (.42, -.30, 1.40, .5, .4), (-.45, -.30, 1.30 + .1 * math.sin(9 * t) * (k < 1), -.5, .4), 1, yaw=-.25 * (k < 1) - .2 * (k >= 1), pitch=.10, brows=.7, lean=.10 * (k < 1), tilt=.05 * math.sin(4 * t), blink=lt - .8)
        for i, p in enumerate(PA):
            f = (lt / 2.4 + q[i, 0]) % 1
            p.location = (x + .2 + 2.6 * f * (.4 + q[i, 1]), 3.3 - 1.0 * q[i, 2], 1.6 + 1.3 * q[i, 3] + .5 * math.sin(PI * f) - 1.2 * f * f)
            p.rotation_euler = (5 * f + 6 * q[i, 1], 4 * f * q[i, 2], 6 * q[i, 4] + 3 * f)
        m = ease(seg(u, .58, .72))
        MO.location = (lerp(.7, .28, m), lerp(4.1, 2.85, m), 2.05 + .07 * math.sin(5 * t))
        MO.scale = (1.9 * max(.0001, m),) * 3
        sg = max(0, math.sin(PI * seg(u, .80, .95)))
        for s, W_ in WI:
            W_.rotation_euler = (0, -s * .7 * sg, s * (.9 * math.sin(26 * t)) * (1 - sg))
        dolly(u, (.95, -.50, 1.35), (-.35, -.45, 1.90), (.25, 3.6, 1.75), (-.15, 3.6, 1.92), 24, (.05, -.05))
        return {}
    return anim


def s_beak(S, T):
    """A dentist's mirror and a tape: Burghi measures her beak, taps it with a small hammer: dong; he puts a nut in it: crack; a pencil: crack; his own pencil from behind the ear: crack; he puts both claws behind his back."""
    P.air("bak42", .85)
    hb(mat("e_ocw", (.36, .20, .055), .95, bump=.4, bscale=5, col2=(.30, .165, .048)), None, (0, 5.2, 2.0), (6.5, .08, 2.6), bevel=0)
    _floor()
    v, b = Rishe(False, 1.75), S0.burghi()
    PC = [cyl(U.SAFF(), None, (0, 0, -9), .020, .16, (0, PI / 2, 0)) for _ in range(2)]
    NU = V.lathe("nut", [(0, -.05), (.045, -.03), (.055, .01), (.03, .05), (0, .065)], K.pbr("e_nut", (.36, .17, .055), .8, bump=1.2, bscale=20), None, n=30)
    SH = S0.Splash(40, (.60, .36, .12), .2, 5, .014)
    keylight(1.1, (0, 3, 1.5))

    def anim(t, lt, u):
        cy = u * 3 % 1
        n = min(2, int(u * 3))
        op = ease(seg(cy, .10, .35)) - (1 if cy > .60 else 0) * 1.
        jw = max(0, op if cy <= .60 else 0)
        v.put(t, (.42, 3.35, -.55), -.45, look=(-.7, -.4), wide=.5, blink=lt - .9, brow=-.3, jaw=1.2 * jw, nod=.05, turn=-.25)
        q = v.beak()
        gv = ease(seg(cy, .15, .50))
        ps = Vector((-.45, 2.35, 1.42)).lerp(q + Vector((-.05, -.06, -.02)), gv)
        NU.location = ps if (n == 0 and cy < .60) else (0, 0, -9)
        for i, o in enumerate(PC):
            w = n >= 1 and cy < .95
            o.location = (ps + Vector((-.08 + .16 * i, 0, 0)) if cy < .60 else ps + Vector((-.10 + .22 * i, -.05, -1.6 * (cy - .60) ** 2 * 6))) if w else (0, 0, -9)
            o.rotation_euler = (0, PI / 2 + (0 if cy < .60 else 5 * (cy - .6) * (-1) ** i), 0)
        SH.set(lt, (n + .60) / 3 * lt / max(u, 1e-6), tuple(q), .35) if n == 0 and cy > .60 else SH.set(0, 1, (0, 0, -9), .1)
        sc = cy > .60
        bu(T, t, lt, b, -.95, 2.75, .45, z=.08 * abs(math.sin(12 * t)) * sc, look=(.7, .25), wide=.8 + .6 * sc, brow=1.1 if sc else .2, tilt=.05, arms=(1.0, lerp(1.2, 1.75, gv) if not sc else .7), blink=lt - 1.3)
        dolly(u, (-.75, -.35, 1.45), (-.15, -.10, 1.65), (-.10, 3.0, 1.35), (-.05, 3.0, 1.42), 26, (-.05, .05))
        return {}
    return anim


def s_buffet(S, T):
    """A long buffet on a green cloth: under three silver domes seeds, leaves, clams; behind it three professors who each hold up one dome and point at the other two: wrong! she eats quietly from all three."""
    S0.gobi(1.05, flat=9)
    v, z = Rishe(False, 1.05), S0.ziad()
    gr = K.pbr("e_clg", (.045, .16, .065), .95, bump=.3, bscale=30)
    hb(gr, None, (0, 2.75, .72), (1.55, .36, .02), bevel=.01)
    a, c = np.meshgrid(np.linspace(-1.57, 1.57, 90), np.linspace(0, 1, 8))
    K.mesh("clo", np.stack([a, 2.385 - .035 * c * np.sin(16 * a), .73 - .55 * c], -1).reshape(-1, 3), OK.grid(90, 8), gr, None)
    DM = []
    F = []
    r = random.Random(4)
    for i, (k, x) in enumerate((("expert1", -1.0), ("lady", .0), ("curator", 1.0))):
        cyl(O.BRASS(), None, (x, 2.62, .755), .27, .015, (0, 0, 0), 60)
        for j in range(46 if i == 0 else 16 if i == 1 else 9):
            g, q = 2.4 * j, .22 * math.sqrt(j / (46 if i == 0 else 16 if i == 1 else 9))
            p = (x + q * math.cos(g), 2.62 + q * math.sin(g) * .8, .785 + .10 * (1 - q / .22) * (1 if i else 1.3))
            if i == 0:
                ball(mat("e_sd%d" % (j % 2), ((.62, .40, .10), (.34, .17, .045))[j % 2], .6), None, p, (.024, .015, .013), (r.uniform(-1, 1), 0, g))
            elif i == 1:
                ball(mat("e_lf%d" % (j % 2), ((.07, .24, .045), (.15, .30, .055))[j % 2], .7), None, p, (.10, .045, .006), (r.uniform(-.5, .5), r.uniform(-.8, .1), g))
            else:
                for s in (-1, 1):
                    ball(K.pbr("e_clm", (.55, .38, .17), .5, bump=.8, bscale=30, coat=.3), None, (p[0], p[1], p[2] + s * .014), (.065, .055, .022), (s * .25, 0, g))
        D = K.empty("dom", (0, 0, 0))
        V.lathe("dom", [(.255, 0), (.25, .08), (.19, .18), (.08, .235), (0, .245)], K.pbr("e_slv2", (.62, .52, .32), .15, metal=.9), D, n=60)
        ball(O.BRASS(), D, (0, 0, .27), .028)
        DM.append((D, x))
        F.append(Z.folk(k, (x + .02, 3.42, 0), 0, 1.02))
    S0.specs(F[0])
    keylight(1., (0, 3, 1.1))
    DS = S0.dust(120)

    def anim(t, lt, u):
        DS(t)
        for i, ((D, x), f) in enumerate(zip(DM, F)):
            k = ease(seg(u, .06 + .20 * i, .16 + .20 * i))
            al = ease(seg(u, .68, .76))
            h = .765 + .92 * k + .03 * math.sin(6 * t + i) * k
            D.location, D.rotation_euler = (x - .34 * k, 2.62 + .30 * k, h), (0, -.25 * k, 0)
            f.pose(t + i, look=((.9, .7 * math.sin(6 * t), -.9)[i] * al, .1), wide=.7, brow=lerp(.6, -.9, al), yaw=(-.35, 0, .35)[i] * al, nod=.05, tilt=.06 * math.sin(5 * t + 2 * i), lean=0, talk=.6 * al, blink=lt - .4 * i, a=(-.34 * (1 if k > .1 else .7), -.40, lerp(.95, 1.62, k)), b=(lerp(.28, (.62, .55, -.30)[i], al), -.42, lerp(.95, 1.18, al)), bob=.02)
        pk = max(0, math.sin(5 * t))
        v.put(t, (1.95 - .1 * u, 2.35, 0), -1.15, look=(-.4, -.6), wide=.6, blink=lt - .8, brow=.2, head=(0, -.18 - .16 * pk, -.10 - .26 * pk), nod=.35 + .3 * pk, jaw=.5 * (1 - pk), wing=.05)
        z.location = (-2.05, 3.0, 0)
        zi(T, t, z, (.52, -.40, 1.18 + .05 * math.sin(3 * t), .5, .5), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.45, brows=.6, tilt=.05, blink=lt - .7)
        dolly(u, (-.85, -.95, 1.35), (.45, -.75, 1.55), (-.15, 3.0, 1.08), (.10, 3.0, 1.10), 23, (-.05, .05))
        return {}
    return anim


def s_shaky(S, T):
    """The case as a house of index cards, higher than Burghi; he sets the last card on top, holds his breath; she breathes out through her beak; it leans left, leans right, and comes down on him; only the eyeshade looks out."""
    S0.newsroom(.95, press=False)
    v, b = Rishe(True, 1.05), S0.burghi()
    CD = []
    for j in range(7):
        n = 7 - j
        for i in range(n):
            x, h = (i - (n - 1) / 2) * .27, .225 * j
            for s in (-1, 1):
                CD.append((x + s * .062, h + .108, s * .55))
            if i < n - 1:
                CD.append((x + .135, h + .222, PI / 2))
    r = np.random.default_rng(3).random((len(CD), 4))
    OB = [hb(S0.CREAM() if i % 3 else mat("e_cdb", (.62, .43, .15), .9), None, (0, 0, 0), (.006, .085, .118), bevel=.001) for i in range(len(CD))]
    keylight(1.05, (0, 2.9, 1.0))
    DS = S0.dust(100)

    def anim(t, lt, u):
        DS(t)
        sw = .10 * math.sin(7 * (u - .30) * 5) * seg(u, .32, .55) * (u < .62)
        f = seg(u, .60, .84)
        for i, (o, (x, h, a)) in enumerate(zip(OB, CD)):
            fall = min(1, max(0, (f * 1.6 - .5 * r[i, 0])))
            z_ = max(.02 + .05 * r[i, 1] + (.22 * r[i, 2] if abs(x) < .5 else 0), h * (1 - fall ** 2 * 1.1) + .10 * math.sin(PI * fall))
            o.location = (.0 + x + sw * h * 1.6 + (r[i, 1] - .5) * 1.7 * fall, 2.85 + (r[i, 2] - .7) * 1.1 * fall, z_)
            o.rotation_euler = (3.0 * (r[i, 3] - .5) * fall, a + sw + 4 * (r[i, 2] - .5) * fall, 2.5 * (r[i, 0] - .5) * fall)
        k = seg(u, 0, .16)
        dn = ease(seg(u, .66, .76))
        bu(T, t, lt, b, -1.02 + .55 * dn, 2.75 + .05 * dn, .40 - .30 * dn, z=.40 * math.sin(PI * min(1, k + .5)) * (k < 1) - .62 * dn, look=(.5 * (1 - dn), lerp(.8, .1, dn)), wide=1.1 - .5 * dn, brow=1.1 - .9 * dn, tilt=.10 * math.sin(4 * t), arms=(1.2, 1.9 - .7 * seg(u, .16, .25)), blink=lt - 1.1)
        pf = max(0, math.sin(PI * seg(u, .24, .40)))
        v.put(t, (1.32, 2.95, 0), -.65, look=(-.7, lerp(.2, -.5, dn)), wide=.8, blink=lt - .9, brow=.6, jaw=.9 * pf, head=(-.05, -.14 * pf, -.04 * pf), wing2=.05, wing=.05 + .45 * dn, tilt=.08)
        dolly(u, (-.55, -.85, .95), (.35, -.75, 1.35), (.05, 2.9, .98), (.08, 2.9, .92), 24, (-.05, .05))
        return {}
    return anim
