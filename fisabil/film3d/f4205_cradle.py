"""FILM 42, scene 5: the egg that opened.

Lines: 0 Z seventy years went by... then they found a broken egg! | 1 B broken?! I did not touch it! | 2 Z of the very same kind! and inside it... a child not yet born! | 3 B a child?! come, let us go in quietly! | 4 Z its head is short... and it has a small beak! | 5 B this nose I know! I saw it a moment ago! | 6 Z and now look at Lady Rishe! | 7 B good heavens! it looks like her! | 8 Z these are not the eggs of others... these are her own!"""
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
SOURCES = [(0, 0, "Arizona State University"), (2, 2, "Arizona State University"), (8, 8, "Arizona State University")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_calendar)), dict(t0=w(1) - .3, f=live(s_innocent)), dict(t0=w(2) - .3, f=live(s_gate)), dict(t0=w(3) - .3, f=live(s_inside)),
            dict(t0=w(4) - .3, f=live(s_face)), dict(t0=w(5) - .3, f=live(s_nose)), dict(t0=w(6) - .3, f=live(s_turn)), dict(t0=w(7) - .3, f=live(s_mirror)),
            dict(t0=w(8) - .3, f=live(s_ring))]


def _baby(name="bby", s=1.):
    """The child in the egg, curled up: a big head on the chest, a tiny crest, eyes shut. Returns (E, H, lids, eyes)."""
    E = K.empty(name, (0, 0, 0))
    E.scale = (s,) * 3
    m = K.pbr("e_bby", (.62, .36, .13), .55, bump=.5, bscale=26, sss=.35, coat=.25)
    ball(m, E, (.02, .04, -.06), (.30, .26, .34))
    K.tube(name, [(.05, .02, .22), (.20, .0, .30), (.24, -.08, .18), (.14, -.16, .06)], .095, m, E, [1.4, 1.2, 1., 1.])
    K.tube(name, [(-.10, .10, -.34), (-.32, .04, -.30), (-.42, -.04, -.08), (-.34, -.10, .12)], .070, m, E, [1.5, 1., .6, .3])
    for x in (-1, 1):
        K.tube(name, [(x * .16, -.02, -.16), (x * .27, -.20, -.02), (x * .16, -.24, -.24)], .060, m, E, [1.4, 1., .7])
        for a in (-.4, 0, .4):
            K.tube(name, [(x * .16, -.24, -.24), (x * .16 + .09 * math.sin(a), -.30, -.31)], .018, m, E, [1.2, .6])
        K.tube(name, [(x * .18, -.06, .06), (x * .30, -.16, .12), (x * .18, -.26, .10)], .036, m, E, [1.3, 1., .7])
    H_ = K.empty(name + "h", (-.02, -.20, .14), E)
    ball(m, H_, (0, 0, 0), (.185, .19, .175))
    ball(m, H_, (0, -.02, .15), (.030, .075, .055))
    V.lathe(name, [(0, 0), (.030, .010), (.060, .050), (.066, .10)], S0.INK(), H_, n=30).location = (0, -.255, -.075)
    H_.children[-1].rotation_euler = (-1.05, 0, 0)
    LD, EY = [], []
    for x in (-1, 1):
        ball(S0.CREAM(), H_, (x * .105, -.125, .035), .070)
        EY.append((x, ball(S0.INK(), H_, (x * .115, -.185, .035), (.032, .020, .038))))
        LD.append((x, ball(m, H_, (x * .105, -.130, .038), .076)))
    return E, H_, LD, EY


def _shell(half=1, r=1., name="hsh", n=70, m=60, seed=3, jag=.07):
    """Half of a great egg, cut from top to bottom with a zigzag edge; half = 1 right, -1 left; about 2.2 r high. Opens round the axis x = 0, y = back."""
    a, c = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    j = jag * np.sign(np.sin(34 * c)) * np.abs(np.sin(34 * c)) ** .6
    g = -PI / 2 + half * (a * PI + j * (1 - a) ** 6)
    z = -1.15 * np.cos(PI * c)
    q = .74 * np.sin(PI * c) ** .74
    X_ = np.stack([q * np.cos(g), q * np.sin(g), z], -1) * r
    o = K.mesh(name, X_.reshape(-1, 3), OK.grid(n, m), TEAL(1), None)
    o.modifiers.new("s", "SOLIDIFY").thickness = .035 * r
    return o


def s_calendar(S, T):
    """The red desert by evening; a calendar as high as a house, its leaves fly off by the thousand and become dunes; from under the last leaf rolls an egg with a crack in it."""
    S0.gobi(1.05, "dus42", flat=9)
    CA = K.empty("cal", (-.55, 4.3, 0))
    hb(S0.WALN(0), CA, (0, .05, 1.35), (.90, .05, 1.25), bevel=.02)
    hb(TOM(), CA, (0, -.02, 2.30), (.80, .02, .20), bevel=.01)
    LV = [hb(S0.CREAM(), None, (0, 0, 0), (.80, .003, .80), bevel=0) for _ in range(16)]
    Y_ = [S0.num(str(y), .42, CA, (0, -.075, 1.16), S0.INK()) for y in (1923, 1935, 1948, 1957, 1966, 1978, 1985, 1993)]
    hb(S0.CREAM(), CA, (0, -.02, 1.28), (.80, .02, .82), bevel=.005)
    EG = egg(None, (0, 0, 0), 2.6, (0, 0, 0), 1)
    K.tube("crk", [(.030 + .012 * (-1) ** i, -.030 + .0, .055 - .013 * i) for i in range(8)], .0022, S0.INK(), EG)
    z = S0.ziad()
    keylight(1., (0, 3.4, 1.1))
    r = np.random.default_rng(3).random((16, 4))
    s0 = [tuple(o.scale) for o in LV]
    DS = S0.dust(120)

    def anim(t, lt, u):
        DS(t, (.4, 0, .05))
        k = seg(u, .02, .64)
        n = min(7, int(k * 8))
        for i, o in enumerate(Y_):
            o.scale = (1 if i == n else .0001,) * 3
        for i, o in enumerate(LV):
            f = (lt * 1.15 + i / 16) % 1
            on = k < 1 or f > .4
            o.location = (-.55 + 6.5 * f ** 1.4 * (r[i, 0] - .35), 4.2 - .5 * f * r[i, 1], 1.6 + 1.9 * math.sin(2.2 * f) * (.4 + r[i, 2]) - 1.2 * f ** 3) if on and u < .85 else (0, 0, -9)
            o.rotation_euler = (3 * f * (r[i, 3] - .3), 5 * f, 2 * f * r[i, 1])
            o.scale = tuple(c * (.42 - .20 * f) for c in s0[i])
        q = ease(seg(u, .60, .86))
        EG.location = (lerp(-.55, .55, q), lerp(4.0, 2.30, q), .11 + .05 * abs(math.sin(9 * q)))
        EG.rotation_euler = (0, 1.45, .3 + .3 * (1 - q))
        z.location = (1.55, 3.55, 0)
        zi(T, t, z, (.24, -.34, 1.02, .1, .2), (-.42, -.44, .95 + .3 * (1 - q), -.4, .4), 1, yaw=-.45, pitch=.25 * q, brows=.4 + .5 * q, tilt=.04, blink=lt - .8)
        dolly(u, (-.75, -.95, 1.05), (.50, -.25, 1.15), (-.05, 3.8, 1.18), (.42, 3.0, .72), 24, (-.04, .05))
        return {}
    return anim


def s_innocent(S, T):
    """The cracked egg stands in a cup of sand; Burghi with both claws in the air rolls backwards; the camel looks at him, the cliff looks at him; he whistles; behind him the egg gives a second small crack."""
    S0.gobi(1.05, flat=9)
    b = S0.burghi()
    c = S0.Camel(1.05, "cml", load=False)
    v = Rishe(True, 1.0)
    EG = egg(None, (-.55, 2.35, .24), 2.7, (0, .12, 0), 1)
    K.tube("crk", [(.020 + .009 * (-1) ** i, -.0395, .050 - .011 * i) for i in range(6)], .0016, S0.INK(), EG)
    C2 = K.tube("crk", [(-.026 + .008 * (-1) ** i, -.036, .040 - .012 * i) for i in range(6)], .0018, S0.INK(), EG)
    V.lathe("ncp", [(0, .10), (.12, .06), (.26, .10), (.40, .0)], bpy.data.objects["san"].data.materials[0], None, n=50).location = (-.55, 2.35, 0)
    keylight(1.05, (0, 2.9, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        x = lerp(-.05, .55, k)
        bu(T, t, lt, b, x, lerp(2.6, 2.95, k), lerp(-.35, -.15, k), z=.02 * abs(math.sin(12 * t)), look=(lerp(-.7, .5 * math.sin(3 * t), k), lerp(-.5, .5, k)), wide=1.2, brow=1.2, tilt=.10 * math.sin(4 * t), arms=(1.95, 1.95), blink=lt - 1.2)
        c.put(t, (2.15, 4.0, 0), .12, 0, 0, look=(-.8, -.1), wide=.25, turn=.15, nod=-.18)
        v.put(t, (-1.55, 3.35, 0), .45, look=(.8, .1), wide=.4, blink=lt - .9, brow=-.8, turn=.3)
        q = u > .66
        C2.scale = (1 if q else .0001,) * 3
        EG.rotation_euler = (0, .12 + .10 * math.sin(40 * t) * (seg(u, .62, .64) - seg(u, .70, .74)), .3)
        dolly(u, (-.75, -.45, .95), (.25, -.70, 1.25), (.0, 2.9, .95), (.05, 2.9, 1.0), 25, (-.05, .05))
        return {}
    return anim


def s_gate(S, T):
    """We are small now: the egg is as high as a cathedral; the crack runs down like lightning, the two halves swing apart like gates; warm light falls on Ziad's back as he steps on the threshold."""
    P.air("dus42", .95)
    O.stars(300, 6, 62., 1.4)
    a, c = np.meshgrid(np.linspace(-16, 16, 100), np.linspace(-3, 34, 100))
    K.mesh("snd", np.stack([a, c, .10 * np.sin(1.1 * a + .8 * c) * np.clip((c - 5) / 5, 0, 1)], -1).reshape(-1, 3), OK.grid(100, 100), K.pbr("v_san", (.46, .175, .055), .95, bump=.5, bscale=18, col2=(.58, .27, .085), cscale=.8), None)
    HA = [(s, K.empty("hin", (s * .0, 6.9, 1.95))) for s in (-1, 1)]
    for s, E in HA:
        o = _shell(s, 1.85)
        o.parent = E
        o.location = (0, -1.40, 0)
    G_ = ball(glow("e_gin", (1, .52, .15), .75), None, (0, 6.7, 1.7), (1.0, .02, 1.6))
    LG = K.light("AREA", (0, 5.9, 1.7), 0, (1, .66, .28), 1.4, (0, 2.0, .3))
    LG.visible_glossy = False
    E, H_, LD, EY = _baby(s=1.55)
    E.location = (0, 6.0, 1.35)
    z = S0.ziad(rot=0)
    b = S0.burghi()
    keylight(.6, (0, 3.6, 1.2))
    DS = S0.dust(180, box_=((-2, 2), (3, 6), (0, 3)), es=.5)

    def anim(t, lt, u):
        DS(t, (0, 0, .08))
        k = ease(seg(u, .18, .66))
        for s, E_ in HA:
            E_.rotation_euler.z = s * .80 * k + .012 * math.sin(30 * t) * (0 < k < 1)
        LG.data.energy = 420 * k
        G_.scale = (1.0 * max(.0001, k), .02, 1.6)
        E.scale = (1.55 * (1 + .012 * math.sin(2.2 * t)),) * 3
        z.location = (-.95, lerp(3.2, 3.7, k), 0)
        zi(T, t, z, (.42, -.20, 1.36, .5, .5), (-.24, -.30, 1.0, -.1, .1), ease(seg(u, .1, .3)), yaw=.40, brows=.8, blink=lt - .8)
        bu(T, t, lt, b, 1.02, 3.35, -.40, z=0, look=(-.6, .5), wide=1.2, brow=1.1, nod=-.08, tilt=.05, arms=(1.4, 1.1), blink=lt - 1.2)
        dolly(u, (.35, -1.25, .65), (-.15, -.35, 1.05), (.0, 5.0, 1.62), (.0, 5.0, 1.55), 22, (.04, -.03))
        return {}
    return anim


def _within(k=1.):
    """Inside the egg: warm amber walls with veins like branches, a floor that glows."""
    P.air("bak42", .35 * k)
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0., 1., 60))
    q = np.sin(PI * c) ** .72
    m = K.pbr("e_wal", (.46, .20, .055), .55, bump=.7, bscale=4, col2=(.62, .33, .095), cscale=1.2, emit=(1, .42, .10), es=.10, sss=.2)
    K.mesh("wal", np.stack([4.2 * q * np.cos(a), 3.6 + 5.6 * q * np.sin(a), 1.9 - 2.4 * np.cos(PI * c)], -1).reshape(-1, 3), OK.grid(90, 60), m, None)
    r = random.Random(4)
    vm = K.pbr("e_vei", (.46, .060, .025), .5, emit=(1, .12, .03), es=.12)
    for i in range(13):
        g = .2 + 2.75 * i / 12
        P_ = []
        for j in range(12):
            q_ = .08 + .075 * j
            w = math.sin(PI * q_) ** .72 * .985
            g += r.uniform(-.09, .09)
            P_.append((4.2 * w * math.cos(g), 3.6 + 5.6 * w * math.sin(g), 1.9 - 2.4 * math.cos(PI * q_)))
        K.tube("vei", P_, .035, vm, None, [1.4 - .1 * j for j in range(12)])
    K.light("AREA", (0, 5.0, 3.6), 260 * k, (1, .66, .30), 3., (0, 3.4, 0)).visible_glossy = False
    keylight(.75 * k, (0, 3, 1.1))


def s_inside(S, T):
    """On tiptoe through the amber hall: Burghi has pulled a sock over his wheel, a finger at his mouth; veins branch over the vault like trees; in the middle, on a cushion of light, breathes the child, larger than both."""
    _within()
    b, z = S0.burghi(), S0.ziad()
    E, H_, LD, EY = _baby(s=2.0)
    ball(K.pbr("e_yol", (.90, .46, .070), .15, coat=1., emit=(1, .45, .06), es=.18, sss=.3), None, (.35, 5.1, .20), (1.35, .9, .55))
    SK = [ball(K.pbr("e_sck", (.10, .24, .075), .95, bump=1., bscale=30), None, (0, 0, 0), s) for s in ((.075, .17, .16), (.076, .165, .05))]
    q = np.random.default_rng(3).random((120, 4))
    MT = W.Dots(120, (1, .70, .30), .9, "e_mot")

    def anim(t, lt, u):
        MT.set(np.stack([-2.6 + 5.2 * q[:, 0], 2.4 + 3 * q[:, 1], (.2 + 3 * q[:, 2] + .15 * t * q[:, 3]) % 3.2], 1) + .06 * np.sin(1.2 * t + 9 * q[:, :3]), .006 + .008 * q[:, 3])
        E.location = (.35, 4.75, 1.18 + .02 * math.sin(1.8 * t))
        br = 1 + .018 * math.sin(1.8 * t)
        E.scale = (2.0 * br, 2.0, 2.0 * br)
        H_.rotation_euler = (.10 + .04 * math.sin(1.8 * t), .10 * math.sin(.9 * t), 0)
        x = lerp(-1.7, -.72, u)
        h = .05 * abs(math.sin(4 * t))
        bu(T, t, lt, b, x, 2.95, .55, z=h, look=(.8, .4), wide=1.1, brow=1., tilt=.10 * math.sin(4 * t), arms=(1.35, 1.85), blink=lt - 1.1)
        SK[0].location, SK[1].location = (x, 2.92, h + .15), (x, 2.92, h + .31)
        z.location = (lerp(1.75, 1.45, u), 3.15, 0)
        zi(T, t, z, (.30, -.30, .98, .2, .2), (-.12, -.46, 1.62, .1, .9), ease(seg(u, .1, .3)), yaw=-.35, brows=.6, tilt=-.08, lean=-.05, blink=lt - .7)
        dolly(u, (-.65, -.75, 1.55), (.30, -.45, 1.25), (.05, 3.8, 1.30), (.10, 3.8, 1.28), 23, (-.05, .05))
        return {}
    return anim


def s_face(S, T):
    """The face of the child, as large as a house front: the short round head, the little beak that twitches, a crest like a comma; Ziad walks along it with a lamp like a museum guide; it sneezes and blows his scarf up."""
    _within(.9)
    z = S0.ziad()
    E, H_, LD, EY = _baby(s=5.2)
    E.location = (.55, 5.0, .85)
    LN = K.empty("lnt", (0, 0, 0))
    cyl(O.BRASS(), LN, (0, 0, -.12), .070, .03)
    cyl(glow("e_lnf", (1, .60, .20), 4.), LN, (0, 0, 0), .042, .16)
    cyl(O.BRASS(), LN, (0, 0, .11), .055, .04)
    LT = K.light("POINT", (0, 0, 0), 55, (1, .74, .40), .1)
    LT.visible_glossy = False
    PF = S0.Splash(70, (.95, .75, .40), .8, 5, .012)

    def anim(t, lt, u):
        sn = seg(u, .74, .80) - seg(u, .84, .95)
        pre = ease(seg(u, .60, .74)) * (1 - seg(u, .74, .78))
        E.scale = (5.2, 5.2, 5.2 * (1 + .014 * math.sin(1.8 * t) + .02 * pre))
        H_.rotation_euler = (-.16 * pre + .24 * sn, .05 * math.sin(.9 * t), .06 * math.sin(.7 * t))
        for x, o in LD:
            o.scale = (.076, .076, .076 * (1 - .06 * pre))
        PF.set(lt, .75 * lt / max(u, 1e-6), (.4, 3.2, 1.0), 1.1) if u > .75 else PF.set(0, 1, (0, 0, -9), .1)
        x = lerp(-1.85, -1.05, ease(seg(u, .0, .5)))
        z.location = (x, 2.95, 0)
        zi(T, t, z, (.46, -.30, 1.42, .5, .5), (-.24, -.30, 1.0, -.1, .1), 1, yaw=lerp(.55, .15, seg(u, .5, .6)), brows=.6 + .5 * sn, lean=-.14 * sn, blink=lt - .8)
        LN.location = (x + .47, 2.60, 1.30)
        LT.location = (x + .5, 2.55, 1.35)
        dolly(u, (-.55, -.85, 1.05), (.15, -1.05, 1.50), (-.10, 3.6, 1.42), (.10, 3.6, 1.42), 22, (-.05, .05))
        return {}
    return anim


def s_nose(S, T):
    """Burghi thinks: over his head turns a carousel of beaks: a duck's, a parrot's, an owl's, a tin opener, a pair of pliers; he takes each and holds it against the picture in his memory: no, no... that one!"""
    P.air("grn42", .95)
    _boards()
    b = S0.burghi()
    BK = []
    E = K.empty("bk0", (0, 0, 0))
    ball(U.SAFF(), E, (0, -.06, .02), (.11, .15, .030))
    ball(U.SAFF(), E, (0, -.05, -.03), (.10, .13, .022), (-.15, 0, 0))
    BK.append(E)
    E = K.empty("bk1", (0, 0, 0))
    V.lathe("bk1", [(0, 0), (.035, .02), (.08, .10), (.10, .20)], TOM(), E, n=30).rotation_euler = (-2.3, 0, 0)
    BK.append(E)
    E = K.empty("bk2", (0, 0, 0))
    V.lathe("bk2", [(0, 0), (.02, .03), (.05, .09), (.06, .14)], mat("e_owb", (.46, .30, .10), .6), E, n=30).rotation_euler = (-2.6, 0, 0)
    BK.append(E)
    E = K.empty("bk3", (0, 0, 0))
    for s in (-1, 1):
        K.tube("bk3", [(s * .10, 0, -.22), (s * .09, 0, -.02), (s * -.02, 0, .06), (s * -.04, 0, .18)], .020, IRON(), E, [1.2, 1, 1.2, .8])
    ball(O.BRASS(), E, (0, -.02, .05), .028)
    BK.append(E)
    E = K.empty("bk4", (0, 0, 0))
    V.lathe("bk4", [(0, 0), (.040, .012), (.082, .060), (.100, .125), (.080, .17)], S0.INK(), E, n=30).rotation_euler = (-.95 - 1.2, 0, 0)
    ball(S0.INK(), E, (0, .02, -.03), (.06, .085, .028))
    BK.append(E)
    HA = ring(glow("e_hal", (1, .62, .18), 1.1), None, (0, 0, -9), .30, .012, (PI / 2, 0, 0))
    ring(O.BRASS(), None, (0, 3.05, 2.18), .82, .012)
    keylight(1.05, (0, 3, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .60))
        a0 = -2 * PI * 1.8 * k
        for i, E in enumerate(BK):
            a = -PI / 2 + 2 * PI * (i - 4) / 5 + a0 + 2 * PI * 1.8
            p = Vector((.82 * math.cos(a), 3.05 + .82 * math.sin(a), 1.92 + .02 * math.sin(3 * t + i)))
            w = ease(seg(u, .60, .74)) if i == 4 else 0
            E.location = p.lerp(Vector((.0, 1.90, 1.72)), w)
            E.scale = ((1.25 + .95 * w) * (1 if i == 4 or u < .62 else max(.0001, 1 - 5 * (u - .62))),) * 3
            E.rotation_euler = (0, 0, .3 * math.sin(2 * t + i) * (1 - w))
        HA.location = (0, 1.94, 1.72) if u > .70 else (0, 0, -9)
        HA.scale = (1 + .05 * math.sin(7 * t),) * 3
        hit = seg(u, .66, .72)
        bu(T, t, lt, b, .0, 3.05, 0, z=.06 * abs(math.sin(9 * t)) * hit, look=(.55 * math.sin(5 * t) * (1 - hit), lerp(.8, .7, hit)), wide=.7 + .7 * hit, brow=lerp(.1, 1.2, hit), tilt=.12 * math.sin(2 * t) * (1 - hit), arms=(lerp(1.1, 1.8, hit), lerp(1.75, 1.8, hit)), blink=lt - 1.1)
        dolly(u, (.45, -.15, 1.15), (-.20, .15, 1.40), (.0, 3.0, 1.46), (.0, 3.0, 1.52), 25, (.05, -.04))
        return {}
    return anim


def _boards():
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)


def s_turn(S, T):
    """A stage of dusk: a spotlight wanders, over the camel, over Burghi who waves, and stops on Rishe, who powders her beak and freezes; the camera goes round her until we have her profile against the light."""
    S0.gobi(.75, "ngt42", flat=9)
    v, z, b = Rishe(True, 1.15), S0.ziad(), S0.burghi()
    c = S0.Camel(.95, "cml", load=False)
    SP = K.light("SPOT", (0, .6, 4.6), 1500, (1, .84, .54), .12, (0, 3, .8), angle=22, blend=.35)
    SP.visible_glossy = False
    BM = ball(glow("e_bac", (1, .50, .14), .85), None, (.15, 9.5, 2.0), (2.3, .05, 2.3))
    PU = K.empty("puf", (0, 0, 0))
    ball(K.pbr("e_puf", (.80, .62, .32), .95, bump=1.6, bscale=30), PU, (0, 0, 0), (.075, .035, .075))
    keylight(.62, (0, 3, 1.1))

    def anim(t, lt, u):
        k = [(-2.1, 4.6), (-2.1, 4.6), (1.75, 3.6), (.05, 3.1), (.05, 3.1)]
        q = min(3.999, u * 6.2)
        i = int(q)
        f = ease(q - i)
        x, y = lerp(k[i][0], k[i + 1][0], f), lerp(k[i][1], k[i + 1][1], f)
        d = Vector((x, y, .8)) - SP.location
        SP.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        BM.scale = (2.3 * max(.0001, ease(seg(u, .60, .80))), .05, 2.3 * max(.0001, ease(seg(u, .60, .80))))
        fz = seg(u, .46, .50)
        tr = ease(seg(u, .55, .85))
        v.put(t, (.05, 3.1, 0), -1.25 * tr, look=(0, .1), wide=lerp(.35, 1.1, fz), blink=lt - .9, brow=lerp(-.1, .9, fz), jaw=.6 * fz * (1 - tr), wing2=.30, wing=.04)
        PU.location = (.22 + .03 * math.sin(16 * t) * (1 - fz), 2.55, 1.38 + .02 * math.cos(16 * t) * (1 - fz)) if u < .60 else (.30, 2.6, max(.04, 1.38 - 9 * (u - .60) ** 2 * 6))
        c.put(t, (-2.0, 4.7, 0), .05, 0, 0, look=(-.4, .1), wide=.4)
        bu(T, t, lt, b, 1.75, 3.6, -.35, z=0, look=(-.5, .2), wide=.9, brow=.8, tilt=.05, arms=(1.2, 1.85 + .15 * math.sin(10 * t)), blink=lt - 1.)
        z.location = (-1.25, 2.95, 0)
        zi(T, t, z, (.55, -.36, 1.36, .6, .4), (-.24, -.30, 1.0, -.1, .1), ease(seg(u, .30, .45)), yaw=.40, brows=.7, blink=lt - .8)
        dolly(u, (-.65, -.75, 1.50), (.35, -.65, 1.22), (-.15, 3.3, 1.18), (.08, 3.3, 1.18), 24, (-.04, .05))
        return {}
    return anim


def s_mirror(S, T):
    """Side by side in one golden frame: the great face of Rishe and the small face of the child, both in profile, beak to beak; the child's lid opens a crack; both blink at the same moment; Burghi puts his claws to his cheeks."""
    _within(.85)
    v, b = Rishe(False, 1.55), S0.burghi()
    E, H_, LD, EY = _baby(s=1.95)
    q = np.linspace(0, 2 * PI, 80)
    K.tube("frm", [(1.65 * math.cos(a), 3.9, 1.55 + 1.12 * math.sin(a)) for a in q], .065, GOLD(), None)

    def anim(t, lt, u):
        op = ease(seg(u, .30, .46))
        bl = 1.0 if .62 < u < .66 or .80 < u < .84 else 0.
        v.put(t, (1.02, 3.55, -.62), -1.02, look=(-.3, -.1), wide=.95 * (1 - bl), blink=9 if not bl else 0., brow=.9, turn=-.15, nod=.12, tilt=.0, head=(0, -.02, 0))
        for _s, w, p, g, li, br in v.ey:
            if bl:
                p.scale.z = .006
        E.location, E.rotation_euler = (-.72, 3.45, 1.18 + .015 * math.sin(1.8 * t)), (0, 0, 1.05)
        H_.rotation_euler = (-.18 * op + .05, .04 * math.sin(1.2 * t), 0)
        o_ = op * (1 - bl)
        for x, o in LD:
            o.location = (x * .105, -.130 + .055 * o_, .038 + .050 * o_)
        for x, o in EY:
            o.scale.z = .038 * max(.1, 1 - bl)
        bu(T, t, lt, b, .18, 2.40, 0, z=-.62, look=(.7 * math.sin(3 * t), .6), wide=1.2, brow=1.2, tilt=.08 * math.sin(4 * t), arms=(1.95, 1.95), blink=lt - 1.3)
        dolly(u, (.25, -.75, 1.45), (-.15, -.35, 1.42), (.08, 3.4, 1.36), (.05, 3.4, 1.36), 25, (.03, -.03))
        return {}
    return anim


def s_ring(S, T):
    """The broken egg goes home: Ziad lays it into the gap in her ring; it fits; all the eggs light up from inside one after another, in each a small shadow that moves; she bends her neck round them; Burghi's pencil falls."""
    S0.gobi(.85, "dus42", flat=9)
    v, z, b = Rishe(True, 1.08), S0.ziad(), S0.burghi()
    NS = Nest((.18, 3.15, 0), 16, .47, 1.12, 2, 1.65)
    GE = []
    for i, e in enumerate(NS.eggs):
        m = K.pbr("e_ge%d" % i, (.060, .24, .165), .45, bump=.35, bscale=34, coat=.35, emit=(1, .52, .14), es=0.)
        e.children[0].data.materials.clear()
        e.children[0].data.materials.append(m)
        GE.append(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"])
    LG = K.light("POINT", (.18, 2.9, .55), 0, (1, .62, .22), .4)
    LG.visible_glossy = False
    keylight(.85, (0, 3, 1.0))
    DS = S0.dust(140, es=.5)

    def anim(t, lt, u):
        DS(t, (0, 0, .06))
        k = ease(seg(u, .04, .34))
        i0 = min(range(16), key=lambda i: (NS.eggs[i].location.x + .42) ** 2 + (NS.eggs[i].location.y + .30) ** 2)
        g_ = NS.eggs[i0]
        for i, s in enumerate(GE):
            on = ease(seg(u, .36 + .022 * ((i - i0) % 16), .44 + .022 * ((i - i0) % 16)))
            s.default_value = on * (.42 + .10 * math.sin(3 * t + i))
        LG.data.energy = 26 * ease(seg(u, .4, .8))
        v.put(t, (.18, 3.38, .08), 0, crouch=1., look=(-.4, -.7), wide=.55, blink=lt - .9, brow=.8, head=(-.16 * k, -.06, -.12 * k), nod=.35, turn=-.25 * k, wing=.95, lift=-.05, tilt=.08 * math.sin(1.4 * t))
        z.location = (-1.22, 2.85, -.18)
        w = NS.E.location + g_.location * 1.12
        zi(T, t, z, (lerp(.45, w.x + 1.22, k), lerp(-.45, w.y - 2.85, k), lerp(1.30, .45, k), .3, .1), (-.18, -.30, .95, -.1, .1), 1 - ease(seg(u, .40, .55)), yaw=.45, pitch=.28, lean=.16 * k * (1 - ease(seg(u, .40, .55))), brows=.7, blink=lt - .8)
        bu(T, t, lt, b, 1.55, 2.80, -.55, z=0, look=(-.6, -.4), wide=1.1, brow=1.2, tilt=.10, arms=(1.0, 1.1), blink=lt - 1.2)
        dolly(u, (-.60, -.35, 1.55), (.30, -.55, 1.35), (.05, 3.1, .82), (.12, 3.1, .82), 25, (-.05, .05))
        return {}
    return anim
