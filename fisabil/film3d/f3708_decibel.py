"""FILM 37, scene 8: a hundred decibels.

Lines: 0 B ladies and gentlemen... the strongest band in the world! | 1 Z wait. where is their throat? | 2 B good question! who stole the throats?! | 3 Z Zuzu has no throat. in its sides are two drums! | 4 B a singer and a drummer in one body?! I saved a whole salary! | 5 Z and its belly is hollow like the body of an oud... so the sound grows in it | 6 B come on, boys! one... two... three! | 7 Z a hundred decibels, Burghi! put on the headphones! | 8 B what?! I can't hear you! my windows are dancing! | 9 Z I said... the concert is a success!"""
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
SOURCES = [(3, 3, "UConn"), (5, 5, "UConn"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ladies)), dict(t0=w(1) - .3, f=live(s_throat)), dict(t0=w(2) - .3, f=live(s_stole)), dict(t0=w(3) - .3, f=live(s_drums)),
            dict(t0=w(4) - .3, f=live(s_salary)), dict(t0=w(5) - .3, f=live(s_oud)), dict(t0=w(6) - .3, f=live(s_three)), dict(t0=w(7) - .3, f=live(s_hundred)),
            dict(t0=w(8) - .3, f=live(s_windows)), dict(t0=w(9) - .3, f=live(s_success))]


def crown(k=1., seed=1, look="nit37", platform=True, lights=True, n=3600, open_=1.):
    """The stage in the crown of the tree: a plank floor on a fork of boughs, walls of leaves, garlands, two spot beams. Returns the bulbs' materials."""
    P.air(look, 1. * k)
    bk = R.bark()
    if platform:
        for i in range(13):
            box(O.WOOD(i % 2), None, (-2.4 + .40 * i, 3.1, -.04), (.385, 2.9, .07), bevel=.010)
        box(O.WOOD(1), None, (0, 1.64, -.10), (5.3, .08, .20), bevel=.02)
        for i in range(13):
            ball(glow("n_ftl", (1, .72, .30), 4), None, (-2.4 + .40 * i, 1.60, -.02), (.040,) * 3)
    K.tube("bgh", [(-.4, 5.4, -3.5), (-.6, 5.2, -.6), (-1.8, 5.0, 1.4), (-3.4, 4.8, 3.6)], .42, bk, None, [1.4, 1.1, .8, .5])
    K.tube("bgh", [(.2, 5.4, -3.5), (.6, 5.3, -.4), (2.0, 5.2, 1.6), (3.6, 5.0, 3.8)], .40, bk, None, [1.4, 1.1, .8, .5])
    K.tube("bgh", [(-.6, 5.2, -.6), (-2.2, 4.0, -.35), (-3.6, 2.6, .1)], .26, bk, None, [1, .8, .4])
    K.tube("bgh", [(.6, 5.3, -.4), (2.3, 4.1, -.3), (3.8, 2.8, .2)], .26, bk, None, [1, .8, .4])
    B_ = [(-3.5 * open_, 3.6, 1.2, 1.0), (-3.4 * open_, 4.8, 2.8, 1.2), (-1.7, 5.9, 3.5, 1.2), (.1, 6.5, 3.9, 1.3), (1.8, 5.9, 3.5, 1.2), (3.5 * open_, 4.8, 2.7, 1.2), (3.6 * open_, 3.5, 1.1, 1.0), (-2.8, 6.4, 1.4, 1.2), (2.9, 6.4, 1.4, 1.2)]
    R.leaves(B_, n, .24, seed, (.050, .16, .035), (.17, .30, .055))
    m = []
    for a, b in (((-3.2, 4.4, 3.0), (0, 5.0, 3.1)), ((0, 5.0, 3.1), (3.2, 4.4, 3.0))):
        m.append(R.garland(a, b, 13, .45)[0])
    if lights:
        for s in (-1, 1):
            K.light("SPOT", (s * 2.6, 1.8, 3.7), 330 * k, (1, .80, .48) if s < 0 else (.70, 1, .62), .06, (s * .3, 3.2, .4), angle=36, blend=.5).visible_glossy = False
            R.beam((s * 2.6, 2.6, 3.7), (s * .1, 3.3, 0), .75, (1, .74, .38) if s < 0 else (.62, 1, .52), .030)
    key(.6 * k, (0, 2.8, .9))
    return m


class Band:
    """The orchestra on leaf stands behind the star. play(t, k): everyone sings with strength k."""

    def __init__(self, n=9, s=.52, y=3.9, seed=2):
        q = random.Random(seed)
        self.Q = []
        for i in range(n):
            x = (-1 + 2 * i / (n - 1)) * 2.05
            yy = y + .35 * abs(x) * -.35 + (.25 if i % 2 else 0)
            h = .10 + .22 * (i % 2)
            cyl(O.WOOD(1), None, (x, yy, h / 2), .28, h, bevel=.012)
            self.Q.append((Zeez("adult", s * q.uniform(.9, 1.1), detail=0), (x, yy, h + .02), q.random() * 6))

    def play(self, t, k=1., lt=9.):
        for i, (z, p, f) in enumerate(self.Q):
            z.pose(t, p, -.12 * p[0], stand=1., wide=.9, look=(-.3 * p[0], .1), sing=k, tilt=.13 * math.sin(4 * t + f) * k, arms=((.06, 0, .10 + .16 * k * abs(math.sin(5 * t + f))), (-.06, 0, .10 + .16 * k * abs(math.cos(5 * t + f)))), blink=(lt + f) % 3.1, wing=.05 + .03 * k * math.sin(30 * t))


def s_ladies(S, T):
    """Ladies and gentlemen: a curtain of ivy goes up over a stage in the crown of a tree; lamps, beams; Burghi at the brass microphone, both arms wide; the band behind him in the half dark."""
    ms = crown(1., 1)
    Bn = Band()
    b = R.burghi()
    U.mic((.34, 2.10, 0), 1.0, .95)
    iv = []
    for i in range(16):
        x = -2.5 + .333 * i
        E = K.empty("ivy", (0, 0, 0))
        o = R.leaves([(x, 1.95, .2 + .30 * j, .16) for j in range(12)], 150, .20, i, (.050, .16, .035), (.17, .30, .055), 0., .1)
        o.parent = E
        iv.append(E)

    def anim(t, lt, u):
        k = ease(seg(u, .06, .42))
        for i, E in enumerate(iv):
            E.location.z = 4.2 * ease(seg(k, .03 * abs(i - 7.5) * .8, .7 + .03 * abs(i - 7.5) * .8)) + .02 * math.sin(3 * t + i)
        Bn.play(t, 0, lt)
        bu(T, t, lt, b, .0, 2.45, .0, z=.02, look=(.5 * math.sin(2.2 * t), .1), wide=1.2, brow=.9, tilt=.07 * math.sin(3 * t), arms=(1.9 + .15 * math.sin(6 * t), 1.9 - .15 * math.sin(6 * t)), blink=lt - 2.4)
        dolly(u, (.15, -2.3, 1.35), (-.10, -1.0, 1.30), (0, 3.0, 1.35), (0, 3.0, 1.20), 20, (.03, -.04))
        return {}
    return anim


def s_throat(S, T):
    """Wait, where is their throat? Ziad puts a wooden spoon... a doctor's lamp on his forehead, looks into Zuzu's mouth: only a straw."""
    crown(.95, 2)
    q = Zeez("adult", .98)
    z = R.ziad((-.72, 2.45, 0), .55)
    ring(R.IRON(), None, (0, 0, -9), .1, .01)
    L_ = K.light("SPOT", (-.5, 1.9, 1.6), 60, (1, .92, .66), .03, (.45, 2.9, 1.0), angle=22, blend=.4)

    def anim(t, lt, u):
        q.pose(t, (.52, 2.85, .02), -.45, stand=1., wide=1.2, look=(-.6, .4), nod=-.22, talk=1.1 * ease(seg(u, .15, .35)), arms=((.05, 0, .02), (-.05, 0, .02)), blink=lt - 1.5)
        L_.location = (-.42 + .10 * math.sin(2 * t), 1.95, 1.62)
        L_.rotation_euler = (Vector((.45, 2.70, 1.10)) - L_.location).to_track_quat("-Z", "Y").to_euler()
        zi(T, t, z, (.50, -.34, 1.20 + .03 * math.sin(3 * t), .3, .2), (-.36, -.24, 1.05, .8, 0), ease(seg(u, .05, .25)), yaw=.40, pitch=.06, lean=.08, brows=.5, blink=lt - 2.)
        dolly(u, (-.85, -.85, 1.30), (.35, -.75, 1.35), (-.05, 2.6, 1.15), (.05, 2.6, 1.18), 23, (-.05, .05))
        return {}
    return anim


def s_stole(S, T):
    """Who stole the throats? Burghi with a magnifier along the row of the band: under a hat, behind a wing, into the microphone."""
    crown(.95, 3)
    Bn = Band(7, .62, 3.55)
    b = R.burghi()

    def anim(t, lt, u):
        Bn.play(t, 0, lt)
        x = lerp(-1.5, 1.3, ease(seg(u, 0, .9)))
        bu(T, t, lt, b, x, 2.55, PI * .0 + .6 * math.sin(4 * t), z=.02 + .03 * abs(math.sin(8 * t)), look=(.9 * math.sin(4.3 * t), .2), wide=1.3, brow=-.8, nod=.10, tilt=.14 * math.sin(3 * t), arms=(1.8, 1.2 + .5 * math.sin(6 * t)), blink=9)
        dolly(u, (-1.2, -1.05, 1.20), (.75, -1.15, 1.30), (-.75, 3.0, .95), (.65, 3.0, .95), 22, (-.05, .05))
        return {}
    return anim


def s_drums(S, T):
    """Two drums in its sides: very near: Zuzu turns its side to us: under the wing an orange shield with ribs; the ribs snap in, out, in: every snap a ring of light."""
    crown(.8, 4)
    q = Zeez("adult", 1.55)
    z = R.ziad((-1.25, 2.75, 0), .75)
    RG = [ring(glow("n_rgs", (1, .56, .12), 1.6), None, (0, 0, -9), 1, .012, (PI / 2, 0, 0)) for _ in range(4)]
    K.light("AREA", (.2, .4, 1.8), 30, (1, .84, .54), .6, (.7, 2.4, .6)).visible_glossy = False
    P0 = Vector((1.12, 1.95, .50))

    def anim(t, lt, u):
        s = seg(u, .25, .45)
        q.pose(t, (.85, 2.45, .02), -1.02, wide=1.0, look=(-.7, .3), sing=s, wing=.14 + .22 * ease(seg(u, .08, .28)), blink=lt - 1.2)
        for i, o in enumerate(RG):
            f = (1.4 * t + i / 4) % 1
            o.location = P0 + Vector((-.10 * f, -.10 * f, 0))
            o.scale = ((.08 + .55 * f) * (s > 0) + .0001,) * 3
            o.rotation_euler = (PI / 2, 0, -.45)
        zi(T, t, z, (.55, -.22, 1.16, .3, .1), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .05, .25)), yaw=.35, pitch=.08, brows=.8, blink=lt - 1.8)
        dolly(u, (.05, -.85, 1.15), (.25, -.35, .92), (-.05, 2.5, .95), (.35, 2.4, .72), 23, (.05, -.04))
        return {}
    return anim


def s_salary(S, T):
    """A singer and a drummer in one body: he crosses out a line on the clipboard, kisses... taps the page, throws the pencil over his shoulder; a coin purse stays shut."""
    crown(1., 5)
    Bn = Band(7, .50, 4.0)
    b = R.burghi()
    c = R.clip(None, 1.25)
    ln = box(mat("n_red", (.62, .06, .012), .7), c, (0, -.016, .03), (.19, .002, .012), bevel=0)
    pc = K.tube("pcl", [(0, 0, 0), (0, 0, .20)], .014, R.SAFF(), None)

    def anim(t, lt, u):
        Bn.play(t, 0, lt)
        k = seg(u, .40, .50)
        ln.scale.x = .19 / 2 * k + .0001
        ln.location.x = -.095 + .095 * k
        c.location, c.rotation_euler = (-.36, 1.72, .92 + .01 * math.sin(4 * t)), (-.28, 0, .18)
        f = seg(u, .62, .85)
        p0 = Vector((-.44 + .19 * k, 1.66, .98))
        pc.location = p0 if f <= 0 else p0 + Vector((.7 * f, 1.4 * f, 1.5 * f - 1.9 * f * f))
        pc.rotation_euler = (-.5 + 9 * f, .5, 0)
        bu(T, t, lt, b, .05, 2.2, -.10, z=.02 + .05 * abs(math.sin(7 * t)) * (u > .6), look=(-.5, -.5 + .7 * seg(u, .55, .65)), wide=1.2, brow=.9, tilt=.10, arms=(1.35, 1.2 + .8 * ease(seg(u, .55, .7))), blink=lt - 1.)
        dolly(u, (-.65, -.45, 1.20), (.15, -.55, 1.18), (-.05, 2.2, 1.0), (0, 2.3, 1.02), 24, (-.05, .05))
        return {}
    return anim


def s_oud(S, T):
    """Its belly is hollow like the body of an oud: the oud and the belly side by side, both glass-clear and lit from inside: in both the same waves run to and fro."""
    crown(.75, 6)
    z = R.ziad((-.10, 2.95, 0), .0)
    ou = K.empty("oud", (-.98, 2.35, .92))
    ou.rotation_euler = (.12, -.35, .15)
    wd = K.pbr("n_oud", (.52, .235, .060), .3, coat=.9, bump=.15, bscale=6, col2=(.72, .38, .11), cscale=3)
    o = K.prim("uv_sphere", "oud", wd, ou, scale=(.33, .22, .43), segments=70, ring_count=44)
    K.keep(o, lambda v: v.y > -.15)
    fc = cyl(K.pbr("n_ouf", (.86, .58, .24), .4, coat=.6), ou, (0, -.028, 0), 1, .015, (PI / 2, 0, 0), n=80, bevel=0)
    fc.scale = (.327, .426, 1 / 2 * 2)
    ring(O.INK(), ou, (0, -.040, .06), .085, .010, (PI / 2, 0, 0))
    cyl(mat("n_drk", (.010, .007, .004), 1.), ou, (0, -.038, .06), .080, .004, (PI / 2, 0, 0), bevel=0)
    box(O.WOOD(1), ou, (0, -.02, .66), (.075, .05, .52), bevel=.008)
    box(O.WOOD(1), ou, (0, .09, .94), (.075, .22, .05), (-.4, 0, 0), .008)
    for i in range(5):
        K.tube("ous", [(-.026 + .013 * i, -.052, -.28), (-.018 + .009 * i, -.052, .90)], .0022, R.GOLD(), ou)
    box(O.WOOD(1), ou, (0, -.045, -.28), (.16, .018, .03), bevel=.004)
    q = Zeez("adult", 1.0)
    WV = [[ring(glow("n_wv", (1, .60, .16), 1.4), None, (0, 0, -9), 1, .010, (PI / 2, 0, 0)) for _ in range(4)] for _ in range(2)]

    def anim(t, lt, u):
        s = seg(u, .28, .42)
        q.pose(t, (1.02, 2.45, .02), -.12, stand=1., wide=.9, sing=s, look=(-.4, .1), arms=((.14, 0, .12), (-.14, 0, .12)), blink=lt - 1.6)
        for j, c in enumerate(((-.98, 2.02, .95), (1.02, 1.98, .30))):
            for i, o_ in enumerate(WV[j]):
                f = (1.1 * t + i / 4) % 1
                o_.location = c
                o_.scale = ((.05 + (.42 if j == 0 else .22) * f) * (s > 0) + .0001,) * 3
        ou.location.z = .92 + .015 * math.sin(2 * t)
        zi(T, t, z, (.50, -.30, .98 + .04 * math.sin(3 * t), .3, .1), (-.50, -.30, 1.20 + .04 * math.sin(3 * t), .3, .1), ease(seg(u, .05, .25)), yaw=.30 * math.sin(1.4 * t), brows=.7, blink=lt - 1.2)
        dolly(u, (-.65, -.95, 1.15), (.60, -1.0, 1.20), (-.10, 2.6, .98), (.10, 2.6, .95), 23, (-.05, .05))
        return {}
    return anim


def s_three(S, T):
    """One, two, three: Burghi with a conductor's stick; with every number a lamp row flares; at three the beams fall on the band, the wings go up, the whole crown of the tree blazes."""
    ms = crown(1., 7)
    Bn = Band(9, .58, 3.7)
    q = Zeez("adult", .85)
    b = R.burghi()
    st = K.tube("bat", [(0, 0, 0), (0, 0, .42)], .012, R.CREAM(), None, [1.5, .5])
    N = R.notes(26, 4)

    def anim(t, lt, u):
        h = [T.lines[6]["words"][i]["t0"] for i in (-3, -2, -1)] if hasattr(T, "lines") else [T.w(6) + 1., T.w(6) + 1.6, T.w(6) + 2.2]
        go = ease(seg(t, h[2] + .15, h[2] + .55))
        p = max(math.exp(-5 * (t - x)) if t > x else 0 for x in h)
        for m in ms:
            OK.ES(m, 1.2 + 6 * p + 5 * go)
        Bn.play(t, go, lt)
        q.pose(t, (0, 3.05, .02), 0, stand=1., wide=1. - .3 * go, sing=go, arms=((.06 + .1 * go, 0, .06 + .40 * go), (-.06 - .1 * go, 0, .06 + .40 * go)), wing=.10 + .55 * go, tilt=.12 * math.sin(5 * t) * go, blink=lt - 1.)
        N(t, (0, 3.2, .9), go, 3.4, 1.9, .5)
        a = 1.3 + .8 * p + .3 * math.sin(9 * t) * go
        bu(T, t, lt, b, -1.05, 2.05, .75, z=.02 + .05 * p, look=(.7, .2), wide=1.2 + .2 * p, brow=.8, tilt=.08 * math.sin(4 * t), arms=(a, a + .3), blink=9)
        st.location = (-.62, 1.86, .72 + .34 * (a - 1.3))
        st.rotation_euler = (.2, .3 - .6 * p, 0)
        dolly(ease(u), (.75, -.75, 1.0), (.10, -1.85, 1.35), (-.25, 2.8, .92), (0, 3.0, 1.10), 21, (.06, -.05))
        return {}
    return anim


def s_hundred(S, T):
    """A hundred decibels: a big dial jumps to 100; the leaves are blown back, Ziad's scarf... his hair flies; he shouts through his hands and points at the ears."""
    crown(1., 8, n=3000)
    z = R.ziad((-.45, 2.35, 0), .15)
    E = K.empty("dbm", (.95, 2.75, 1.15))
    cyl(mat("n_scg", (.030, .17, .125), .35, coat=.8), E, (0, .06, 0), .56, .14, (PI / 2, 0, 0), bevel=.04)
    cyl(R.CREAM(), E, (0, -.015, 0), .50, .02, (PI / 2, 0, 0), bevel=0)
    ring(R.GOLD(), E, (0, -.02, 0), .52, .026, (PI / 2, 0, 0))
    for i in range(11):
        a = -2.1 + .42 * i
        box(R.IRON() if i < 8 else mat("n_red", (.62, .06, .012), .7), E, (.42 * math.sin(a), -.028, .42 * math.cos(a)), (.018, .004, .09), (0, a, 0), 0)
    U.number("100", .19, mat("n_red", (.62, .06, .012), .7), E, (0, -.030, -.24))
    N_ = K.empty("dbn", (0, -.035, 0), E)
    box(R.IRON(), N_, (0, 0, .17), (.024, .008, .40), bevel=.003)
    box(O.WOOD(1), None, (.95, 2.85, .30), (.10, .10, .62), bevel=.01)
    LV = R.leaves([(0, 0, 0, .01)], 70, .16, 3, (.10, .26, .035), (.30, .44, .06), 0., .1)
    v0 = np.array([p.co for p in LV.data.vertices]).reshape(-1, 6, 3)
    v0 = v0 - v0[:, :1]
    r = np.random.default_rng(5).random((70, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .04, .14))
        N_.rotation_euler.y = -2.1 + 4.0 * k + .07 * math.sin(33 * t) * k
        f = (r[:, 0] + (.5 + .4 * r[:, 1]) * t) % 1
        p = np.column_stack([-3 + 6 * r[:, 2] + .3 * np.sin(5 * t + 9 * r[:, 3]), 4.2 - 4.6 * f, .3 + 2.4 * r[:, 3] + .2 * np.sin(7 * f)])
        c, si = np.cos(7 * t + 9 * r[:, 0]), np.sin(7 * t + 9 * r[:, 0])
        v = np.stack([v0[..., 0] * c[:, None] - v0[..., 2] * si[:, None], v0[..., 1], v0[..., 0] * si[:, None] + v0[..., 2] * c[:, None]], -1)
        A.put(LV, (p[:, None] + v).reshape(-1, 3))
        zi(T, t, z, (.24, -.34, 1.52, 1.0, .1), (-.24, -.34, 1.52, 1.0, .1), ease(seg(u, .05, .2)), wob=1.2, yaw=.12 + .02 * math.sin(30 * t), pitch=-.04, brows=.9, blink=.08 if .3 < u < .36 else lt - 2.)
        j = .012 * math.sin(41 * t) * k
        dolly(u, (.70, -.75 + j, 1.25 + j), (-.05, -.55, 1.35 + j), (.10, 2.4, 1.25), (.18, 2.4, 1.25), 23, (.06, -.05))
        return {}
    return anim


def s_windows(S, T):
    """What? I can't hear you! the street: the house itself hops on its porch to the beat, windows and door dance, cups jump on the rail; Burghi is thrown up at every beat."""
    P.air("nit37", 1.)
    R.lawn("nit37", 1., (), 41, 26000)
    H1 = R.home((-.2, 4.6, 0), 1.0, .06, 1, 1.)
    H2 = R.home((-6.4, 6.0, 0), 1.0, .2, 0, 1.)
    H3 = R.home((6.2, 6.4, 0), 1.0, -.25, 2, 1.)
    R.oak((-3.4, 6.6, 0), 6.4, .36, 6)
    R.oak((3.6, 7.2, 0), 6.0, .36, 7)
    key(1.05, (0, 2.0, .9))
    b = R.burghi()
    N = R.notes(20, 6)

    def anim(t, lt, u):
        for i, H_ in enumerate((H1, H2, H3)):
            j = abs(math.sin(7.5 * t + .5 * i))
            H_.location.z = .16 * j
            H_.scale = (1 + .035 * (1 - j), 1, .95 + .08 * j)
            H_.rotation_euler.y = .025 * math.sin(7.5 * t + i)
        j = abs(math.sin(7.5 * t))
        N(t, (0, 4.6, 3.0), 1.4, 6., 1.6, .45)
        bu(T, t, lt, b, .35, 1.95, -.10 + .10 * math.sin(3.7 * t), z=.02 + .22 * j, look=(-.5, .3), wide=1.45, brow=1., tilt=.14 * math.sin(7.5 * t), arms=(2.0, 2.0), shake=.8, blink=9)
        dolly(u, (.75, -1.55, .95), (-.15, -1.75, 1.35), (.05, 3.0, 1.25), (0, 3.0, 1.35), 21, (.07, -.07))
        return {}
    return anim


def s_success(S, T):
    """I said... a success: suddenly quiet for his line? no: from far away: the whole street of trees glows with music; on the stage two small figures; Ziad writes the words with sparks... he raises the thumb; the light beams swing over the roofs."""
    P.air("nit37", 1.05)
    R.lawn("nit37", 1., (), 42, 16000, x=(-9, 9), y=(1, 12), h=(.08, .2))
    for i, (x, y) in enumerate(((-6.5, 11), (-2.4, 14.5), (2.6, 13.5), (7.4, 11.5))):
        R.home((x, y, 0), 1.05, -.03 * x, i, 1.)
    TR = [(-4.4, 9.0, 6.2), (0., 9.6, 7.0), (4.6, 9.2, 6.4), (-8.6, 9.5, 6.4), (8.8, 9.6, 6.2)]
    G_ = []
    for i, (x, y, h) in enumerate(TR):
        R.oak((x, y, 0), h, .40, 11 + i, 1.05, 2300, (.060, .18, .035), (.22, .34, .055), .24)
        r = random.Random(i)
        m = glow("n_trl%d" % i, (1, .70, .26), 4)
        for k in range(20):
            a = r.uniform(0, 2 * PI)
            ball(m, None, (x + 1.65 * math.cos(a) * r.uniform(.5, 1), y - 1.7 * abs(math.sin(a)), h * r.uniform(.55, .98)), (.055,) * 3)
        K.light("POINT", (x, y - 1.6, h * .75), 130, (1, .74, .38), .4)
        G_.append(m)
    N = [R.notes(12, 20 + i) for i in range(3)]
    BM = [R.beam((0, 0, 8), (0, 0, 0), 1.1, (1, .76, .40), .035) for _ in range(2)]
    b, z = R.burghi(), R.ziad((-.55, 2.6, 0), .10)
    key(1.1, (0, 2.4, 1.))

    def anim(t, lt, u):
        for i, m in enumerate(G_):
            OK.ES(m, 2.5 + 3 * abs(math.sin(5 * t + i)))
        for i, f in enumerate(N):
            f(t, (TR[i][0], TR[i][1] - 1.5, TR[i][2] * .8), 2.0, 3., 3.0, .4)
        for i, o in enumerate(BM):
            a = .5 * math.sin(1.1 * t + 2 * i) * (1 if i else -1)
            p0 = Vector((-3.0 + 6 * i, 12, 2.0))
            d = Vector((math.sin(a), 0, math.cos(a)))
            o.location = p0 + d * 4
            o.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
        c = abs(math.sin(5 * t))
        bu(T, t, lt, b, .55, 2.6, -.10, z=.02 + .08 * c, look=(-.5, .2), wide=1.3, brow=.8, tilt=.12 * math.sin(5 * t), arms=(1.8, 1.8), blink=lt - 1.4)
        zi(T, t, z, (.48, -.40, 1.32, .9, .9), (-.38, -.22, 1.05, .9, 0), ease(seg(u, .10, .30)), yaw=.18, tilt=.05, brows=.9, blink=lt - 1.1)
        dolly(ease(u), (.05, -.25, 1.25), (.10, -2.6, 2.05), (0, 3.4, 1.35), (0, 5.4, 2.05), 21, (.03, -.03))
        return {}
    return anim
