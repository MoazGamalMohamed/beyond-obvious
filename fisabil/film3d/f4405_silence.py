"""FILM 44, scene 5: a moment of silence. (No jokes, no music.)

Lines: 0 B why has the passenger gone quiet, Ziad? | 1 Z because the volcano pushed the sea as well. | 2 B a wave? and how high was it? | 3 Z more than thirty metres... like a high building. | 4 B and the villages? and the people on the shore? | 5 Z more than thirty-six thousand people... did not come back. | 6 B I'll switch off my lamps... for one moment. | 7 Z and that is why we tell their story... so that it does not happen again. | 8 B and you, my friend... come! the road is still long."""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Nautilus"), (5, 5, "Nautilus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_quiet)), dict(t0=w(1) - .3, f=live(s_push)), dict(t0=w(2) - .3, f=live(s_rise)), dict(t0=w(3) - .3, f=live(s_high)),
            dict(t0=w(4) - .3, f=live(s_shore)), dict(t0=w(5) - .3, f=live(s_lamps)), dict(t0=w(6) - .3, f=live(s_dark)), dict(t0=w(7) - .3, f=live(s_story)),
            dict(t0=w(8) - .3, f=live(s_come))]


def _lamps(n, seed, x=(-7, 7), y=(3, 26), m=None):
    """Small floating lamps of paper on the sea. Returns put(t, sea, k): k = how many are lit, 0..1."""
    r = random.Random(seed)
    gl = m or glow("t_flt", (1, .60, .20), 2.0)
    L_ = []
    for _ in range(n):
        E = K.empty("flt", (0, 0, 0))
        hb(O.WOOD(1), E, (0, 0, .01), (.10, .10, .012), bevel=.004)
        hb(gl, E, (0, 0, .12), (.065, .065, .095), bevel=.012)
        yy = y[0] + (y[1] - y[0]) * r.random() ** 1.5
        L_.append((E, r.uniform(*x) * (.35 + yy / y[1]), yy, r.random(), r.uniform(0, 6)))
    L_.sort(key=lambda q: q[2])

    def put(t, sea, k=1., dx=0.):
        for i, (E, x_, yy, p, w) in enumerate(L_):
            on = seg(k * 1.15, p, p + .12)
            xx = x_ + .12 * math.sin(.4 * t + w) + dx
            E.location = (xx, yy, sea.at(xx, yy) + .01) if on > .01 else (0, 0, -9)
            E.scale = (.9 * on + .001,) * 3
            E.rotation_euler = (.05 * math.sin(1.1 * t + w), .05 * math.sin(1.3 * t + 2 * w), .3 * w)
    return put


def s_quiet(S, T):
    """Night over a black sea; the taxi drifts with folded wings, engine off; the rings of the Sound have died down to one slow breath, he has taken his suitcase to his chest and looks at the water; Burghi turns round to him."""
    P.air("nit44", 1.0)
    sea = Sea(SEA44(1), amp=.45)
    stars(90, 3)
    tr = Trip(T)
    keylight(.95, (0, 2.9, 1.4))

    def anim(t, lt, u):
        sea.put(t * .6)
        k = ease(seg(u, .15, .45))
        tr.put(t, lt, (.15 - .2 * u, 3.3, .20 + .03 * math.sin(.9 * t)), .34, 0, .02 * math.sin(.8 * t), .03, spin=.6, km=160, puff=False, speed=0, wob=.4, bm=dict(loc=(0, 1.0, .5), s=1.05, look=(-.3, -.8), wide=.72, brow=.9, jaw=0, amp=.12, tilt=.03 * math.sin(.8 * t), arms=(-.3, -.3)),
               bp=(-.35, -.16, 1.7 * k), b=dict(look=(.5 * (1 - k), .2), wide=.9, brow=.7, tilt=.08 * k, arms=(1.0, 1.0)), zl=(.22, -.24, 1.0, -.1, .1), zr=(-.22, -.24, 1.0, -.1, .1), zk=dict(yaw=-.4, pitch=.12, brows=.4))
        dolly(u, (-.85, -1.5, 1.35), (-.35, -.9, 1.45), (.05, 3.5, 1.15), (.05, 3.5, 1.25), 25, (.0, .0))
        return {}
    return anim


def s_push(S, T):
    """A clear bowl of night: on its floor the mountain sinks into itself, the water falls into the hole, meets itself in the middle and goes out again as one long hump; Ziad's hands show it over the bowl: press, and away."""
    P.air("nit44", 1.05)
    stars(110, 7)
    hb(O.WOOD(1), None, (.25, 3.2, .30), (1.75, .95, .30), bevel=.04)
    n = 110
    c, d = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, 60))
    WT = K.mesh("bwt", np.zeros((n * 60, 3)), OK.grid(n, 60), SEA44(1), None)
    ED = K.mesh("bwe", np.zeros((n * 2, 3)), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], K.pbr("t_bed", (.020, .115, .085), .15, coat=1.), None)
    for q in (-1, 1):
        hb(O.BRASS(), None, (.25 + q * 1.63, 3.2, .92), (.03, .84, .34), bevel=.01)
    hb(O.BRASS(), None, (.25, 2.37, .62), (1.65, .03, .04), bevel=.01)
    MT = V.lathe("mnt", [(.42, 0), (.30, .16), (.18, .40), (.10, .56), (.06, .54), (0, .50)], S0.ROCK(1), None, n=60, wave=.10, k=7)
    z = T0.ziad()
    keylight(1.05, (0, 2.7, 1.4))

    def anim(t, lt, u):
        s0 = seg(u, .20, .36)
        s1 = seg(u, .30, .44)
        d_ = max(0, u - .40) * lt / max(u, 1e-6)
        x, y = 1.62 * c, .82 * d
        rr_ = np.hypot(x, y)
        h = -.30 * np.exp(-(rr_ / .32) ** 2) * math.sin(PI * min(1, max(0, (u - .22) / .20))) + .32 * np.exp(-((rr_ - .55 * d_) / .16) ** 2) * math.exp(-.35 * d_) * (d_ > 0) * min(1, 3 * d_)
        zt = .98 + h + .012 * np.sin(6 * x + 2.2 * t) + .010 * np.sin(7 * y - 1.8 * t)
        A.put(WT, np.stack([.25 + x, 3.2 + y, zt], -1).reshape(-1, 3))
        A.put(ED, np.concatenate([np.stack([.25 + x[0], 3.2 + y[0], zt[0]], -1), np.stack([.25 + x[0], 3.2 + y[0], .62 + 0 * x[0]], -1)]))
        MT.location = (.25, 3.2, .74 - .75 * s0)
        MT.rotation_euler = (0, .12 * s0, 0)
        del s1
        z.location = (-1.95, 3.0, 0)
        a = seg(u, .20, .38)
        b_ = ease(seg(u, .42, .70))
        zi(T, t, z, (lerp(.46, .62, b_), -.30, lerp(1.50, 1.22, a) + .15 * b_, .2, .8 - .6 * a), (lerp(.05, -.30, b_), -.42, lerp(1.45, 1.20, a) + .05 * b_, .2, .8 - .6 * a), 1, yaw=.65, pitch=.22, brows=.3, blink=lt - .8)
        dolly(u, (-1.0, -.9, 2.15), (.30, -.75, 1.95), (-.30, 3.1, .98), (-.25, 3.1, .98), 26, (.0, .0))
        return {}
    return anim


def s_rise(S, T):
    """The horizon is not straight any more: a dark line lifts itself out there, slowly, silently, the stars behind it go out one after another; the small taxi before it; Burghi's eyes follow it upwards."""
    P.air("nit44", 1.0)
    st = stars(220, 9, (30, 44))
    del st
    sea = Sea(SEA44(1), amp=.4)
    n = 90
    W_ = K.mesh("rwv", np.zeros((n * 30, 3)), OK.grid(n, 30), SEA44(1), None)
    c, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, 30))
    tx = Taxi(1.)
    b = T0.burghi()
    b.parent = tx.E
    keylight(.9, (0, 2.6, 1.4))

    def anim(t, lt, u):
        sea.put(t * .6)
        h = .5 + 5.2 * ease(u)
        y = 21 - 3 * u
        prof = np.sin(PI * f) ** 1.3
        A.put(W_, np.stack([26 * c, y + 7 * (f - .5) - .9 * prof * h * .4 + 1.6 * c ** 2, -.4 + h * prof + .06 * np.sin(20 * c + t) * prof + .04 * np.sin(9 * f + 2 * t)], -1).reshape(-1, 3))
        tx.put(t, (.42, 3.0, .18 + .03 * math.sin(t)), 2.6, 0, .02 * math.sin(.9 * t), .03, km=160, puff=False, speed=0)
        bu(T, t, lt, b, 0, -.1, -2.6 + .55, z=.13, look=(.2, .1 + .6 * u), wide=.95 + .3 * u, brow=.9, tilt=-.10 * u, nod=-.12 * u, arms=(1.0, 1.05), blink=lt - 1.)
        dolly(u, (-.75, -1.6, 1.05), (-.15, -1.5, 1.15), (.10, 4., 1.25), (.15, 4., 1.45), 23, (.0, .0))
        return {}
    return anim


def s_high(S, T):
    """A model on Ziad's palm-high plinth: a house of ten floors, all windows lit; beside it the water climbs in a glass column, floor after floor, and lights go out as it passes; it stops above the roof; Ziad measures with an outstretched arm."""
    P.air("nit44", 1.0)
    stars(110, 11)
    hb(S0.LEATHER(), None, (.35, 3.2, -.02), (2.6, 1.0, .06), bevel=.03)
    hb(CANV(), None, (.05, 3.3, 1.12), (.42, .34, 1.08), bevel=.015)
    hb(S0.TOM(), None, (.05, 3.3, 2.23), (.47, .39, .04), bevel=.015)
    WN = []
    dk = K.pbr("t_wdk", (.03, .05, .045), .2, coat=.8)
    for i in range(10):
        for j in range(4):
            x = -.25 + .20 * j
            hb(dk, None, (x, 2.952, .16 + .208 * i), (.060, .006, .070), bevel=.004)
            WN.append((hb(glow("t_wlt", (1, .66, .24), 2.0), None, (x, 2.945, .16 + .208 * i), (.055, .006, .065), bevel=.004), i))
    n = 40
    gl = K.pbr("t_gls", (.72, .78, .58), .03, coat=1., alpha=.10)
    G_ = hb(gl, None, (1.05, 3.3, 1.32), (.42, .34, 1.28), bevel=.02)
    G_.visible_shadow = False
    WB = hb(K.pbr("t_wbk", (.018, .110, .082), .08, coat=1.), None, (1.05, 3.3, .5), (.395, .315, .5), bevel=0)
    c, d = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, 12))
    TP = K.mesh("wtp", np.zeros((n * 12, 3)), OK.grid(n, 12), SEA44(1), None)
    for i in range(1, 11):
        hb(O.BRASS(), None, (1.52, 3.0, .04 + .208 * i), (.05 if i % 5 else .09, .01, .006), bevel=0)
    z = T0.ziad()
    keylight(1.05, (0, 2.8, 1.5))

    def anim(t, lt, u):
        h = .06 + 2.32 * ease(seg(u, .05, .82))
        WB.scale.z, WB.location.z = h / 2, .04 + h / 2
        A.put(TP, np.stack([1.05 + .395 * c, 3.3 + .315 * d, .045 + h + .018 * np.sin(7 * c + 3 * t) + .012 * np.sin(5 * d - 2 * t)], -1).reshape(-1, 3))
        for o, i in WN:
            off = h > .16 + .208 * i
            o.location.y = 2.945 if not off else 4.
        z.location = (-1.25, 2.9, .04)
        zi(T, t, z, (.42, -.20, min(1.95, .9 + .55 * h), .35, .7), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.55, pitch=-.16 * u, brows=.6, blink=lt - .8)
        dolly(u, (-.55, -1.5, 1.05), (.30, -1.35, 1.55), (.0, 3.1, 1.05), (.10, 3.1, 1.30), 25, (.0, .0))
        return {}
    return anim


def s_shore(S, T):
    """The shore before: a village of palm roofs, each with its light, boats on the sand; mist passes in front; when it has passed, only the posts of the houses stand there in still water, and one small lamp. Nobody is shown."""
    P.air("nit44", 1.0)
    stars(90, 13)
    sea = Sea(SEA44(1), amp=.18)
    sd = K.pbr("t_sdn", (.20, .145, .075), .95, bump=.6, bscale=14)
    c, d = np.meshgrid(np.linspace(-9, 9, 80), np.linspace(2.6, 16, 50))
    SD = K.mesh("shr", np.stack([c, d, -.06 + .10 * np.clip(d - 3, 0, 4) ** .8 + .03 * np.sin(1.7 * c) * np.sin(1.3 * d)], -1).reshape(-1, 3), OK.grid(80, 50), sd, None)
    HO, PS = [], []
    r = random.Random(5)
    th = K.pbr("t_thc", (.26, .16, .055), .95, bump=1., bscale=30)
    for i in range(9):
        x, y = -3.6 + 1.8 * (i % 5) + .4 * (i // 5), 5.6 + 2.3 * (i // 5) + r.uniform(-.2, .2)
        E = K.empty("hut", (x, y, .22))
        E.rotation_euler.z = r.uniform(-.25, .25)
        for a in (-.40, .40):
            for q in (-.30, .30):
                cyl(O.WOOD(1), None, (x + a, y + q, .42), .035, .95 if i != 4 else .7)
        hb(O.WOOD(2), E, (0, 0, .55), (.46, .36, .26), bevel=.02)
        hb(glow("t_wlt", (1, .66, .24), 1.8), E, (0, -.365, .56), (.11, .006, .13), bevel=.01)
        K.mesh("rof", [(-.62, -.50, .78), (.62, -.50, .78), (.62, .50, .78), (-.62, .50, .78), (-.50, 0, 1.28), (.50, 0, 1.28)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], th, E)
        HO.append(E)
    for x, y, a in ((-1.5, 3.9, .4), (.9, 4.1, -.3), (2.6, 3.8, .2)):
        o = rowboat((x, y, .10), a, .45, (.30, .115, .035))
        PS.append(o)
    mm = K.pbr("t_mst", (.42, .46, .32), 1., alpha=.15)
    MS = [ball(mm, None, (0, 0, -9), (1.6 + .5 * (i % 3), .5, .75 + .15 * (i % 4))) for i in range(16)]
    for o in MS:
        o.visible_shadow = False
    lam = _lamps(1, 4, (0, 0), (3.4, 3.41))
    keylight(.75, (0, 3.6, 1.2))

    def anim(t, lt, u):
        k = seg(u, .46, .50)
        sea.z = .42 * k - .15
        sea.put(t * .5)
        SD.location.z = -.55 * k
        for o in HO + PS:
            o.location.z = -9 if k > .5 else (.22 if o in HO else .10)
        for i, o in enumerate(MS):
            f = (u - .10) / .80
            o.location = (-9.5 + 19 * f + 1.1 * ((i * 7) % 5 - 2), 4.0 + .28 * (i % 5), .5 + .42 * (i % 4)) if 0 < f < 1 else (0, 0, -9)
        lam(t, sea, 1. if k > .5 else 0.)
        dolly(u, (-.65, -1.7, 1.45), (.35, -1.2, 1.25), (0, 5.2, .75), (0, 5.2, .70), 25, (.0, .0))
        return {}
    return anim


def s_lamps(S, T):
    """The whole sea, black and calm, and on it small lamps, first one, then ten, then thousands up to the horizon; the camera rises quite slowly; Ziad stands small in the taxi in the middle, his head bowed."""
    P.air("nit44", .95)
    sea = Sea(SEA44(1), amp=.35)
    stars(60, 15)
    lam = _lamps(150, 6, (-9, 9), (2.6, 24))
    r = random.Random(9)
    gm = glow("t_far", (1, .60, .20), 2.2)
    FR = [(ball(gm, None, (0, 0, -9), (.035, .035, .05)), r.uniform(-15, 15), r.uniform(12, 38), r.random()) for _ in range(420)]
    tr = Trip(T)
    keylight(.85, (0, 5.0, 1.4))

    def anim(t, lt, u):
        sea.put(t * .5)
        k = .02 + .98 * seg(u, .05, .72) ** 1.8
        lam(t, sea, k)
        for o, x, y, p in FR:
            o.location = (x, y, sea.at(x, y) + .06) if k * 1.1 > .15 + .85 * p else (0, 0, -9)
        tr.put(t, lt, (.05, 5.0, .16 + .02 * math.sin(.9 * t)), .25, 0, .015 * math.sin(.8 * t), .02, spin=.0, km=160, puff=False, speed=0, wob=.3, bm=dict(loc=(0, 1.0, .5), s=1.05, look=(0, -.8), wide=.5, brow=.8, jaw=0, amp=.08, arms=(-.35, -.35)),
               b=dict(look=(0, -.7), wide=.6, brow=.7, tilt=0, nod=.16, arms=(.9, .9)), zl=(.07, -.26, .94, -.1, .1), zr=(-.07, -.26, .94, -.1, .1), zk=dict(yaw=0, pitch=.34, brows=.3))
        dolly(u, (-.3, -.9, 1.35), (.15, -2.6, 4.2), (.05, 5.6, 1.05), (.05, 7.6, .40), 25, (.0, .0))
        return {}
    return anim


def s_dark(S, T):
    """Burghi takes off his cap, holds it to his chest; he turns a small brass switch: his chest light, the taxi's lamps, the meter go out, one after the other; what stays is the light of the floating lamps on his metal."""
    P.air("nit44", .9)
    sea = Sea(SEA44(1), amp=.35)
    lam = _lamps(70, 8, (-6, 6), (3.6, 18))
    tx = Taxi(1.)
    b = T0.burghi(cap=False)
    b.parent = tx.E
    CP = K.empty("cpx", (0, 0, 0))
    V.lathe("cpx", [(.24, 0), (.26, .05), (.30, .13), (.26, .20), (0, .22)], PETR(), CP, n=60)
    ring(O.BRASS(), CP, (0, 0, .04), .255, .018)
    keylight(.95, (0, 2.9, 1.4))
    LK = [(o, o.data.energy) for o in bpy.data.objects if o.type == "LIGHT"]
    LL = [K.light("POINT", (x, 3.4 + .3 * i, .35), 12, (1, .62, .26), .12) for i, x in enumerate((-1.1, 1.2, -.1))]
    for o in LL:
        o.visible_glossy = False
    ES = []
    for o in tx.E.children_recursive:
        for s in o.material_slots:
            if s.material and s.material not in ES:
                ES.append(s.material)
    EM = []
    for m_ in ES:
        for nd in m_.node_tree.nodes:
            for nm in ("Emission Strength", "Strength"):
                if nm in nd.inputs and nd.type in ("BSDF_PRINCIPLED", "EMISSION") and nd.inputs[nm].default_value > .05:
                    EM.append((nd.inputs[nm], nd.inputs[nm].default_value))

    def anim(t, lt, u):
        sea.put(t * .5)
        lam(t, sea, 1.)
        tx.put(t, (.0, 3.0, .15 + .02 * math.sin(.9 * t)), .30, 0, .015 * math.sin(.8 * t), .02, spin=0, km=160, puff=False, speed=0)
        off = seg(u, .44, .50)
        for i, (p, v) in enumerate(EM):
            p.default_value = v * (1 - seg(u, .44 + .03 * (i % 5), .47 + .03 * (i % 5)))
        for o, v in LK:
            o.data.energy = v * (1 - .72 * off)
        k = ease(seg(u, .10, .32))
        bu(T, t, lt, b, 0, -.16, .0, z=.13, look=(0, lerp(.1, -.6, k)), wide=lerp(.9, .62, k), brow=.8, tilt=.0, nod=.15 * k, arms=(lerp(2.4, 1.35, k), 1.0), blink=lt - 1.)
        CP.location = Vector((.0, 2.80, 1.72)).lerp(Vector((-.20, 2.42, .88)), k)
        CP.rotation_euler = (1.1 * k, .15 * k, 0)
        dolly(u, (.45, -.7, 1.45), (.15, -.35, 1.45), (0, 3.0, 1.15), (0, 3.0, 1.18), 27, (.0, .0))
        return {}
    return anim


def s_story(S, T):
    """Ziad sits on the edge of the taxi and folds a leaf from the book into a lamp, lights it, lets it down on the water; its light runs over his face; it floats off to the others and joins their line, which turns into a line of writing without letters."""
    P.air("nit44", .95)
    sea = Sea(SEA44(1), amp=.30)
    stars(80, 17)
    r = random.Random(12)
    gl = glow("t_flt", (1, .60, .20), 2.0)
    LN = []
    for i in range(46):
        E = K.empty("flt", (0, 0, 0))
        hb(O.WOOD(1), E, (0, 0, .01), (.10, .10, .012), bevel=.004)
        hb(gl, E, (0, 0, .12), (.065, .065, .095), bevel=.012)
        f = i / 45
        LN.append((E, .2 + 3.0 * math.sin(7.0 * f) * (.35 + f), 3.6 + 13 * f, r.uniform(0, 6)))
    E0 = K.empty("fl0", (0, 0, 0))
    hb(O.WOOD(1), E0, (0, 0, .01), (.11, .11, .012), bevel=.004)
    hb(glow("t_fl0", (1, .62, .22), 2.2), E0, (0, 0, .13), (.07, .07, .105), bevel=.012)
    LL = K.light("POINT", (0, 0, 0), 16, (1, .66, .30), .08)
    LL.visible_glossy = False
    hb(MUST(), None, (-.75, 3.0, .02), (.85, .60, .08), bevel=.04)
    z = T0.ziad()
    keylight(1.0, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(t * .5)
        for E, x, y, w in LN:
            xx = x + .06 * math.sin(.5 * t + w)
            E.location = (xx, y, sea.at(xx, y) + .01)
            E.rotation_euler = (.04 * math.sin(t + w), .04 * math.sin(1.2 * t + w), w)
        k = ease(seg(u, .30, .52))
        v = ease(seg(u, .52, 1.))
        h = Vector((-.36, 2.42, 1.28)).lerp(Vector((.02, 2.35, .55)), k)
        p = h if v <= 0 else Vector((.02 + .45 * v, 2.35 + 1.1 * v, 0))
        if v > 0:
            p.z = lerp(.55, sea.at(p.x, p.y) + .01, min(1, 6 * v))
        E0.location = p
        LL.location = p + Vector((0, -.05, .32))
        z.location = (-.62, 2.95, .10 - .28 * k * (1 - .6 * v))
        zi(T, t, z, tuple(Vector((h.x + .62 + .09, h.y - 2.95 - .02, h.z - .10 + .22 * k - .02))) + (.0, .3), tuple(Vector((h.x + .62 - .12, h.y - 2.95 - .02, h.z - .10 + .22 * k - .02))) + (.0, .3), 1, yaw=.25, pitch=.10 + .16 * k - .22 * v, brows=.5, lean=.14 * k * (1 - .7 * v), blink=lt - .8)
        dolly(u, (.15, -.4, 1.45), (-.25, -1.3, 1.95), (-.35, 3.0, 1.15), (.05, 4.6, .55), 27, (.0, .0))
        return {}
    return anim


def s_come(S, T):
    """First light at the horizon; Burghi's cap is on again, he reaches his claw back to the Sound, who takes it; the lamps of the taxi come on, wings unfold, she lifts off the water, the drops fall; the floating lamps stay behind her."""
    P.air("morn44", .75)
    sea = Sea(SEA44(1), amp=.45)
    lam = _lamps(90, 18, (-7, 7), (4.5, 24))
    tr = Trip(T)
    r = random.Random(6)
    DR = [(ball(K.pbr("t_drp", (.30, .42, .32), .05, coat=1.), None, (0, 0, -9), (.022, .022, .035)), r.uniform(-.6, .6), r.uniform(-1., 1.2), r.uniform(0, .8)) for _ in range(50)]
    keylight(1.1, (0, 2.9, 1.5))

    def anim(t, lt, u):
        sea.put(t * .7)
        lam(t, sea, 1.)
        k = ease(seg(u, .10, .34)) * (1 - ease(seg(u, .56, .68)))
        up = ease(seg(u, .58, 1.))
        x, y, zz = .05, 3.3 - .3 * up, .18 + .75 * up
        tr.put(t, lt, (x, y, zz), .22 - .15 * up, -.10 * up, .03 * math.sin(1.4 * t), .03 + .30 * seg(u, .50, .66), spin=16 * seg(u, .5, .6), km=160, puff=False, speed=1.5 * up, wob=.6, bm=dict(loc=(0, 1.0, .5), s=1.05, look=(-.5 * k, -.5 + .7 * up), wide=.7 + .3 * up, brow=.8, jaw=.04 + .1 * up, amp=.15 + .5 * up, arms=(-.2 + .9 * k, .1)),
               bp=(-.35, -.16, 2.3 * k), b=dict(look=(.2 * k, .2), wide=.95, brow=.6, arms=(1.2, 1.2 + .9 * k)), zk=dict(yaw=-.45 * k, brows=.6))
        for o, dx, dy, p in DR:
            f = (u - .60) * lt / max(u, 1e-6) - p
            zd = zz - 2.4 * f * f
            o.location = (x + dx, y + dy, zd) if f > 0 and zd > .02 else (0, 0, -9)
        dolly(u, (-.65, -1.45, 1.25), (.40, -1.75, 1.35), (.05, 3.5, 1.20), (.05, 3.5, 1.65), 24, (.0, .0))
        return {}
    return anim
