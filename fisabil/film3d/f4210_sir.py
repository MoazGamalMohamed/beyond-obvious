"""FILM 42, scene 10: lady or gentleman?

Lines: 0 Z perhaps... she is not a lady! | 1 B what?! I have been calling her madam for an hour! | 2 Z they examined the bones of those who sat on eggs... and did not find the sign of mothers! | 3 B so this is a father?! forgive me, Mr Rishe! | 4 Z perhaps a father! the scientists are not sure! | 5 B dear sir... dear madam... my dear neighbour! | 6 Z with the emu bird today... the father sits alone on the eggs! | 7 B and the mother? where did she go? | 8 Z she laid the eggs... and said: your turn now!"""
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
SOURCES = [(0, 0, "National Geographic"), (2, 2, "National Geographic"), (4, 4, "National Geographic"), (6, 6, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_studio)), dict(t0=w(1) - .3, f=live(s_bows)), dict(t0=w(2) - .3, f=live(s_bone)), dict(t0=w(3) - .3, f=live(s_moustache)),
            dict(t0=w(4) - .3, f=live(s_coin)), dict(t0=w(5) - .3, f=live(s_letter)), dict(t0=w(6) - .3, f=live(s_emu)), dict(t0=w(7) - .3, f=live(s_beach)),
            dict(t0=w(8) - .3, f=live(s_turn))]


def _boards():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def _drop(k=1., col=(.055, .15, .085)):
    """A photographer's studio: a painted backcloth that rolls onto the floor, a brass rail, two lamps with umbrellas."""
    P.air("bak42", .8 * k)
    _boards()
    hb(mat("e_ocw", (.34, .19, .055), .95, bump=.4, bscale=5, col2=(.28, .155, .045)), None, (0, 6.0, 2.0), (6.5, .08, 2.6), bevel=0)
    s = np.linspace(0, 1, 40)
    y = np.interp(s, [0, .45, .62, 1.], [2.3, 4.0, 4.55, 4.7])
    z = np.interp(s, [0, .45, .62, 1.], [.006, .006, .35, 2.9])
    for _ in range(4):
        y[1:-1], z[1:-1] = (y[:-2] + y[1:-1] + y[2:]) / 3, (z[:-2] + z[1:-1] + z[2:]) / 3
    a = np.linspace(-1.75, 1.75, 20)
    A_, Y_ = np.meshgrid(a, y)
    Z_ = np.meshgrid(a, z)[1]
    K.mesh("bkc", np.stack([A_, Y_, Z_], -1).reshape(-1, 3), OK.grid(20, 40), mat("e_bkc", col, .95, bump=.5, bscale=3, col2=tuple(c * .65 for c in col)), None)
    cyl(O.BRASS(), None, (0, 4.72, 2.92), .035, 3.8, (0, PI / 2, 0))
    for x in (-2.05, 2.05):
        cyl(S0.INK(), None, (x, 3.4, 1.1), .018, 2.2)
        V.lathe("umb", [(0, .16), (.20, .10), (.38, -.06), (.375, -.065), (.19, .09), (0, .15)], K.pbr("e_umb", (.86, .66, .34), .7, sss=.3, emit=(1, .70, .34), es=.35), None, n=8).location = (x, 3.35, 2.25)
        K.light("SPOT", (x * .92, 3.1, 2.15), 170 * k, (1, .80, .50), .25, (0, 3, .8), angle=80, blend=.7).visible_glossy = False
    keylight(1.05 * k, (0, 2.9, 1.1))


def _mst(par=None, s=1., m=None):
    """A moustache with two curls."""
    E = K.empty("mst", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = m or S0.INK()
    for q in (-1, 1):
        K.tube("mst", [(0, 0, 0), (q * .06, -.012, -.022), (q * .13, 0, -.015), (q * .185, .02, .025), (q * .180, .025, .070), (q * .145, .02, .070)], .026, m, E, [1., 1.25, 1., .7, .5, .3])
    return E


def s_studio(S, T):
    """A photo studio: Rishe on a plush chair before a green backcloth, bag on the knees, chin up; Ziad bends in and holds a gentleman's hat over her crest, a lady's hat, a gentleman's hat; she goes along with every one."""
    _drop()
    v, z = Rishe(True, 1.12), S0.ziad()
    lt_ = K.pbr("e_vlv", (.40, .085, .030), .8, bump=.4, bscale=40, coat=.1)
    hb(lt_, None, (.25, 3.32, .26), (.36, .32, .08), bevel=.05)
    ball(lt_, None, (.25, 3.68, .80), (.40, .10, .50))
    ring(GOLD(), None, (.25, 3.62, .80), .44, .030, (PI / 2, 0, 0)).scale = (.94, 1.12, 1)
    for s in (-1, 1):
        for y in (3.08, 3.56):
            cyl(GOLD(), None, (.25 + s * .30, y, .10), .024, .20)
    H1, H2 = K.empty("ht1", (0, 0, 0)), K.empty("ht2", (0, 0, 0))
    bk = K.pbr("e_hbk", (.030, .040, .032), .35, bump=.2, bscale=60, coat=.3)
    V.lathe("ht1", [(.25, .02), (.26, .0), (.15, .0), (.14, .20), (.155, .26), (0, .27)], bk, H1, n=50)
    cyl(TOM(), H1, (0, 0, .035), .150, .05)
    sw = K.pbr("e_hsw", (.78, .52, .15), .9, bump=1., bscale=30)
    V.lathe("ht2", [(.36, -.03), (.34, .0), (.15, .02), (.13, .11), (0, .13)], sw, H2, n=50)
    cyl(S0.TEAL(0), H2, (0, 0, .045), .148, .04)
    for i in range(6):
        g = i * 1.05
        ball((TOM(), U.SAFF())[i % 2], H2, (.10 + .05 * math.cos(g), -.13 + .03 * math.sin(2 * g), .08 + .05 * math.sin(g)), .035)

    def anim(t, lt, u):
        c = u * 3.6
        n, f = int(c), c % 1
        for i, H in enumerate((H1, H2)):
            on = (n % 2 == i) and u < .97
            q = ease(seg(f, .0, .30)) * (1 - ease(seg(f, .78, 1.)))
            p = v.H.matrix_world @ Vector((0, .02, .20))
            H.location = p + Vector((-.20 * (1 - q), -.05 * (1 - q), .04 + .55 * (1 - q))) if on else (0, 0, -9)
            H.rotation_euler = (0, .06 - .4 * (1 - q), 0)
        v.put(t, (.25, 3.22, .22), 0, crouch=.55, look=(.0, .15), wide=.75, blink=lt - .9, brow=(.7, -.2, .5, .7)[min(3, n)], turn=.28 * math.sin(1.7 * t), tilt=(.10, -.10)[n % 2] * math.sin(PI * f), nod=-.06)
        z.location = (-.98, 3.0, 0)
        q = ease(seg(f, .0, .30)) * (1 - ease(seg(f, .78, 1.)))
        zi(T, t, z, (.62, -.10, 1.62 + .18 * (1 - q), .5, .8), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.45, brows=.5, lean=.06, tilt=.06, blink=lt - .8)
        dolly(u, (.55, -.65, 1.05), (-.25, -.35, 1.30), (.0, 3.1, 1.08), (.03, 3.1, 1.12), 25, (.05, -.05))
        return {}
    return anim


def s_bows(S, T):
    """A long hall of memories: ten Burghis one behind another bow to ten doors and take off their eyeshades, all in time; the front one is red with embarrassment to the tips of his ears; steam comes from his valve."""
    P.air("pre42", .95)
    _boards()
    for s in (-1, 1):
        for i in range(8):
            y = 2.6 + 1.5 * i
            hb(mat("e_hlw", (.055, .115, .060), .95, bump=.4, bscale=5), None, (s * 2.1, y, 1.6), (.06, .74, 1.7), bevel=0)
            hb(S0.WALN(0), None, (s * 2.02, y, 1.0), (.05, .42, 1.0), bevel=.012)
            hb(TOM(), None, (s * 1.96, y, 1.0), (.03, .35, .92), bevel=.012)
            ball(O.BRASS(), None, (s * 1.90, y - .26, 1.0), .035)
    hb(glow("e_end", (1, .62, .22), .8), None, (0, 15.5, 1.7), (2.1, .02, 1.8), bevel=0)
    for i in range(24):
        hb(S0.WALN(i % 3), None, (0, 6 + .5 * i, -.03), (2.2, .243, .03), bevel=.006)
    BB = []
    for i in range(6):
        b = S0.burghi()
        b.scale = (1.,) * 3
        BB.append(b)
    ST = [ball(K.pbr("e_flr", (.86, .78, .60), 1., sss=.3), None, (0, 0, -9), .05) for _ in range(20)]
    q = np.random.default_rng(3).random((20, 3))
    BL = [ball(K.pbr("e_blu", (.80, .16, .045), .6, emit=(1, .15, .03), es=.25), None, (0, 0, 0), (.055, .02, .038)) for _ in range(2)]
    keylight(1.05, (0, 2.8, 1.1))
    K.light("AREA", (0, 9, 3.0), 300, (1, .76, .42), 2.5, (0, 8, 0)).visible_glossy = False

    def anim(t, lt, u):
        for i, b in reversed(list(enumerate(BB[::-1]))):                                # the front one was built last: only it has a moving face
            w = .5 - .5 * math.cos(2 * PI * (lt / 1.15 - .10 * i))
            x = (.10 if i == 0 else (-.72 if i % 2 else .78) * (1 - .06 * i))
            y = 2.75 + 1.75 * i
            bu(T, t, lt, b, x, y, .10 * (1 if i % 2 else -1) * (i > 0), z=0, look=(.2, .3 - .8 * w), wide=1.1, brow=1.2, nod=.34 * w, tilt=.05 * math.sin(2 * t), arms=(1.7 - .6 * w, 1.1), blink=lt - 1.2 - .1 * i)
            b.rotation_euler.x = .30 * w
        w = .5 - .5 * math.cos(2 * PI * lt / 1.15)
        for i, o in enumerate(ST):
            a = (t * (.8 + .3 * q[i, 0]) + q[i, 1]) % 1
            s = -1 if i % 2 else 1
            o.location = (.10 + s * (.30 + .55 * a), 2.70 - .3 * w, 1.33 - .10 * w + .25 * a + .1 * q[i, 2])
            o.scale = (.055 * math.sin(PI * a) + .0001,) * 3
        for s, o in zip((-1, 1), BL):
            o.location = (.10 + s * .185, 2.50 - .36 * w, 1.115 - .10 * w)
        dolly(u, (.75, -.75, 1.75), (-.45, -.55, 1.45), (.02, 3.6, 1.02), (.05, 3.6, 1.05), 23, (.05, -.05))
        return {}
    return anim


def s_bone(S, T):
    """A bone as big as a tree trunk on two trestles, sawn through: in the cut rings like in wood; Ziad walks along with a lamp and a list; a stamp with an egg on it would sit here if she were a mother: the place is empty."""
    P.air("grn42", .85)
    _boards()
    hb(mat("e_ocw", (.33, .20, .060), .95, bump=.4, bscale=5, col2=(.27, .165, .05)), None, (0, 5.6, 2.0), (6.5, .08, 2.6), bevel=0)
    bo = K.pbr("e_bnx", (.68, .52, .26), .7, bump=.8, bscale=10, col2=(.52, .36, .16), cscale=2.)
    BN = K.empty("bon", (.42, 3.35, .98))
    BN.rotation_euler = (0, 0, .62)
    K.tube("bon", [(0, 0, 0), (.6, 0, .03), (1.3, 0, -.02), (2.0, 0, .02), (2.5, 0, .10)], .36, bo, BN, [1., .86, .82, 1., 1.35])
    ball(bo, BN, (2.62, .20, .16), (.40, .34, .40))
    ball(bo, BN, (2.62, -.22, .10), (.38, .32, .38))
    for i in range(6):
        r = .355 - .045 * i
        m = K.pbr("e_rg%d" % (i % 2), ((.80, .62, .32), (.46, .29, .12))[i % 2], .8, bump=.5, bscale=20)
        cyl(m, BN, (-.012 - .004 * i, 0, 0), r, .02, (0, PI / 2, 0), 70)
    cyl(K.pbr("e_rgc", (.16, .085, .035), .9), BN, (-.045, 0, 0), .10, .02, (0, PI / 2, 0), 50)
    RQ = ring(glow("e_rq", (1, .60, .18), 1.4), BN, (-.055, 0, 0), .16, .010, (0, PI / 2, 0))
    for x in (.85, 2.0):
        for s in (-1, 1):
            hb(S0.WALN(0), BN, (x, s * .24, -.62), (.035, .035, .40), (s * .35, 0, 0), .006)
        hb(S0.WALN(0), BN, (x, 0, -.38), (.05, .40, .035), bevel=.006)
    SG = K.empty("sig", (0, 0, 0))                                                      # the sign of mothers: a seal with an egg, only as a dashed place
    cd = glow("e_sig", (1, .64, .22), 1.1)
    for i in range(16):
        g = 2 * PI * i / 16
        ball(cd, SG, (.26 * math.cos(g), 0, .26 * math.sin(g)), (.028, .008, .012), (0, -g - PI / 2, 0))
    [ball(cd, SG, (.095 * math.cos(2 * PI * i / 12), 0, .14 * math.sin(2 * PI * i / 12)), .011) for i in range(12)]
    z = S0.ziad()
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .16, .018, (PI / 2, 0, 0))
    cyl(S0.WALN(0), MG, (0, 0, -.30), .022, .28)
    cyl(K.pbr("e_len", (.70, .85, .72), .02, alpha=.18, coat=1.), MG, (0, 0, 0), .155, .012, (PI / 2, 0, 0), 50)
    keylight(1.05, (0, 3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .45))
        RQ.scale = (.6 + 1.7 * (.5 + .5 * math.sin(2.6 * t)),) * 3
        z.location = (lerp(-1.75, -.62, k), lerp(2.7, 2.95, k), 0)
        zi(T, t, z, (.46, -.30, lerp(1.2, 1.28, k), .4, .5), (-.24, -.30, 1.0, -.1, .1), 1, yaw=lerp(.6, .45, k), pitch=.06, lean=.05 * k, brows=.5 + .5 * (u > .7), blink=lt - .8)
        MG.location = (z.location.x + .52, 2.58, 1.44 + .02 * math.sin(3 * t))
        MG.rotation_euler = (0, .15, 0)
        a = seg(u, .55, .66)
        SG.location = (-.05, 2.55, lerp(2.15, 1.95, ease(a))) if a > 0 else (0, 0, -9)
        SG.scale = (max(.0001, a * (1 + .05 * math.sin(6 * t))) * (1 if (u < .80 or int(t * 7) % 2) else .75),) * 3
        SG.rotation_euler = (0, .3 * math.sin(1.3 * t), 0)
        dolly(u, (-.75, -.85, 1.35), (.05, -.45, 1.50), (.15, 3.4, 1.22), (.30, 3.4, 1.28), 23, (-.05, .04))
        return {}
    return anim


def s_moustache(S, T):
    """Flash! Burghi puts a moustache on Rishe with a long pole; she squints along her beak at it; he kneels, eyeshade against his chest; the moustache slowly slides, hangs from one corner, falls into the handbag; snap: she shuts it."""
    _drop(1., (.30, .13, .040))
    v, b = Rishe(True, 1.25), S0.burghi(visor=False)
    MS = _mst(None, 1.25)
    VS = K.empty("hat", (0, 0, 0))
    gr = K.pbr("e_vis", (.030, .20, .085), .2, coat=1.)
    V.lathe("hat", [(.12, .06), (.26, .0), (.255, -.006), (.115, .05)], gr, VS, n=50)
    ring(O.BRASS(), VS, (0, 0, .06), .125, .014)
    PO = cyl(S0.WALN(2), None, (0, 0, 0), .014, 1.0)

    def anim(t, lt, u):
        on = ease(seg(u, .06, .24))
        sl = seg(u, .50, .70)
        fa = seg(u, .74, .84)
        v.put(t, (.42, 3.25, 0), -.10, look=(-.15 * (u < .7), lerp(-.95, -.3, fa)), wide=lerp(.6, .9, on), blink=lt - .9, brow=lerp(.7, .2, on), tilt=.10 * sl - .1 * fa, turn=-.10, wing=.02, wing2=.25 * (u > .86))
        q = v.beak()
        at = q + Vector((0, -.045, .035))
        bag = Vector((.42 - .40, 2.90, .62))
        if u < .24:
            MS.location = Vector((-.55, 2.6, 1.2)).lerp(at, on)
            MS.rotation_euler = (0, .6 * (1 - on), 0)
        elif fa <= 0:
            MS.location = at + Vector((-.05 * sl, -.01, -.09 * sl))
            MS.rotation_euler = (0, .85 * sl + .10 * math.sin(9 * t) * sl, 0)
        else:
            MS.location = (at + Vector((-.05, -.01, -.09))).lerp(bag, fa) + Vector((0, 0, .18 * math.sin(PI * fa)))
            MS.rotation_euler = (0, .85 + 5 * fa, 0)
        MS.scale = (1.25 * (1 if fa < 1 else .0001),) * 3
        kn = ease(seg(u, .28, .42))
        bx = -.98
        bu(T, t, lt, b, bx, 2.65, .55, z=-.16 * kn, look=(.6, .5), wide=1.1, brow=1.2, nod=.12 * kn, tilt=.10 * kn, arms=(lerp(1.0, 1.5, kn), lerp(1.9, 1.0, kn)), blink=lt - 1.2)
        b.rotation_euler.x = .14 * kn
        VS.location, VS.rotation_euler = (bx - .10, lerp(2.60, 2.24, kn), lerp(1.55, .62, kn)), (lerp(0, PI / 2, kn), 0, 0)
        rt = ease(seg(u, .24, .34))
        a_, b_ = Vector((bx + .42, 2.45, .95)), MS.location.copy() if rt == 0 else Vector((bx + .8, 2.5, .2))
        d = b_ - a_
        PO.location = (a_ + b_) / 2 if rt < 1 else (0, 0, -9)
        PO.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        PO.scale = (PO.scale[0], PO.scale[1], d.length * PO_L)
        dolly(u, (.55, -.45, 1.15), (.05, -.25, 1.35), (-.10, 3.0, 1.10), (.02, 3.0, 1.18), 25, (.05, -.05))
        return {}
    PO_L = PO.scale[2]
    return anim


def s_coin(S, T):
    """A coin as big as a table spins on its edge: on one side a bow in the crest, on the other a moustache; it will not fall; Rishe, Ziad and three scholars turn their heads with it: left, right, left; it goes on spinning."""
    P.air("bak42", .9)
    _boards()
    hb(mat("e_ocw", (.055, .125, .065), .95, bump=.4, bscale=5, col2=(.045, .10, .052)), None, (0, 5.6, 2.0), (6.5, .08, 2.6), bevel=0)
    CO = K.empty("coi", (0, 2.75, .74))
    cyl(GOLD(), CO, (0, 0, 0), .66, .07, (PI / 2, 0, 0), 90)
    ring(GOLD(), CO, (0, 0, 0), .64, .050, (PI / 2, 0, 0))
    dg = K.pbr("e_dgl", (.50, .27, .050), .35, metal=.7)
    for s in (-1, 1):
        E = K.empty("sid", (0, s * -.045, 0), CO)
        E.rotation_euler = (0, 0, 0 if s > 0 else PI)
        ball(dg, E, (0, 0, -.32), (.34, .022, .20))
        ball(dg, E, (0, 0, -.06), (.10, .022, .26))
        ball(dg, E, (0, 0, .18), (.18, .026, .155))
        ball(TOM(), E, (0, 0, .40), (.05, .020, .11))
        ball(S0.INK(), E, (0, -.015, .10), (.05, .025, .07))
        for q in (-1, 1):
            ball(S0.CREAM(), E, (q * .075, -.012, .22), (.052, .022, .056))
            ball(S0.INK(), E, (q * .070, -.030, .22), (.022, .012, .026))
        if s > 0:
            M_ = _mst(E, 1.2)
            M_.location = (0, -.05, .045)
        else:
            for q in (-1, 1):
                ball(S0.TEAL(0), E, (.10 + q * .075, -.03, .345), (.075, .022, .050), (0, q * -.4, 0))
            ball(U.SAFF(), E, (.10, -.045, .345), .026)
    v, z = Rishe(True, 1.05), S0.ziad()
    F = [Z.folk(k, (x, y, 0), 0, 1.) for k, x, y in (("expert1", -.75, 4.3), ("lady", .0, 4.5), ("curator", .78, 4.3))]
    S0.specs(F[0])
    keylight(1.1, (0, 2.9, 1.1))

    def anim(t, lt, u):
        CO.rotation_euler = (.05 * math.sin(3.1 * t), .05 * math.sin(2.3 * t), 2.3 * t)
        CO.location = (.10 * math.sin(1.4 * t), 2.70 + .05 * math.cos(1.4 * t), .73)
        s = math.sin(2.3 * t)
        for i, f in enumerate(F):
            f.pose(t + i, look=(.9 * s, -.3), wide=.8, brow=.7, yaw=.30 * s, nod=.05, tilt=.12 * s, lean=0, talk=0, blink=lt - .5 * i, a=(-.24, -.36, 1.02 + .3 * (i == 1)), b=(.24, -.36, .95 + .4 * (i == 0)), bob=.02)
        v.put(t, (1.52, 3.15, 0), -.40, look=(-.6 + .4 * s, -.1), wide=.8, blink=lt - .9, brow=.6, turn=.25 * s, tilt=.10 * s)
        z.location = (-1.52, 3.0, 0)
        zi(T, t, z, (.42, -.42, 1.12, .5, .5), (-.42, -.38, 1.12, -.5, .5), 1, yaw=.35 + .12 * s, brows=.8, tilt=.08 * s, blink=lt - .8)
        dolly(u, (.65, -.95, 1.45), (-.45, -.75, 1.25), (.0, 3.1, 1.06), (.0, 3.1, 1.02), 23, (.05, -.05))
        return {}
    return anim


def s_letter(S, T):
    """Burghi at a machine as big as a wardrobe with only three keys: Sir, Madam, Neighbour: a hat, a bow, a house; paper shoots out, crossed through, crossed through; at the third he embraces the machine; Rishe reads over his shoulder and nods."""
    S0.newsroom(1.0, press=False)
    b, v = S0.burghi(), Rishe(True, 1.05)
    MC = K.empty("mch", (.55, 3.2, 0))
    gn = K.pbr("e_mcg", (.040, .13, .075), .3, coat=1.)
    hb(gn, MC, (0, .1, .52), (.62, .42, .52), bevel=.06)
    hb(gn, MC, (0, .25, 1.16), (.62, .26, .14), bevel=.06)
    cyl(S0.INK(), MC, (0, .15, 1.36), .085, 1.30, (0, PI / 2, 0))
    for s in (-1, 1):
        cyl(O.BRASS(), MC, (s * .70, .15, 1.36), .11, .08, (0, PI / 2, 0))
    KY = []
    for i in range(3):
        E = K.empty("key", (-.36 + .36 * i, -.40, .84), MC)
        E.rotation_euler = (-.5, 0, 0)
        cyl(S0.CREAM(), E, (0, 0, 0), .145, .05, (PI / 2, 0, 0), 50)
        ring(O.BRASS(), E, (0, -.02, 0), .145, .016, (PI / 2, 0, 0))
        if i == 0:
            hb(S0.INK(), E, (0, -.035, .02), (.045, .006, .045), bevel=.004)
            hb(S0.INK(), E, (0, -.035, -.032), (.085, .006, .010), bevel=.004)
        elif i == 1:
            for q in (-1, 1):
                ball(TOM(), E, (q * .045, -.035, 0), (.045, .010, .035), (0, q * -.4, 0))
            ball(U.SAFF(), E, (0, -.045, 0), .016)
        else:
            hb(S0.TEAL(0), E, (0, -.035, -.02), (.050, .006, .040), bevel=.002)
            K.tube("key", [(-.075, -.040, .015), (0, -.040, .075), (.075, -.040, .015)], .012, TOM(), E)
        KY.append(E)
    PP = []
    for i in range(3):
        E = K.empty("ppr", (0, 0, 0))
        hb(S0.CREAM(), E, (0, 0, .30), (.30, .004, .30), bevel=0)
        for j in range(5):
            hb(S0.INK(), E, (-.04 * (j % 2), -.007, .46 - .07 * j), (.19 - .04 * (j % 2), .002, .010), bevel=0)
        if i < 2:
            for s in (-1, 1):
                hb(TOM(), E, (0, -.010, .32), (.30, .002, .018), (0, s * .75, 0), 0)
        else:
            for q in (-1, 1):
                ball(TOM(), E, (.0 + q * .040, -.014, .145), (.052, .006, .050))
                ball(TOM(), E, (.0 + q * .030, -.014, .095), (.028, .006, .075), (0, q * -.62, 0))
        PP.append(E)
    keylight(1.05, (0, 2.8, 1.1))

    def anim(t, lt, u):
        c = min(2, int(u * 3.05))
        f = (u * 3.05) % 1 if u * 3.05 < 3 else 1
        for i, E in enumerate(KY):
            pr = math.sin(PI * seg(f, .08, .26)) if i == c else 0
            E.location.y = -.40 + .06 * pr
        for i, E in enumerate(PP):
            if i < c:
                g = min(1, (u * 3.05 - i - .85) / .5)
                E.location = (.55 + .9 * g * (-1) ** i * .9, 3.1 - .5 * g, 1.42 + .9 * g - 1.9 * g * g) if g < 1 else (0, 0, -9)
                E.rotation_euler = (3 * g, 0, 2 * g)
            elif i == c:
                h = ease(seg(f, .24, .52))
                E.location, E.rotation_euler = (.55, 3.30, .84 + .58 * h), (-.12, 0, 0)
            else:
                E.location = (0, 0, -9)
        hg = ease(seg(u, .86, .94))
        tp = math.sin(PI * seg(f, .02, .22))
        bu(T, t, lt, b, lerp(-.52 + .16 * c, -.22, hg), lerp(2.55, 2.75, hg), .75, z=.05 * abs(math.sin(9 * t)) * hg + .05 * tp, look=(.5, .1), wide=.9, brow=(1.1, 1.0, .5)[c], tilt=.06 * (-1) ** c + .10 * hg, arms=(1.3 + .3 * hg, 1.3 + .4 * tp + .3 * hg), blink=lt - 1.2)
        v.put(t, (-1.18, 3.45, 0), .55, look=(.7, .1), wide=lerp(.5, .3, hg), blink=lt - .9, brow=(.0, -.5, .6)[c], head=(.10, -.05, .04), nod=.22 * max(0, math.sin(8 * t)) * hg, turn=.1)
        dolly(u, (-.55, -.65, 1.35), (.35, -.65, 1.45), (.05, 3.0, 1.12), (.10, 3.0, 1.15), 24, (-.05, .05))
        return {}
    return anim


class Emu:
    """An emu: a haystack of feathers on two long legs. put(t, loc, yaw, sit, step, look, nod)."""

    def __init__(self, s=1., name="emu", dark=0):
        E = self.E = K.empty(name, (0, 0, 0))
        E.scale = (s,) * 3
        self.B = K.empty(name + "b", (0, 0, .95), E)
        m = K.pbr("e_emu%d" % dark, ((.23, .145, .070), (.17, .11, .055))[dark], .98, bump=1.4, bscale=16)
        ball(m, self.B, (0, .06, 0), (.36, .52, .33))
        r = random.Random(4 + dark)
        for i in range(150):                                                            # loose long feathers
            a, c = r.uniform(0, 2 * PI), r.uniform(-.4, 1.)
            p = Vector((.35 * math.cos(a) * math.sqrt(1 - .6 * c * c), .06 + .50 * math.sin(a) * math.sqrt(1 - .6 * c * c), .30 * c))
            K.tube(name, [tuple(p), tuple(p * 1.16 + Vector((0, .05, -.05))), tuple(p * 1.14 + Vector((0, .10, -.20)))], .020, m, self.B, [1., .9, .3])
        nk = K.pbr("e_emn", (.075, .17, .165), .7, bump=.5, bscale=20)
        self.N = K.tube(name + "n", [(0, 0, 0)] * 10, .070, nk, E, [2.0, 1.7, 1.4, 1.2, 1.1, 1., 1., 1., 1., 1.])
        self.H = K.empty(name + "h", (0, 0, 0), E)
        ball(nk, self.H, (0, 0, 0), (.095, .12, .095))
        for i in range(22):
            a = r.uniform(-1.5, 1.5)
            K.tube(name, [(.07 * math.sin(a), .02, .07), (.10 * math.sin(a), .05, .16), (.16 * math.sin(a), .09, .20)], .007, m, self.H, [1, .8, .3])
        ball(S0.INK(), self.H, (0, -.15, -.015), (.052, .10, .026))
        ball(S0.INK(), self.H, (0, -.13, -.042), (.046, .085, .018))
        self.ey = []
        for x in (-1, 1):
            ball(K.pbr("e_eme", (.80, .42, .05), .2, coat=1.), self.H, (x * .062, -.065, .040), .046)
            self.ey.append((x, ball(S0.INK(), self.H, (0, 0, 0), (.022, .014, .025))))
        lg = K.pbr("e_eml", (.20, .145, .080), .8, bump=.7, bscale=18)
        self.L = [(x, K.tube(name + "l", [(0, 0, 0)] * 4, .042, lg, E, [1.8, 1., .9, .9]), [K.tube(name + "f", [(0, 0, 0)] * 3, .024, lg, E, [1.1, 1., .5]) for _ in range(3)]) for x in (-1, 1)]

    def put(self, t, loc, yaw=0., sit=0., step=0., look=(0, 0), nod=0., turn=0., tilt=0.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, yaw)
        h = lerp(.95, .36, sit)
        self.B.location.z = h + .02 * abs(math.sin(step)) + .008 * math.sin(2 * t)
        self.B.rotation_euler = (0, .03 * math.sin(step), 0)
        top = Vector((.10 * math.sin(turn), -.62, h + .80 + .02 * math.sin(2.4 * t)))
        b = Vector((0, -.38, h + .10))
        P_ = []
        for i in range(10):
            q = i / 9
            p = b.lerp(top, q)
            p.y += -.13 * math.sin(PI * q) * (1 - q) * 1.6 + .06 * math.sin(PI * q)
            P_.append(tuple(p))
        A.pts(self.N, P_)
        self.H.location, self.H.rotation_euler = top + Vector((0, 0, .03)), (nod, tilt, turn)
        for x, p in self.ey:
            p.location = (x * .072 + .014 * look[0], -.100, .042 + .014 * look[1])
        for x, l, F in self.L:
            w = math.sin(step + (0 if x > 0 else PI)) * .28 * (step != 0)
            up = .16 * max(0, math.cos(step + (0 if x > 0 else PI))) * (step != 0)
            ft = Vector((x * .14, w - .30 * sit, .03 + up))
            A.pts(l, [(x * .15, .06, h - .12), (x * .15, -.04 + .4 * w, h * .60), (x * .14, .16 * (1 - sit) + .7 * w, h * .40 + up), tuple(ft)])
            for i, f in enumerate(F):
                g = (i - 1) * .45
                A.pts(f, [tuple(ft), tuple(ft + Vector((.09 * math.sin(g), -.09 * math.cos(g), -.004))), tuple(ft + Vector((.16 * math.sin(g), -.16 * math.cos(g), -.012)))])


def _outback(k=1.):
    S0.gobi(k, flat=9, cliffs=False, col=((.52, .21, .060), (.62, .33, .095)))
    r = random.Random(9)
    tr = K.pbr("e_gum", (.62, .48, .28), .8, bump=.8, bscale=6)
    lf = [K.pbr("e_gl%d" % i, c, .85, bump=.8, bscale=6) for i, c in enumerate(((.13, .20, .070), (.17, .24, .080)))]
    for x, y, s in ((-3.6, 8.5, 1.2), (2.9, 9.5, 1.4), (6.4, 13, 1.5), (-8, 14, 1.6), (-1.2, 17, 1.4)):
        K.tube("gum", [(x, y, 0), (x + .15 * s, y, .9 * s), (x - .05, y, 1.7 * s)], .10 * s, tr, None, [1.4, 1., .7])
        for i in range(7):
            ball(lf[i % 2], None, (x + r.uniform(-.8, .8) * s, y + r.uniform(-.4, .4), (2.0 + r.uniform(-.2, .5)) * s), (.55 * s, .45 * s, .30 * s))


def s_emu(S, T):
    """The dry red country today: an emu father like a haystack sits on dark green eggs; a day passes over in a second, a night, a day, stars, rain; he sits; only his neck turns; a small counter of leaves beside him grows."""
    _outback(1.0)
    m = Emu(1.12)
    r = random.Random(3)
    st = [K.pbr("e_st%d" % i, c, .8) for i, c in enumerate(((.72, .47, .13), (.60, .36, .085), (.80, .56, .20)))]
    for i in range(210):
        a, q = r.uniform(0, 6.3), r.uniform(.30, .82)
        cyl(st[i % 3], None, (.30 + q * math.cos(a), 3.1 + q * math.sin(a) * .85, .06 + r.uniform(0, .05)), .008, r.uniform(.2, .40), (PI / 2 + r.uniform(-.2, .2), 0, a + PI / 2 + r.uniform(-.6, .6)))
    dg = K.pbr("e_eeg", (.022, .085, .055), .35, bump=.5, bscale=40, coat=.6)
    for i in range(7):
        a = PI + PI * i / 6
        S0.egg(None, (.30 + .46 * math.cos(a), 3.05 + .42 * math.sin(a), .13), 2.0, (0, PI / 2, a + .8), i, dg)
    z = S0.ziad()
    SK_ = [K.light("AREA", (0, 5, 7), 0, c, 6., (0, 4, 0)) for c in ((1, .74, .36), (.30, .55, .50))]
    for l in SK_:
        l.visible_glossy = False
    SU = ball(glow("e_sun", (1, .60, .18), 1.), None, (0, 40, 0), (2.2, .1, 2.2))
    MO = ball(glow("e_moo", (.80, .84, .52), .8), None, (0, 40, 0), (1.5, .1, 1.5))
    RN = W.Dots(90, (.80, .82, .55), .5, "e_rai")
    q = np.random.default_rng(3).random((90, 3))
    LV = [ball(K.pbr("e_day", (.60, .30, .045), .7), None, (-.72 + .10 * (i % 4), 2.35 - .09 * (i // 4), .015 + .012 * (i % 3)), (.045, .028, .006), (0, 0, i)) for i in range(16)]
    keylight(.95, (0, 3, 1.0))

    def anim(t, lt, u):
        a = 2 * PI * (3.2 * u)
        SU.location = (13 * math.sin(a - .3), 40, 5.5 * math.cos(a - .3) + 1.5)
        MO.location = (-13 * math.sin(a - .3), 40, -5.5 * math.cos(a - .3) + 1.5)
        d = math.cos(a - .3)
        SK_[0].data.energy, SK_[1].data.energy = 420 * max(0, d), 130 * max(0, -d)
        ra = seg(u, .44, .48) * (1 - seg(u, .62, .66))
        f = (t * 1.5 + q[:, 0]) % 1
        RN.set(np.stack([-2 + 4 * q[:, 1], 1.8 + 3 * q[:, 2], 3.2 * (1 - f)], 1), .008 * ra * np.ones(90))
        m.put(t, (.30, 3.25, 0), .12, sit=1., look=(.6 * math.sin(1.9 * t), .1), turn=.7 * math.sin(1.1 * t), nod=.10 * math.sin(2.3 * t), tilt=.06 * math.sin(1.7 * t))
        for i, o in enumerate(LV):
            o.location.z = (.015 + .012 * (i % 3)) if u * 17 > i else -9
        z.location = (-1.42, 3.05, 0)
        zi(T, t, z, (.44, -.40, 1.15, .5, .4), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.42, brows=.6, tilt=.05, blink=lt - .8)
        dolly(u, (.55, -.75, 1.05), (-.25, -.55, 1.25), (.0, 3.1, .98), (.0, 3.1, 1.0), 24, (.05, -.04))
        return {}
    return anim


def s_beach(S, T):
    """Burghi searches with a telescope: the horizon, under a stone, in his own bow tie; behind his back the emu mother strolls through the picture with a suitcase, sunglasses and a scarf, very calm, and out again."""
    _outback(1.1)
    m = Emu(1.15, dark=1)
    SG = K.empty("sgl", (0, -.095, .045), m.H)
    for x in (-1, 1):
        ball(K.pbr("e_sgl", (.012, .018, .014), .08, coat=1.), SG, (x * .066, -.005, 0), (.062, .040, .046))
    hb(TOM(), SG, (0, -.035, .02), (.035, .008, .008), bevel=.003)
    SC = K.tube("scf", [(0, 0, 0)] * 6, .055, TOM(), None, [1., 1., .9, .8, .7, .5])
    BG = K.empty("sut", (0, 0, 0))
    hb(S0.LEATHER(), BG, (0, 0, 0), (.09, .27, .19), bevel=.03)
    for y in (-.14, .14):
        hb(O.BRASS(), BG, (0, y, 0), (.094, .022, .194), bevel=.006)
    K.tube("sut", [(0, -.09, .18), (0, -.07, .26), (0, .07, .26), (0, .09, .18)], .016, S0.INK(), BG)
    b = S0.burghi()
    TL = K.empty("tel", (0, 0, 0))
    for i in range(3):
        cyl(O.BRASS(), TL, (0, -.12 - .19 * i, 0), .057 + .014 * (2 - i), .20, (PI / 2, 0, 0))
    RK = ball(K.pbr("e_rck", (.40, .17, .060), .95, bump=1., bscale=5, col2=(.30, .12, .045)), None, (.62, 2.45, .13), (.34, .26, .20))
    keylight(1.1, (0, 2.8, 1.0))

    def anim(t, lt, u):
        s = seg(u, .16, .92)
        x = lerp(-2.7, 2.9, s)
        ph = 9.5 * t
        m.put(t, (x, 4.25, 0), PI / 2 + .10, step=ph, look=(0, 0), nod=.10 * math.sin(2 * ph), tilt=0)
        nz = Vector((x + .42, 4.25, 1.55))
        A.pts(SC, [(nz.x, nz.y, nz.z), (nz.x - .22, nz.y - .02, nz.z + .03 + .04 * math.sin(9 * t)), (nz.x - .42, nz.y, nz.z + .05 * math.sin(9 * t - 1)), (nz.x - .62, nz.y, nz.z - .02 + .07 * math.sin(9 * t - 2)), (nz.x - .80, nz.y, nz.z - .05 + .08 * math.sin(9 * t - 3)), (nz.x - .95, nz.y, nz.z - .08 + .09 * math.sin(9 * t - 4))])
        BG.location = (x - .10, 3.75, .62 + .03 * math.sin(ph))
        BG.rotation_euler = (0, .10 * math.sin(ph), PI / 2)
        c1, c2 = ease(seg(u, .34, .42)), ease(seg(u, .66, .74))
        yaw = lerp(.6 * math.sin(2.2 * t), .55, c1) * (1 - c2)
        bu(T, t, lt, b, -.15, 2.6, yaw, z=-.04 * c1 * (1 - c2), look=(.1 + .3 * c1 * (1 - c2), lerp(.2, -.6, max(c1, c2))), wide=1.0, brow=.8, nod=.14 * c1, tilt=.18 * c1 * (1 - c2) + .05 * math.sin(3 * t), arms=(1.2, lerp(1.85, 1.2, c1)), blink=lt - 1.2)
        RK.rotation_euler = (0, .55 * c1 * (1 - c2), 0)
        RK.location.z = .13 + .16 * c1 * (1 - c2)
        TL.location = Vector((-.15 + .12 * math.sin(yaw), 2.42, 1.23)) if c1 < .5 else (0, 0, -9)
        TL.rotation_euler = (0, 0, yaw)
        dolly(u, (-.45, -.95, 1.15), (.35, -.85, 1.25), (.0, 3.0, 1.02), (.05, 3.0, 1.0), 23, (-.04, .05))
        return {}
    return anim


def s_turn(S, T):
    """A relay race: the emu mother comes at a run along a red track, in her beak an egg like a baton; she passes it to the father: he takes it, she presses a stopwatch, gone; he looks at the egg, at us, and sits down on the finishing line."""
    _outback(1.05)
    tk = K.pbr("e_trk", (.46, .10, .035), .95, bump=.5, bscale=20)
    hb(tk, None, (0, 3.2, .008), (7, .95, .010), bevel=0)
    for y in (2.3, 3.2, 4.1):
        hb(S0.CREAM(), None, (0, y, .020), (7, .018, .004), bevel=0)
    for i in range(8):
        for j in range(2):
            hb((S0.CREAM(), S0.INK())[(i + j) % 2], None, (1.02 + .12 * j, 2.42 + .235 * i, .022), (.06, .117, .004), bevel=0)
    M_, F_ = Emu(1.0, "emm", 1), Emu(1.08, "emf", 0)
    EG = S0.egg(None, (0, 0, 0), 1.9, (0, 0, 0), 0, K.pbr("e_eeg", (.022, .085, .055), .35, bump=.5, bscale=40, coat=.6))
    z = S0.ziad()
    SW = K.empty("stw", (0, 0, 0))
    cyl(O.BRASS(), SW, (0, 0, 0), .10, .04, (PI / 2, 0, 0), 40)
    cyl(S0.CREAM(), SW, (0, -.022, 0), .082, .01, (PI / 2, 0, 0), 40)
    cyl(O.BRASS(), SW, (0, 0, .12), .018, .05)
    HN = hb(TOM(), SW, (0, -.032, .03), (.006, .003, .036), bevel=0)
    keylight(1.1, (0, 3, 1.1))
    DS = S0.dust(120, box_=((-3, 3), (2, 5), (0, 1.2)))

    def anim(t, lt, u):
        DS(t, (.5, 0, 0))
        r1 = seg(u, .0, .34)
        out = seg(u, .44, .68)
        x = lerp(-2.9, -.42, r1) + 4.2 * out ** 1.2
        run = r1 < 1 or out > 0
        M_.put(t, (x, 3.55 if out == 0 else 3.55 + .7 * out, 0), PI / 2, step=17 * t if run else 0, look=(0, 0), nod=.1)
        sd = ease(seg(u, .72, .90))
        lk = seg(u, .50, .56) * (1 - seg(u, .62, .68))
        F_.put(t, (.95, 3.05, 0), lerp(-PI / 2 + .35, -.25, ease(seg(u, .44, .56))), sit=sd, look=(.0, -.6 * lk), nod=.35 * lk, turn=.0, tilt=.10 * math.sin(2 * t) * (u > .6))
        bk = Vector((x + .93, 3.55, 1.72))
        fy = lerp(-PI / 2 + .35, -.25, ease(seg(u, .44, .56)))
        d = Vector((math.sin(fy), -math.cos(fy), 0))
        fb = Vector((.95, 3.05, 0)) + d * .98 + Vector((0, 0, 1.86 - .64 * sd))
        k = ease(seg(u, .34, .44))
        g = ease(seg(u, .66, .76))
        EG.location = bk.lerp(fb, k).lerp(Vector((.92, 2.72, .13)), g)
        EG.rotation_euler = (0, PI / 2, .4)
        z.location = (-1.45, 2.65, 0)
        zi(T, t, z, (.44, -.42, 1.22, .4, .6), (-.40, -.36, 1.08, -.4, .4), 1, yaw=.42, brows=.8, tilt=.05, blink=lt - .8)
        SW.location = (-1.00, 2.18, 1.30)
        HN.rotation_euler = (0, 9 * t if u < .42 else 1.2, 0)
        dolly(u, (-.35, -1.15, 1.15), (.35, -.85, 1.30), (-.15, 3.1, 1.12), (.15, 3.1, 1.05), 22, (-.05, .05))
        return {}
    return anim
