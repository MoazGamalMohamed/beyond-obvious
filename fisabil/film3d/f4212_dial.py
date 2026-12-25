"""FILM 42, scene 12: twenty-four eggs.

Lines: 0 Z and in China another nest... in it twenty-four eggs! | 1 B twenty-four?! who tells them a bedtime story?! | 2 Z and in seven of them... the little ones were getting ready to come out! | 3 B and who was with them? | 4 Z one of the grown-ups... still sitting over them. | 5 B still?! and why did it not get up? | 6 Z we do not know what happened. But it did not leave them. | 7 B to the end? | 8 Z to the end, Burghi."""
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
SOURCES = [(0, 0, "Carnegie Museum"), (2, 2, "Carnegie Museum"), (4, 4, "Carnegie Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_clock)), dict(t0=w(1) - .3, f=live(s_story)), dict(t0=w(2) - .3, f=live(s_seven)), dict(t0=w(3) - .3, f=live(s_tracks)),
            dict(t0=w(4) - .3, f=live(s_grown)), dict(t0=w(5) - .3, f=live(s_moonwalk)), dict(t0=w(6) - .3, f=live(s_river)), dict(t0=w(7) - .3, f=live(s_small)),
            dict(t0=w(8) - .3, f=live(s_lights))]


def _night(k=1., cliffs=True):
    S0.gobi(.62 * k, "ngt42", flat=9, cliffs=cliffs)
    O.stars(420, 6, 62., 1.5)


def _rivers(k=1.):
    """The land by the river: ferns, giant horsetails, a slow river that carries the moon."""
    P.air("ngt42", .62 * k)
    O.stars(420, 6, 62., 1.5)
    a, c = np.meshgrid(np.linspace(-26, 26, 130), np.linspace(-3, 40, 130))
    z = .05 * np.sin(1.3 * a + .4 * c) - .55 * np.exp(-((c - 8.2 - .5 * np.sin(.5 * a)) / 1.4) ** 2) + .10 * np.clip(c - 11, 0, 30) ** .8 * (1 + .4 * np.sin(.6 * a))
    z = np.where(c < 5.2, z * np.clip((c - 3.8) / 1.4, 0, 1), z)
    K.mesh("riv", np.stack([a, c, z], -1).reshape(-1, 3), OK.grid(130, 130), K.pbr("e_grd", (.105, .085, .038), .95, bump=.9, bscale=9, col2=(.070, .105, .045), cscale=1.3), None)
    hb(K.pbr("e_rvw", (.020, .060, .050), .06, coat=1.), None, (0, 8.2, -.24), (26, 2.0, .01), bevel=0)
    r = random.Random(5)
    gr = [K.pbr("e_hst%d" % i, x, .8) for i, x in enumerate(((.055, .16, .075), (.080, .19, .070)))]
    for i in range(30):
        x = r.uniform(-9, 9)
        y = r.choice((r.uniform(5.6, 6.8), r.uniform(10.2, 13)))
        h = r.uniform(1.0, 2.6)
        if abs(x) < 1.6 and y < 8:
            continue
        K.tube("hst", [(x, y, 0), (x + .04, y, h * .5), (x + .12, y, h)], .035, gr[i % 2], None, [1.2, 1., .3])
        for j in range(5):
            for q in range(6):
                g = q * 1.05 + j
                L_ = .34 * (1 - j / 6)
                K.tube("hst", [(x + .02 * j, y, h * (.25 + .15 * j)), (x + L_ * math.cos(g), y + L_ * math.sin(g) * .6, h * (.25 + .15 * j) + .14)], .009, gr[i % 2], None, [1, .3])


def _moon(x=1.6, z=7.5, y=38, r=1.9):
    ball(glow("e_moo", (1, .86, .42), .95), None, (x, y, z), (r, .1, r))
    K.light("AREA", (x * .3, 9, 7), 210, (.78, .80, .50), 3., (0, 3, 0)).visible_glossy = False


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


def s_clock(S, T):
    """By night from above: twenty-four eggs in a ring like the hours of a dial; one after the other a light goes on in each, as if a hand of light went round; at the twenty-fourth we see: in the middle sleeps a grown-up, head on the wing."""
    _night(.9, False)
    NS = S0.Nest((.12, 3.2, 0), 24, .98, 1.05, 1, 1.7)
    L = _egglight(NS)
    v = Rishe(False, .98)
    K.light("AREA", (-2.5, 2.0, 5), 120, (.80, .82, .50), 2., (0, 3.2, 0)).visible_glossy = False
    SW = K.light("SPOT", (.12, 3.2, 2.8), 0, (1, .70, .30), .1, None, angle=26, blend=.7)
    SW.visible_glossy = False
    AN = [math.atan2(e.location.y, e.location.x) for e in NS.eggs]
    od = sorted(range(24), key=lambda i: (PI / 2 - AN[i]) % (2 * PI))

    def anim(t, lt, u):
        k = seg(u, .06, .80) * 24
        for j, i in enumerate(od):
            f = min(1, max(0, k - j))
            L[i].default_value = .50 * f + .55 * f * max(0, 1 - (k - j - 1) / 3)
        a = PI / 2 - 2 * PI * k / 24
        d = Vector((.98 * math.cos(a), .98 * math.sin(a), -2.7))
        SW.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        SW.data.energy = 420 * (0 < k < 24)
        v.put(t, (.12, 3.30, .02), 0, crouch=1., look=(0, -.9), wide=.02, blink=99, brow=.1, wing=.72, lift=-.08 + .012 * math.sin(1.5 * t), head=(-.24, .02, -.40 + .010 * math.sin(1.5 * t)), nod=.45, tilt=.55)
        dolly(u, (.35, .95, 4.6), (-.15, .75, 3.9), (.05, 3.1, .1), (.08, 3.1, .15), 26, (.30, -.05))
        return {}
    return anim


def s_story(S, T):
    """Burghi sits on a small milking stool by the ring, big spectacles, a book as big as himself; the eggs lean over to hear; he turns a page and a paper dinosaur unfolds; one egg leans too far and falls on its side."""
    _rivers()
    _moon()
    NS = S0.Nest((.55, 3.55, 0), 24, .95, 1.05, 1, 1.75)
    b = S0.burghi(visor=False)
    V.lathe("stl", [(0, .22), (.20, .22), (.21, .18), (0, .17)], S0.WALN(1), None, n=40).location = (-1.05, 2.95, 0)
    for g in range(3):
        a = 2.1 * g + .5
        K.tube("stl", [(-1.05 + .13 * math.cos(a), 2.95 + .13 * math.sin(a), .18), (-1.05 + .19 * math.cos(a), 2.95 + .19 * math.sin(a), 0)], .018, S0.WALN(0), None)
    BK = K.empty("bok", (-.62, 2.50, .62))
    BK.rotation_euler = (-.60, 0, .45)
    for s in (-1, 1):
        hb(TOM(), BK, (s * .235, .02, 0), (.235, .012, .30), (0, 0, s * .16), .006)
        hb(S0.CREAM(), BK, (s * .225, -.018, 0), (.215, .022, .28), (0, 0, s * .16), .006)
    PG_ = K.empty("pge", (0, -.055, 0), BK)
    hb(S0.CREAM(), PG_, (.21, 0, 0), (.21, .003, .275), bevel=0)
    DN = K.empty("dno", (.0, -.06, .02), BK)
    pp = mat("e_ppd", (.60, .16, .040), .9)
    for p, s, an in (((0, 0, .13), (.15, .006, .085), .1), ((-.17, 0, .17), (.13, .006, .030), -.35), ((.12, 0, .26), (.035, .006, .12), .35), ((.17, 0, .37), (.075, .006, .045), 0), ((-.05, 0, .03), (.022, .006, .075), 0), ((.07, 0, .03), (.022, .006, .075), 0)):
        ball(pp, DN, p, s, (0, an, 0))
    LN = K.empty("lnt", (-1.62, 2.75, 0))
    hb(S0.WALN(0), LN, (0, .08, .50), (.02, .02, .50), bevel=.004)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, .92), .045, .15)
    cyl(O.BRASS(), LN, (0, 0, 1.02), .060, .04)
    cyl(O.BRASS(), LN, (0, 0, .83), .065, .03)
    K.light("POINT", (-1.55, 2.55, .95), 75, (1, .74, .40), .1).visible_glossy = False
    keylight(.72, (0, 3, .9))
    AN = [math.atan2(e.location.y, e.location.x) for e in NS.eggs]
    ix = min(range(24), key=lambda i: abs(AN[i] + 2.3))

    def anim(t, lt, u):
        bu(T, t, lt, b, -1.05, 2.98, .55, z=.21, look=(.5 * math.sin(1.3 * t), -.25), wide=.8, brow=.7 + .3 * math.sin(3 * t), nod=.06, tilt=.10 * math.sin(1.8 * t), arms=(1.3, 1.5 + .2 * math.sin(3 * t)), blink=lt - 1.2)
        g = ease(seg(u, .34, .50))
        PG_.rotation_euler = (0, 0, -PI * g - .1)
        DN.scale = (max(.0001, ease(seg(u, .48, .62))),) * 3
        DN.rotation_euler = (.60, 0, .10 * math.sin(4 * t))
        ln = ease(seg(u, .10, .34))
        for i, e in enumerate(NS.eggs):
            e.rotation_euler.x = 0
            e.rotation_euler.y = .22 * ln * math.sin(1.8 * t + i)
        f = ease(seg(u, .66, .74))
        NS.eggs[ix].rotation_euler.y = .22 * ln * (1 - f) + 1.25 * f + .15 * math.sin(16 * t) * f * (1 - seg(u, .74, .9))
        dolly(u, (.55, -.45, 1.35), (-.30, -.35, 1.20), (-.10, 3.0, .82), (-.15, 3.0, .85), 25, (.05, -.05))
        return {}
    return anim


def s_seven(S, T):
    """Seven of the eggs become clear like paper lanterns: in each a little one, curled, that shifts, stretches a claw, taps once with its beak: tock; the others answer; Ziad bends down to them and listens."""
    _rivers(.85)
    S0.Nest((.10, 3.75, 0), 17, 1.15, 1.0, 1, 1.75)
    KD = []
    for i in range(7):
        a = PI + PI * (i + .5) / 7
        x, y = .15 + 1.18 * math.cos(a), 3.55 + .85 * math.sin(a)
        E = K.empty("sev", (x, y, .30))
        a_, c_ = np.meshgrid(np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 26))
        zz = -np.cos(PI * c_)
        q_ = np.sin(PI * c_) ** .82 * (1 - .10 * zz)
        K.mesh("svs", np.stack([.165 * q_ * np.cos(a_), .165 * q_ * np.sin(a_), .30 * zz], -1).reshape(-1, 3), OK.grid(40, 26), K.pbr("e_svs", (.35, .70, .42), .15, alpha=.13, coat=1., emit=(1, .62, .20), es=.05), E)
        m = K.pbr("e_svb", (.42, .20, .060), .7, sss=.3, emit=(1, .34, .06), es=.38)
        B = K.empty("svk", (0, .01, -.03), E)
        ball(m, B, (.01, .02, -.07), (.095, .085, .115))
        H_ = K.empty("svh", (-.01, -.05, .075), B)
        ball(m, H_, (0, 0, 0), (.070, .072, .066))
        V.lathe("svb", [(0, 0), (.012, .010), (.022, .035)], S0.INK(), H_, n=16).location = (0, -.105, -.025)
        K.last(H_).rotation_euler = (-1.05, 0, 0)
        for s in (-1, 1):
            ball(S0.INK(), H_, (s * .040, -.050, .016), (.018, .010, .005))
        C_ = K.tube("svc", [(0, 0, 0)] * 3, .016, m, E, [1.2, 1., .5])
        L_ = K.light("POINT", (x, y - .25, .5), 1.6, (1, .62, .24), .08)
        L_.visible_glossy = False
        KD.append((E, B, H_, C_, i))
    z = S0.ziad()
    keylight(.72, (0, 3, 1.0))

    def anim(t, lt, u):
        for E, B, H_, C_, i in KD:
            ta = [.24, .52, .40, .60, .46, .68, .56][i]
            hit = sum(max(0, 1 - abs(u - ta - d) / .022) for d in (0, .06, .24))
            E.rotation_euler = (.05 * hit, .05 * math.sin(1.5 * t + i), 0)
            B.rotation_euler = (0, .16 * math.sin(1.1 * t + 2 * i), .3 * math.sin(.7 * t + i))
            H_.rotation_euler = (-.22 * hit + .06 * math.sin(1.9 * t + i), 0, .2 * math.sin(.9 * t + i))
            r = .5 + .5 * math.sin(1.3 * t + 1.7 * i)
            A.pts(C_, [(.05, -.03, -.03), (.10, -.07, .0 + .04 * r), (.09, -.10 - .015 * r, .05 + .08 * r)])
        k = ease(seg(u, .10, .30))
        z.location = (-1.62, 2.85, 0)
        zi(T, t, z, (.42, -.24, 1.18, .5, .5), (-.20, -.30, .98, -.1, .1), 1, yaw=lerp(.45, .10, k), pitch=.34 * k, tilt=-.16 * k, lean=.16 * k, brows=.5, blink=(lt - .8) if u < .6 else 0.)
        dolly(u, (.55, .05, 1.35), (-.15, .15, 1.10), (.05, 3.1, .55), (-.05, 3.1, .52), 25, (.05, -.04))
        return {}
    return anim


def s_tracks(S, T):
    """Burghi's lamp follows footprints in wet mud: large three-toed ones, they come from the river, go once round the nest, and end at the ring: none leads away; his lamp stops; he turns it off himself."""
    _rivers(.95)
    _moon(-2.2)
    S0.Nest((.85, 3.9, 0), 20, .80, 1.05, 1, 1.7)
    v = Rishe(False, 1.05)
    dk = K.pbr("e_mud", (.030, .022, .012), .25, coat=.8)
    P0 = []
    for i in range(18):
        s = i / 17
        if s < .45:
            q = s / .45
            p = Vector((-2.4 + 1.75 * q, 5.3 - 2.5 * q ** 1.4, 0))
        else:
            q = (s - .45) / .55
            a = PI + .55 + 2.0 * q
            p = Vector((.85 + 1.60 * math.cos(a) * (1 - .15 * q), 3.9 + 1.32 * math.sin(a) * (1 - .10 * q), 0))
        P0.append(p)
    for i in range(17):
        d = (P0[i + 1] - P0[i]).normalized()
        n = Vector((-d.y, d.x, 0)) * .10 * (-1) ** i
        p = P0[i] + n
        g0 = math.atan2(d.y, d.x)
        for a in (-.5, 0, .5):
            ball(dk, None, (p.x + .11 * math.cos(g0 + a), p.y + .11 * math.sin(g0 + a), .006), (.105, .028, .006), (0, 0, g0 + a))
        ball(dk, None, (p.x, p.y, .006), (.045, .045, .006))
    b = S0.burghi()
    LP = K.empty("trc", (0, 0, 0))
    cyl(O.BRASS(), LP, (0, .06, 0), .045, .22, (PI / 2, 0, 0))
    cyl(O.BRASS(), LP, (0, -.08, 0), .070, .08, (PI / 2, 0, 0))
    GL = glow("e_trg", (1, .84, .46), 3.)
    ball(GL, LP, (0, -.12, 0), (.058, .012, .058))
    SP = K.light("SPOT", (0, 0, 0), 420, (1, .84, .50), .05, None, angle=38, blend=.5)
    SP.visible_glossy = False
    es = [n for n in GL.node_tree.nodes if "Strength" in n.inputs or "Emission Strength" in n.inputs][0]
    es = es.inputs["Strength"] if "Strength" in es.inputs else es.inputs["Emission Strength"]
    keylight(.66, (0, 3, .9))

    def anim(t, lt, u):
        s = min(16.99, 17 * ease(seg(u, .04, .70)))
        i = int(s)
        tg = P0[i].lerp(P0[i + 1], s - i)
        k = ease(seg(u, .04, .70))
        bx, by = lerp(-1.75, -.72, k), 2.45
        off = u > .84
        lift = ease(seg(u, .70, .82))
        src = Vector((bx + .44, by - .28, 1.02))
        tg = tg.lerp(Vector((.85, 3.8, .75)), lift)
        d = tg - src
        SP.location, SP.rotation_euler = src, d.to_track_quat("-Z", "Y").to_euler()
        SP.data.energy = 0 if off else 420
        es.default_value = .05 if off else 3.
        LP.location, LP.rotation_euler = src, d.to_track_quat("-Y", "Z").to_euler()
        bu(T, t, lt, b, bx, by, .75, z=0, look=(.6, lerp(-.6, .1, lift)), wide=lerp(.9, 1.15, lift), brow=lerp(.5, 1.2, lift), nod=lerp(.14, 0, lift), tilt=.05 * math.sin(1.6 * t), arms=(1.0, 1.45), blink=lt - 1.2)
        v.put(t, (.85, 4.0, .02), -.1, crouch=1., look=(-.3, -.3), wide=.45 * lift + .02, blink=99, brow=.5, wing=.90, lift=-.06, nod=.1, head=(0, 0, -.12 * (1 - lift)))
        dolly(u, (-.95, -.95, 1.75), (-.10, -.75, 1.55), (-.55, 3.2, .70), (.10, 3.2, .75), 23, (-.05, .04))
        return {}
    return anim


def s_grown(S, T):
    """We come close: she sits over the twenty-four, wings spread as wide as they go, eyes half shut, breathing slowly; a small light under her wing goes on and off with the breath; Ziad and Burghi stand in the grass, quite small beside her."""
    _rivers(.9)
    _moon(2.4, 6.5)
    NS = S0.Nest((.35, 3.7, 0), 24, 1.0, 1.1, 1, 1.75)
    L = _egglight(NS, .10)
    v = Rishe(False, 1.6)
    z, b = S0.ziad(), S0.burghi(visor=False)
    b.scale = (.85,) * 3
    KL = K.light("POINT", (.35, 3.0, .45), 20, (1, .62, .24), .3)
    KL.visible_glossy = False
    fl = GR.fireflies(14, 3, ((-3, 3), (3, 7), (.2, 1.8)), (1, .78, .30))
    keylight(.72, (0, 3, 1.1))

    def anim(t, lt, u):
        fl(t) if callable(fl) else None
        br = .5 + .5 * math.sin(1.5 * t)
        for i, s in enumerate(L):
            s.default_value = .10 + .26 * br
        KL.data.energy = 10 + 18 * br
        v.put(t, (.35, 3.85, .0), 0, crouch=1., look=(-.25, -.6), wide=.42, blink=lt - 1.4, brow=.7, wing=1.05, lift=-.05 + .03 * br, nod=.22, head=(-.05, 0, -.04 * br), turn=-.15, tilt=.06)
        z.location = (-1.62, 2.75, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.24, -.34, 1.0, -.1, .1), 1, yaw=.42, pitch=-.10, brows=.5, tilt=-.08, blink=lt - .8)
        bu(T, t, lt, b, 1.72, 2.55, -.50, z=-.05, look=(-.6, .5), wide=.8, brow=1.0, nod=-.06, tilt=-.10, arms=(.9, .9), blink=lt - 1.2)
        dolly(u, (.25, -1.15, 1.20), (-.05, -.55, 1.35), (.05, 3.3, 1.12), (.08, 3.3, 1.12), 23, (.02, -.02))
        return {}
    return anim


def s_moonwalk(S, T):
    """Burghi acts out how it could have gone: he makes himself wings of two ferns, sits down on a stone; gets up; sits down again; he looks at his shadow on the bank: there the shadow does not get up."""
    _rivers(.95)
    ball(K.pbr("e_grc", (.17, .14, .070), .95, bump=1., bscale=6), None, (-.45, 2.95, .10), (.42, .34, .20))
    wl = mat("e_shw2", (.30, .25, .11), .95, bump=.5, bscale=5, col2=(.24, .21, .09))
    a, c = np.meshgrid(np.linspace(-3.2, 3.2, 80), np.linspace(0, 1, 30))
    K.mesh("bnk", np.stack([a, 5.0 + .5 * c + .10 * np.sin(1.8 * a), 2.35 * c ** .8 * (1 + .06 * np.sin(2.3 * a))], -1).reshape(-1, 3), OK.grid(80, 30), wl, None)
    sm = mat("e_shd2", (.045, .040, .018), 1.)
    SD = K.empty("shd", (.85, 4.86, .0))
    SD.rotation_euler = (-.20, 0, 0)
    BD = K.empty("shb", (0, 0, 0), SD)
    for p, s, an in (((0, .55), (.55, .30), 0), ((0, .98), (.13, .34), 0), ((.04, 1.36), (.21, .16), 0), ((.0, 1.56), (.045, .12), 0), ((.24, 1.32), (.09, .05), .3)):
        ball(sm, BD, (p[0], 0, p[1]), (s[0], .012, s[1]), (0, an, 0))
    for q in (-1, 1):
        for i in range(5):
            ball(sm, BD, (q * (.55 + .13 * i), 0, .50 - .07 * i), (.30, .010, .075), (0, q * (.25 + .10 * i), 0))
    for i in range(9):
        ball(sm, SD, (-1.0 + .25 * i, .0, .16), (.10, .010, .17))
    b = S0.burghi(visor=False)
    WG = []
    lf = K.pbr("e_frn", (.075, .22, .070), .75)
    for q in (-1, 1):
        E = K.empty("frn", (0, 0, 0))
        K.tube("frn", [(0, 0, 0), (q * .35, 0, .10), (q * .72, 0, .02)], .014, lf, E, [1.2, 1, .4])
        for i in range(9):
            x = .08 + .07 * i
            ball(lf, E, (q * x, 0, .07 * math.sin(PI * x / .72) - .09), (.030, .008, .12 * math.sin(PI * (i + 1.5) / 11)), (0, q * .25, 0))
        WG.append((q, E))
    LT = K.light("SPOT", (-1.4, -.2, .35), 330, (1, .78, .42), .05, (.5, 4.8, .9), angle=60, blend=.5)
    LT.visible_glossy = False
    keylight(.72, (0, 2.9, 1.0))

    def anim(t, lt, u):
        up = ease(seg(u, .18, .28)) * (1 - ease(seg(u, .36, .44))) + ease(seg(u, .54, .64))
        lk = ease(seg(u, .66, .76))
        x, y = -.45 - .35 * up, 2.90 - .25 * up
        zz = .26 * (1 - up) + .10 * math.sin(PI * up)
        bu(T, t, lt, b, x, y, lerp(.0, 1.1, lk), z=zz, look=(.4 * lk + .2 * math.sin(2 * t) * (1 - lk), .2), wide=lerp(.8, 1.15, lk), brow=lerp(.5, 1.2, lk), tilt=.10 * math.sin(3 * t) * (1 - lk), arms=(1.35 + .3 * (1 - up), 1.35 + .3 * (1 - up)), blink=lt - 1.2)
        for q, E in WG:
            E.location = (x + q * .40, y - .10, zz + .62)
            E.rotation_euler = (0, q * (.35 * up + .06 * math.sin(3 * t)) * (1 - lk) + q * .9 * lk, .2 * q)
        BD.scale = (1 + .010 * math.sin(1.5 * t), 1, 1 + .015 * math.sin(1.5 * t))
        dolly(u, (.45, -.85, 1.25), (-.15, -.55, 1.40), (.0, 3.4, 1.05), (.15, 3.4, 1.05), 24, (.04, -.03))
        return {}
    return anim


def s_river(S, T):
    """The river in the moonlight, seen from far: rain begins, the water rises to the edge of the grass, ferns bend; on the small rise the wings stay open, and under them the little lights; nothing else; the drops do not reach the ring."""
    _rivers(1.0)
    _moon(-3.0, 8.0)
    a, c = np.meshgrid(np.linspace(-3, 3, 60), np.linspace(-1, 1, 40))
    d = np.sqrt((a / 2.6) ** 2 + c ** 2)
    K.mesh("ris", np.stack([a, 4.4 + 1.9 * c, .55 * np.clip(1 - d, 0, 1) ** .7 - .02], -1).reshape(-1, 3), OK.grid(60, 40), K.pbr("e_grd", (.105, .085, .038), .95, bump=.9, bscale=9, col2=(.070, .105, .045), cscale=1.3), None)
    NS = S0.Nest((0, 4.4, .34), 24, .80, 1.0, 1, 1.6)
    L = _egglight(NS, .3)
    v = Rishe(False, 1.05)
    WT = K.mesh("flw", np.zeros((90 * 60, 3)), OK.grid(90, 60), K.pbr("e_rvw", (.020, .060, .050), .06, coat=1.), None)
    wa, wc = np.meshgrid(np.linspace(-9, 9, 90), np.linspace(1.0, 11, 60))
    RN = W.Dots(420, (.80, .82, .50), .45, "e_rai")
    q = np.random.default_rng(3).random((420, 3))
    ln = K.pbr("e_rln", (.70, .74, .50), .1, emit=(.8, .85, .5), es=.10)
    RL = [hb(ln, None, (0, 0, -9), (.0022, .0022, .11), (0, .12, 0), 0) for _ in range(150)]
    r2 = np.random.default_rng(5).random((150, 3))
    KL = K.light("POINT", (0, 3.8, .95), 14, (1, .62, .24), .3)
    KL.visible_glossy = False
    keylight(.70, (0, 4, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .95))
        A.put(WT, np.stack([wa, wc, lerp(-.10, .22, k) + .018 * np.sin(5 * wa + 3 * t) * np.sin(4 * wc - 2 * t)], -1).reshape(-1, 3))
        ra = seg(u, .02, .30)
        for i, o in enumerate(RL):
            f = (t * 1.6 + r2[i, 0]) % 1
            x, y = -3.4 + 6.8 * r2[i, 1], 1.6 + 6 * r2[i, 2]
            near = ((x / 1.35) ** 2 + ((y - 4.3) / 1.2) ** 2) < 1
            h = 3.6 * (1 - f)
            o.location = (x - .3 * f, y, h) if (i / 150 < ra and h > (1.55 if near else .2)) else (0, 0, -9)
        f = (t * 2.2 + q[:, 0]) % 1
        RN.set(np.stack([-4 + 8 * q[:, 1], 1.4 + 7 * q[:, 2], lerp(-.10, .22, k) + .10 * np.sin(PI * f)], 1), .010 * ra * np.sin(PI * f) * (np.hypot((-4 + 8 * q[:, 1]) / 2.3, (1.4 + 7 * q[:, 2] - 4.4) / 1.7) > 1))
        br = .5 + .5 * math.sin(1.4 * t)
        for s in L:
            s.default_value = .28 + .25 * br
        KL.data.energy = 10 + 8 * br
        v.put(t, (0, 4.55, .36), 0, crouch=1., look=(0, -.5), wide=.40, blink=lt - 1.6, brow=.8, wing=1.05, lift=-.04 + .02 * br, nod=.20, tilt=.03 * math.sin(.9 * t))
        dolly(u, (1.05, -2.35, 1.55), (.15, -1.35, 1.45), (.10, 4.2, .98), (.05, 4.2, 1.0), 25, (.03, .0))
        return {}
    return anim


def s_small(S, T):
    """Burghi, small, from behind her wing: he holds one long feather that hangs down over the nest, very carefully, with two claws; he looks up to Ziad's face; no eyeshade, no pencil; the light of an egg on his cheek."""
    _rivers(.85)
    NS = S0.Nest((.75, 3.5, 0), 20, .92, 1.1, 1, 1.75)
    L = _egglight(NS, .4)
    v = Rishe(False, 1.55)
    b, z = S0.burghi(visor=False), S0.ziad()
    KL = K.light("POINT", (-.10, 2.35, .55), 17, (1, .62, .24), .15)
    KL.visible_glossy = False
    FE = [ball(S0.FEA(i), None, (0, 0, 0), (.035, .008, .20)) for i in range(3)]
    keylight(.80, (0, 2.8, 1.1))

    def anim(t, lt, u):
        br = .5 + .5 * math.sin(1.4 * t)
        for s in L:
            s.default_value = .30 + .22 * br
        KL.data.energy = 12 + 8 * br
        v.put(t, (.85, 3.75, 0), -.10, crouch=1., look=(-.5, -.4), wide=.4, blink=lt - 1.5, brow=.7, wing=1.05, lift=-.04 + .02 * br, nod=.16, turn=-.25)
        k = ease(seg(u, .06, .26))
        up = ease(seg(u, .36, .52))
        bu(T, t, lt, b, -.52, 2.62, lerp(.45, -.25, up), z=0, look=(lerp(.5, -.7, up), lerp(-.3, .75, up)), wide=1.0, brow=1.25, nod=-.10 * up, tilt=.10 * up, arms=(.9, lerp(1.0, 1.55, k)), blink=lt - 1.0)
        for i, o in enumerate(FE):
            o.location = (-.06 + .035 * i, 2.52 + .01 * i, .86 + .01 * math.sin(1.4 * t + i))
            o.rotation_euler = (0, .25 - .22 * i, 0)
        z.location = (-1.52, 2.95, 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.45, pitch=.16, brows=.4, tilt=-.06, blink=lt - .8)
        dolly(u, (.10, -.35, 1.10), (-.30, .05, 1.20), (-.20, 2.9, 1.02), (-.42, 2.9, 1.05), 26, (.02, -.02))
        return {}
    return anim


def s_lights(S, T):
    """The camera rises: the nest becomes small, a ring of twenty-four little lamps in the dark land; other rings in other places light up, near and far, as many as stars; Ziad and Burghi stand still at the edge; the sky and the ground look the same."""
    P.air("ngt42", .55)
    O.stars(700, 6, 62., 1.7)
    a, c = np.meshgrid(np.linspace(-60, 60, 90), np.linspace(-6, 90, 90))
    K.mesh("lnd", np.stack([a, c, .25 * np.sin(.35 * a + .2 * c) * np.clip((c - 7) / 5, 0, 1)], -1).reshape(-1, 3), OK.grid(90, 90), K.pbr("e_grd2", (.070, .060, .030), .95, bump=.9, bscale=5, col2=(.045, .070, .034), cscale=.8), None)
    NS = S0.Nest((.25, 4.2, 0), 24, .85, 1.05, 1, 1.6)
    L = _egglight(NS, .5)
    v = Rishe(False, 1.05)
    z, b = S0.ziad(), S0.burghi(visor=False)
    r = np.random.default_rng(4)
    P_, W_ = [], []
    for i in range(70):
        y = 8.5 + 60 * r.random() ** 1.5
        x = (r.random() - .5) * 1.7 * (y + 3)
        R_ = .75 + .3 * r.random()
        for j in range(12):
            g = 2 * PI * j / 12
            P_.append((x + R_ * math.cos(g), y + R_ * math.sin(g), .32))
            W_.append(i / 70)
    P_, W_ = np.array(P_), np.array(W_)
    DT = W.Dots(len(P_), (1, .50, .13), .65, "e_far")
    KL = K.light("POINT", (.25, 3.6, .55), 16, (1, .62, .24), .3)
    KL.visible_glossy = False
    keylight(.60, (0, 3.6, 1.0))

    def anim(t, lt, u):
        br = .5 + .5 * math.sin(1.3 * t)
        for s in L:
            s.default_value = .45 + .25 * br
        k = seg(u, .22, .86)
        DT.set(P_, (.050 + .0012 * P_[:, 1]) * np.clip((k - W_ * .85) * 8, 0, 1) * (1 + .15 * np.sin(2 * t + 9 * W_ * 7)))
        v.put(t, (.25, 4.35, 0), 0, crouch=1., look=(0, -.5), wide=.35, blink=lt - 1.6, brow=.7, wing=1.0, lift=-.05, nod=.25)
        z.location = (-1.30, 3.25, 0)
        zi(T, t, z, (.24, -.24, .98, .1, .1), (-.24, -.24, .98, -.1, .1), 1, yaw=.45, pitch=.10, brows=.4, blink=lt - .9)
        bu(T, t, lt, b, -.62, 2.95, .55, z=0, look=(.4, .1), wide=.8, brow=1., tilt=-.10, arms=(.9, .9), blink=lt - 1.3)
        dolly(u, (.15, -.65, 1.35), (.05, -3.4, 4.6), (-.05, 4.0, .95), (.05, 9.0, .6), 25, (.02, 0))
        return {}
    return anim
