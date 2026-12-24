"""FILM 37, scene 14: the grandmother.

Lines: 0 Z this grandmother has been to all the concerts! | 1 B all of them?! and how many are they? | 2 Z four. at the first she was a bride... and today her granddaughter is with her | 3 B so she counts her life in cicadas! | 4 Z and after a few weeks... the street fell silent | 5 B Zuzu? where is Zuzu? | 6 Z he sang everything he had, Burghi... then he slept | 7 B I don't like this ending | 8 Z because it isn't an ending! look at this branch"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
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
    import band as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from band import Zeez, home, key, lawn
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_granny)), dict(t0=w(1) - .3, f=live(s_howmany)), dict(t0=w(2) - .3, f=live(s_four)), dict(t0=w(3) - .3, f=live(s_counts)),
            dict(t0=w(4) - .3, f=live(s_silent)), dict(t0=w(5) - .3, f=live(s_where)), dict(t0=w(6) - .3, f=live(s_slept)), dict(t0=w(7) - .3, f=live(s_ending)),
            dict(t0=w(8) - .3, f=live(s_branch))]


def porch(look="eve37", k=1., lamp=1., seed=1):
    """The grandmother's porch, seen from the garden side: planks, a green wall with a lit window and a door, a rail at the right, creepers, a hanging lamp."""
    P.air(look, k)
    for i in range(14):
        box(mat("n_pk%d" % (i % 3), ((.40, .24, .11), (.46, .28, .13), (.35, .20, .09))[i % 3], .7, bump=.35, bscale=8, coat=.2), None, (0, .55 + .30 * i, -.04), (9.4, .29, .08), bevel=.010)
    for i in range(16):
        box(mat("n_wl%d" % (i % 2), ((.065, .22, .145), (.075, .25, .165))[i % 2], .7, bump=.2, bscale=20), None, (0, 4.55 - .012 * (i % 2), .16 + .30 * i), (9.4, .10, .295), bevel=.016)
    wn = glow("n_wnp", (1, .60, .22), .75 * lamp)
    for x in (-2.5, 2.6):
        box(wn, None, (x, 4.48, 1.55), (1.10, .04, 1.15), bevel=0)
        for q in (-.60, 0, .60):
            box(R.CREAM(), None, (x + q, 4.45, 1.55), (.075, .08, 1.36), bevel=.008)
        for q in (-.64, 0, .64):
            box(R.CREAM(), None, (x, 4.45, 1.55 + q), (1.28, .08, .075), bevel=.008)
    box(mat("n_dr", (.40, .115, .035), .5, coat=.4, bump=.2, bscale=9), None, (.25, 4.47, 1.05), (.95, .08, 2.1), bevel=.012)
    for z in (.62, 1.42):
        box(mat("n_dr2", (.30, .080, .025), .5, coat=.4), None, (.25, 4.42, z), (.66, .03, .62), bevel=.02)
    ball(R.GOLD(), None, (.60, 4.38, 1.0), (.040,) * 3)
    lp = glow("n_pl", (1, .66, .28), 3. * lamp)
    ball(lp, None, (-1.05, 3.6, 2.55), (.13,) * 3)
    K.tube("lpc", [(-1.05, 3.6, 2.65), (-1.05, 3.6, 3.4)], .010, R.IRON(), None)
    if lamp > .05:
        K.light("POINT", (-1.05, 3.3, 2.45), 85 * lamp, (1, .72, .38), .14)
    R.leaves([(-4.0, 3.9, 2.6, .55), (-3.7, 4.0, 1.7, .4), (-4.1, 3.9, .8, .4), (4.0, 3.9, 2.5, .55), (3.9, 4.0, 1.4, .4)], 620, .16, seed, (.060, .18, .035), (.22, .34, .055))
    for x in (-3.4, 3.5):
        V.lathe("ptr", [(0, 0), (.17, 0), (.24, .34), (.26, .36), (.23, .36), (.18, .05), (0, .04)], R.TERRA(), None, n=50).location = (x, 2.7, 0)
        R.leaves([(x, 2.7, .66, .30)], 150, .20, seed + 10 + int(x), (.065, .20, .035), (.26, .40, .055), 0, .3)
    K.light("AREA", (1.4, -1.2, 2.8), 80 * k, (1, .84, .58), 1.8, (0, 2.5, .9)).visible_glossy = False
    K.light("AREA", (-3.4, .2, 1.8), 28 * k, (.55, 1, .75), 1.2, (0, 2.5, .9)).visible_glossy = False


def rail(y=1.35, x0=-4.2, x1=4.2, h=.78):
    for z in (.12, h):
        box(R.CREAM(), None, ((x0 + x1) / 2, y, z), (x1 - x0, .085, .070), bevel=.012)
    n = int((x1 - x0) / .30)
    for i in range(n + 1):
        box(R.CREAM(), None, (x0 + (x1 - x0) * i / n, y, h / 2 + .06), (.050, .050, h - .1), bevel=.006)


class Rocker:
    """The rocking chair with the grandmother, a moss blanket on her knees. pose(t, k, **folk)"""

    def __init__(self, loc, rot=0., old=True):
        E = self.E = K.empty("rkr", loc)
        self.r = rot
        w = O.WOOD(1)
        for q in (-1, 1):
            K.tube("rkr", [(q * .34, -.62, .14), (q * .34, -.25, .03), (q * .34, .15, .025), (q * .34, .55, .10), (q * .34, .75, .19)], .028, w, E)
            for y, z in ((-.30, .60), (.30, 1.62)):
                K.tube("rkl", [(q * .34, y, .04), (q * (.34 + .02 * (z > 1)), y + .16 * (z > 1), z)], .026, w, E)
            K.tube("rka", [(q * .36, -.36, .62), (q * .37, .0, .64), (q * .35, .36, .62)], .032, w, E)
        box(w, E, (0, 0, .42), (.72, .66, .05), bevel=.015)
        for i in range(5):
            box(w, E, (-.24 + .12 * i, .42, 1.02), (.055, .025, 1.05), (-.15, 0, 0), .008)
        box(w, E, (0, .50, 1.60), (.76, .045, .13), (-.15, 0, 0), .02)
        self.f = R.granny() if old else None
        self.f.R.parent = E
        self.f.R.location = (0, .10, .02)
        m = mat("n_blk2", (.52, .20, .035), .95, bump=.8, bscale=40, col2=(.12, .22, .07), cscale=2.5)
        ball(m, E, (0, -.20, .38), (.36, .40, .26))
        ball(m, E, (0, -.50, .22), (.33, .16, .24))

    def pose(self, t, k=1., **kw):
        self.E.rotation_euler = (.07 * k * math.sin(1.7 * t), 0, self.r)
        self.f.pose(t, **kw)


def picture(S_, y, par, loc, sz=(.30, .24)):
    """One picture of the album, painted with solid things: a tree, small singers on it, one small person. S_ = her age step 0..3."""
    E = K.empty("pct", loc, par)
    w, h = sz
    box(R.CREAM(), E, (0, 0, 0), (w, h, .006), bevel=0)
    sk = ((.80, .50, .16), (.62, .50, .20), (.30, .46, .30), (.16, .36, .30))[S_]
    box(mat("n_ph%d" % S_, sk, .6), E, (0, .008, .004), (w * .88, h * .72, .004), bevel=0)
    box(mat("n_phg", (.10, .22, .05), .8), E, (0, -h * .27, .007), (w * .88, h * .18, .004), bevel=0)
    box(mat("n_pht", (.20, .10, .04), .8), E, (w * .24, -.02, .009), (.022, h * .42, .004), bevel=0)
    ball(mat("n_phl", (.14, .30, .05), .8), E, (w * .24, h * .22, .010), (.058, .045, .006))
    for i in range(5):
        ball(mat("n_phc", (.70, .10, .02), .5), E, (w * .24 + .040 * math.cos(1.3 * i), h * .22 + .028 * math.sin(1.3 * i), .017), (.007, .010, .004))
    x = -w * .16
    s = (.95, 1., 1.05, 1.)[S_]
    dr = ((.94, .88, .70), (.72, .20, .04), (.09, .30, .20), (.10, .20, .085))[S_]
    hr = ((.05, .03, .02), (.05, .03, .02), (.26, .22, .16), (.62, .59, .50))[S_]
    K.prim("cone", "php", mat("n_pd%d" % S_, dr, .7), E, loc=(x, -.030 * s, .012), rot=(-PI / 2, 0, 0), scale=(1, .25, 1), radius1=.038 * s, radius2=.010, depth=.085 * s, vertices=24)
    ball(mat("n_phs", (.50, .28, .16), .7), E, (x, .030 * s, .014), (.021, .023, .008))
    ball(mat("n_hr%d" % S_, hr, .8), E, (x, .044 * s, .012), (.024, .017, .008))
    if S_ == 0:                                                                  # the bride's veil and flowers
        ball(mat("n_phv", (.96, .92, .78), .8), E, (x - .012, .020, .010), (.034, .046, .004))
        ball(mat("n_phf", (.88, .42, .05), .6), E, (x + .02, -.020, .022), (.012, .012, .006))
    if S_ == 2:                                                                  # her child beside her
        ball(mat("n_phk", (.80, .42, .05), .7), E, (x + .055, -.045, .014), (.016, .030, .006))
        ball(mat("n_phs", (.50, .28, .16), .7), E, (x + .055, -.010, .015), (.014, .015, .007))
    if S_ == 3:
        ball(mat("n_phk", (.80, .42, .05), .7), E, (x + .055, -.045, .014), (.018, .032, .006))
        ball(mat("n_phs", (.50, .28, .16), .7), E, (x + .055, -.006, .015), (.015, .016, .007))
    return E


def s_granny(S, T):
    """This grandmother has been to all the concerts: a porch in the evening glow; she rocks, a singer sits on her finger; Ziad shows her to us with an open hand."""
    porch(seed=1)
    c = Rocker((.75, 2.75, 0), -.25)
    q = Zeez("adult", .30)
    z = R.ziad((-.85, 2.45, 0), .30)

    def anim(t, lt, u):
        c.pose(t, 1., look=(-.4, -.1), wide=.3, brow=.2, nod=.04, tilt=.05 * math.sin(1.7 * t), a=(.42, -.38, .95), b=(-.36, -.44, .90), blink=lt - 1.4)
        q.pose(t, (.27, 2.36, .99 + .012 * math.sin(1.7 * t)), .2, stand=1., wide=.8, sing=.8, look=(.6, .3), blink=lt - 2.)
        zi(T, t, z, (.55, -.22, 1.12, .9, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.30, brows=.6, blink=lt - 1.6)
        dolly(u, (.60, -1.25, 1.25), (-.05, -1.0, 1.30), (.05, 2.7, 1.12), (.08, 2.7, 1.12), 22, (.04, -.04))
        return {}
    return anim


def s_howmany(S, T):
    """All of them? Burghi pulls up a stool, counts his claws... kneels before her; the granddaughter peeks from behind the chair and gives him the thick album."""
    porch(seed=2)
    c = Rocker((.95, 2.85, 0), -.35)
    g = R.girl((1.85, 2.55, 0), -.4)
    b = R.burghi()
    al = K.empty("alb", (0, 0, 0))
    box(mat("n_alb", (.30, .085, .030), .5, coat=.4, bump=.3, bscale=30), al, (0, 0, 0), (.44, .34, .07), bevel=.012)
    box(R.CREAM(), al, (.012, 0, 0), (.42, .315, .052), bevel=0)
    ball(R.GOLD(), al, (0, 0, .034), (.05, .05, .008))

    def anim(t, lt, u):
        k = ease(seg(u, .35, .75))
        c.pose(t, .8, look=(-.6, -.2), wide=.3, brow=.3, nod=.08, a=(.40, -.40, .80), b=(-.40, -.44, .82), blink=lt - 1.1)
        g.pose(t, look=(-.6, .2), wide=.4, brow=.4, a=(.30, -.42, .85 + .1 * k), b=(-.30, -.42, .85 + .1 * k), blink=lt - 1.9, bob=.02 * math.sin(6 * t))
        al.location = (lerp(1.55, -.20, k), lerp(2.20, 1.72, k), .60 + .04 * math.sin(PI * k))
        al.rotation_euler = (.55, 0, lerp(-.4, .3, k))
        bu(T, t, lt, b, -.75, 2.20, .55, z=.02, look=(.8, .1 - .4 * k), wide=1.3, brow=.8, tilt=.07 * math.sin(3 * t), arms=(1.3, 1.3 + .2 * k), blink=lt - 2.2)
        dolly(u, (-.45, -1.15, 1.15), (.25, -1.05, 1.20), (.15, 2.6, .98), (.20, 2.6, .98), 22, (-.05, .05))
        return {}
    return anim


def s_four(S, T):
    """Four: the album open on the porch table, seen from above: a bride; a mother... four pictures, four springs; under each a real empty suit lies as a keepsake; a finger of light goes from one to the next."""
    porch(seed=3)
    R.bench((0, 2.45, 0), 2.3, 1.25, .62)
    A_ = K.empty("alb", (0, 2.40, .64))
    A_.rotation_euler = (.16, 0, 0)
    box(mat("n_alb", (.30, .085, .030), .5, coat=.4, bump=.3, bscale=30), A_, (0, 0, .005), (1.72, .84, .02), bevel=.008)
    for q in (-1, 1):
        for i in range(4):
            box(mat("n_pg", (.56, .40, .20), .9, bump=.2, bscale=40), A_, (q * (.415 - .004 * i), 0, .022 + .006 * i), (.80, .78, .005), (0, q * .012, 0), 0)
    K_ = []
    for i, x in enumerate((-.62, -.215, .215, .62)):
        P_ = picture(i, 0, A_, (x, .10, .055), (.36, .30))
        n = U.number(str((1970, 1987, 2004, 2021)[i]), .085, mat("n_ink3", (.030, .09, .060), .6), A_, (x, -.13, .055), ext=.003)
        n.data.bevel_depth = .0004
        n.rotation_euler = (0, 0, 0)
        h = Zeez("husk", .125, detail=0)
        h.E.parent = A_
        h.pose(0, (x, -.27, .055), .4 * (i - 1.5))
        K_.append((P_, x))
    sp = K.light("SPOT", (0, 1.7, 2.2), 60, (1, .84, .52), .03, (0, 2.4, .7), angle=15, blend=.5)
    c = Rocker((1.75, 3.35, 0), -.55)
    g = R.girl((-1.45, 3.35, 0), .35)

    def anim(t, lt, u):
        i = min(3., 4 * seg(u, .04, .96))
        x = lerp(-.62, .62, ease(seg(u, .06, .90)))
        sp.rotation_euler = (Vector((x, 2.42, .72)) - sp.location).to_track_quat("-Z", "Y").to_euler()
        for j, (P_, px) in enumerate(K_):
            d = max(0, 1 - abs(px - x) / .22)
            P_.location.z = .055 + .05 * d
            P_.rotation_euler = (.12 * d, 0, .03 * (j - 1.5))
        c.pose(t, .6, look=(-.7, -.6), wide=.2, brow=.3, nod=.12, a=(.40, -.40, .80), b=(-.40, -.44, .82), blink=lt - 1.7)
        g.pose(t, look=(.5, -.7), wide=.4, brow=.4, nod=.15, a=(.30, -.40, .80), b=(-.30, -.40, .80), blink=lt - 2.4)
        dolly(u, (-.40, .55, 1.95), (.35, .45, 1.95), (-.22, 2.42, .72), (.22, 2.42, .72), 25, (.03, -.03))
        return {}
    return anim


def s_counts(S, T):
    """She counts her life in cicadas: on the wall four frames like four rings; Burghi with a finger on each, then on the empty fifth nail beside them; the old one laughs without a sound; the girl points to herself."""
    porch(seed=4)
    for i in range(5):
        x = -1.10 + .52 * i
        E = K.empty("frm", (x, 4.36, 2.62 + .05 * (i % 2)))
        if i < 4:
            for a, b_, w_, h_ in ((0, .19, .44, .04), (0, -.19, .44, .04), (.20, 0, .04, .40), (-.20, 0, .04, .40)):
                box(R.GOLD(), E, (a, -.02, b_), (w_, .04, h_), bevel=.006)
            p = picture(i, 0, E, (0, -.012, 0), (.38, .36))
            p.rotation_euler = (PI / 2, 0, 0)
        else:
            cyl(R.IRON(), E, (0, -.05, .1), .012, .10, (PI / 2, 0, 0), bevel=0)
    c = Rocker((1.15, 2.95, 0), -.35)
    g = R.girl((1.95, 2.45, 0), -.45)
    b = R.burghi()
    st = box(O.WOOD(1), None, (-.45, 3.4, .22), (.55, .45, .44), bevel=.02)

    def anim(t, lt, u):
        k = seg(u, .05, .75)
        bu(T, t, lt, b, -.45 + .15 * k, 3.35, .25 + .4 * ease(seg(u, .72, .88)), z=.46 + .02 * abs(math.sin(8 * t)), look=(lerp(-.6, .5, k), .7 - 1.0 * seg(u, .75, .85)), wide=1.2, brow=.7, tilt=.06, arms=(1.3, 2.1 + .1 * math.sin(8 * t)), blink=lt - 1.3)
        c.pose(t, 1.2, look=(-.6, .3), wide=.0, brow=.5, nod=-.06, talk=0, a=(.40, -.40, .80), b=(-.40, -.44, .82), blink=.08 if u > .75 else lt - 1.)
        w = ease(seg(u, .70, .85))
        g.pose(t, look=(-.6, .4), wide=.5, brow=.6, a=(.30, -.42, .85), b=(lerp(-.32, -.05, w), -.36, lerp(.70, .95, w)), blink=lt - 1.8, bob=.03 * w * abs(math.sin(7 * t)))
        dolly(u, (.55, -1.25, 1.55), (.05, -1.20, 1.65), (.10, 3.2, 1.48), (.12, 3.2, 1.52), 22, (.05, -.05))
        return {}
    return anim


def s_silent(S, T):
    """After a few weeks the street fell silent: the camera rises off the street in the pale morning; lamps go out one after the other, the last note sinks to the grass; empty suits on the fence; Ziad stands still, his hat... scarf in his hand."""
    P.air("gol37", .92)
    R.lawn("gol37", .95, (), 91, 24000)
    for i, (x, y) in enumerate(((-5.6, 9.8), (0, 10.8), (5.6, 9.8))):
        R.home((x, y, 0), 1.05, -.03 * x, i, .10)
    R.oak((-3.4, 6.6, 0), 6.2, .42, 51, 1., 2400, (.075, .16, .035), (.32, .32, .055))
    R.oak((3.6, 6.9, 0), 6.0, .42, 52, 1., 2400, (.075, .16, .035), (.32, .32, .055))
    R.fence(-6, 6, 4.2, .75)
    LM = [(glow("n_ll%d" % i, (1, .70, .30), 3), i) for i in range(9)]
    for m, i in LM:
        ball(m, None, (-3.2 + .8 * i, 5.6, 2.9 - .32 * math.sin(PI * i / 8)), (.055,) * 3)
    K.tube("wre", [(-3.4 + .4 * i, 5.6, 2.96 - .32 * math.sin(PI * i / 17)) for i in range(18)], .008, R.IRON(), None)
    H_ = [Zeez("husk", .20, detail=0) for _ in range(7)]
    for i, h in enumerate(H_):
        h.pose(0, (-2.4 + .8 * i + .1 * (i % 2), 4.13, .40 + .08 * (i % 3)), PI + .1 * (i % 3 - 1), climb=1.)
    N = R.notes(3, 3)
    z = R.ziad((-.35, 2.35, 0), .20)
    key(.9, (0, 2.2, 1.))
    FL = K.empty("fal", (0, 0, 0))

    def anim(t, lt, u):
        for m, i in LM:
            OK.ES(m, .05 + 3 * (1 - seg(u, .10 + .07 * i, .16 + .07 * i)))
        N(t * .4, (.9, 3.2, 1.6 - 1.2 * u), .8 * (1 - seg(u, .5, .8)), .8, .5, .15)
        zi(T, t, z, RL, RR, 0, yaw=.25 * math.sin(.5 * t), pitch=.10 * seg(u, .4, .6), brows=-.2, blink=lt - 2.2)
        dolly(ease(u), (.45, -.85, 1.15), (.10, -2.4, 1.75), (.0, 3.0, 1.20), (.05, 4.4, 1.35), 21, (.03, -.02))
        return {}
    return anim


def s_where(S, T):
    """Zuzu? Where is Zuzu? Burghi looks under a leaf, into a flower pot, behind the microphone; on the stool of the star lies only the little bow tie."""
    porch("eve37", .95, .8, seed=6)
    st = cyl(O.WOOD(1), None, (.85, 2.45, .24), .24, .48, bevel=.02)
    U.mic((1.25, 2.55, 0), .85, .9)
    SF = mat("n_bow2", (.86, .42, .035), .5, coat=.5)
    for s in (-1, 1):
        ball(SF, None, (.85 + s * .07, 2.36, .515), (.070, .035, .045), (0, s * .3, 0))
    ball(SF, None, (.85, 2.35, .515), (.026,) * 3)
    K.light("SPOT", (.85, 1.9, 3.0), 60, (1, .82, .50), .04, (.85, 2.45, .4), angle=17, blend=.5)
    b = R.burghi()

    def anim(t, lt, u):
        a = [ease(seg(u, .26, .36)), ease(seg(u, .56, .68))]
        x = -1.35 + .75 * a[0] + .45 * a[1]
        bu(T, t, lt, b, x, 2.25, lerp(-.6, .55, a[0]), z=.02 + .04 * abs(math.sin(8 * t)) * (0 < a[0] < 1 or 0 < a[1] < 1), look=(lerp(-.7, .7, a[0]), -.5 * (1 - a[1]) - .3 * a[1]), wide=1.0 + .2 * a[1], brow=.9, nod=.12 * a[1], tilt=.10 * math.sin(2 * t) * (1 - a[1]), arms=(lerp(1.5, .8, a[1]), lerp(1.5, .8, a[1])), blink=lt - 1.9)
        dolly(u, (-.55, -.95, 1.15), (.25, -.60, 1.12), (-.35, 2.4, .85), (.28, 2.4, .78), 23, (-.03, .03))
        return {}
    return anim


def s_slept(S, T):
    """He sang everything he had, then he slept: a big curled leaf in the light of the last sun; Zuzu in it as in a hammock, wings as a blanket, eyes closed; Ziad lays down the microphone beside him; a leaf sinks."""
    P.air("gol37", .92)
    R.lawn("gol37", .95, (), 95, 26000)
    R.oak((1.9, 5.2, 0), 5.4, .46, 54, 1.1, 2600, (.085, .16, .030), (.44, .32, .05))
    R.home((-4.4, 9.8, 0), 1.0, .2, 1, .5)
    m = mat("n_lfb", (.42, .36, .05), .55, coat=.4, bump=.4, bscale=7, col2=(.56, .30, .04), cscale=2)
    n, p = 40, 22
    a, w_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, p))
    hw = .46 * np.sin(PI * a ** .8) ** .8
    V_ = np.stack([.62 + (a - .5) * 1.75, 2.15 + w_ * hw, .10 + .34 * (w_ * hw / .46) ** 2 + .30 * (2 * a - 1) ** 2], -1)
    K.mesh("lfb", V_.reshape(-1, 3), OK.grid(n, p), m).modifiers.new("t", "SOLIDIFY").thickness = .015
    K.tube("lfv", [(.62 + (f - .5) * 1.75, 2.15, .115 + .30 * (2 * f - 1) ** 2) for f in np.linspace(0, 1.12, 14)], .016, mat("n_lfv", (.60, .42, .08), .6), None, [1.4] + [1] * 12 + [.6])
    q = Zeez("adult", .80, eye=(.040, .055, .038))
    for p, l in q.ey:                                                           # asleep: the lids are one skin with the head, only a line is left
        p.scale = (.001,) * 3
        l.hide_render = True
        K.tube("lsh", [(.088 * math.sin(a), -.100 * math.cos(a) * .98, -.030 - .022 * math.cos(1.5 * a)) for a in np.linspace(-1.5, 1.5, 11)], .008, mat("n_lsh", (.80, .27, .022), .4), l.parent, [.5] + [1] * 9 + [.5])
    z = R.ziad((-.70, 2.25, 0), .55)
    K.light("SUN", (-5, -1, 2.2), 2.0, (1, .66, .32), .04, (0, 2.5, .5))
    key(.8, (0, 2.1, .8))
    fl = R.leaves([(0, 0, 0, .001)], 1, .20, 60, (.42, .30, .04), (.56, .36, .05), 0, .1)

    def anim(t, lt, u):
        q.pose(t, (.66, 2.12, .16), PI / 2 + .25 - PI, wide=-.6, blink=.08, nod=.10, tilt=.10)
        q.E.rotation_euler.x += .02 * math.sin(1.2 * t)
        k = ease(seg(u, .15, .45))
        zi(T, t, z, (lerp(.40, .54, k), -.32, lerp(1.10, .92, k), .3, .1), (-.38, -.22, 1.05, .9, 0), k, yaw=.35, pitch=.18, lean=.10 * k, brows=-.1, blink=lt - 1.8)
        f = seg(u, .2, .95)
        fl.location = (1.1 - .5 * f + .16 * math.sin(6 * f), 1.75, 2.1 - 1.9 * f)
        fl.rotation_euler = (.8 * math.sin(5 * f), .8 * math.cos(6 * f), 2 * f)
        dolly(u, (.55, -.95, 1.30), (.25, -.50, 1.15), (.05, 2.2, .82), (.15, 2.2, .78), 23, (.03, -.02))
        return {}
    return anim


def s_ending(S, T):
    """I don't like this ending: Burghi alone on the porch step takes the gold jacket's bow... headphones off, holds them; one empty suit on the rail beside him; behind him the rocking chair rocks empty."""
    porch("eve37", .85, .6, seed=8)
    rail(1.95, .35, 4.2)
    b = R.burghi(phones=False)
    h = Zeez("husk", .34)
    ph = K.empty("phn", (0, 0, 0))
    K.tube("phn", [(.17 * math.cos(a), 0, .17 * math.sin(a)) for a in np.linspace(0, PI, 12)], .016, R.IRON(), ph)
    for s in (-1, 1):
        cyl(R.SAFF(), ph, (s * .17, 0, 0), .060, .05, (0, PI / 2, 0), bevel=.01)
    g = K.empty("dmy", (0, 0, 0))

    def anim(t, lt, u):
        h.pose(t, (.85, 1.92, .82), .2 + .03 * math.sin(2 * t))
        s = ease(seg(u, .1, .35))
        bu(T, t, lt, b, -.40, 2.0, .20, z=-.02 * s, look=(.5 * (1 - s) + .1, -.4 - .4 * s), wide=.35, brow=.9, nod=.10 + .08 * s, tilt=.06, arms=(1.0, 1.05), blink=lt - 1.4)
        ph.location, ph.rotation_euler = (-.38, 1.56, .55), (.7, .05 * math.sin(2 * t), .1)
        dolly(u, (.45, -.95, 1.10), (.10, -.45, 1.08), (.05, 2.1, .88), (.02, 2.1, .88), 23, (.03, -.03))
        return {}
    return anim


def s_branch(S, T):
    """It isn't an ending! Look at this branch: Ziad bends a thin twig of the oak down into the light: along its bark a row of tiny slits like stitches, in each a row of ivory eggs like rice; a big magnifier makes them glow."""
    P.air("sum37", 1.)
    R.lawn("sum37", 1., (), 97, 20000)
    R.oak((3.0, 6.0, 0), 5.6, .44, 56)
    R.home((-4.6, 9.8, 0), 1.0, .2, 1, 0)
    key(.7, (0, 2.0, 1.2))
    bk = R.bark()
    K.tube("twg", [(3.4, 2.9, 2.05), (2.0, 2.35, 1.72), (.8, 2.05, 1.45), (-.05, 1.95, 1.40)], .075, bk, None, [1.5, 1.2, 1., .5])
    R.leaves([(2.3, 2.6, 2.05, .3), (1.2, 2.25, 1.75, .12), (.0, 2.0, 1.42, .10), (3.0, 2.8, 1.75, .3)], 60, .26, 9, (.070, .20, .035), (.26, .40, .055), 0, .3)
    M_ = K.empty("mgl", (.88, 1.80, 1.36))
    ring(R.GOLD(), M_, (0, 0, 0), .44, .034, (PI / 2, 0, 0))
    K.tube("mgh", [(.30, 0, -.32), (.62, -.05, -.74)], .034, O.WOOD(1), M_, [1, 1.3])
    cyl(mat("n_bk2", (.20, .115, .055), .95, bump=1., bscale=9), M_, (0, .09, 0), .43, .06, (PI / 2, 0, 0), bevel=0)
    eg = mat("n_egg", (.94, .84, .60), .3, coat=.7, emit=(1, .80, .46), es=.10)
    dk = mat("n_slt", (.050, .022, .010), .95)
    EG = []
    for i in range(3):
        for s in (-1, 1):
            x0, z0 = s * .15, .22 - .21 * i
            ball(dk, M_, (x0, .058, z0), (.135, .020, .055), (0, s * .35, 0))
            for j in range(6):
                EG.append(ball(eg, M_, (x0 - .085 + .034 * j, .030, z0 - s * .35 * (-.085 + .034 * j)), (.0135, .014, .040), (0, s * .35 + .25, 0)))
    z = R.ziad((-.72, 2.15, 0), .35)

    def anim(t, lt, u):
        k = ease(seg(u, .2, .45))
        M_.scale = (lerp(.02, 1, k),) * 3
        for i, o in enumerate(EG):
            o.location.y = .030 - .006 * abs(math.sin(3 * t + i))
        zi(T, t, z, (.52, -.30, 1.38, .4, .1), (-.42, -.34, 1.10, .9, .2), ease(seg(u, .04, .2)), yaw=.32, tilt=.05, brows=.9, blink=lt - 1.6)
        dolly(u, (-.35, -1.0, 1.35), (.25, -.45, 1.38), (.0, 2.0, 1.30), (.22, 2.0, 1.34), 23, (-.04, .04))
        return {}
    return anim
