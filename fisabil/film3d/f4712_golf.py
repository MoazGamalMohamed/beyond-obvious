"""FILM 47, scene 12: a place without an ear.

Lines: 0 B come, let us go back to the palace and ask it! | 1 Z they tore it down, Burghi, after twenty years! | 2 B tore down the palace?! and what did they do with its place? | 3 Z it became part of a golf course! | 4 B small balls in holes... instead of the stars?! | 5 Z but a volunteer saved the papers... he photographed seventy five thousand pages! | 6 B a page after a page after a page?! | 7 Z yes... more than ten years! | 8 B this is the true knight of the tale!"""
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
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from circus import Lens, spot, moss, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    import ballkit as B0
    from ballkit import BigEar, CAPE, Cloud, Comet, GILD, Guests, HERS, Lady, MARB, Oven, Pulsar, Sat, Scrap, Shoe, coach, column, crown, cushion, floor47, foot, palace, prince, printout, six, stairs
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "arXiv"), (7, 7, "arXiv")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_gallop)), dict(t0=w(1) - .3, f=live(s_gone)), dict(t0=w(2) - .3, f=live(s_what)), dict(t0=w(3) - .3, f=live(s_golf)),
            dict(t0=w(4) - .3, f=live(s_balls)), dict(t0=w(5) - .3, f=live(s_photo)), dict(t0=w(6) - .3, f=live(s_pages)), dict(t0=w(7) - .3, f=live(s_years)),
            dict(t0=w(8) - .3, f=live(s_knight))]


def _pin(loc, s=1., m=None):
    """A golf hole with its flag."""
    E = K.empty("pin", loc)
    E.scale = (s,) * 3
    cyl(INK(), E, (0, 0, .012), .10, .02, n=50)
    cyl(CREAM(), E, (0, 0, .70), .014, 1.4)
    F = K.mesh("pfl", np.zeros((24, 3)), OK.grid(12, 2), m or S0.TOM(), E)
    return E, F


def _wave(F, t, w=.42, h=.26):
    A.put(F, np.array([(w * i / 11, .05 * math.sin(6 * t - 5 * i / 11) * i / 11, 1.12 + q * (1 - .55 * i / 11) * h / 2 + h / 2) for q in (-1, 1) for i in range(12)]))


def _camera(par=None):
    """An old camera on a copy stand, looks down; returns (stand, flash material)."""
    E = K.empty("cam", (0, 0, 0), par)
    for x in (-.42,):
        cyl(IRON(), E, (x, .1, .55), .025, 1.1)
    hb(IRON(), E, (-.20, .1, 1.02), (.25, .03, .03), bevel=.008)
    hb(LEATHER(), E, (0, .1, 1.02), (.15, .10, .09), bevel=.02)
    cyl(GILD(), E, (0, .1, .90), .075, .10, n=50)
    cyl(INK(), E, (0, .1, .845), .060, .02, n=50)
    m = K.pbr("b_fla", (.7, .6, .4), .4, emit=(1, .84, .56), es=.001)
    ball(m, E, (.22, .1, 1.06), (.075, .06, .075))
    return E, m


def s_gallop(S, T):
    """The coach at full gallop over the evening hill towards the camera, Burghi stands on the roof with his sword a spanner, cape flat behind him; stops dead: the wheels dig in; all fly forward; before them: nothing but grass."""
    P.air("dawn47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    CT = K.empty("cht", (0, 0, 0))
    E, WS = coach(CT, (0, 0, 0), 1.0)
    b = prince()
    z = B0.ziad()
    SP = K.empty("spn", (0, 0, 0))
    hb(IRON(), SP, (0, 0, .22), (.022, .012, .22), bevel=.008)
    for q in (-1, 1):
        hb(IRON(), SP, (q * .045, 0, .47), (.016, .012, .05), (0, q * .3, 0), bevel=.005)
    PF = Puffs(18, (.62, .46, .24), .14)
    TR = []
    for i in range(12):
        F = K.empty("bsh", (0, 6.2 + .5 * (i % 4), .1))
        for j in range(4):
            ball(GREEN(i + j), F, (.22 * math.cos(1.6 * j), .16 * math.sin(1.6 * j), .1 * (j % 2)), (.26, .22, .24))
        TR.append((F, i))
    r = random.Random(4)
    GR_ = [K.tube("grs", [(x, y, 0), (x + .03, y, .14), (x + .07, y, .24)], .010, GREEN(i), None, [1, .7, .1]) for i, (x, y) in enumerate([(r.uniform(-2.6, 2.6), r.uniform(2.9, 3.7)) for _ in range(60)])]
    keylight(1.2, (0, 2.8, 1.3))
    assert E and GR_

    def anim(t, lt, u):
        v = 1 - seg(u, .50, .60)
        ts = t if u < .55 else t - lt + .55 * lt / u                                         # the land stands still after the stop
        for F, i in TR:
            F.location.x = ((.85 * i + 3.0 * ts) % 10.2) - 5.1
        hop = .07 * v * abs(math.sin(13 * t))
        st = math.sin(PI * seg(u, .52, .72))
        CT.location, CT.rotation_euler = (.35 - .3 * st, 4.3, hop), (0, -.16 * st, 0)
        for w_ in WS:
            w_.rotation_euler = (w_.rotation_euler[0], -11 * t if v > 0 else w_.rotation_euler[1], w_.rotation_euler[2])
        fl = seg(u, .56, .74)
        x = lerp(.40, -.72, ease(fl)) - .3 * st * (fl == 0)
        zz = lerp(1.14 + hop, 0, fl) + .85 * math.sin(PI * fl)
        bu(T, t, lt, b, x, lerp(4.3, 3.45, fl), lerp(-.75, .1, fl), z=zz, look=(-.4 * v, 0), wide=lerp(1.1, 1.7, fl), brow=lerp(-.7, 1.2, fl), tilt=-.10 * v + .5 * math.sin(PI * fl), arms=(lerp(1.8, 2.7, math.sin(PI * fl)), lerp(2.65, 1.8, fl)), blink=lt - 1.4)
        SP.location, SP.rotation_euler = ((x + .38, lerp(4.05, 3.3, fl), zz + 1.10) if fl == 0 else (lerp(.4, .55, fl), 3.2, lerp(2.3, .04, fl) + math.sin(PI * fl))), (0, lerp(-.5, 0, fl) + 9 * fl, .4) if fl < 1 else (0, 1.55, .4)
        PF.put(t, (1.15, 4.2, .1), (.3, 0, .15), .7 * v + .8 * st)
        z.location = (1.12, 4.55, .30 + hop - .1 * st)
        zi(T, t, z, (.30, -.28, 1.05 + hop, .1, .3), (-.40, -.18, 1.08 - hop, -.1, .3), 1, yaw=-.55, lean=.16 * st, brows=lerp(.5, 1.2, fl), blink=lt - 2.)
        dolly(u, (-.55, -.65, .75), (.25, -.45, 1.45), (.10, 4.3, 1.20), (.02, 4.1, .92), 26, (.07, -.05))
        return {}
    return anim


def s_gone(S, T):
    """Ziad puts a stereoscope of paper before the camera: in the frame the big ear stands; he pulls the slide: scaffolds, a yellow excavator with sad eyes nibbles at it like at a biscuit; it crumbles leaf by leaf; the frame is empty; same hill."""
    P.air("dawn47", 1.15)
    ground((.30, .30, .075), (.17, .24, .050))
    BE = BigEar((.55, 10.5, 0), .34)
    PC = []
    r = random.Random(3)
    for i in range(48):
        o = hb((CREAM(), STONE())[i % 2], None, (0, 0, -9), (.17, .02, .13), bevel=.004)
        PC.append((o, Vector((r.uniform(-1.4, 2.5), r.uniform(9.2, 11.4), r.uniform(.3, 1.6))), r.random(), r.random() * 6))
    XC = K.empty("exc", (0, 0, 0))
    ym = K.pbr("b_exc", (.74, .42, .04), .4, coat=.6)
    hb(ym, XC, (0, 0, .52), (.36, .28, .20), bevel=.05)
    hb(ym, XC, (.12, 0, .86), (.20, .22, .18), bevel=.04)
    Eyes(XC, (.0, -.245, .90), .62).put(look=(-.5, .2), wide=1.1, brow=1.4)
    for q in (-1, 1):
        for i in range(4):
            cyl(INK(), XC, (-.30 + .20 * i, q * .24, .14), .13, .12, (PI / 2, 0, 0), n=40)
    A1 = K.empty("ar1", (-.30, 0, .60), XC)
    cyl(ym, A1, (-.22, 0, .30), .055, .78, (0, -.62, 0))
    A2 = K.empty("ar2", (-.45, 0, .62), A1)
    cyl(ym, A2, (-.18, 0, -.16), .045, .52, (0, .85, 0))
    BK = K.empty("bkt", (-.38, 0, -.34), A2)
    hb(IRON(), BK, (0, 0, -.06), (.13, .15, .10), bevel=.02)
    for i in range(4):
        K.prim("cone", "tth", CREAM(), BK, loc=(-.12, -.11 + .075 * i, -.17), rot=(PI, 0, 0), radius1=.024, radius2=.002, depth=.07, vertices=8)
    PF = Puffs(20, (.66, .54, .34), .22)
    z = B0.ziad((-1.15, 3.45, 0))
    FR = K.empty("frm", (0, 0, 0))
    for q in (-1, 1):
        hb(GILD(), FR, (q * .60, 0, 0), (.035, .03, .42), bevel=.012)
        hb(GILD(), FR, (0, .003, q * .39), (.570, .026, .032), bevel=.010)
    keylight(1.15, (0, 2.8, 1.3))

    def anim(t, lt, u):
        BE.put(.5)
        k = seg(u, .30, .72)
        nib = math.sin(8 * t) * (0 < k < 1)
        s = 1 - ease(k)
        BE.E.scale = (.34, .34, max(.001, .34 * s))
        BE.E.location.z = -1.5 if s < .02 else 0
        for o, p, a, q in PC:
            f = min(1, max(0, (k - .7 * a) / .3))
            o.location = Vector((p.x, p.y, p.z * (1 - f * f))) if 0 < f < 1 else (0, 0, -9)
            o.rotation_euler = (5 * f + q, 4 * f, q)
        XC.location = (lerp(3.6, 1.55, ease(seg(u, .10, .32))) + lerp(0, 2.6, ease(seg(u, .76, .98))), 7.2, .02 * abs(math.sin(16 * t)))
        XC.scale = (1.25,) * 3
        A1.rotation_euler, A2.rotation_euler, BK.rotation_euler = (0, .18 * nib, 0), (0, -.30 * nib, 0), (0, .5 * nib, 0)
        PF.put(t, (.9, 9.6, .3), (-.1, -.1, .2), .9 * math.sin(PI * seg(u, .30, .92)))
        dn = seg(u, .80, .90)
        zi(T, t, z, (lerp(.56, .34, dn), lerp(-.20, -.26, dn), lerp(1.22, .92, dn), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.62, pitch=.06 * dn, brows=1.2, blink=lt - 1.9)
        FR.location, FR.rotation_euler = (lerp(-.05, -.10, dn), lerp(3.55, 3.3, dn), lerp(1.32, .62, dn)), (.05 + .9 * dn, 0, -.05)
        dolly(u, (-.45, -.15, 1.25), (.15, -.45, 1.45), (.10, 5.5, 1.08), (.12, 5.5, 1.02), 27, (.04, -.04))
        return {}
    return anim


def s_what(S, T):
    """Burghi on his knees in the grass, digs with both claws like a dog, earth flies: finds a bolt, a mole with glasses, who shrugs, and a white small dimpled egg; he sits on it to hatch it."""
    P.air("dawn47", 1.2)
    ground((.30, .30, .075), (.17, .24, .050))
    r = random.Random(4)
    for i in range(90):
        x, y = r.uniform(-2.6, 2.6), r.uniform(2.9, 6.6)
        if abs(x - .35) < .55 and abs(y - 3.55) < .5:
            continue
        K.tube("grs", [(x, y, 0), (x + .03, y, .14), (x + .07, y, .24)], .010, GREEN(i), None, [1, .7, .1])
    dm = K.pbr("b_drt", (.17, .095, .04), .95, bump=1., bscale=9)
    ball(dm, None, (.35, 3.62, -.02), (.50, .36, .05))
    HP_ = ball(dm, None, (1.18, 3.95, 0), (.40, .30, .02))
    CL = [(ball(dm, None, (0, 0, -9), r.uniform(.025, .06)), r.random(), r.uniform(-1, 1)) for _ in range(40)]
    b = prince()
    MO = K.empty("mol", (.35, 3.70, 0))
    mm = K.pbr("b_mol", (.13, .085, .05), .8, sss=.2, bump=.4, bscale=40)
    ball(mm, MO, (0, 0, .10), (.17, .14, .24))
    ball(K.pbr("b_msl", (.60, .36, .20), .6), MO, (0, -.15, .17), (.05, .06, .04))
    for q in (-1, 1):
        ring(GILD(), MO, (q * .065, -.135, .235), .050, .009, (PI / 2, 0, 0))
        ball(GLASS(.12), MO, (q * .065, -.135, .235), (.048, .008, .048))
    me = Eyes(MO, (0, -.115, .235), .40)
    HA = []
    for q in (-1, 1):
        h = K.empty("mha", (q * .15, -.06, .10), MO)
        ball(K.pbr("b_msl", (.60, .36, .20), .6), h, (q * .06, -.02, .02), (.07, .03, .05))
        HA.append((h, q))
    EG = K.empty("gbl", (0, 0, 0))
    ball(CREAM(), EG, (0, 0, 0), .10)
    for i in range(60):
        zz = 1 - 2 * (i + .5) / 60
        a = 2.4 * i
        q = math.sqrt(1 - zz * zz)
        ball(STONE(), EG, (.0975 * q * math.cos(a), .0975 * q * math.sin(a), .0975 * zz), .0105)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        dg = 1 - seg(u, .40, .44)
        w = math.sin(15 * t) * dg
        sit = ease(seg(u, .72, .84))
        x, y = lerp(-.42, .12, sit), lerp(3.45, 3.20, sit)
        bu(T, t, lt, b, x, y, lerp(.85, .15, sit), z=-.04 * dg + .16 * sit + .35 * math.sin(PI * sit), look=(lerp(.5, .1, sit), lerp(-.8, .3, sit)), wide=lerp(.9, 1.4, seg(u, .44, .5)), brow=lerp(-.6, 1.1, seg(u, .44, .5)), tilt=.26 * dg + .05 * w, nod=.15 * dg, arms=(1.45 + .45 * w, 1.45 - .45 * w) if dg > 0 else (1.8, 1.9), blink=lt - 2.3)
        HP_.scale = (.40, .30, .02 + .32 * seg(u, .0, .42))
        for o, p, q in CL:
            f = (p + 1.5 * t) % 1
            o.location = (lerp(.30, 1.15 + .3 * q, f), 3.6 + .3 * f + .15 * q, .05 + 1.0 * 4 * f * (1 - f) * (.7 + .3 * q)) if dg > .5 else (0, 0, -9)
        k = ease(seg(u, .46, .56))
        MO.location.z = -.45 + .47 * k
        sg = math.sin(PI * seg(u, .58, .72))
        for h, q in HA:
            h.rotation_euler, h.location = (0, -q * .7 * sg, 0), (q * .15, -.06, .10 + .05 * sg)
        me.put(look=(-.6, .2), wide=.9, blink=t)
        e = seg(u, .60, .72)
        EG.location = (lerp(.42, .12, e), lerp(3.55, 3.16, e), lerp(-.15, .10, seg(e, 0, .3)) + .45 * math.sin(PI * e)) if sit == 0 else (.12, 3.12, .10)
        EG.rotation_euler = (4 * e, 0, 0)
        dolly(u, (-.35, .75, .75), (.25, .35, 1.05), (.10, 3.8, .62), (.10, 3.8, .68), 27, (-.05, .05))
        return {}
    return anim


def s_golf(S, T):
    """The hill from above: where the big ear stood lies a lawn cut like velvet in stripes, sand spots, three flags; the outline of the telescope shines through the grass like a ghost; Ziad with a golf bag; from the left a man in checked cap swings."""
    P.air("dawn47", 1.25)
    gm = [K.pbr("b_lw%d" % i, c, .9, bump=.35, bscale=30) for i, c in enumerate(((.18, .33, .060), (.235, .39, .075)))]
    n = 26
    X = np.linspace(-9, 9, n)
    for i in range(n - 1):
        ys = np.linspace(1.8, 24, 50)
        zs = lambda x, y: .10 * np.sin(.5 * x + .3 * y) + .045 * np.clip(y - 8, 0, 99) - .10
        K.mesh("lwn", np.array([(x + .12 * y * 0, y, float(zs(x, y))) for x in (X[i], X[i + 1]) for y in ys]), OK.grid(50, 2), gm[i % 2], None)
    H = lambda x, y: float(.10 * np.sin(.5 * x + .3 * y) + .045 * max(0, y - 8) - .10)
    for x, y, a, c in ((-1.9, 6.8, .85, .40), (2.3, 8.6, 1.0, .5), (-.6, 12.5, 1.2, .5)):
        ball(K.pbr("b_snd", (.78, .64, .38), .95, bump=.3, bscale=40), None, (x, y, H(x, y) + .015), (a, c, .03))
    PN = [_pin((x, y, H(x, y) + .02), 1.0, m) for x, y, m in ((.95, 6.0, S0.TOM()), (-1.4, 10.0, MUST()), (2.9, 12.2, PETR()))]
    gh = K.pbr("b_gho", (.95, .80, .45), .8, emit=(1, .78, .36), es=.35)
    for pts in ([(-1.6, 9.0), (2.6, 9.0), (2.6, 14.5), (-1.6, 14.5), (-1.6, 9.0)], [(-1.8, 15.2), (2.8, 15.2)], [(-1.8, 8.6), (2.8, 8.6)]):
        P_ = []
        for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
            P_ += [(lerp(x0, x1, q), lerp(y0, y1, q), H(lerp(x0, x1, q), lerp(y0, y1, q)) + .035) for q in np.linspace(0, 1, 14)]
        K.tube("gho", P_, .022, gh, None)
    f = Z.folk("mason", (0, 0, 0))
    CL = K.empty("clb", (0, 0, 0))
    cyl(IRON(), CL, (0, 0, -.33), .013, .70)
    hb(LEATHER(), CL, (.05, 0, -.68), (.075, .03, .035), bevel=.012)
    BA = ball(CREAM(), None, (0, 0, 0), .035)
    z = B0.ziad((-1.10, 3.50, H(-1.1, 3.5)))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for E, F in PN:
            _wave(F, t)
        x, y = .75, 4.35
        f.R.location, f.R.rotation_euler = (x, y, H(x, y)), (0, 0, .1)
        k = seg(u, .30, .44)
        s = -1.2 * ease(k) if u < .46 else lerp(-1.2, 1.7, ease(seg(u, .46, .53)))
        f.pose(t, look=(-.1, -.5) if u < .53 else (.6, .8), wide=1.0 if u < .53 else 1.5, brow=.4, tilt=.05 * s, blink=lt - 2.1, a=(.06 + .32 * s / 1.7, -.34, .72 + .28 * abs(s) / 1.7), b=(-.06 + .32 * s / 1.7, -.34, .72 + .28 * abs(s) / 1.7))
        CL.location, CL.rotation_euler = (x - .0 + .36 * s / 1.7, y - .40, H(x, y) + .74 + .28 * abs(s) / 1.7), (0, -s, 0)
        e = seg(u, .50, .86)
        p0, p1 = Vector((x + .08, y - .40, H(x, y) + .035)), Vector((.95, 5.98, H(.95, 6.0) + .03))
        BA.location = p0.lerp(p1, e) + Vector((.9 * math.sin(PI * e), 0, 1.6 * math.sin(PI * e)))
        g = seg(u, .10, .24)
        zi(T, t, z, (lerp(.30, .48, g), -.10, lerp(1.0, 1.32, g), .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, brows=lerp(1.2, .7, g), blink=lt - 1.6)
        dolly(u, (-.55, -.65, 1.65), (.35, -.35, 1.95), (.05, 6.4, .55), (.10, 6.4, .72), 25, (.05, -.05))
        return {}
    return anim


def s_balls(S, T):
    """Burghi lies flat with his eye at the hole: inside: a tiny night sky with stars and a little moon; a golf ball falls on his head: tock; another; he looks out with a ball stuck in each eye... in his crown; fills the hole with a star from his pocket."""
    P.air("dawn47", 1.2)
    gm = [K.pbr("b_lw%d" % i, c, .9, bump=.35, bscale=30) for i, c in enumerate(((.18, .33, .060), (.235, .39, .075)))]
    for i in range(16):
        hb(gm[i % 2], None, (-5.6 + .75 * i, 9, -.05), (.375, 7.4, .05), bevel=0)
    for i in range(6):
        x = -4.5 + 1.8 * i
        for j in range(4):
            ball(GREEN(i + j), None, (x + .5 * math.cos(1.6 * j), 13 + .3 * j, .5 + .4 * (j % 2)), (.75, .6, .7))
    E, F = _pin((.62, 3.75, 0), 1.0)
    HL = K.empty("hol", (.30, 3.45, 0))
    cyl(K.pbr("b_nsk", (.012, .020, .024), .9), HL, (0, 0, .012), .26, .02, n=90)
    ring(CREAM(), HL, (0, 0, .02), .265, .014)
    r = random.Random(5)
    SS = [ball(glow("b_spk", (1, .76, .36), 2.2), HL, (.21 * math.cos(2.4 * i) * (i / 24) ** .5, .21 * math.sin(2.4 * i) * (i / 24) ** .5, .026), r.uniform(.006, .014)) for i in range(24)]
    MN = ball(glow("b_mn", (1, .84, .52), 1.0), HL, (.08, .06, .030), (.045, .045, .010))
    hl = K.light("POINT", (.30, 3.40, .35), 5, (1, .74, .40), .06)
    BA = [(ball(CREAM(), None, (0, 0, -9), .055), i) for i in range(6)]
    b = prince()
    ST = K.empty("stp", (0, 0, 0))
    for i in range(5):
        a = PI / 2 + 2 * PI * i / 5
        ball(glow("b_st0", (1, .78, .36), .85), ST, (.055 * math.cos(a), 0, .055 * math.sin(a)), (.045, .025, .035), (0, -a, 0))
    ball(glow("b_st0", (1, .78, .36), .85), ST, (0, 0, 0), (.06, .032, .06))
    keylight(1.2, (0, 2.8, 1.3))
    assert SS and MN and hl and E

    def anim(t, lt, u):
        _wave(F, t)
        up = ease(seg(u, .56, .66))
        hit = sum(math.exp(-30 * max(0, u - q)) * (u >= q) for q in (.30, .42, .54))
        bu(T, t, lt, b, lerp(-.72, -.45, up), 3.45, lerp(1.1, .55, up), z=.36 * (1 - up) - .05 * hit, look=(.4, lerp(-.7, -.2, up)), wide=lerp(1.4, 1.1, up) + .3 * hit, brow=lerp(1.0, -.5, up), tilt=lerp(1.05, .06, up) + .10 * hit, arms=(1.6, lerp(1.6, 1.95, up)), blink=lt - 1.2 if hit < .2 else .05)
        for o, i in BA:
            q = (.30, .42, .54, .44, .56, .60)[i]
            f = u - q
            top = Vector((.10, 3.42, 1.02)) if up == 0 else Vector((-.2, 3.4, 1.4))
            if f < 0:
                e = min(1, max(0, 1 + f / .10))
                o.location = Vector((1.6, 5.2, 3.2)).lerp(top, e) if e > 0 else (0, 0, -9)
            else:
                e = min(1, f / .12)
                o.location = top.lerp(Vector((-.1 + .22 * i, 2.98 + .06 * i, .055)), e) + Vector((0, 0, .5 * math.sin(PI * e)))
        k = seg(u, .74, .90)
        ST.location, ST.rotation_euler = (Vector((-.05, 3.18, .98)).lerp(Vector((.30, 3.42, .06)), ease(k)) + Vector((0, 0, .25 * math.sin(PI * k)))) if u > .66 else (0, 0, -9), (.2 + .9 * k, 0, 2 * k)
        dolly(u, (-.05, .75, 1.60), (.35, -.65, 1.15), (.10, 3.6, .55), (.05, 3.8, .93), 27, (.05, -.06))
        return {}
    return anim


def s_photo(S, T):
    """A cellar full to the ceiling with paper towers; a man with rolled sleeves at a copy stand: page, flash, page, flash; behind him the towers flash like a storm cloud; Ziad hands him the pages from a ladder with a lantern."""
    P.air("home47", .85)
    hb(K.pbr("b_kfl", (.42, .24, .10), .4, coat=.4), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    hb(BRICK(), None, (0, 7.2, 1.8), (5, .06, 1.9), bevel=0)
    r = random.Random(7)
    pm = [K.pbr("b_pa%d" % i, c, .9, bump=.05) for i, c in enumerate(((.78, .68, .46), (.70, .60, .39), (.82, .74, .54)))]
    for i in range(20):
        x, y, h = -2.6 + .58 * (i % 10), 5.6 + .8 * (i // 10), r.uniform(1.1, 2.5)
        k = 0
        while k < h:
            d = r.uniform(.05, .11)
            hb(pm[r.randrange(3)], None, (x + r.uniform(-.03, .03), y + r.uniform(-.03, .03), k + d), (.23, .19, d * .97), (0, 0, r.uniform(-.12, .12)), bevel=.004)
            k += 2 * d
    hb(O.WOOD(0), None, (.70, 4.15, .60), (.72, .36, .03), bevel=.01)
    for x in (.05, 1.35):
        for y in (3.85, 4.45):
            cyl(O.WOOD(0), None, (x, y, .29), .03, .58)
    CS, fm = _camera()
    CS.location = (.78, 4.05, .62)
    CS.scale = (.9,) * 3
    PG = [hb(CREAM(), None, (0, 0, -9), (.17, .13, .003), bevel=0) for _ in range(3)]
    f = Z.folk("curator", (0, 0, 0))
    z = B0.ziad((-.92, 3.95, .34))
    hb(O.WOOD(1), None, (-.92, 4.0, .17), (.30, .24, .17), bevel=.012)
    fl = K.light("POINT", (.95, 3.7, 1.7), 0, (1, .88, .66), .2)
    f2 = K.light("POINT", (.6, 5.0, 2.2), 0, (1, .88, .66), .4)
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        p = (t / .62) % 1
        n = int(t / .62)
        c = math.exp(-9 * max(0, p - .55)) if p > .55 else 0
        fl.data.energy, f2.data.energy = 85 * c, 60 * c
        fm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.2 * c
        f.R.location, f.R.rotation_euler = (.95, 4.85, .0), (0, 0, 0)
        q = seg(p, 0, .45)
        f.pose(t, look=(-.3, -.5), wide=.9, brow=.3, nod=.12, blink=.05 if c > .4 else t, a=(.22, -.42, .82 + .05 * math.sin(PI * q)), b=(lerp(-.44, -.20, q), -.42, .82 + .18 * math.sin(PI * q)))
        A_, B_, C_ = Vector((-.30, 3.85, 1.24)), Vector((.74, 4.12, .645)), Vector((1.75, 4.3, .10 + .10 * u))
        PG[0].location, PG[0].rotation_euler = A_.lerp(B_, ease(q)) + Vector((0, 0, .15 * math.sin(PI * q))), (.3 * math.sin(PI * q), .3 * math.sin(PI * q), .1 * math.sin(3 * n))
        PG[1].location, PG[1].rotation_euler = B_.lerp(C_, ease(q)) + Vector((0, -.1, .25 * math.sin(PI * q))), (2 * q, q, 0)
        PG[2].location = C_
        w = math.sin(PI * q)
        zi(T, t, z, (lerp(.40, .56, w), -.14, lerp(1.0, .92, w), .1, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.55, brows=.8, blink=lt - 1.8)
        dolly(u, (-.55, .25, 1.05), (.35, .05, 1.55), (-.05, 4.6, 1.05), (.10, 4.6, 1.08), 26, (.05, -.05))
        return {}
    return anim


def s_pages(S, T):
    """Page after page after page: Burghi is caught in a flood of sheets like in a snow slide, swims, is folded: into a paper hat, a paper fan, a paper crane; he comes up, one page on his face; on it: his own eyes photographed."""
    P.air("home47", 1.2)
    ground((.36, .18, .065), (.30, .15, .05))
    r = random.Random(15)
    pm = [K.pbr("b_pa%d" % i, c, .9, bump=.05) for i, c in enumerate(((.78, .68, .46), (.70, .60, .39), (.82, .74, .54)))]
    SH = []
    for i in range(420):
        a, q = r.uniform(0, 2 * PI), r.random() ** .55
        SH.append((hb(pm[i % 3], None, (0, 0, -9), (.17, .13, .003), bevel=0), 2.7 * q * math.cos(a), 1.5 * q * math.sin(a), r.random(), q, r.uniform(0, 6)))
    b = prince(False)
    HT = K.empty("pht", (0, 0, 0))
    v = np.array([(-.27, -.02, 0), (.27, -.02, 0), (0, -.02, .36), (-.27, .02, 0), (.27, .02, 0), (0, .02, .36), (0, -.14, 0), (0, .14, 0)])
    K.mesh("pht", v, [(0, 6, 2), (6, 1, 2), (3, 5, 7), (7, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], CREAM(), HT)
    v = np.array([(-.33, -.03, -.03), (0, -.17, -.03), (.33, -.03, -.03), (.25, -.03, .10), (0, -.165, .10), (-.25, -.03, .10)])
    K.mesh("phb", v, [(0, 1, 4, 5), (1, 2, 3, 4)], MUST(), HT)
    FC = K.empty("fce", (0, 0, 0))
    hb(CREAM(), FC, (0, 0, 0), (.30, .004, .24), (0, .06, 0), bevel=.001)
    fe = Eyes(FC, (0, -.012, .02), 1.05)
    CR_ = K.empty("crn", (0, 0, 0))
    v2 = np.array([(0, 0, 0), (-.10, 0, .02), (-.22, 0, .16), (-.27, 0, .12), (.14, 0, .14), (-.02, -.26, .10), (-.02, .26, .10), (.05, 0, .05), (-.07, 0, .06)])
    K.mesh("crn", v2, [(1, 2, 8), (2, 3, 8), (0, 4, 7), (8, 5, 7), (8, 6, 7), (0, 1, 8, 7)], CREAM(), CR_)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        for o, x, y, p, q, a in SH:
            h = (1.0 * (1 - q) + .10) * k
            zz = p * h + .05 * math.sin(4 * t + 1.6 * x + a * .3) * k
            f = min(1, max(0, (seg(u, 0, .62) - .7 * p) / .3))
            o.location = Vector((x + 3.2 * (1 - f), 4.2 + y, zz + 1.8 * (1 - f) ** 1.2)) if f > 0 else (0, 0, -9)
            w = .35 * math.sin(5 * t + a) * (1 - .8 * f) + .2 * math.sin(a)
            o.rotation_euler = (w + 3 * (1 - f), .3 * math.cos(a) + 2 * (1 - f), a)
        sw = 1 - seg(u, .60, .70)
        w = math.sin(7 * t) * sw
        x, zz = -.15 + .10 * w, .10 + .42 * k + .05 * math.sin(5 * t)
        g = seg(u, .74, .80)
        bu(T, t, lt, b, x, 3.95, .12 + .2 * w, z=zz, look=(.2 * w, .3), wide=lerp(1.5, 1.0, seg(u, .6, .7)), brow=1.1, tilt=.12 * w, arms=(2.2 + .55 * w, 2.2 - .55 * w), blink=lt - 1.0)
        HT.location, HT.rotation_euler = (x + .02 * w, 3.93, zz + 1.60) if u > .42 else (0, 0, -9), (0, .10 * w + .10, .15)
        e = seg(u, .66, .76)
        FC.location = Vector((x + 1.2 * (1 - e), 3.95 - .42 - .3 * (1 - e), zz + 1.36 + .8 * (1 - e))) if e > 0 else (0, 0, -9)
        FC.rotation_euler = (.05, .6 * (1 - e) + .04 * math.sin(6 * t), .10)
        fe.put(look=(.5 * math.sin(4 * t), 0), wide=1.0 + .4 * g, blink=t, brow=.9)
        CR_.location, CR_.rotation_euler = (.95 + .1 * math.sin(2 * t), 3.7, 1.15 + .10 * math.sin(3 * t)), (0, .1 * math.sin(3 * t), .5)
        dolly(u, (.55, -.25, 1.25), (-.15, -.05, 1.55), (.05, 4.1, .92), (.0, 4.1, 1.12), 27, (-.06, .05))
        return {}
    return anim


def s_years(S, T):
    """The same cellar as a stage in a time lapse, seen in the small window: snow, blossoms, leaves, snow; the towers sink, the stack of finished film cans grows; the man's hair turns from brown to grey; Ziad brings a birthday cake every time: 1 to 10 candles."""
    P.air("home47", 1.1)
    hb(K.pbr("b_kfl", (.42, .24, .10), .4, coat=.4), None, (0, 4, -.03), (5, 4, .03), bevel=0)
    hb(K.pbr("b_kwl", (.24, .30, .15), .8, bump=.2, bscale=20), None, (0, 6.6, 1.8), (5, .06, 1.8), bevel=0)
    hb(GILD(), None, (.15, 6.52, 1.85), (.62, .05, .52), bevel=.02)
    wm = K.pbr("b_wnd", (.10, .16, .13), .3, emit=(.8, .75, .45), es=.35)
    hb(wm, None, (.15, 6.46, 1.85), (.54, .02, .44), bevel=.005)
    for q in (0, 1):
        hb(GILD(), None, (.15, 6.43, 1.85), ((.54, .012, .018), (.018, .012, .44))[q], bevel=0)
    TW = []
    r = random.Random(9)
    for i in range(4):
        E = K.empty("twr", (-1.95 + .52 * i, 5.7, 0))
        n = 22
        L_ = [hb(CREAM() if j % 3 else STONE(), E, (r.uniform(-.02, .02), 0, .05 + .095 * j), (.21, .17, .045), (0, 0, r.uniform(-.1, .1)), bevel=.004) for j in range(n)]
        TW.append(L_)
    CN = [cyl((GILD(), O.BRASS())[i % 2], None, (1.35 + .50 * (i % 2), 5.65, .05 + .095 * (i // 2)), .21, .085, n=70) for i in range(40)]
    FA = [(ball((CREAM(), GREEN(2), MUST())[0], None, (0, 0, -9), (.025, .008, .022)), r.random(), r.random(), r.random()) for _ in range(22)]
    f = Z.folk("clerk1", (0, 0, 0))
    hm = K.pbr("b_hai", (.16, .08, .03), .8, bump=.6, bscale=20)
    CK = K.empty("cak", (0, 0, 0))
    cyl(CREAM(), CK, (0, 0, .06), .20, .12, n=60)
    cyl(S0.TOM(), CK, (0, 0, .125), .205, .02, n=60)
    cyl(GILD(), CK, (0, 0, -.008), .26, .015, n=60)
    CD = []
    for i in range(10):
        a = 2 * PI * i / 10
        E = K.empty("cdl", (.15 * math.cos(a), .15 * math.sin(a), .135), CK)
        cyl(MUST(), E, (0, 0, .045), .010, .09)
        ball(glow("b_cfl", (1, .62, .18), 2.4), E, (0, 0, .11), (.010, .010, .022))
        CD.append(E)
    z = B0.ziad((-.72, 3.55, 0))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        q = 10 * seg(u, .02, .92)
        n = int(q)
        for j, L_ in enumerate(TW):
            for i, o in enumerate(L_):
                o.hide_render = i >= len(L_) * (1 - q / 10) + j % 2
        for i, o in enumerate(CN):
            o.hide_render = i > 4 * q
        se = (q * 1.0) % 1
        c = np.array([(.62, .66, .56), (.40, .48, .16), (.80, .62, .16), (.62, .30, .06), (.62, .66, .56)])
        i = int(se * 4)
        col = c[i] * (1 - (se * 4 % 1)) + c[i + 1] * (se * 4 % 1)
        wm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*[float(v) for v in col], 1)
        for o, a, x, p in FA:
            e = (p + 1.3 * t) % 1
            o.location = (.15 - .5 + 1.0 * x, 6.40, 2.27 - .84 * e)
        g = q / 10
        hm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (lerp(.16, .60, g), lerp(.08, .56, g), lerp(.03, .44, g), 1)
        x, y = .62, 4.45
        f.R.location, f.R.rotation_euler = (x, y, .04 * abs(math.sin(PI * q))), (0, 0, -.25)
        f.pose(t, look=(-.5, -.1), wide=lerp(1.2, .75, g), brow=.6, tilt=.04 * math.sin(3 * t), blink=t, a=(.24, -.34, .74), b=(-.24, -.34, .74))
        for i, E in enumerate(CD):
            E.scale = (1, 1, 1) if i <= n else (.001,) * 3
        h = .06 * abs(math.sin(PI * q))
        zi(T, t, z, (.42, -.30, .98 + h, .1, .2), (.10, -.42, .98 + h, .1, .2), 1, yaw=.55, brows=.9, blink=lt - 1.3)
        CK.location = (-.72 + .30, 3.55 - .46, .93 + h)
        dolly(u, (.45, .05, 1.35), (-.25, .25, 1.45), (.05, 4.6, 1.10), (.05, 4.6, 1.12), 26, (.05, -.05))
        return {}
    return anim


def s_knight(S, T):
    """A real accolade: the palace, all guests; the man kneels on a red cushion, Burghi lays the spanner on his shoulder, left, right, sets his own crown on his head, too big, it slides over his eyes; paper sheets rain like petals."""
    palace(1.05, True)
    gs = Guests(22, 101)
    f = Z.folk("curator", (0, 0, 0))
    b = prince(True)
    SP = K.empty("spn", (0, 0, 0))
    hb(IRON(), SP, (0, 0, .30), (.024, .013, .30), bevel=.008)
    for q in (-1, 1):
        hb(IRON(), SP, (q * .048, 0, .63), (.017, .013, .055), (0, q * .3, 0), bevel=.005)
    C2 = K.empty("cr2", (0, 0, 0))
    crown(C2, .95)
    cu = cushion()
    r = random.Random(6)
    SH = [(hb((CREAM(), MUST(), CREAM(), S0.TOM())[i % 4], None, (0, 0, -9), (.07, .05, .002), bevel=0), r.uniform(-2.4, 2.4), r.uniform(3.2, 5.6), r.random()) for i in range(60)]
    sh = Shoe()
    cyl(MARB(1), None, (1.65, 4.6, .40), .20, .80, n=60)
    spot(None, (.42, 3.95, 0), .75, .028)
    keylight(1.25, (0, 2.8, 1.3))

    def anim(t, lt, u):
        gs.put(t, 1.2 * seg(u, .6, .7) + .2, wide=1.4)
        for o, x, y, p in SH:
            e = (p + .22 * t) % 1
            o.location, o.rotation_euler = (x + .2 * math.sin(4 * t + 9 * p), y, 2.7 * (1 - e)) if u > .55 else (0, 0, -9), (2 * math.sin(3 * t + p), 2 * math.cos(3 * t + p), p)
        cu.location, cu.scale = (.45, 3.95, .06), (1.1,) * 3
        k = seg(u, .56, .68)
        dr = seg(u, .74, .80)
        f.R.location, f.R.rotation_euler = (.45, 4.05, .0), (0, 0, -.55)
        f.pose(t, look=(-.4, .5), wide=lerp(1.2, 1.5, k), brow=1.0, nod=lerp(.12, 0, k), talk=.4 * dr, blink=lt - 1.1, a=(.20, -.34, .62), b=(-.20, -.34, .62))
        l_, r_ = math.sin(PI * seg(u, .16, .32)), math.sin(PI * seg(u, .34, .50))
        tp = Vector((.45 - .24, 3.95, 1.02)) if u < .33 else Vector((.45 + .26, 3.95, 1.02))
        kk = max(l_, r_)
        h = Vector((-.28, 3.30, 1.10 + .25 * (1 - kk)))
        d = (tp - h)
        SP.location = h
        SP.rotation_euler = Vector((lerp(-.1, d.x, kk), lerp(.05, d.y, kk), lerp(1., d.z, kk))).normalized().to_track_quat("Z", "Y").to_euler() if k == 0 else (0, 0, 0)
        if k > 0:
            SP.location, SP.rotation_euler = (-1.25, 3.2, .04), (PI / 2, 0, 1.)
        bu(T, t, lt, b, -.70, 3.55, .75, look=(.6, -.1), wide=1.0, brow=lerp(.1, .8, k), tilt=.06 * kk, nod=.05, arms=(1.8, lerp(2.2, 2.55, k) - .2 * dr), blink=lt - 2.)
        C2.location = Vector((-.32, 3.3, 1.55)).lerp(Vector((.45, 4.03, 1.36)), ease(k)) + Vector((0, 0, .25 * math.sin(PI * k) - .20 * dr)) if u > .54 else (0, 0, -9)
        C2.rotation_euler = (0, .12 * dr, 0)
        sh.put((1.65, 4.6, .80), (0, 0, -.6), 1.0, (3 * t) % 7)
        dolly(u, (.45, -.25, 1.05), (-.15, -.35, 1.45), (.10, 4.0, .98), (.10, 4.0, 1.02), 27, (.05, -.05))
        return {}
    return anim
