"""FILM 42, scene 15: the handbag.

Lines: 0 B Ziad! her bag is moving! | 1 Z that is why she never left it for a moment! there is an egg in it! | 2 B it is breaking! I did not touch it! | 3 Z the little one is out! and the first face it saw... is yours! | 4 B no, no! I am not your mother! I am the editor in chief! | 5 Z before you judge anybody... ask: what were they protecting? | 6 B it is eating the newspaper! it is eating the correction! | 7 Z we shall print another! and you... sit on it gently! | 8 Z follow us. For in the next film, the book of the Earth... has lost pages a billion years long!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_hop)), dict(t0=w(1) - .3, f=live(s_inside)), dict(t0=w(2) - .3, f=live(s_crack)), dict(t0=w(3) - .3, f=live(s_first)),
            dict(t0=w(4) - .3, f=live(s_notmum)), dict(t0=w(5) - .3, f=live(s_ask)), dict(t0=w(6) - .3, f=live(s_eats)), dict(t0=w(7) - .3, f=live(s_sits)),
            dict(t0=w(8) - .3, f=live(s_earth))]


def s_hop(S, T):
    """The bag stands alone on the big desk; it twitches; it hops, once, twice, towards the edge; Burghi climbs up the lamp in fear; Rishe's head shoots into the picture; the bag stops as if it had been caught."""
    S0.newsroom(1.05, press=False)
    S0.desk((.10, 2.75, 0), 1.15)
    b, v = S0.burghi(), Rishe(False, 1.15)
    BG = K.empty("bg0", (0, 0, 0))
    S0.handbag(BG, s=1.25)
    keylight(1.1, (0, 2.8, 1.1))

    def anim(t, lt, u):
        h1, h2, h3 = seg(u, .18, .28), seg(u, .34, .44), seg(u, .50, .60)
        x = .35 - .22 * (h1 + h2 + h3)
        z_ = sum(.16 * math.sin(PI * h) for h in (h1, h2, h3))
        jit = .06 * math.sin(34 * t) * (u < .72) * (.4 + .6 * (math.sin(5 * t) > 0))
        BG.location = (x, 2.62, .745 + z_)
        BG.rotation_euler = (0, jit + .25 * z_, .2 + .3 * z_)
        cl = ease(seg(u, .20, .40))
        bu(T, t, lt, b, -1.38, 3.05, .55, z=.62 * cl + .02 * math.sin(30 * t) * cl, look=(.7, -.6), wide=lerp(.6, 1.3, cl), brow=lerp(.3, 1.3, cl), tilt=-.12 * cl, arms=(1.95 * cl + 1.0 * (1 - cl), 1.6), blink=lt - 1.2)
        k = ease(seg(u, .62, .72))
        v.put(t, (lerp(3.4, 1.35, k), 3.35, 0), -.70, look=(-.6, -.6), wide=1.1, blink=lt - .9, brow=1.0, wing=.30 * k, head=(-.10 * k, -.10 * k, -.04 * k), jaw=.5 * (.62 < u < .8), nod=.15 * k)
        dolly(u, (.45, -.55, 1.35), (-.25, -.25, 1.25), (.05, 2.9, 1.02), (.0, 2.9, 1.05), 24, (.05, -.05))
        return {}
    return anim


def s_inside(S, T):
    """Rishe opens the clasp herself: golden light out of the bag onto three faces that bend over it, seen from inside the bag upwards; on red velvet in a ring of down lies one egg of the colour of the sea; it taps."""
    P.air("bak42", .75)
    hb(mat("e_ce", (.055, .115, .060), .95, bump=.4, bscale=4), None, (0, 3.0, 4.6), (7, 6, .05), bevel=0)
    # the mouth of the bag: a wide oval of leather and brass, we look up out of it
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0, 1, 20))
    ox, oy = 1.62, 1.02
    K.mesh("bgw", np.stack([(ox - .35 * (1 - c)) * np.cos(a), 3.0 + (oy - .22 * (1 - c)) * np.sin(a), .10 + .95 * c], -1).reshape(-1, 3), OK.grid(90, 20), K.pbr("e_vlv", (.40, .070, .025), .85, bump=.5, bscale=30, coat=.05), None)
    ball(K.pbr("e_vlv", (.40, .070, .025), .85, bump=.5, bscale=30), None, (0, 3, .12), (1.45, .95, .08))
    K.tube("brm", [(ox * math.cos(q), 3.0 + oy * math.sin(q), 1.06) for q in np.linspace(0, 2 * PI, 60)], .045, O.BRASS(), None)
    r = random.Random(3)
    for i in range(120):
        g, q = r.uniform(0, 6.3), r.uniform(.24, .55)
        ball(S0.FEA(i), None, (q * math.cos(g), 2.75 + q * math.sin(g) * .7, .20 + r.uniform(0, .06)), (.05, .018, .13), (r.uniform(-.9, .9), r.uniform(-.9, .9), g))
    EG = S0.egg(None, (0, 2.72, .42), 4.6, (0, 0, 0), 1)
    v, z, b = Rishe(False, 1.0), S0.ziad(), S0.burghi()
    LG = K.light("POINT", (0, 2.45, .75), 0, (1, .68, .26), .2)
    LG.visible_glossy = False
    keylight(.7, (0, 3, 1.5))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .16))
        LG.data.energy = 48 * k * (1 + .06 * math.sin(5 * t))
        tp = max(0, 1 - abs(((lt / .85) % 1) - .4) / .10) * (u > .40)
        EG.rotation_euler = (0, .10 * tp * (-1) ** int(lt / .85), .2)
        EG.location.z = .42 + .03 * tp
        q1, q2, q3 = ease(seg(u, .06, .22)), ease(seg(u, .18, .34)), ease(seg(u, .30, .46))
        v.put(t, (.05, 4.65, lerp(-1.2, .28, q1)), 0, look=(0, -.8), wide=.7, blink=lt - .9, brow=.9, nod=.45, head=(0, -.10, -.05), wing=.05, tilt=.08 * math.sin(1.5 * t))
        z.location = (-1.32, 4.25, lerp(-1.2, .18, q2))
        zi(T, t, z, (.36, -.40, .98, .2, .2), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.45, pitch=.38, lean=.14, brows=.8, blink=lt - .8)
        bu(T, t, lt, b, 1.30, 4.15, -.45, z=lerp(-1.2, .30, q3), look=(-.6, -.7), wide=1.2, brow=1.2, nod=.22, tilt=.06, arms=(1.4, 1.6), blink=lt - 1.2)
        dolly(u, (.25, .85, 1.55), (-.10, .95, 1.75), (.0, 3.4, 1.05), (.0, 3.4, 1.02), 23, (.05, -.05))
        return {}
    return anim


def _cracks(par, n=6, seed=2):
    """Lines of a crack that grow over the front of an egg."""
    r = random.Random(seed)
    L = []
    for i in range(n):
        a, z = r.uniform(-.5, .5), r.uniform(-.005, .03)
        P_ = [(a, z)]
        d = r.uniform(0, 6.3)
        for j in range(7):
            d += r.uniform(-1.1, 1.1)
            P_.append((P_[-1][0] + .16 * math.cos(d), P_[-1][1] + .0085 * math.sin(d)))
        Q_ = []
        for g, z in P_:
            z = max(-.05, min(.052, z))
            rr = .0405 * math.sqrt(max(.05, 1 - (z / .075) ** 2))
            Q_.append((rr * math.sin(g), -rr * math.cos(g), z))
        L.append((Q_, K.tube("crk", Q_, .0011, S0.INK(), par)))
    return L


def s_crack(S, T):
    """The egg stands on the desk on a pile of ink pads; a crack runs like lightning; Burghi throws up his claws, hides behind a cushion, holds a magnifying glass before his eye: his eye is as big as a plate; a piece of shell flies and sticks to his forehead."""
    S0.newsroom(1.0, press=False)
    S0.desk((.35, 2.70, 0), 1.0)
    b, v = S0.burghi(), Rishe(False, 1.1)
    hb(TOM(), None, (.45, 2.55, .775), (.17, .14, .032), bevel=.02)
    EG = S0.egg(None, (.45, 2.55, .97), 3.0, (0, 0, 0), 1)
    CR = _cracks(EG, 7)
    SH = ball(S0.TEAL(1), None, (0, 0, -9), (.055, .012, .045))
    MG = K.empty("mag", (0, 0, 0))
    ring(O.BRASS(), MG, (0, 0, 0), .20, .020, (PI / 2, 0, 0))
    cyl(S0.WALN(0), MG, (.18, 0, -.20), .020, .22, (0, -.75, 0))
    ball(S0.CREAM(), MG, (0, .02, 0), (.185, .010, .185))
    BI = ball(S0.INK(), MG, (0, 0, 0), (.085, .008, .095))
    LG = K.light("POINT", (.45, 2.2, 1.0), 6, (1, .68, .26), .1)
    LG.visible_glossy = False
    keylight(1.05, (0, 2.8, 1.1))

    def anim(t, lt, u):
        for i, (Q_, o) in enumerate(CR):
            f = seg(u, .10 + .10 * i, .20 + .10 * i)
            m = max(1, int(7 * f))
            A.pts(o, [Q_[min(j, m)] for j in range(8)])
            o.scale = (1 if f > 0 else .0001,) * 3
        sh = max(0, math.sin(4.5 * t)) ** 3
        EG.rotation_euler = (.03 * math.sin(50 * t) * sh, .06 * math.sin(44 * t) * sh, .2)
        up = ease(seg(u, .06, .14)) * (1 - ease(seg(u, .34, .42)))
        mg = ease(seg(u, .42, .54))
        fl = seg(u, .78, .84)
        x = lerp(-.80, -.62, mg)
        bu(T, t, lt, b, x, 2.75, .30, z=.10 * math.sin(PI * seg(u, .06, .16)), look=(.6, -.2), wide=1.2, brow=1.2, tilt=.10 * math.sin(3 * t) - .15 * fl * (1 - seg(u, .88, .96)), nod=-.10 * fl, arms=(lerp(1.0, 1.95, up), lerp(1.2, 1.95, max(up, .75 * mg))), blink=lt - 1.2)
        MG.location = (x + .16, 2.33, 1.16) if mg > .02 else (0, 0, -9)
        MG.scale = (max(.0001, mg),) * 3
        BI.location = (.05 + .03 * math.sin(5 * t), -.005, -.01 + .03 * math.sin(3 * t))
        p0, p1 = Vector((.42, 2.42, 1.08)), Vector((x + .04, 2.42, 1.40))
        SH.location = (p0.lerp(p1, fl) + Vector((0, -.1 * math.sin(PI * fl), .25 * math.sin(PI * fl)))) if fl > 0 else (0, 0, -9)
        SH.rotation_euler = (0, 5 * fl, .2)
        v.put(t, (1.62, 3.15, 0), -.75, look=(-.6, -.5), wide=1., blink=lt - .9, brow=1.1, head=(-.12, -.10, -.02), wing=.35, nod=.12)
        LG.data.energy = 6 + 8 * u
        dolly(u, (.45, -.40, 1.25), (-.10, -.05, 1.20), (.05, 2.8, 1.06), (.05, 2.8, 1.08), 26, (.05, -.05))
        return {}
    return anim


def s_first(S, T):
    """What the child sees: it is dark, a jagged hole, light; blurred colours; the lids blink three times; then sharp and huge: Burghi's face with a bit of shell on the forehead; hearts of down float up; it peeps."""
    P.air("bak42", 1.05)
    hb(mat("e_ce", (.055, .115, .060), .95, bump=.4, bscale=4), None, (0, 7, 2.0), (7, .05, 3.6), bevel=0)
    for i in range(-6, 7):
        hb(S0.WALN(i % 3), None, (.5 * i, 6.9, 1.0), (.24, .03, 1.0), bevel=.01)
    b, v, z = S0.burghi(), Rishe(False, 1.0), S0.ziad()
    # the hole in the shell, right before the eye
    n = 100
    a, c = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 10))
    sm = K.pbr("e_shi", (.16, .30, .20), .8, bump=.5, bscale=40, sss=.3)
    HO = K.mesh("hol", np.zeros((n * 10, 3)), OK.grid(n, 10), sm, None)
    q = np.random.default_rng(4).random(26)
    jag = np.interp(np.linspace(0, 25, n), range(26), np.r_[q[:25], q[0]])
    LI = [hb(K.pbr("e_lid", (.44, .22, .07), .8, bump=.5, bscale=30), None, (0, .62, 0), (1.4, .004, .6), bevel=0) for _ in range(2)]
    SH = ball(S0.TEAL(1), None, (0, 0, 0), (.055, .012, .045))
    FL = [ball(S0.FEA(i), None, (0, 0, -9), (.030, .006, .07)) for i in range(18)]
    r = np.random.default_rng(3).random((18, 4))
    keylight(1.1, (0, 3, 1.2))

    def anim(t, lt, u):
        op = lerp(.10, .40, ease(seg(u, .0, .22)))
        rr = (op + .055 * jag[None, :] * 1.4) + 1.6 * c
        A.put(HO, np.stack([rr * np.cos(a) * 1.35, np.full_like(rr, .78) + .10 * c, 1.18 + rr * np.sin(a)], -1).reshape(-1, 3))
        bl = 0
        for t0 in (.26, .36, .45):
            bl = max(bl, 1 - min(1, abs(u - t0) / .035))
        for s, o in zip((-1, 1), LI):
            o.location = (0, .60, 1.18 + s * (.60 + .42 * (1 - bl)))
        k = ease(seg(u, .28, .55))
        bu(T, t, lt, b, .0, lerp(3.4, 1.98, k), .05 * math.sin(2 * t), z=.02 * math.sin(3 * t), look=(.0, -.05), wide=1.25, brow=lerp(.9, 1.2, k), tilt=.12 * math.sin(1.7 * t), arms=(1.2, 1.2), blink=lt - 1.2)
        SH.location = (.04 + .12 * .5 * math.sin(1.7 * t), lerp(3.4, 1.98, k) - .33, 1.42)
        z.location = (-1.25, 3.8, 0)
        zi(T, t, z, (.30, -.40, 1.35, .3, .7), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.25, brows=.9, tilt=.10, blink=lt - .8)
        v.put(t, (1.25, 3.8, 0), -.25, look=(-.3, -.2), wide=.9, blink=lt - .9, brow=.9, tilt=-.08)
        for i, o in enumerate(FL):
            f = (lt * .30 + r[i, 0]) % 1
            o.location = (-.9 + 1.8 * r[i, 1] + .1 * math.sin(3 * t + i), 1.6 + .8 * r[i, 2], .7 + 1.2 * f) if u > .55 else (0, 0, -9)
            o.rotation_euler = (.6 * math.sin(2 * t + i), .8 * math.sin(1.6 * t + 2 * i), i)
        dolly(u, (.05, -.10, 1.14), (-.03, .0, 1.20), (.0, 3.0, 1.12), (.0, 3.0, 1.20), 22, (-.10, .06))
        return {}
    return anim


def s_notmum(S, T):
    """Burghi backs away through the whole hall, the chick follows him step for step, with a piece of shell as a hat; he stops: it stops; he goes left: it goes left; he points at his eyeshade: editor; it salutes with a tiny wing."""
    S0.newsroom(1.05, press=False)
    b, v, z = S0.burghi(), Rishe(False, 1.0), S0.ziad()
    ch = S0.Chick(1.35, "chk", shell=True)
    keylight(1.1, (0, 2.8, 1.0))

    def anim(t, lt, u):
        X_ = lambda q: 1.15 * math.sin(2 * PI * q) if 0 < q < 1 else 0.
        q = seg(u, .04, .70)
        st = 1 if (.32 < q < .42) else 0
        q = q - .10 * seg(q, .32, .42)
        x, xc = X_(q), X_(max(0, q - .10))
        y, yc = 3.35 - .35 * math.cos(2 * PI * q), 2.70 - .25 * math.cos(2 * PI * q)
        mv = (0 < q < .9) and not st
        dr = 1 if math.cos(2 * PI * q) > 0 else -1
        pt = ease(seg(u, .72, .80))
        bu(T, t, lt, b, x, y, .35 * dr * mv * (1 - pt), z=.05 * abs(math.sin(13 * t)) * mv, look=(-.3 * dr * mv, -.7), wide=1.2, brow=lerp(1.2, .4, pt), tilt=.10 * math.sin(9 * t) * mv, nod=.08, arms=(lerp(1.7, .9, pt), lerp(1.7, 1.95, pt)), blink=lt - 1.2)
        sa = seg(u, .86, .90)
        ch.put((xc, yc - .30, 0), .5 * dr * mv, t, look=(.4 * dr, .9), wide=1.1, blink=lt - .7, jaw=.7 * (math.sin(10 * t) > .2), hop=.7 * abs(math.sin(13 * t)) * mv + .5 * math.sin(PI * sa), tilt=.15 * math.sin(3 * t), nod=-.25)
        v.put(t, (1.85, 4.2, 0), -.35, look=(-.5 + .4 * x, -.3), wide=.8, blink=lt - .9, brow=.8, turn=-.2 + .25 * x, jaw=.6 * (math.sin(14 * t) > 0) * (u > .5))
        z.location = (-1.85, 4.0, 0)
        zi(T, t, z, (.18, -.34, 1.10, .1, .5), (-.02, -.40, 1.55, .1, 1.), 1, yaw=.30 + .2 * x, brows=.8, tilt=.06, blink=lt - .8)
        dolly(u, (.45, -.75, 1.15), (-.25, -.65, .95), (.0, 3.1, .92), (.0, 3.1, .85), 23, (.05, -.05))
        return {}
    return anim


def s_ask(S, T):
    """It grows quiet: Ziad stands by the window with the two front pages, one in each hand: the thief and the nest; behind him, against the evening light, Rishe bends her neck to the chick; he lets the first page fall; it slides out of the picture."""
    P.air("bak42", .85)
    for i in range(-12, 13):
        hb(S0.WALN(i % 3), None, (.5 * i, 2.5, -.03), (.243, 5.0, .03), bevel=.006)
    hb(mat("e_wlg", (.055, .115, .060), .95, bump=.4, bscale=5), None, (0, 6.2, 2.0), (6.5, .08, 2.6), bevel=0)
    hb(glow("e_win", (1, .56, .17), .75), None, (.75, 6.08, 1.65), (1.55, .01, 1.25), bevel=0)
    for i in range(7):
        hb(S0.WALN(0), None, (-.75 + .5 * i, 6.03, 1.65), (.028, .03, 1.27), bevel=.004)
    for i in range(5):
        hb(S0.WALN(0), None, (.75, 6.03, .42 + .615 * i), (1.57, .03, .028), bevel=.004)
    K.light("AREA", (.8, 5.7, 1.9), 130, (1, .70, .32), 1.6, (0, 2.6, .6)).visible_glossy = False
    z, v = S0.ziad(), Rishe(False, 1.15)
    ch = S0.Chick(1.3, "chk", shell=True)
    P1, P2 = S0.page(None, (0, 0, 0), .60, kind="thief", old=True), S0.page(None, (0, 0, 0), .60, kind="nest")
    DS = S0.dust(130, es=.5)
    keylight(1.0, (0, 2.9, 1.1))

    def anim(t, lt, u):
        DS(t, (0, 0, .02))
        z.location = (-.72, 2.85, 0)
        lf = ease(seg(u, .40, .50))
        zi(T, t, z, (.44, -.38, 1.14 + .06 * ease(seg(u, .55, .7)), .4, .4), (-.44, -.38, lerp(1.14, 1.0, lf), -.4, .4), 1, yaw=.10 * math.sin(1.1 * t), brows=.5, tilt=.04 * math.sin(1.2 * t), blink=lt - .9)
        P2.location, P2.rotation_euler = (-.72 + .47, 2.42, 1.16 + .06 * ease(seg(u, .55, .7))), (-.05, .06 * math.sin(1.4 * t), -.10)
        f = seg(u, .48, .86)
        P1.location = (-.72 - .47 - .9 * f + .35 * math.sin(7 * f), 2.40 - .5 * f, 1.16 - 1.12 * f ** 1.2)
        P1.rotation_euler = (-1.35 * f, .5 * math.sin(7 * f), .10)
        k = ease(seg(u, .10, .40))
        v.put(t, (1.05, 3.85, 0), -.45, look=(-.4, -.8), wide=.55, blink=lt - 1.0, brow=.6, head=(-.16 * k, -.20 * k, -.36 * k), nod=.45 * k, wing=.12, tilt=.06)
        ch.put((.62, 3.20, 0), .55, t, look=(.5, .8), wide=.9, blink=lt - .7, jaw=.5 * (math.sin(6 * t) > .5), hop=.3 * (math.sin(4 * t) > .8), nod=-.3)
        dolly(u, (.35, -.65, 1.30), (-.05, -.35, 1.30), (.02, 3.1, 1.12), (.02, 3.1, 1.08), 25, (.02, -.02))
        return {}
    return anim


def s_eats(S, T):
    """The big sheet of the correction on the floor; the chick eats its way through it like a caterpillar: a tunnel from corner to corner; Burghi pulls at the paper from the other side; it comes out right in front of his nose with a full mouth; burps; a small scrap flies."""
    S0.newsroom(1.05, press=False)
    b, v = S0.burghi(), Rishe(False, 1.0)
    ch = S0.Chick(1.35, "chk", shell=True)
    nx, ny = 120, 56
    a, c = np.meshgrid(np.linspace(-1.55, 1.05, nx), np.linspace(0, 1, ny))
    pp = K.mesh("cor", np.zeros((nx * ny, 3)), OK.grid(nx, ny), S0.CREAM(), None)
    # lines of writing as short bars, which vanish when eaten
    r = random.Random(3)
    BR = []
    for j in range(6):
        x = -1.40
        while x < .85:
            w = r.uniform(.05, .13)
            BR.append((x + w, .14 + .14 * j, hb(S0.INK(), None, (0, 0, -9), (w, .003, .016), bevel=0)))
            x += 2 * w + .05
    SC = S0.Splash(50, (.86, .76, .52), .1, 5, .014)
    keylight(1.1, (0, 2.8, 1.0))

    def path(k):
        return -1.45 + 2.35 * k, .34 + .20 * math.sin(7 * k)

    def anim(t, lt, u):
        k = ease(seg(u, .04, .74))
        px, pz = path(k)
        KK = np.linspace(0, k, 40)
        eaten = np.zeros_like(a)
        for kk in KK:
            x, z = path(kk)
            eaten = np.maximum(eaten, (np.hypot(a - x, (c * 1.05 - z)) < .175 + .02 * np.sin(40 * a + 30 * c)) * 1.)
        sag = .05 * np.sin(4 * a + 2 * t) * (1 - c)
        Y_ = 2.72 + sag + .03 * np.sin(9 * a - 5 * t) * (c > .5)
        Z_ = .10 + 1.05 * c
        X2, Y2, Z2 = a.copy(), Y_.copy(), Z_.copy()
        i_ = eaten > .5
        # every eaten point jumps to the nearest edge above it, so that a clean hole stays
        for ii in range(nx):
            col = i_[:, ii]
            if col.any():
                lo, hi = np.argmax(col), ny - 1 - np.argmax(col[::-1])
                mid = (lo + hi) / 2
                for jj in range(lo, hi + 1):
                    e = max(0, lo - 1) if jj <= mid else min(ny - 1, hi + 1)
                    X2[jj, ii], Y2[jj, ii], Z2[jj, ii] = a[jj, ii], Y_[e, ii], Z_[e, ii]
        A.put(pp, np.stack([X2, Y2, Z2], -1).reshape(-1, 3))
        for x, z, o in BR:
            d = min(math.hypot(x - path(kk)[0], z * 1.05 - path(kk)[1]) for kk in KK[::3])
            o.location = (x, 2.72 + .05 * math.sin(4 * x + 2 * t) * (1 - z) - .008, .10 + 1.05 * z) if d > .23 else (0, 0, -9)
        out = ease(seg(u, .74, .82))
        bp = max(0, 1 - abs(u - .90) / .03)
        ch.put((px + .12 * out, 2.62 - .35 * out, lerp(pz - .20, .0, out)), lerp(1.2, .5, out), t, look=(.4, .3), wide=lerp(.5, 1.1, out), blink=lt - .7, jaw=.9 * (math.sin(24 * t) > 0) * (u < .76) + 1. * bp, hop=0, tilt=.1 * math.sin(20 * t) * (u < .74))
        SC.set(lt, int(lt / .3) * .3, (px, 2.5, .10 + pz), .45) if u < .74 else SC.set(0, 1, (0, 0, -9), .1)
        bu(T, t, lt, b, 1.42, 2.75, -.55, z=.03 * abs(math.sin(16 * t)) * (u < .74), look=(-.7, lerp(-.2, -.6, out)), wide=1.2, brow=1.25, tilt=.08 * math.sin(12 * t) * (u < .74), arms=(1.45 + .1 * math.sin(16 * t), 1.0), nod=.10 * out, blink=lt - 1.2)
        v.put(t, (-1.75, 3.6, 0), .45, look=(.6, -.3), wide=.6, blink=lt - .9, brow=.6, jaw=.7 * (math.sin(15 * t) > 0) * (u > .4), tilt=.08)
        dolly(u, (-.55, -.65, 1.15), (.35, -.55, 1.00), (-.10, 2.9, .85), (.15, 2.9, .82), 24, (-.05, .05))
        return {}
    return anim


def s_sits(S, T):
    """Burghi in his own nest of old newspapers, in the hole of the ring, spine straight, wings of folded front pages at his sides; under the left wing looks the chick; Rishe knits beside him and nods; he shuts his eyes, very proud; the press hums a lullaby."""
    PR = S0.newsroom(1.0)
    PR.E.location = (.2, 5.2, 0)
    b, v, z = S0.burghi(), Rishe(True, 1.05), S0.ziad()
    ch = S0.Chick(1.1, "chk", shell=True)
    r = random.Random(3)
    pm = [S0.CREAM(), mat("e_np1", (.60, .48, .26), .95), mat("e_np2", (.70, .60, .38), .95)]
    for i in range(150):
        g, q = r.uniform(0, 6.3), .52 + .22 * r.random()
        hb(pm[i % 3], None, (-.05 + q * math.cos(g), 2.85 + q * math.sin(g) * .85, .05 + .20 * r.random()), (.15, .003, .05), (r.uniform(-.7, .7), r.uniform(-.6, .6), g + PI / 2 + r.uniform(-.4, .4)), 0)
    WG = []
    for q in (-1, 1):
        E = K.empty("wgp", (0, 0, 0))
        for i in range(6):
            hb(pm[i % 3], E, (q * (.09 + .085 * i), .01 * i, -.06 - .012 * i), (.060, .003, .20 - .012 * i), (0, q * -(.10 + .10 * i), 0), 0)
            hb(S0.INK(), E, (q * (.09 + .085 * i), .01 * i - .005, -.02), (.035, .002, .008), (0, q * -(.10 + .10 * i), 0), 0)
        WG.append((q, E))
    KN = K.empty("knt", (0, 0, 0))
    ball(K.pbr("e_knw", (.62, .20, .045), .95, bump=1.6, bscale=22), KN, (0, 0, -.08), (.10, .03, .12))
    for s in (-1, 1):
        cyl(O.BRASS(), KN, (s * .04, -.02, .02), .006, .24, (0, s * 1.0, 0))
    keylight(1.05, (0, 2.8, 1.0))

    def anim(t, lt, u):
        PR.set(1.6 * lt, .8)
        dn = ease(seg(u, .06, .34))
        op = ease(seg(u, .30, .52))
        cl = ease(seg(u, .62, .76))
        zb = lerp(.42, .04, dn)
        bu(T, t, lt, b, -.05, 2.88, 0, z=zb, look=(.45 * (1 - cl) * math.sin(2 * t), lerp(-.7, .1, op)), wide=lerp(.95, .06, cl), brow=lerp(1.1, .35, op), tilt=.05 * math.sin(1.4 * t), nod=-.05 * op, arms=(.95, .95), blink=lt - 1.1 if u < .6 else 9)
        for q, E in WG:
            E.location = (-.05 + q * .30, 2.74, zb + .70)
            E.rotation_euler = (.10, q * lerp(1.15, .10, op) + .02 * math.sin(2 * t), 0)
        ch.put((.42, 2.42, lerp(-.02, .06, op)), .15, t, look=(.3 * math.sin(2 * t), .4 - 1.0 * cl), wide=lerp(1.0, .4, cl), blink=lt - .7, jaw=.6 * (math.sin(5 * t) > .5) * (1 - cl), tilt=.15 * cl)
        v.put(t, (1.48, 3.05, 0), -.45, look=(-.6, -.4), wide=.5, blink=lt - .9, brow=.5, nod=.10 + .12 * max(0, math.sin(3 * t)), wing2=.10, tilt=.06)
        KN.location, KN.rotation_euler = (1.28, 2.55, .92 + .012 * math.sin(18 * t)), (0, .05 * math.sin(9 * t), 0)
        z.location = (-1.42, 3.0, 0)
        zi(T, t, z, (.36, -.36, .98, .3, -.1), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.40, pitch=.12, brows=.6, tilt=.05, blink=lt - .8)
        dolly(u, (-.45, -.75, 1.10), (.15, -.45, 1.20), (.02, 3.0, .95), (.04, 3.0, .92), 24, (-.04, .04))
        return {}
    return anim


def s_earth(S, T):
    """Tomorrow: the Grand Canyon as a book: cliffs open like two covers, layers are the pages, red, ochre, green; Ziad, tiny, turns one over: beneath it the next pages are torn out: a dark gap runs right through the world; wind blows out of it; a scrap flies to us."""
    P.air("dus42", 1.0)
    cs = [(.50, .17, .050), (.62, .36, .12), (.38, .12, .042), (.70, .48, .20), (.30, .17, .070), (.56, .26, .070), (.44, .33, .13)]
    M_ = [K.pbr("e_by%d" % i, x, .95, bump=.9, bscale=6) for i, x in enumerate(cs)]
    dk = K.pbr("e_gap", (.012, .014, .010), 1.)
    r = np.random.default_rng(5)
    SD = []
    for s in (-1, 1):
        E = K.empty("cov", (0, 8.2, 0))
        z = -1.2
        i = 0
        while z < 4.2:
            h = .10 + .22 * r.random()
            gap = 1.15 < z < 1.62
            a, c = np.meshgrid(np.linspace(0, 1, 70), np.linspace(0, 1, 6))
            jg = .22 * np.sin(9 * a + 2 * i) + .10 * np.sin(23 * a + i)
            x0 = .25 + .50 * max(0, z) ** .8 + (1.05 if gap else 0) + .10 * r.random()
            # a layer: its broken edge towards the canyon, and its top
            P1 = np.stack([s * (x0 + 7.5 * a), 1.1 * jg * (1 - a) - 2.8 * a ** 1.4 * .9, z + h * c], -1)
            K.mesh("lay", P1.reshape(-1, 3), OK.grid(70, 6), dk if gap else M_[i % 7], E)
            a2, c2 = np.meshgrid(np.linspace(0, 1, 70), np.linspace(0, 1, 5))
            jg2 = .22 * np.sin(9 * a2 + 2 * i) + .10 * np.sin(23 * a2 + i)
            K.mesh("top", np.stack([s * (x0 + 7.5 * a2), 1.1 * jg2 * (1 - a2) - 2.8 * a2 ** 1.4 * .9 + 5 * c2, np.full_like(a2, z + h)], -1).reshape(-1, 3), OK.grid(70, 5), dk if gap else M_[i % 7], E)
            z += h
            i += 1
        SD.append((s, E))
    hb(K.pbr("e_rvb", (.36, .15, .050), .95, bump=.8, bscale=5), None, (0, 6, -1.25), (12, 9, .05), bevel=0)
    a, c = np.meshgrid(np.linspace(-14, 14, 80), np.linspace(-2, 5.4, 40))
    K.mesh("rim", np.stack([a, c, .04 * np.sin(2 * a + c) - 1.3 * np.clip((c - 4.5) / .9, 0, 1)], -1).reshape(-1, 3), OK.grid(80, 40), K.pbr("v_san", (.46, .175, .055), .95, bump=.6, bscale=12, col2=(.58, .27, .085), cscale=.8), None)
    ball(glow("e_sun", (1, .56, .16), .9), None, (0, 40, 4.6), (3.0, .1, 3.0))
    PG_ = K.mesh("pgx", np.zeros((40 * 20, 3)), OK.grid(40, 20), M_[1], None)
    pa, pc = np.meshgrid(np.linspace(0, 1, 40), np.linspace(0, 1, 20))
    z_, b = S0.ziad(), S0.burghi()
    SCR = [hb(mat("e_scp", (.66, .44, .18), .9), None, (0, 0, -9), (.05, .003, .035), bevel=0) for _ in range(26)]
    q = np.random.default_rng(3).random((26, 4))
    K.light("AREA", (-4, 0, 6), 650, (1, .78, .44), 3., (0, 8, 1)).visible_glossy = False
    keylight(1.0, (0, 2.8, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .34))
        for s, E in SD:
            E.rotation_euler = (0, 0, s * lerp(.42, 0, k))
            E.location.x = -s * .15 * (1 - k)
        f = ease(seg(u, .34, .62))
        an = PI * .92 * f
        rr = 2.1 * pa
        bend = .35 * np.sin(PI * pa) * math.sin(PI * f)
        X_ = .95 + rr * np.cos(an) + bend * math.sin(an)
        Z_ = 1.66 + rr * np.sin(an) * .9 + bend * .4
        A.put(PG_, np.stack([X_, 6.9 - .35 * pc - .9 * pa * math.cos(an) * .4, Z_ - .10 * pc], -1).reshape(-1, 3))
        z_.location = (-1.12, 3.0, 0)
        zi(T, t, z_, (lerp(.30, .56, f), -.20, lerp(1.0, 1.52, math.sin(PI * min(1, f * .7 + .15))), .5, .6), (-.24, -.30, 1.0, -.1, .1), 1, yaw=lerp(.5, .10, seg(u, .7, .8)), brows=.8, tilt=.05, blink=lt - .8)
        bu(T, t, lt, b, 1.12, 2.85, -.35, z=.08 * math.sin(PI * seg(u, .62, .70)), look=(-.5, .5), wide=lerp(.8, 1.3, seg(u, .55, .65)), brow=1.1, tilt=.08 * math.sin(2 * t), arms=(1.2, lerp(1.1, 1.8, seg(u, .6, .68))), blink=lt - 1.2)
        for i, o in enumerate(SCR):
            g = (lt * (.35 + .2 * q[i, 0]) + q[i, 1]) % 1
            o.location = ((.6 - 1.2 * q[i, 2]) * (.4 + 1.6 * g), lerp(8.0, .9, g), 1.35 + .7 * (q[i, 3] - .4) * g + .15 * math.sin(7 * g + i)) if u > .60 else (0, 0, -9)
            o.rotation_euler = (7 * g + i, 5 * g, 4 * g * q[i, 0])
        dolly(u, (.35, -.95, 1.15), (-.05, -.35, 1.35), (.0, 4.2, 1.28), (.0, 4.6, 1.42), 22, (.03, -.03))
        return {}
    return anim
