"""FILM 37, scene 7: the dressing room.

Lines: 0 B Zuzu! where are you climbing to? the stage is here! | 1 Z leave it, Burghi. it is going to the dressing room | 2 B its back is splitting! a doctor! I want a doctor! | 3 Z don't be afraid! it takes off the last of its old suits | 4 B it came out soft... the colour of milk! | 5 Z and its wings are like a wet umbrella... watch how they open! | 6 B that's more beautiful than my golden jacket! | 7 Z and before noon its body gets dark and hard | 8 B and this empty suit? I'll sell it to the fans! | 9 Z you have millions of them, Burghi!"""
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
SOURCES = [(3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_climb)), dict(t0=w(1) - .3, f=live(s_room)), dict(t0=w(2) - .3, f=live(s_split)), dict(t0=w(3) - .3, f=live(s_oldsuit)),
            dict(t0=w(4) - .3, f=live(s_milk)), dict(t0=w(5) - .3, f=live(s_wings)), dict(t0=w(6) - .3, f=live(s_jacket)), dict(t0=w(7) - .3, f=live(s_dark)),
            dict(t0=w(8) - .3, f=live(s_suit)), dict(t0=w(9) - .3, f=live(s_million))]


def trunk(x=0., y=3.2, r=1.05, look="nit37", k=.95, seed=1, n=9000, lit=.7, h=6.2):
    """One huge trunk, as wide as a room; the lawn and the street behind."""
    P.air(look, k)
    a, z = np.meshgrid(np.linspace(0, 2 * PI, 330), np.linspace(-.05, 1, 260))
    f = np.exp(-np.clip(z, 0, 1) * 11)
    R0 = r * (1 - .16 * z) * (1 + .55 * f * (1 + .5 * np.sin(5 * a + seed)))
    g = np.abs(np.sin(13 * a + 2.2 * np.sin(5 * z + 2 * a) + 1.4 * CO.noise(a * 2 % 13, z * 9, 3)))
    R0 = R0 + .075 * r * (g ** .5 - .6) + .030 * CO.noise(a * 9 % 57, z * 30, 3)
    K.mesh("trk", np.stack([x + R0 * np.cos(a), y + R0 * np.sin(a), z * h], -1).reshape(-1, 3), OK.grid(330, 260), R.bark())
    K.mesh("lwn", [(-70, -8, -.012), (70, -8, -.012), (70, 90, -.012), (-70, 90, -.012)], [(0, 1, 2, 3)], mat("n_erd", (.050, .070, .022), .95, bump=.7, bscale=24))
    if n:
        R.grass(n, (-5, 5), (-.6, 6), (.06, .14), seed)
    if lit:
        R.home((-5.4, 10.5, 0), 1.0, .2, 0, lit)
        R.home((5.2, 10.5, 0), 1.0, -.2, 1, lit)
    return lambda zz: r * (1 - .16 * zz / h)                                       # radius at a height


def mirror(x, y, z, w=.95, h=1.25, watt=10, hole=None):
    """The dressing table on the bark: an oval of bulbs."""
    P_ = [(x + w / 2 * math.cos(a), y, z + h / 2 * math.sin(a)) for a in np.linspace(0, 2 * PI, 19)[:-1]]
    m, _ = R.bulbs(P_, 5., .042)
    ring(R.GOLD(), None, (x, y + .06, z), 1, .022, (PI / 2, 0, 0)).scale = (w / 2, h / 2, 1)
    for q in (-1, 1):
        K.light("POINT", (x + q * w * .52, y - .22, z + .15), watt, (1, .78, .46), .08)
    return m


def s_climb(S, T):
    """Where are you climbing to? Zuzu goes past the stage straight up the great trunk; Burghi runs after it to the root, stretches both claws up."""
    trunk()
    key(1., (0, 2.2, .9))
    b = R.burghi()
    q = Zeez("nymph", .52)
    O_ = [Zeez("nymph", .30, detail=0) for _ in range(4)]

    def anim(t, lt, u):
        k = seg(u, .0, .95)
        q.pose(t, (.05 + .06 * math.sin(4 * t), 2.02 + .02 * k, .55 + 1.45 * k), PI, climb=1., walk=lt * 1.5, red=1.)
        for i, o in enumerate(O_):
            o.pose(t + i, ((-.55, .55, -.30, .70)[i], (2.18, 2.16, 2.08, 2.30)[i], (.3, .9, 1.7, 1.9)[i] + .5 * k), PI, climb=1., walk=lt + i, red=1.)
        r_ = ease(seg(u, .02, .30))
        bu(T, t, lt, b, lerp(-2.2, -.85, r_), 1.70, lerp(1.1, .75, r_), z=.02 + .04 * abs(math.sin(9 * t)) * (r_ < 1), look=(.4, .9), wide=1.3, brow=.8, nod=-.30 * r_, arms=(1.5 + .6 * r_, 1.5 + .6 * r_), blink=lt - 1.6)
        dolly(u, (.85, -1.55, .75), (.20, -1.65, 1.15), (-.15, 2.2, .95), (0, 2.2, 1.40), 22, (.05, -.05))
        return {}
    return anim


def s_room(S, T):
    """It is going to the dressing room: high on the bark an oval of bulbs lights up; a small sign: Zuzu; the little one steps into the light. Ziad looks up, a hand at his brow."""
    trunk(seed=2)
    m = mirror(.10, 2.08, 1.95)
    K.light("AREA", (-1.6, -.8, 2.6), 45, (1, .82, .54), 1., (0, 2.2, 1.5)).visible_glossy = False
    q = Zeez("nymph", .60)
    R.sheet_("s37_zuzu.png", .46, .264, None, (.10, 1.98, 2.86), (0, .04, 0))
    z = R.ziad((-1.15, 1.75, 0), .65)

    def anim(t, lt, u):
        OK.ES(m, .1 + 5 * seg(u, .22, .30))
        k = ease(seg(u, .10, .55))
        q.pose(t, (.10, 2.06, lerp(1.10, 1.78, k)), PI, climb=1., walk=lt * 1.4 * (k < 1), red=1.)
        zi(T, t, z, (.40, -.30, 1.48, .2, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.40, pitch=-.22, brows=.7, blink=lt - 1.3)
        dolly(u, (.65, -1.45, 1.05), (.15, -1.05, 1.85), (-.15, 2.2, 1.45), (.0, 2.2, 1.85), 22, (.05, -.04))
        return {}
    return anim


def s_split(S, T):
    """Its back is splitting: a line of light down the back of the suit, it opens like a zip; behind the bark Burghi with a red cross... no cross: with a plaster as large as a towel, in panic."""
    trunk(seed=3, lit=0)
    mirror(.25, 2.04, 1.35)
    q = Zeez("nymph", 1.0)
    b = R.burghi()
    sp = ball(glow("n_spl", (1, .86, .52), 3.2), None, (.25, 1.70, 1.45), (.02, .02, .1))
    pl = box(mat("n_pls", (.86, .60, .34), .8, bump=.3, bscale=40), None, (0, 0, 0), (.62, .02, .20), bevel=.008)
    pq = box(R.CREAM(), None, (0, 0, 0), (.20, .024, .19), bevel=.004)

    def anim(t, lt, u):
        k = ease(seg(u, .12, .85))
        q.pose(t, (.25, 2.02, 1.02), PI, climb=1., red=1., tilt=.0)
        q.E.rotation_euler.z += .03 * math.sin(11 * t)
        sp.location = (.25, 1.715, 1.10)
        sp.scale = (.012 + .040 * k, .030, .02 + .20 * k)
        j = math.sin(12 * t)
        bu(T, t, lt, b, -.85 + .04 * j, 1.55, .85, z=.10 + .04 * abs(j), look=(.8, .3), wide=1.5, brow=1., arms=(1.7 + .2 * j, 1.7 - .2 * j), shake=1., blink=9)
        p = Vector((-.62, 1.10, 1.02 + .03 * j))
        pl.location = pq.location = p
        pl.rotation_euler = pq.rotation_euler = (.1, .12 * j, .45)
        dolly(u, (.75, -.95, 1.35), (.10, -.60, 1.30), (-.05, 2.0, 1.12), (-.02, 2.0, 1.15), 24, (.06, -.06))
        return {}
    return anim


def s_oldsuit(S, T):
    """The last of its old suits: Ziad lays a calming hand on the golden shoulder; five hangers on the bark, four with small suits, the fifth is still empty."""
    trunk(seed=4)
    mirror(.85, 2.18, 1.90, .7, .95)
    key(1., (0, 1.9, 1.))
    q = Zeez("nymph", .52)
    HK = [Zeez("husk", .17 + .07 * i, detail=0) for i in range(4)]
    K.tube("hkr", [(-.92, 2.02, 2.12), (.30, 1.98, 2.12)], .020, R.GOLD(), None)
    hg = K.tube("hgr", [(.14, 1.96, 2.12), (.14, 1.96, 2.02), (.02, 1.96, 1.94), (.26, 1.96, 1.94), (.14, 1.96, 2.02)], .009, R.GOLD(), None)
    b, z = R.burghi(), R.ziad((-.95, 1.55, 0), .30)

    def anim(t, lt, u):
        q.pose(t, (.85, 2.08, 1.72), PI, climb=1., red=1.)
        for i, h in enumerate(HK):
            s = .17 + .07 * i
            h.pose(t, (-.80 + .25 * i, 1.94, 0), .15 * math.sin(1.5 * t + i), stand=1.)
            h.E.location.z = 2.10 - 1.02 * s
        k = ease(seg(u, .10, .30))
        zi(T, t, z, (.50, -.10, 1.02 + .02 * math.sin(6 * t) * k, .6, .1), (-.38, -.22, 1.05, .9, 0), k, yaw=.30, brows=.4, blink=lt - 1.2)
        bu(T, t, lt, b, -.22, 1.50, .30, z=.02, look=(.5, .8 - .4 * k), wide=1.3 - .3 * k, brow=1. - .4 * k, tilt=-.08, arms=(1.4 - .8 * k, 1.4 - .8 * k), shake=.5 * (1 - k), blink=lt - 1.9)
        dolly(u, (.55, -1.25, 1.25), (.10, -1.15, 1.50), (-.10, 1.9, 1.25), (-.05, 1.9, 1.45), 22, (-.05, .05))
        return {}
    return anim


def s_milk(S, T):
    """It came out soft, the colour of milk: the pale one hangs head down out of the suit like out of a sleeping bag, folds up, holds on; red eyes open; Burghi melts."""
    trunk(seed=5, lit=0)
    mirror(.0, 2.02, 1.55, 1.3, 1.6, 9)
    hk = Zeez("husk", .92)
    q = Zeez("pale", .86)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .05, .60))
        hk.pose(t, (.0, 2.02, 1.05), PI, climb=1.)
        q.pose(t, (.0, 1.86 - .16 * k, lerp(1.10, 1.42, k)), PI * (1 - ease(seg(u, .45, .75))) * 0 + 0, stand=1., wide=lerp(.2, 1.2, seg(u, .5, .7)), look=(-.4 * seg(u, .7, .8), -.1), grow=.02, arms=((.02, 0, .18), (-.02, 0, .18)), blink=lt - 2.4 if u > .6 else .08)
        q.E.scale = (.86, .86, .86 * lerp(.75, 1, k))
        bu(T, t, lt, b, -.95, 1.25, .75, z=.06, look=(.8, .4), wide=1.2, brow=.9, tilt=.14 * math.sin(1.6 * t), arms=(1.9, 1.5), blink=lt - 1.2)
        dolly(u, (.70, -1.05, 1.40), (.05, -.95, 1.50), (-.10, 1.9, 1.35), (-.12, 1.9, 1.42), 23, (.05, -.04))
        return {}
    return anim


def s_wings(S, T):
    """Like a wet umbrella: from the shoulders two crumpled buds; they fill, grow, unfold in the light of the bulbs until they are great clear sails with honey veins."""
    trunk(seed=6, lit=0)
    mirror(0, 2.05, 1.55, 2.3, 1.9, 13)
    q = Zeez("pale", 1.0)
    z = R.ziad((-1.55, 1.20, -.05), .75)
    K.light("AREA", (.4, 2.3, 3.4), 40, (1, .80, .46), .8, (0, 1.9, 1.5)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .06, .92)
        g = ease(k)
        q.pose(t, (.10, 1.90, 1.08), PI, climb=1., grow=g, wing=.12 + .55 * g * (.9 + .1 * math.sin(3 * t)))
        zi(T, t, z, (.54, -.18, 1.38, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .3)), yaw=.45, pitch=-.06, brows=.9, blink=lt - 1.7)
        dolly(u, (.55, -1.25, 1.35), (.05, -1.05, 1.60), (-.15, 1.9, 1.30), (0, 1.9, 1.40), 23, (.05, -.05))
        return {}
    return anim


def s_jacket(S, T):
    """More beautiful than my golden jacket: Burghi looks at the sails, looks down at himself, holds out the jacket's hem; a sequin falls."""
    trunk(seed=7, lit=0)
    mirror(.75, 2.06, 1.45, 1.6, 1.5, 11)
    q = Zeez("pale", .80)
    b = R.burghi()
    sq = cyl(R.SEQ(), None, (0, 0, -9), .022, .005, (.4, .2, 0), bevel=0)

    def anim(t, lt, u):
        q.pose(t, (.75, 1.92, 1.02), PI, climb=1., grow=1., wing=.62 + .06 * math.sin(3 * t))
        d = ease(seg(u, .42, .58))
        bu(T, t, lt, b, -.62, 1.65, .65 - .60 * d, z=.04, look=(.8 - .8 * d, .5 - 1.4 * d), wide=1.3 - .4 * d, brow=.9 - 1.3 * d, nod=.30 * d, tilt=.08, arms=(1.2 - .5 * d, 1.2 - .5 * d), blink=lt - 1.0)
        f = seg(u, .74, .94)
        sq.location = (-.42 + .06 * math.sin(9 * f), 1.36, max(.06, .52 - .5 * f)) if f > 0 else (0, 0, -9)
        sq.rotation_euler = (9 * f, 7 * f, 0)
        dolly(u, (.35, -1.20, 1.15), (-.20, -1.0, 1.15), (.05, 1.8, 1.10), (-.10, 1.8, 1.02), 23, (-.05, .05))
        return {}
    return anim


def s_dark(S, T):
    """Before noon its body gets dark and hard: the sun climbs behind the trunk, its light runs over the bark; the pale one becomes the dark one with orange veins; it knocks on its own chest: tock."""
    trunk(seed=8, look="gol37", k=1.0, lit=.05, n=12000)
    q = Zeez("pale", 1.0)
    a = Zeez("adult", 1.0)
    z = R.ziad((1.45, 1.15, -.05), -.75)
    SK = {}
    for n0, n1 in (("n_pb", "n_ab"), ("n_pd", "n_ad"), ("n_pl", "n_al"), ("n_pv", "n_av")):
        SK[n0] = n1
    su = K.light("SUN", (-4, -3, 2), 2.4, (1, .78, .42), .03, (0, 3, 1))
    key(.5, (0, 1.9, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .70))
        kn = abs(math.sin(9 * t)) * (.80 < u < .95)
        for w, on in ((q, k < .5), (a, k >= .5)):
            p = (-.05, 1.66, .95) if on else (0, 0, -30)
            w.pose(t, p, .15 * math.sin(1.1 * t), stand=1., wide=1.1, look=(.3, .1), wing=.10, arms=((.02 - .22 * kn, -.10 * kn, .06), (-.02, 0, .10)), blink=lt - 1.5)
        for m in bpy.data.materials:                                             # the pale skin darkens until the dark one takes its place
            for n0, c in (("n_pb", (.12, .10, .055)), ("n_pd", (.72, .30, .05)), ("n_pl", (.80, .33, .05)), ("n_pv", (.95, .45, .08))):
                if m.name.startswith(n0):
                    bs = m.node_tree.nodes["Principled BSDF"]
                    for nd in m.node_tree.nodes:
                        if nd.type == "VALTORGB":
                            c0 = ((.88, .76, .50), (.94, .84, .60))
                            nd.color_ramp.elements[0].color = (*[lerp(x, y, min(1, 2 * k)) for x, y in zip(c0[0], c)], 1)
                            nd.color_ramp.elements[-1].color = (*[lerp(x, y * 1.4, min(1, 2 * k)) for x, y in zip(c0[1], c)], 1)
                    if not bs.inputs["Base Color"].is_linked:
                        c0 = {"n_pd": (.80, .62, .34), "n_pl": (.90, .74, .44), "n_pv": (.96, .84, .52), "n_pb": (.88, .76, .50)}[n0]
                        bs.inputs["Base Color"].default_value = (*[lerp(x, y, min(1, 2 * k)) for x, y in zip(c0, c)], 1)
        su.rotation_euler = (lerp(1.25, .55, ease(u)), 0, lerp(-1.1, -.5, ease(u)))
        zi(T, t, z, (.38, -.22, 1.05, .9, 0), (-.52, -.18, 1.32, .3, .1), ease(seg(u, .05, .25)), yaw=-.42, brows=.7, blink=lt - 1.9)
        dolly(u, (-.75, -1.05, 1.25), (.15, -1.0, 1.50), (.15, 1.8, 1.30), (.10, 1.8, 1.42), 23, (-.04, .04))
        return {}
    return anim


def s_suit(S, T):
    """This empty suit, I'll sell it to the fans: he holds the amber suit to the light like a crystal cup, blows dust off, hangs a price on it."""
    trunk(seed=9, look="gol37", k=.95, lit=.05, n=12000)
    key(.9, (0, 1.9, 1.))
    b = R.burghi()
    h = Zeez("husk", .55)
    tg = box(mat("n_tkt", (.92, .62, .16), .7), None, (0, 0, 0), (.13, .008, .19), bevel=.004)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .30))
        p = (.42 + .02 * math.sin(3 * t), 1.42, lerp(.55, .96, k))
        h.pose(t, p, -.5 + 1.0 * math.sin(1.3 * t), stand=1., wide=1.)
        tg.location = (p[0] + .16, 1.32, p[2] + .02 - .4 * (u < .55))
        tg.rotation_euler = (0, .25 * math.sin(4 * t), .1)
        if u < .55:
            tg.location = (0, 0, -9)
        bu(T, t, lt, b, -.05, 1.72, .18, z=.02, look=(.6, .1), wide=.8, brow=.7, tilt=.10 * math.sin(2 * t), arms=(1.3, 1.65), blink=.08 if .62 < u < .68 else lt - 2.)
        dolly(u, (.60, -.70, 1.05), (.05, -.55, 1.20), (.10, 1.7, 1.0), (.12, 1.7, 1.05), 24, (.05, -.05))
        return {}
    return anim


def s_million(S, T):
    """You have millions of them: the picture goes back: the whole trunk, all the way up, is covered with amber suits that glow in the morning sun; Burghi's price tag flutters away."""
    rr = trunk(seed=10, look="gol37", k=1., lit=.05, n=16000, h=8.)
    key(.8, (0, 1.9, 1.2))
    b, z = R.burghi(), R.ziad((-1.55, 1.75, 0), .55)

    def put(i, r):
        a = r.uniform(-PI * .97, -PI * .03)
        zz = .35 + 5.8 * ((i + r.random()) / 250)
        q = rr(zz) * 1.03
        return (q * math.cos(a), 3.2 + q * math.sin(a), zz), (-PI / 2, 0, PI + (a + PI / 2))
    CR = R.crowd("husk", 250, put, (.20, .30), 4)
    K.light("SUN", (-5, 1, 3), 2.2, (1, .76, .40), .03, (0, 3, 1))

    def anim(t, lt, u):
        bu(T, t, lt, b, 1.15, 1.75, -.35 - .6 * ease(seg(u, .3, .6)), z=.02, look=(-.4, .9 * seg(u, .2, .5)), wide=1.45, brow=1. - 1.6 * seg(u, .7, .8), nod=-.30 * ease(seg(u, .2, .5)), arms=(.6, .6), blink=lt - 2.1)
        zi(T, t, z, (.56, -.18, 1.20 + .30 * ease(seg(u, .1, .4)), .3, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.35, pitch=-.12, tilt=.06, brows=.8, blink=lt - 1.3)
        dolly(ease(u), (.25, -.55, 1.15), (.05, -2.7, 2.15), (0, 2.4, 1.25), (0, 2.6, 2.0), 22, (.04, -.03))
        return {}
    return anim
