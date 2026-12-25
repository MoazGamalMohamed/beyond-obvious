"""FILM 42, scene 9: what colour?

Lines: 0 B I shall colour the eggs for the picture! brown... like breakfast eggs! | 1 Z leave the colours! it was green, leaning to blue! | 2 B and how did they know?! did the colour last?! | 3 Z traces of the dye were left in the shells! | 4 B eggs the colour of the sea... in the heart of the desert! | 5 Z because the nest was open! and eggs need to hide! | 6 B so she was no thief... she was afraid of thieves! | 7 Z but I have a surprise for you... about Lady Rishe! | 8 B a surprise?! I am sitting! say it!"""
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "PeerJ"), (5, 5, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_loft)), dict(t0=w(1) - .3, f=live(s_wash)), dict(t0=w(2) - .3, f=live(s_lift)), dict(t0=w(3) - .3, f=live(s_shell)),
            dict(t0=w(4) - .3, f=live(s_sea)), dict(t0=w(5) - .3, f=live(s_hide)), dict(t0=w(6) - .3, f=live(s_guard)), dict(t0=w(7) - .3, f=live(s_present)),
            dict(t0=w(8) - .3, f=live(s_chair))]


def _loft(k=1.):
    """A painter's loft: slanted beams, a great window with evening light, easels, jars full of brushes, splashes on the boards."""
    P.air("bak42", .9 * k)
    r = random.Random(6)
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)
    hb(mat("e_lof", (.30, .20, .075), .95, bump=.5, bscale=6, col2=(.24, .155, .055)), None, (0, 5.6, 2.0), (6.5, .08, 2.6), bevel=0)
    hb(glow("e_win", (1, .64, .24), .85), None, (.9, 5.50, 1.75), (1.0, .01, .95), bevel=0)
    for i in range(5):
        hb(S0.WALN(0), None, (-.1 + .5 * i, 5.46, 1.75), (.025, .03, .97), bevel=.004)
    for i in range(4):
        hb(S0.WALN(0), None, (.9, 5.46, .80 + .635 * i), (1.02, .03, .025), bevel=.004)
    for s in (-1, 1):
        for y in (2.6, 5.3):
            hb(S0.WALN(1), None, (s * 2.9, y, 2.0), (.09, .09, 2.6), (0, s * -.32, 0), .02)
    cs = [(.60, .20, .035), (.10, .30, .12), (.78, .46, .06), (.05, .28, .24), (.40, .10, .035)]
    for i in range(34):
        c = i % 5
        ball(K.pbr("e_sp%d" % c, cs[c], .25, coat=.7), None, (r.uniform(-2.6, 2.6), r.uniform(1.6, 5), .001), (r.uniform(.03, .13), r.uniform(.03, .10), .004), (0, 0, r.uniform(0, 3)))
    for x, y, h in ((-2.35, 4.6, 1.05), (2.55, 4.4, .95)):
        for q in (-.26, .26):
            hb(S0.WALN(2), None, (x + q, y, .8), (.022, .025, .85), (-.12, q * .35, 0), .004)
        hb(S0.CREAM(), None, (x, y - .12, h + .12), (.40, .02, .48), (-.12, 0, 0), .006)
        for i in range(7):
            c = r.randrange(5)
            ball(K.pbr("e_sp%d" % c, cs[c], .25, coat=.7), None, (x + r.uniform(-.25, .25), y - .16, h + .12 + r.uniform(-.3, .3)), (r.uniform(.05, .13), .010, r.uniform(.04, .15)), (0, r.uniform(-1, 1), 0))
    keylight(1.05 * k, (0, 2.9, 1.1))


def _brush(n=0, L=.42):
    """A brush: tip at the origin, handle up."""
    E = K.empty("bru", (0, 0, 0))
    cs = [(.60, .20, .035), (.05, .28, .24), (.78, .46, .06)]
    V.lathe("bru", [(0, 0), (.020, .030), (.034, .075), (.028, .12)], K.pbr("e_brh%d" % n, cs[n], .5, bump=1., bscale=40), E, n=24)
    cyl(O.BRASS(), E, (0, 0, .145), .029, .055)
    V.lathe("brs", [(.026, .17), (.032, .24), (.014, .17 + L), (0, .18 + L)], S0.WALN(n), E, n=24)
    return E


def _bigegg(loc, s=9., m=None, name="beg", n=90, k=60):
    """One large egg standing up, as a mesh whose material can blend two colours by height through a vertex mask (we move a second skin over it)."""
    a, c = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    z = -np.cos(PI * c)
    q = np.sin(PI * c) ** .82 * (1 - .10 * z)
    X_ = np.stack([.42 * q * np.cos(a), .42 * q * np.sin(a), .92 * z], -1) * s / 9.
    o = K.mesh(name, X_.reshape(-1, 3), OK.grid(n, k), m, None)
    o.location = loc
    return o, a, c, X_


def s_loft(S, T):
    """A painter's loft in the evening sun: Burghi with a beret of paint and three brushes, one in each claw and one behind the ear; an egg as high as Ziad; he throws brown at it with wide strokes; brown rains on everything, on Rishe's crest too."""
    _loft()
    br = K.pbr("e_brn", (.42, .19, .055), .3, coat=.6)
    o, a, c, X_ = _bigegg((.35, 3.35, .92), 8.6, K.pbr("e_crm", (.80, .66, .40), .5, bump=.2, bscale=30), "beg")
    P2 = K.mesh("bep", (X_ * 1.012).reshape(-1, 3), OK.grid(90, 60), br, None)
    P2.location = o.location
    b, v = S0.burghi(visor=False), Rishe(True, 1.0)
    BR = ball(K.pbr("e_ber", (.55, .14, .035), .9, bump=.4, bscale=30), None, (0, 0, 0), (.24, .22, .075))
    B1, B2 = _brush(0), _brush(2)
    SP = S0.Splash(60, (.42, .19, .055), .1, 5, .016)
    SPT = [ball(br, None, (0, 0, -9), .03) for _ in range(12)]
    r = np.random.default_rng(5).random((12, 3))

    def anim(t, lt, u):
        D = lt / max(u, 1e-6)
        th = 2.6 * t
        cov = seg(u, .10, .88)
        edge = -PI / 2 - 2.4 + 5.2 * cov
        g = (a + PI / 2 + PI) % (2 * PI) - PI - PI / 2
        w = np.clip((edge + .35 * np.sin(9 * c * PI) - g) * 4, 0, 1)
        A.put(P2, (X_ * (.97 + .045 * w)[..., None]).reshape(-1, 3))
        ax = -PI / 2 - 1.1 + 2.2 * cov
        tip = Vector((.35 + .42 * .95 * math.cos(ax), 3.35 + .42 * .95 * math.sin(ax), 1.05 + .42 * math.sin(th * 1.6)))
        bx = lerp(-.75, -.45, cov)
        bu(T, t, lt, b, bx, 2.65, .35, z=.05 + .10 * max(0, math.sin(th * 1.6)), look=(.6, .3 * math.sin(th * 1.6)), wide=.9, brow=.8, tilt=.14 * math.sin(th * .8), arms=(1.2 + .3 * math.sin(th), 1.6 + .5 * math.sin(th * 1.6)), blink=lt - 1.2)
        BR.location = (bx + .03 + .10 * math.sin(th * .8), 2.66, 1.58 + .10 * max(0, math.sin(th * 1.6)))
        BR.rotation_euler = (0, .25 + .14 * math.sin(th * .8), 0)
        B1.location, B1.rotation_euler = tip + Vector((0, -.03, 0)), (.5, -1.0 - .3 * math.sin(th * 1.6), 0)
        B2.location, B2.rotation_euler = (bx - .62, 2.45, 1.02 + .2 * math.sin(th)), (.3, -.5 + .4 * math.sin(th), 0)
        k0 = int(lt / .9)
        SP.set(lt, k0 * .9, tuple(tip), .9) if u < .92 else SP.set(0, 1, (0, 0, -9), .1)
        for i, o_ in enumerate(SPT):
            on = u > .15 + .06 * i
            o_.location = (1.42 + .16 * (r[i, 0] - .5), 2.86, .60 + .5 * r[i, 1]) if on and i < 7 else ((-.2 + 1.8 * r[i, 0], 2.3 + r[i, 1], .006) if on else (0, 0, -9))
            o_.scale = (.03 + .02 * r[i, 2], .012, .04) if i < 7 else (.09, .06, .004)
        v.put(t, (1.45, 3.12, 0), -.5, look=(-.6, .1), wide=lerp(.9, .3, u), blink=lt - .9, brow=lerp(.6, -.8, u), wing2=.05, turn=.10, tilt=.05, head=(0, 0, 0))
        dolly(u, (.65, -.95, 1.45), (-.35, -.65, 1.25), (.10, 3.1, 1.10), (.15, 3.1, 1.10), 23, (.05, -.05))
        return {}
    return anim


def s_wash(S, T):
    """Ziad pulls a chain: a bucket tips over the brown egg; the brown runs down and leaves the true colour: green that leans to blue, wet and shining; the light in the loft follows the colour; Burghi stands in a brown puddle."""
    _loft(.95)
    br = K.pbr("e_brn", (.42, .19, .055), .3, coat=.6)
    o, a, c, X_ = _bigegg((.30, 3.25, .92), 8.6, K.pbr("e_blg", (.045, .27, .20), .22, bump=.25, bscale=34, coat=1., col2=(.035, .22, .13), cscale=2.), "beg")
    P2 = K.mesh("bep", (X_ * 1.012).reshape(-1, 3), OK.grid(90, 60), br, None)
    P2.location = o.location
    BK_ = K.empty("bkt", (.30, 3.25, 2.35))
    V.lathe("bkt", [(0, -.20), (.15, -.20), (.21, .16), (.195, .16), (.14, -.17)], O.BRASS(), BK_, n=50)
    CH = K.tube("chn", [(0, 0, 0)] * 8, .012, O.BRASS(), None)
    WT = K.mesh("wtr", np.zeros((24 * 30, 3)), OK.grid(24, 30), K.pbr("e_wtr", (.50, .62, .40), .05, coat=1.), None)
    ag, ac = np.meshgrid(np.linspace(0, 2 * PI, 24), np.linspace(0, 1, 30))
    PU = ball(br, None, (.30, 3.0, .004), (.01, .01, .006))
    SP = S0.Splash(70, (.60, .66, .34), .5, 5, .016)
    z, b = S0.ziad(), S0.burghi()
    LG = K.light("POINT", (.1, 2.2, 1.4), 0, (.45, 1, .62), .5)
    LG.visible_glossy = False

    def anim(t, lt, u):
        D = lt / max(u, 1e-6)
        pl = ease(seg(u, .10, .20))
        tp = ease(seg(u, .18, .28)) - ease(seg(u, .62, .72))
        BK_.rotation_euler = (0, 2.0 * tp, 0)
        fl = seg(u, .24, .30) * (1 - seg(u, .58, .66))
        A.put(WT, np.stack([.34 + (.09 + .05 * np.sin(6 * ac - 12 * t + ag)) * fl * np.cos(ag), 3.25 + (.09 + .04 * np.cos(5 * ac - 11 * t)) * fl * np.sin(ag), 1.84 + .42 * (1 - ac) - (0 if fl > 0 else 9)], -1).reshape(-1, 3))
        k = ease(seg(u, .28, .72))
        zl = 1 - 2.15 * k + .16 * np.sin(5 * a) + .08 * np.sin(11 * a + 1)
        w = np.clip((zl - (-np.cos(PI * c))) * 7, 0, 1)
        A.put(P2, (X_ * (.97 + .045 * w)[..., None]).reshape(-1, 3))
        SP.set(lt, .28 * D + int(max(0, lt - .28 * D) / .5) * .5, (.30, 3.0, 1.75), 1.1) if .28 < u < .64 else SP.set(0, 1, (0, 0, -9), .1)
        PU.scale = (1.15 * k + .001, .85 * k + .001, .006)
        LG.data.energy = 26 * ease(seg(u, .5, .8))
        z.location = (-1.05, 3.0, 0)
        zi(T, t, z, (.42, -.24, lerp(1.62, 1.35, pl), .3, .6), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.35, brows=.6, tilt=.05, blink=lt - .8)
        A.pts(CH, [(lerp(-.62, .10, i / 7), lerp(2.76, 3.25, i / 7), lerp(lerp(1.62, 1.35, pl), 2.55, i / 7) - .10 * math.sin(PI * i / 7) * (1 - pl)) for i in range(8)])
        bu(T, t, lt, b, 1.42, 2.75, -.45, z=0, look=(-.6, .4), wide=lerp(.7, 1.25, k), brow=lerp(-.4, 1.1, k), tilt=.08 * math.sin(3 * t), arms=(1.1, 1.0), blink=lt - 1.2)
        dolly(u, (-.65, -.85, 1.30), (.25, -.65, 1.15), (.05, 3.1, 1.22), (.12, 3.1, 1.10), 23, (-.05, .05))
        return {}
    return anim


def s_lift(S, T):
    """Burghi sits in a small lift that runs down the outside of a cliff of time; at the bottom a door opens on a dark hall: in it, under glass, one splinter glows green; he presses his face flat against the glass."""
    S0.gobi(.85, "dus42", flat=9)
    a, c = np.meshgrid(np.linspace(-6, 6, 90), np.linspace(0, 1, 60))
    for i in range(6):
        col = [(.50, .19, .060), (.33, .13, .045), (.60, .31, .10), (.42, .21, .08), (.26, .10, .040), (.52, .26, .075)][i]
        z = 5.6 - 1.0 * i
        K.mesh("cly", np.stack([a, 4.6 + .12 * np.sin(2 * a + i) + .10 * np.sin(5 * a + 3 * c) - .05 * i, z - 1.0 * c + .12 * np.sin(1.3 * a + i)], -1).reshape(-1, 3), OK.grid(90, 60), K.pbr("e_cl%d" % i, col, .95, bump=1., bscale=7), None)
    LF = K.empty("lft", (0, 3.75, 0))
    for s in (-1, 1):
        hb(O.BRASS(), LF, (s * .52, 0, .95), (.022, .022, .95), bevel=.004)
        cyl(S0.INK(), LF, (s * .45, .1, 4.9), .010, 6)
    hb(O.BRASS(), LF, (0, 0, .02), (.55, .36, .025), bevel=.006)
    hb(O.BRASS(), LF, (0, 0, 1.92), (.55, .36, .025), bevel=.006)
    for i in range(7):
        cyl(O.BRASS(), LF, (-.52 + .173 * i, -.33, .26), .009, .46)
    hb(O.BRASS(), LF, (0, -.33, .50), (.54, .014, .014), bevel=.003)
    b = S0.burghi()
    VT = K.empty("vit", (1.45, 3.35, 0))
    hb(S0.WALN(0), VT, (0, 0, .35), (.30, .26, .35), bevel=.012)
    V.lathe("dme", [(.24, 0), (.24, .30), (.17, .44), (0, .50)], K.pbr("e_gls", (.65, .85, .70), .02, alpha=.16, coat=1.), VT, n=50).location = (0, 0, .70)
    SH = K.empty("shd", (0, 0, .92), VT)
    m = K.pbr("e_gsp", (.045, .30, .20), .4, bump=.6, bscale=20, emit=(.16, 1, .55), es=.20)
    p, q = np.meshgrid(np.linspace(-1, 1, 24), np.linspace(-1, 1, 24))
    rr = .11 * (1 + .18 * np.sign(np.sin(5 * np.arctan2(q, p))))
    K.mesh("shd", np.stack([p * rr, .04 * (p ** 2 + q ** 2), q * rr * 1.2], -1).reshape(-1, 3), OK.grid(24, 24), m, SH).modifiers.new("s", "SOLIDIFY").thickness = .018
    LG = K.light("POINT", (1.45, 3.05, 1.0), 4, (.40, 1, .60), .1)
    LG.visible_glossy = False
    keylight(.9, (0, 3.2, 1.0))
    for n, h in ((25, 3.6), (50, 2.3), (75, 1.0)):
        S0.num(str(n), .22, None, (-1.55, 4.28, h), U.SAFF())

    def anim(t, lt, u):
        k = ease(seg(u, .02, .55))
        h = lerp(2.6, .02, k)
        LF.location = (-.55, 3.75, h)
        ou = ease(seg(u, .60, .80))
        x, y = lerp(-.55, .98, ou), lerp(3.75, 2.75, ou)
        bu(T, t, lt, b, x, y, lerp(.1, .75, ou), z=h * (1 - ou) + .05 * (1 - ou) + .02 * math.sin(20 * t) * (k < 1), look=(lerp(-.4, .6, ou), lerp(-.5, .1, ou)), wide=1.0 + .25 * ou, brow=.9, tilt=.06 * math.sin(4 * t), arms=(1.3, 1.3 + .4 * ou), blink=lt - 1.2)
        SH.rotation_euler = (0, 0, 1.4 * t)
        dolly(u, (.35, -1.35, 1.55), (-.15, -.65, 1.15), (.0, 3.4, 1.62), (.35, 3.2, .95), 22, (.04, -.05))
        return {}
    return anim


def s_shell(S, T):
    """We fly over the splinter as over a mountain land: pores like craters, and in the cracks still lies green dye like small lakes; Ziad, as big as an ant, dips a glass pipette into a lake; it fills; the colour climbs in the glass."""
    P.air("grn42", .75)
    n = 200
    a, c = np.meshgrid(np.linspace(-9, 9, n), np.linspace(-1, 22, n))
    q = np.random.default_rng(7)
    h = .16 * np.sin(1.1 * a + .5 * c) + .12 * np.sin(2.3 * a - 1.4 * c) + .20 * np.clip(c - 6, 0, 20) ** .9 * .6
    PO = [(.75, 3.15, .72)] + [(q.uniform(-7, 7), q.uniform(4.4, 14), q.uniform(.5, 1.3)) for _ in range(20)]
    LK = K.pbr("e_lak", (.030, .30, .21), .06, coat=1., emit=(.10, 1, .55), es=.10)
    for x, y, r in PO:
        d = np.hypot(a - x, c - y) / r
        h += .22 * np.exp(-((d - 1.05) / .22) ** 2) - .55 * np.exp(-(d / .85) ** 4)
        z0 = .16 * math.sin(1.1 * x + .5 * y) + .12 * math.sin(2.3 * x - 1.4 * y) + .12 * max(0, y - 6) ** .9
        ball(LK, None, (x, y, z0 - .20), (r * .93, r * .93, .02))
    K.mesh("shl", np.stack([a, c, h], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("e_shm", (.52, .36, .16), .85, bump=.9, bscale=9, col2=(.36, .30, .12), cscale=1.2), None)
    z = S0.ziad()
    PP = K.empty("pip", (0, 0, 0))
    gl = K.pbr("e_pgl", (.75, .85, .70), .03, alpha=.22, coat=1.)
    V.lathe("pip", [(.012, 0), (.045, .16), (.055, .26), (.055, 1.05), (.03, 1.12)], gl, PP, n=30)
    ball(TOM(), PP, (0, 0, 1.24), (.085, .085, .14))
    LQ = K.mesh("lqd", np.zeros((24 * 20, 3)), OK.grid(24, 20), K.pbr("e_lqd", (.035, .34, .23), .1, coat=1., emit=(.10, 1, .55), es=.35), PP)
    ag, ac = np.meshgrid(np.linspace(0, 2 * PI, 24), np.linspace(0, 1, 20))
    K.light("AREA", (3.5, 6, 6), 700, (1, .80, .46), 2.5, (0, 5, 0)).visible_glossy = False
    keylight(1.0, (0, 3, 1.1))
    PF = W.Dots(60, (.30, 1, .60), .8, "e_pfl")
    qq = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        dp = ease(seg(u, .10, .26))
        ri = ease(seg(u, .70, .84))
        PP.location = (.60, 2.95, lerp(.75, -.10, dp) + .55 * ri)
        PP.rotation_euler = (0, .10, 0)
        L_ = .95 * ease(seg(u, .28, .68)) + .02
        zz = ac * L_
        rr = np.interp(zz, [0, .16, .26, 1.05], [.009, .040, .049, .049])
        A.put(LQ, np.stack([rr * np.cos(ag), rr * np.sin(ag), zz + .004], -1).reshape(-1, 3))
        z.location = (-.02, 3.15, .10)
        hz = PP.location.z + .92
        zi(T, t, z, (.50, -.22, hz - .10, .4, .5), (-.30, -.19, .98, 1.05, .35), 1, yaw=.42, pitch=.25 * (1 - ri), brows=.7, lean=.05, blink=lt - .8)
        f = (t * .12 + qq[:, 0]) % 1
        PF.set(np.stack([-4 + 8 * qq[:, 1], 2.5 + 8 * qq[:, 2], -.1 + 2.6 * f], 1), .012 * np.sin(PI * f))
        dolly(u, (-.95, -1.55, 1.75), (.55, -.95, 1.35), (.15, 3.6, .72), (.25, 3.5, .95), 23, (-.06, .05))
        return {}
    return anim


def s_sea(S, T):
    """The red desert, and in it eggs the colour of the sea; Burghi blinks: for him the ring becomes a pool, dunes become waves; he runs with a towel and a rubber ring, jumps: thud, sand; the eggs roll with laughter."""
    S0.gobi(1.15, flat=9)
    NS = S0.Nest((.45, 3.2, 0), 18, .74, 1.15, 1, 1.75)
    WA = K.mesh("wat", np.zeros((60 * 30, 3)), OK.grid(60, 30), K.pbr("e_wat", (.030, .30, .22), .06, coat=1.), None)
    ag, ac = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 30))
    b, v = S0.burghi(visor=False), Rishe(True, 1.0)
    TB = K.empty("tub", (0, 0, 0))
    aa, cc = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 2 * PI, 24))
    K.mesh("tub", np.stack([(.33 + .10 * np.cos(cc)) * np.cos(aa), (.33 + .10 * np.cos(cc)) * np.sin(aa), .10 * np.sin(cc)], -1).reshape(-1, 3), OK.grid(60, 24), U.SAFF(), TB)
    for i in range(6):
        g = PI * i / 3
        ball(TOM(), TB, (.33 * math.cos(g), .33 * math.sin(g), 0), (.108, .06, .107), (0, 0, g))
    PM = K.empty("plm", (1.85, 4.3, 0))
    K.tube("plm", [(0, 0, 0), (.10, 0, .7), (.05, 0, 1.4), (-.08, 0, 2.0)], .075, S0.WALN(1), PM, [1.3, 1., .9, .8])
    lf = K.pbr("e_plf", (.055, .22, .055), .7)
    for i in range(9):
        g = 2 * PI * i / 9
        K.tube("plm", [(-.08, 0, 2.0), (-.08 + .45 * math.cos(g), .45 * math.sin(g), 2.22), (-.08 + .85 * math.cos(g), .85 * math.sin(g), 1.90)], .055, lf, PM, [.6, 1.5, .2])
    SP = S0.Splash(90, (.60, .28, .09), .1, 5, .018)
    keylight(1.1, (0, 3, 1.1))

    def anim(t, lt, u):
        D = lt / max(u, 1e-6)
        c = .56
        w = 1 - ease(seg(u, .50, .555))
        A.put(WA, np.stack([.45 + .72 * ac * np.cos(ag), 3.2 + .72 * ac * np.sin(ag), .05 + .10 * w + .020 * np.sin(12 * ac - 5 * t) * w - .3 * (1 - w)], -1).reshape(-1, 3))
        PM.scale = (max(.0001, w),) * 3
        rn = seg(u, .05, .36)
        jp = seg(u, .36, c)
        x = lerp(-1.75, -.62, rn) + 1.07 * jp
        y = lerp(2.75, 3.10, jp)
        zz = .06 * abs(math.sin(15 * t)) * (0 < rn < 1) + 1.05 * math.sin(PI * jp * .94) * (jp > 0)
        hd = seg(u, c, c + .02)
        bu(T, t, lt, b, x, y, .3 * (1 - hd), z=(zz if hd == 0 else -.20), look=(.5 * (1 - hd), .2 - .5 * hd), wide=1.0 + .3 * hd, brow=1.0 + .2 * hd, tilt=(.15 * math.sin(9 * t)) * (1 - hd) + .22 * hd, arms=(1.9 - 1.0 * hd, 1.9 - 1.0 * hd), blink=lt - 1.2)
        TB.location = (x, y, (zz if hd == 0 else -.14) + .40)
        TB.rotation_euler = (.1 * math.sin(9 * t) * (1 - hd), .14 * hd, 0)
        SP.set(lt, c * D, (.45, 2.9, .15), 1.0) if u > c else SP.set(0, 1, (0, 0, -9), .1)
        for i, e in enumerate(NS.eggs):
            e.rotation_euler.y = .16 * math.sin(15 * t + i) * seg(u, c + .04, c + .10)
        v.put(t, (-1.45, 3.75, 0), .45, look=(.5, .1), wide=.7, blink=lt - .9, brow=.4, jaw=.8 * (math.sin(15 * t) > 0) * (u > c + .06), tilt=.06)
        dolly(u, (.55, -1.05, 1.35), (-.25, -.85, 1.20), (.0, 3.1, .98), (.10, 3.1, .85), 23, (.05, -.05))
        return {}
    return anim


def s_hide(S, T):
    """Evening from above: grey-green shrubs in the sand, among them the open ring; a shadow with a long tail walks over the ground, sniffs left, sniffs right; and the eggs are gone: between leaves of the same colour nobody sees them; one egg holds its breath."""
    S0.gobi(.95, "dus42", flat=11)
    r = random.Random(8)
    lm = [K.pbr("e_lv%d" % i, c, .8, bump=.5, bscale=14) for i, c in enumerate(((.055, .22, .14), (.075, .25, .12), (.045, .18, .115)))]
    NS = S0.Nest((.15, 3.3, 0), 16, .55, 1.15, 2, 1.7)
    for i in range(34):
        g, q = r.uniform(0, 6.3), r.uniform(.95, 3.2)
        x, y = .15 + q * math.cos(g), 3.3 + q * math.sin(g) * .9
        if y < 1.6:
            continue
        for j in range(9):
            a = r.uniform(0, 6.3)
            L_ = r.uniform(.16, .34)
            ball(lm[(i + j) % 3], None, (x + .12 * math.cos(a), y + .12 * math.sin(a), .10 + .4 * L_), (.030, .045, L_ * .62), (r.uniform(-.6, .6), r.uniform(-.6, .6), a))
    LV = []
    for i in range(26):
        g = 2 * PI * i / 26
        o = ball(lm[i % 3], None, (0, 0, 0), (.075, .20, .020))
        LV.append((g, o))
    HT = K.empty("hun", (0, 0, 0))                                                      # the shadow: a hunter seen only as a dark shape in the dusk
    dk = K.pbr("e_hun", (.030, .040, .026), .9)
    ball(dk, HT, (0, 0, .95), (.52, .26, .27), (0, .15, 0))
    K.tube("hun", [(-.35, 0, .98), (-.95, 0, 1.08), (-1.65, 0, .95)], .14, dk, HT, [1.4, .8, .1])
    K.tube("hun", [(.35, 0, 1.0), (.62, 0, 1.25), (.75, 0, 1.45)], .11, dk, HT, [1.6, 1., .9])
    HH = K.empty("huh", (.80, 0, 1.50), HT)
    ball(dk, HH, (.05, 0, 0), (.19, .11, .11))
    ball(dk, HH, (.24, 0, -.03), (.17, .07, .06))
    [ball(glow("e_hey", (1, .62, .10), 2.2), HH, (.10, s * .09, .05), (.032, .02, .026)) for s in (-1, 1)]
    LG = []
    for s in (-1, 1):
        LG.append((s, K.tube("hul", [(0, 0, 0)] * 4, .075, dk, HT, [1.6, 1., .7, .9])))
    keylight(.8, (0, 3, .7))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .30))
        for i, (g, o) in enumerate(LV):
            q = lerp(1.25, .72, k)
            o.location = (.15 + q * math.cos(g), 3.3 + q * math.sin(g) * .95, lerp(.02, .24, k) + .02 * math.sin(2 * t + i))
            o.rotation_euler = (.30, 0, g + PI / 2)
        x = lerp(-3.4, -.95, ease(seg(u, .10, .48))) - 3.0 * ease(seg(u, .82, 1.))
        go = 1. if u < .48 or u > .82 else 0.
        HT.location = (x, 4.75, 0)
        HT.rotation_euler = (0, 0, 0)
        HT.scale = (1.15,) * 3
        sn = math.sin(PI * seg(u, .48, .82))
        HH.location = (.80 + .15 * sn, 0, 1.50 - .45 * sn)
        HH.rotation_euler = (.4 * math.sin(6 * t) * sn, .5 * sn + .08 * math.sin(16 * t) * sn, .5 * math.sin(3 * t) * sn)
        for s, o in LG:
            w = .35 * math.sin(7 * t + (0 if s > 0 else PI)) * go
            A.pts(o, [(0, s * .14, .85), (.18 + .5 * w, s * .15, .52), (-.08 + w, s * .15, .26), (.10 + w * 1.3, s * .15, .04 + .12 * max(0, math.cos(7 * t + (0 if s > 0 else PI))) * go)])
        for i, e in enumerate(NS.eggs):
            e.rotation_euler.y = .05 * math.sin(30 * t + i) * sn
        dolly(u, (.55, -.75, 2.35), (-.25, -.45, 1.85), (.05, 3.5, .62), (.0, 3.6, .68), 24, (.06, -.05))
        return {}
    return anim


def s_guard(S, T):
    """Rishe as a watchman on the edge of the nest: a lantern, both wings spread like a cloak, she growls at every rustle: at a beetle, at a leaf, at Burghi, who holds up both claws; he salutes; she thinks, and salutes back."""
    S0.gobi(.72, "ngt42", flat=9)
    O.stars(260, 6, 62., 1.4)
    v, b = Rishe(False, 1.15), S0.burghi()
    S0.Nest((.75, 3.3, 0), 14, .50, 1.1, 2, 1.7)
    LN = K.empty("lnt", (-.02, 2.55, 0))
    hb(S0.WALN(0), LN, (0, .1, .55), (.02, .02, .55), bevel=.004)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, .92), .045, .15)
    cyl(O.BRASS(), LN, (0, 0, 1.02), .060, .04)
    cyl(O.BRASS(), LN, (0, 0, .83), .065, .03)
    LT = K.light("POINT", (0, 2.45, .95), 85, (1, .74, .40), .1)
    LT.visible_glossy = False
    BT = K.empty("btl", (0, 0, 0))
    ball(K.pbr("e_btl", (.03, .12, .06), .15, coat=1.), BT, (0, 0, .05), (.09, .065, .05))
    ball(S0.INK(), BT, (-.09, 0, .045), .035)
    keylight(.75, (0, 3, 1.0))

    def anim(t, lt, u):
        LT.data.energy = 85 + 8 * math.sin(23 * t)
        x = lerp(.05, -.85, seg(u, 0, .30)) if u < .30 else -.85 - 2.5 * seg(u, .30, .48)
        BT.location = (x, 2.25, .02)
        g1 = seg(u, .22, .28) * (1 - seg(u, .40, .46))
        g2 = seg(u, .50, .56) * (1 - seg(u, .68, .74))
        g = max(g1, g2)
        sl = ease(seg(u, .86, .93))
        v.put(t, (.75, 3.42, .05), -.35 * g2, look=(-.9 * g, lerp(.1, -.6 * g1, g)), wide=lerp(.6, 1.1, g), blink=lt - .9, brow=lerp(.0, -1.2, g) + .8 * sl, wing=.35 + .7 * g, lift=.25 * g + .5 * sl, jaw=.9 * g * (.6 + .4 * math.sin(26 * t)), head=(-.12 * g, -.10 * g, -.05 * g), crouch=.15 * g)
        k = ease(seg(u, .44, .54))
        sa = ease(seg(u, .74, .82))
        bu(T, t, lt, b, lerp(-2.4, -1.12, k), 2.85, .45, z=.04 * abs(math.sin(9 * t)) * (0 < k < 1), look=(.6, .2), wide=lerp(1.1, .7, sa), brow=lerp(1.2, .1, sa), tilt=.05, arms=(lerp(1.95, 1.0, sa), 1.95), blink=lt - 1.2)
        dolly(u, (.45, -.85, .95), (-.35, -.65, 1.25), (.10, 3.1, .98), (.0, 3.1, 1.02), 23, (.05, -.05))
        return {}
    return anim


def s_present(S, T):
    """Ziad wheels in a box as high as himself with a bow; it hops, something inside whistles; Rishe behind it hides her face in her wing; the ribbon unties itself, the lid lifts a finger's breadth, light and one curl of a moustache come out."""
    P.air("grn42", .9)
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)
    hb(mat("e_ocw", (.36, .20, .055), .95, bump=.4, bscale=5, col2=(.30, .165, .048)), None, (0, 5.4, 2.0), (6.5, .08, 2.6), bevel=0)
    BX = K.empty("box", (.30, 3.0, 0))
    m = K.pbr("e_bxg", (.040, .19, .11), .5, bump=.2, bscale=30, coat=.3)
    hb(m, BX, (0, 0, .52), (.52, .44, .46), bevel=.02)
    hb(U.SAFF(), BX, (0, 0, .52), (.075, .446, .463), bevel=.005)
    hb(U.SAFF(), BX, (0, 0, .52), (.526, .075, .463), bevel=.005)
    for x in (-.4, .4):
        ring(S0.INK(), BX, (x, -.36, .05), .045, .016, (PI / 2, 0, 0))
    LD = K.empty("lid", (0, .44, .98), BX)
    hb(m, LD, (0, -.44, .06), (.56, .48, .06), bevel=.015)
    hb(U.SAFF(), LD, (0, -.44, .06), (.075, .486, .063), bevel=.005)
    BW = K.empty("bow", (0, -.44, .14), LD)
    for s in (-1, 1):
        K.tube("bow", [(0, 0, 0), (s * .18, 0, .16), (s * .36, 0, .10), (s * .26, 0, -.01), (0, 0, 0)], .034, U.SAFF(), BW)
        K.tube("bow", [(0, 0, 0), (s * .12, -.05, -.02), (s * .24, -.12, .0)], .030, U.SAFF(), BW, [1, 1, .8])
    LG = K.light("POINT", (.30, 2.75, 1.04), 0, (1, .70, .28), .15)
    LG.visible_glossy = False
    hb(glow("e_bxl", (1, .62, .20), 2.2), BX, (0, 0, .97), (.50, .42, .01), bevel=0)
    MS = K.tube("mst", [(0, 0, 0)] * 9, .040, S0.INK(), None, [1.5, 1.4, 1.2, 1., .85, .7, .5, .35, .2])
    z, v = S0.ziad(), Rishe(True, 1.05)
    keylight(1.05, (0, 2.9, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .28))
        x = lerp(-1.5, .30, k)
        hp = max(0, math.sin(9 * t)) * (.34 < u < .62)
        BX.location = (x, 3.0, .07 * hp)
        BX.rotation_euler = (0, .05 * math.sin(18 * t) * (.34 < u < .62), 0)
        op = ease(seg(u, .66, .80))
        LD.rotation_euler = (-.36 * op, 0, 0)
        BW.scale = (max(.0001, 1 - ease(seg(u, .56, .66))),) * 3
        LG.location.x = x
        LG.data.energy = 22 * op
        c = ease(seg(u, .76, .90))
        P_ = []
        for i in range(9):
            q = i / 8
            a = 2.2 * PI * q ** 1.4
            P_.append((x + .16 + c * (.10 + .30 * q - .10 * q * math.sin(a)), 2.52 - .04 * q, 1.02 + c * (.02 + .16 * math.sin(1.6 * PI * q) * q + .10 * q) + .01 * math.sin(6 * t + 4 * q)))
        A.pts(MS, P_)
        MS.scale = (1 if c > 0 else .0001,) * 3
        z.location = (x - 1.02, 2.95, 0)
        zi(T, t, z, (.44, -.18, 1.0 if u < .6 else 1.15, .5, .2), (-.24, -.30, 1.0, -.1, .1) if u < .4 else (-.02, -.42, 1.58, .1, 1.), 1, yaw=.35 - .3 * (u > .4), brows=.8, lean=.08 * (k < 1), tilt=.06, blink=lt - .8)
        hd = .5 + .5 * math.sin(1.6 * t)
        v.put(t, (1.42, 3.45, 0), -.40, look=(-.5, -.2), wide=.8, blink=lt - .9, brow=1.0, wing=.10, wing2=.10, turn=.45 * hd, nod=.25 * hd, tilt=.15 * hd)
        dolly(u, (.55, -.85, 1.35), (-.15, -.55, 1.45), (.0, 3.0, 1.08), (.08, 3.0, 1.10), 24, (.05, -.05))
        return {}
    return anim


def s_chair(S, T):
    """Burghi brings himself a chair, then a second chair for the first, a cushion, a footstool, a glass of water with a parasol; he ties himself fast with his bow tie ribbon, shuts his eyes, one opens again; the chair creaks and loses a leg."""
    S0.newsroom(1.0, press=False)
    b, v = S0.burghi(), Rishe(True, 1.0)
    CH = K.empty("chr", (0, 3.0, 0))
    lt_ = K.pbr("e_clr", (.055, .17, .085), .45, bump=.5, bscale=9, coat=.3)
    hb(lt_, CH, (0, 0, .30), (.42, .38, .09), bevel=.05)
    hb(lt_, CH, (0, .36, .88), (.44, .08, .62), (-.12, 0, 0), .06)
    for s in (-1, 1):
        ball(lt_, CH, (s * .47, .02, .55), (.09, .36, .11))
        for y in (-.3, .3):
            if (s, y) != (1, -.3):
                cyl(S0.WALN(0), CH, (s * .34, y, .11), .030, .22)
    LG = cyl(S0.WALN(0), None, (0, 0, 0), .030, .22)
    TB = K.empty("tbl", (-1.12, 2.65, 0))
    V.lathe("tbl", [(.20, 0), (.04, .05), (.03, .60), (.26, .63), (.26, .66), (0, .66)], S0.WALN(1), TB, n=40)
    V.lathe("gla", [(0, .0), (.05, 0), (.075, .22), (.068, .22), (.045, .015)], K.pbr("e_gls", (.65, .85, .70), .02, alpha=.25, coat=1.), TB, n=30).location = (0, 0, .665)
    cyl(K.pbr("e_drk", (.80, .42, .05), .1, coat=1.), TB, (0, 0, .755), .058, .15)
    PR = K.empty("prs", (.03, 0, 1.0), TB)
    V.lathe("prs", [(0, .07), (.12, 0), (.115, -.004), (0, .06)], TOM(), PR, n=8)
    cyl(O.BRASS(), PR, (0, 0, -.08), .005, .28)
    PR.rotation_euler = (0, .35, 0)
    BE = K.tube("blt", [(0, 0, 0)] * 14, .032, TOM(), None)
    FS = K.empty("fst", (0, 0, 0))
    hb(lt_, FS, (0, 0, .13), (.24, .16, .06), bevel=.03)
    for s in (-1, 1):
        cyl(S0.WALN(0), FS, (s * .16, 0, .04), .022, .09)
    keylight(1.1, (0, 2.8, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .16))
        CH.location = (lerp(-2.4, .05, k), 3.0, 0)
        j = ease(seg(u, .17, .27))
        TB.location = (lerp(-3.0, -1.12, ease(seg(u, .24, .34))), 2.65, 0)
        FS.location = (.05, lerp(.6, 2.35, ease(seg(u, .30, .40))), 0)
        bt = ease(seg(u, .40, .54))
        cr = ease(seg(u, .84, .90))
        CH.rotation_euler = (.10 * cr, .20 * cr + .02 * math.sin(30 * t) * seg(u, .74, .8) * (1 - cr), 0)
        LG.location = (.39, 2.7, .11) if u < .83 else (.39 + 1.1 * seg(u, .83, .96), 2.55, .04)
        if u < .16:
            LG.location = (CH.location.x + .34, 2.7, .11)
        LG.rotation_euler = (0, 0, 0) if u < .83 else (PI / 2, 0, 5 * seg(u, .83, .96))
        x = lerp(.95, .05, j)
        zb = lerp(0, .12, j) + .45 * math.sin(PI * j)
        sh = u > .60
        bu(T, t, lt, b, x + .06 * cr, lerp(2.75, 2.92, j), 0, z=zb - .10 * cr, look=(-.5 * (1 - j), .1), wide=(.12 if .58 < u < .70 else lerp(.8, 1.3, cr)), brow=lerp(.4, 1.1, cr) if not sh else .9, tilt=.14 * cr + .05 * math.sin(2 * t), arms=(lerp(1.3, .9, bt), lerp(1.3, .9, bt)), blink=lt - 1.2)
        m = max(2, int(bt * 13))
        A.pts(BE, [(lerp(-.50, .56, min(i, m) / 13) + .06 * cr, 2.92 - .42 * max(0., math.sin(PI * min(i, m) / 13)) ** .6, .62 + zb * .5 - .10 * cr + .10 * (min(i, m) / 13 - .5) * cr) for i in range(14)])
        BE.scale = (1 if bt > .02 else .0001,) * 3
        v.put(t, (1.42, 3.35, 0), -.45, look=(-.6, -.1), wide=.8, blink=lt - .9, brow=.7, tilt=.08 * math.sin(1.4 * t), jaw=0)
        dolly(u, (-.55, -.75, 1.05), (.25, -.35, 1.25), (.05, 3.0, .92), (.08, 3.0, .95), 24, (-.05, .05))
        return {}
    return anim
