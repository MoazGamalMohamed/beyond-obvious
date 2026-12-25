"""FILM 46, scene 11: one drop.

Lines: 0 B the capsule is back! is he well? | 1 Z we put a drop of water... and wait! | 2 B I cannot look! you tell me what you see! | 3 Z one leg... two legs... eight legs! | 4 B he survived! Dabdoub survived! | 5 Z most of them survived the cold and the emptiness! | 6 B and those the Sun touched there? | 7 Z most of them died... and a small number survived! | 8 B even heroes need a parasol!"""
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
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(5, 5, "Wikipedia"), (7, 7, "Discover")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_back)), dict(t0=w(1) - .3, f=live(s_wait)), dict(t0=w(2) - .3, f=live(s_cannot)), dict(t0=w(3) - .3, f=live(s_legs)),
            dict(t0=w(4) - .3, f=live(s_alive)), dict(t0=w(5) - .3, f=live(s_most)), dict(t0=w(6) - .3, f=live(s_touched)), dict(t0=w(7) - .3, f=live(s_died)),
            dict(t0=w(8) - .3, f=live(s_parasol))]


def _para(par, r_=1.15, z0=1.9):
    """A round parachute of coral and cream over par, with lines."""
    n, m = 73, 14
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = r_ * np.sin(PI / 2 * f) * (1 - .05 * np.abs(np.sin(6 * a)) * f)
    P_ = np.stack([rr * np.cos(a), rr * np.sin(a), z0 + r_ * .75 * np.cos(PI / 2 * f)], -1).reshape(-1, 3)
    for g in range(2):
        K.mesh("par", P_, [q for i, q in enumerate(OK.grid(n, m)) if (((i % (n - 1)) // 6) % 2) == g], (S0.TOM(), CREAM())[g], par).modifiers.new("s", "SOLIDIFY").thickness = .012
    for i in range(8):
        b = 2 * PI * i / 8
        K.tube("par", [(.95 * r_ * math.cos(b), .95 * r_ * math.sin(b), z0 + .02), (0, 0, .45)], .007, LEATHER(), par)


def _steppe(look="eve46", k=1.2):
    """Wide golden grass country under an evening sky. Returns the tufts."""
    P.air(look, k)
    ground((.52, .33, .10), (.44, .30, .09))
    r = random.Random(6)
    gm = [K.pbr("o_gs%d" % i, c, .9) for i, c in enumerate(((.66, .46, .12), (.56, .36, .09), (.46, .40, .10)))]
    Q = []
    for i in range(170):
        x, y = r.uniform(-5.5, 5.5), r.uniform(2.9, 11)
        if abs(x) < 1.7 and y < 4.3:
            continue
        h = r.uniform(.18, .50)
        Q.append(K.prim("cone", "gss", gm[i % 3], None, loc=(x, y, h / 2 - .02), rot=(r.uniform(-.2, .2), r.uniform(-.25, .25), 0), radius1=.035, radius2=.002, depth=h, vertices=4))
    return Q


def s_back(S, T):
    """Golden grass country; the capsule swings down on its striped parachute, bumps, tips, the cloth falls over Burghi who came with a net; he runs about under it in a circle."""
    _steppe()
    CP = Capsule(wings=False)
    PA = K.empty("pra", (0, 0, 0))
    _para(PA, 1.25, 1.35)
    n = 34
    cl = K.mesh("clo", np.zeros((n * n, 3)), OK.grid(n, n), S0.TOM(), None)
    b = master()
    z = C0.ziad()
    PF = Puffs(14, (.70, .50, .22), .5)
    for i in range(4):
        c = C0.cloud(i)
        c.location, c.scale = (-5 + 3.4 * i, 14, 4.2 + .4 * (i % 2)), (1.5,) * 3
    keylight(1.2, (0, 2.8, 1.3))
    hit = .46

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        f = seg(u, 0, hit)
        sw = .18 * math.sin(2.2 * t) * (1 - f)
        g = max(0, u - hit) * dur
        CP.put((.62 + 1.2 * sw, 3.75, lerp(3.7, .42, f) + .16 * abs(math.sin(7 * g)) * math.exp(-4 * g)), (0, -sw + .5 * min(1, 2 * g), 0), 0.)
        k = ease(seg(u, hit, hit + .16))
        PA.location, PA.rotation_euler, PA.scale = (.62 + 1.2 * sw - 1.1 * k, 3.75 - .2 * k, lerp(3.9, .60, f) - .9 * k), (0, -sw - .9 * k, 0), ((1,) * 3 if k < .9 else (.001,) * 3)
        PF.put(.9 * t, (.62, 3.6, .1), (.3, -.4, .5), .32 * (1 - seg(u, .62, .76)) if u > hit else 0.)
        a = 2.6 * max(0, u - hit - .14) * dur
        bx, by = (-.62, 3.2) if u < hit + .14 else (-.62 + .22 * math.sin(a), 3.2 + .16 * (1 - math.cos(a)))
        q = k > .86
        X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
        rr = np.hypot(X, Y)
        A.put(cl, np.stack([bx + .78 * X, by + .70 * Y, 1.98 - 1.25 * np.clip(rr - .30, 0, 2) ** .8 - .3 * np.clip(.0 + rr - .30, 0, 1) + .05 * np.sin(6 * np.arctan2(Y, X) + 2 * a) * rr], -1).reshape(-1, 3) if q else np.zeros((n * n, 3)) - 9)
        bu(T, t, lt, b, bx, by, .3 + (a if q else 0), look=(.3, .8 * (1 - f)), wide=1.35, brow=1., tilt=.08 * math.sin(6 * t), arms=(2.4 + .2 * math.sin(6 * t), 2.4 - .2 * math.sin(6 * t)) if not q else (1.2, 1.2), blink=lt - 1.6)
        z.location = (1.55, 4.2, 0)
        w = ease(seg(u, hit + .1, hit + .2))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.34, -.42, w), -.24, lerp(1.45, 1.10, w), -.1, .7), 1, yaw=-.5, pitch=-.14 * (1 - w), brows=1., blink=lt - .9)
        dolly(u, (-.40, -.45, 1.10), (.15, -.25, 1.35), (.05, 4.2, 1.45), (.0, 4.0, 1.10), 27, (-.06, .05))
        return {}
    return anim


def _lab(k=1.15):
    """A warm night laboratory: a bench, bottles on a shelf, a round window with stars."""
    P.air("eve46", k)
    ground((.34, .19, .07), (.28, .14, .05))
    hb(K.pbr("o_lbw", (.20, .36, .28), .9), None, (0, 6.3, 2.5), (7, .05, 3), bevel=0)
    hb(O.WOOD(1), None, (0, 6.0, 1.95), (3.4, .22, .04), bevel=.01)
    r = random.Random(8)
    for i in range(15):
        x = -3.0 + .43 * i
        m = (S0.TOM(), MUST(), PETR(), CREAM())[i % 4]
        q = r.uniform(.07, .13)
        V.lathe("btl", [(0, 0), (q, 0), (q, .20), (q * .4, .30), (q * .4, .38), (0, .38)], m, None, n=30).location = (x, 6.0, 1.99)
    ring(O.BRASS(), None, (-1.9, 6.2, 3.1), .55, .06, (PI / 2, 0, 0))
    cyl(K.pbr("o_nsk", (.010, .016, .022), .9), None, (-1.9, 6.24, 3.1), .54, .03, (PI / 2, 0, 0), n=60)
    ball(glow("o_mon", (1, .86, .52), .9), None, (-1.75, 6.20, 3.2), (.14, .01, .14))
    hb(O.WOOD(0), None, (.35, 3.85, .66), (1.9, .55, .06), bevel=.02)
    for x in (-1.3, 2.0):
        hb(O.WOOD(0), None, (x, 3.85, .30), (.07, .45, .30), bevel=.01)


def s_wait(S, T):
    """Night in the lab. A drop leaves the pipette in the light of one lamp; the clock's hands; Ziad's chin on his arms at the bench's level with the barrel in the wet ring; nothing. nothing."""
    _lab(.95)
    d = Dab()
    WT = ball(DROP(), None, (0, 0, -9), 1.)
    DR = ball(DROP(), None, (0, 0, -9), 1.)
    PP = K.empty("pip", (0, 0, 0))
    V.lathe("pip", [(.010, -.42), (.018, -.36), (.040, -.15), (.040, .16), (.045, .18)], GLASS(.15), PP, n=40)
    V.lathe("pip", [(.045, .16), (.055, .20), (.070, .27), (.065, .36), (.03, .41), (0, .42)], S0.TOM(), PP, n=40)
    LP = K.empty("lmp", (1.42, 3.95, .72))
    cyl(O.BRASS(), LP, (0, 0, .02), .16, .04, n=40)
    K.tube("lmp", [(0, 0, 0), (.06, 0, .45), (-.08, 0, .82), (-.30, 0, .92)], .020, O.BRASS(), LP)
    V.lathe("lmp", [(.05, .14), (.20, -.04), (.19, -.05), (.04, .12)], S0.TOM(), LP, n=40).location = (-.36, 0, .86)
    ball(glow("o_blb", (1, .80, .42), 1.6), LP, (-.36, 0, .84), .06)
    l = K.light("SPOT", (1.06, 3.95, 1.52), 90, (1, .82, .50), .1)
    l.data.spot_size, l.rotation_euler = 1.5, (0, .35, 0)
    l.visible_glossy = False
    CK = K.empty("clk", (.9, 6.2, 3.0))
    cyl(O.BRASS(), CK, (0, 0, 0), .40, .06, (PI / 2, 0, 0), n=60)
    cyl(CREAM(), CK, (0, -.04, 0), .35, .02, (PI / 2, 0, 0), n=60)
    H1, H2 = K.empty("hnd", (0, -.06, 0), CK), K.empty("hnd", (0, -.065, 0), CK)
    hb(INK(), H1, (0, 0, .10), (.014, .003, .11), bevel=0)
    hb(INK(), H2, (0, 0, .13), (.009, .003, .15), bevel=0)
    z = C0.ziad()
    keylight(.75, (0, 2.8, 1.3))
    hit = .30

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        g = seg(u, hit, 1.)
        H1.rotation_euler, H2.rotation_euler = (0, .5 + 1.1 * g, 0), (0, 2 * PI * 2.2 * g, 0)
        d.put(0, (.55, 3.60, .72), 0, tun=1., s=.62, rot=(0, 0, -1.15))
        up = ease(seg(u, .34, .46))
        tip = Vector((.55, 3.55, 1.42))
        PP.location, PP.rotation_euler = tip + Vector((0, 0, .42)) + Vector((-.9, 0, .5)) * up, (0, -.05, 0)
        q = ease(seg(u, .06, .20))
        f = seg(u, .20, hit)
        DR.location, DR.scale = (tip + Vector((0, 0, -.05 - .48 * f * f)) if u < hit else (0, 0, -9)), (.07 * q + .003, .07 * q + .003, .09 * q + .003)
        k = ease(seg(u, hit, hit + .05))
        w = math.sin(13 * (u - hit) * dur) * math.exp(-3 * (u - hit) * dur) if u > hit else 0
        WT.location, WT.scale = ((.55, 3.60, .74) if u >= hit else (0, 0, -9)), (.46 * k + .01 + .03 * w, .38 * k + .01, .24 * k - .03 * w + .01)
        z.location = (-.55, 3.05, lerp(0, -.24, up))
        zi(T, t, z, (lerp(.62, .36, up), lerp(.16, .20, up), lerp(1.60, 1.05, up), .1, .2), (lerp(-.28, .08, up), lerp(-.2, .22, up), 1.05, -.1, .3), 1, yaw=lerp(.6, .85, up), pitch=.10, lean=.06 * up, brows=lerp(.6, 1., up), blink=lt - 1.2)
        dolly(u, (-.20, .15, 1.65), (.20, .75, 1.15), (.10, 4.0, 1.20), (.20, 3.8, .98), 29, (.03, -.03))
        return {}
    return anim


def s_cannot(S, T):
    """Burghi behind a chair, hat pulled over his eyes, one eye looks out under the brim, back in; he bites on his bow tie; the wheel trembles; behind him Ziad bends over the dish."""
    _lab(1.0)
    b = master(hat_=False)
    H_ = bpy.data.objects["b_head"]
    HT = K.empty("hts", (0, 0, 0), H_)
    tophat(HT, 1.12)
    CH = K.empty("chr", (-.35, 2.85, 0))
    for x in (-.30, .30):
        cyl(O.WOOD(1), CH, (x, 0, .55), .032, 1.10)
        cyl(O.WOOD(1), CH, (x, -.45, .26), .032, .52)
        ball(O.BRASS(), CH, (x, 0, 1.12), .045)
    for i in range(3):
        hb(O.WOOD(1), CH, (0, 0, .70 + .15 * i), (.29, .014, .040), bevel=.01)
    hb(S0.TOM(), CH, (0, -.22, .53), (.33, .26, .035), bevel=.02)
    z = C0.ziad()
    d = Dab()
    V.lathe("dsh", [(0, .725), (.34, .725), (.36, .74), (.37, .83), (.355, .83), (.34, .75)], GLASS(.10), None, n=60).location = (1.05, 3.6, 0)
    keylight(1.05, (0, 2.8, 1.3))

    def anim(t, lt, u):
        p = max(ease(seg(u, .26, .34)) * (1 - ease(seg(u, .46, .52))), ease(seg(u, .72, .80)) * .75)
        sh = .012 * math.sin(38 * t)
        HT.location, HT.rotation_euler = (0, .02, lerp(.02, .22, p)), (lerp(.0, -.22, p), .06 * math.sin(2 * t), 0)
        bu(T, t, lt, b, -.38 + sh, 3.25, .20, z=-.10, look=(.5 * p, .1), wide=1.6, brow=1.2, tilt=.06 + sh, nod=.08, arms=(2.35 + 3 * sh, 2.35 - 3 * sh), blink=9.)
        d.put(0, (1.05, 3.6, .74), 0, tun=.96, s=.46, rot=(0, 0, -1.1))
        z.location = (1.02, 4.42, .0)
        zi(T, t, z, (.34, -.42, 1.02, .1, .4), (-.34, -.42, 1.02, -.1, .4), 1, yaw=-.10, pitch=.26, lean=.08, brows=.9, blink=lt - 1.)
        dolly(u, (.35, .45, 1.30), (-.10, .80, 1.20), (.10, 3.6, 1.05), (.05, 3.6, 1.08), 29, (-.04, .05))
        return {}
    return anim


def s_legs(S, T):
    """Through the big lens: the wet barrel, one paw comes out: 1, then 2, then all: a counter's beads slide on a wire; the head pops out last with a yawn."""
    _lab(1.05)
    LE = Lens()
    d = Dab(par=LE.I, bow=False)
    WT = ball(DROP(), LE.I, (0, 0, -.44), (.80, .16, .22))
    assert WT
    z = C0.ziad()
    cyl(O.BRASS(), None, (.62, 4.4, 2.62), .010, 2.0, (0, PI / 2, 0))
    BD = [ball((S0.TOM(), MUST())[i % 2], None, (0, 4.4, 2.62), (.075, .075, .085)) for i in range(8)]
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        LE.put((.62, 3.75, 1.32), 1.0, (0, .02 * math.sin(1.2 * t), 0))
        n = 1 * (u > .14) + 1 * (u > .34) + 6 * seg(u, .52, .74)
        k = 1 - ease(seg(u, .50, .80))
        d.put(t, (.02, .0, -.42), .85, tun=lerp(.92, 1., .5) * k if k > .02 else 0., walk=.35 * (u > .8), look=(-.4, .1), wide=1.1, brow=.6, s=.98, blink=lt - 2.6, jaw=.8 * math.sin(PI * seg(u, .80, .97)))
        for j, q, J in d.L:                                                               # the first two paws come alone
            i = 0 if (j, q) == (0, -1) else 1 if (j, q) == (1, -1) else 2
            f = (ease(seg(u, .12, .18)), ease(seg(u, .32, .38)), 0)[i]
            if f > 0 and k > .3:
                J.scale = (lerp(.2, .9, f),) * 3
                J.location.z = lerp(J.location.z, .20, f)
                J.rotation_euler = (.5 * math.sin(7 * t), .5 * f, 0)
        for i, o in enumerate(BD):
            g = ease(min(1, max(0, (n - i) * 1.0)))
            o.location.x = lerp(1.50 - .155 * (7 - i) * -1 - .0, -.25 + .155 * i, g) if g > 0 else 1.45 + .155 * i * .35
        z.location = (-.85, 3.2, 0)
        c = min(1, n / 2)
        zi(T, t, z, (.50, -.22, 1.20 + .12 * c * abs(math.sin(5 * t)), .1, .4), (-.40, -.26, 1.05 + .35 * seg(u, .7, .8), -.1, .7), 1, yaw=.55, pitch=.04, brows=lerp(.6, 1.2, c), blink=lt - 1.1)
        dolly(u, (-.25, .0, 1.45), (.30, .45, 1.40), (.0, 3.9, 1.42), (.25, 3.9, 1.38), 28, (.04, -.04))
        return {}
    return anim


def s_alive(S, T):
    """Hats fly, the whole circus band on the lab bench: trumpets of brass, Burghi dances with the chair, Dabdoub on his hat with both paws up; confetti."""
    P.air("tent46", 1.25)
    tent()
    pu = Public(56)
    b = master()
    d = Dab()
    HT = [K.empty("hhh", (0, 0, 0)) for _ in range(12)]
    for i, E in enumerate(HT):
        m = (S0.TOM(), MUST(), PETR(), CREAM())[i % 4]
        V.lathe("hhh", [(.20, 0), (.13, .01), (.12, .13), (0, .15)], m, E, n=30)
    r = random.Random(7)
    HQ = [(r.uniform(-2.6, 2.6), r.uniform(4.2, 5.6), r.uniform(2.4, 3.6), r.uniform(2, 7), r.uniform(0, .5)) for _ in HT]
    CF = [(hb((S0.TOM(), MUST(), PETR(), CREAM())[i % 4], None, (0, 0, -9), (.024, .002, .034), bevel=0), r.uniform(-2.4, 2.4), r.uniform(2.4, 5), r.random(), r.uniform(.6, 1.2), r.uniform(2, 7)) for i in range(110)]
    z = C0.ziad()
    TP = []
    for i in range(2):
        E = K.empty("tpt", (0, 0, 0))
        V.lathe("tpt", [(.022, 0), (.024, .34), (.045, .46), (.13, .58), (.14, .585)], O.BRASS(), E, n=50)
        hb(S0.TOM(), E, (0, -.0, .22), (.09, .004, .10), bevel=0)
        TP.append(E)
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(t, 1.2, 1.)
        for E, (x, y, v, w, p) in zip(HT, HQ):
            f = ((.55 * t + p) % 1) * 1.5
            E.location, E.rotation_euler = (x, y, 1.1 + v * f - 2.3 * f * f), (w * f, .5 * w * f, 0)
        for o, x, y, p, v, w in CF:
            f = (.35 * v * t + p) % 1
            o.location, o.rotation_euler = (x + .1 * math.sin(4 * t + 6 * p), y, 3.1 - 3.1 * f), (w * t, .6 * w * t, 0)
        s = math.sin(7 * t)
        j = abs(math.sin(7 * t))
        bu(T, t, lt, b, -.35 + .12 * s, 3.2, .45 * s, z=.16 * j, look=(.2 * s, .2), wide=1.35, brow=.5, tilt=.12 * s, arms=(2.6 + .3 * s, 2.6 - .3 * s), blink=lt - 1.2)
        d.put(t, (.68, 3.3, .02 + .22 * abs(math.sin(7 * t + .6))), -.15 - .3 * s, up=1., look=(-.2, .2), wide=1.3, brow=.7, s=.85, wave=1., jaw=.8 * j, blink=lt - 1.7)
        z.location = (1.62, 3.9, 0)
        zi(T, t, z, (.44, -.22, 1.60 + .12 * s, .1, .8), (-.44, -.22, 1.60 - .12 * s, -.1, .8), 1, yaw=-.3, tilt=.06 * s, brows=1.1, blink=lt - .8)
        for q, E in zip((-1, 1), TP):
            E.location, E.rotation_euler = (q * 1.55 - .35, 3.0, 1.55 + .04 * s), (-.5, -q * .9, 0)
        dolly(u, (-.45, .10, 1.10), (.25, .15, 1.45), (.05, 3.8, 1.22), (.05, 3.8, 1.22), 28, (-.07, .06))
        return {}
    return anim


def s_most(S, T):
    """A shelf of ten small glass beds; out of seven a head comes, looks left and right in time with the others; Ziad goes along with a soft brush of light... with a tray of tiny breakfast."""
    _lab(1.2)
    BD = []
    for i in range(10):
        x, zz = -.55 + .46 * (i % 5), .74 + .62 * (i // 5)
        E = K.empty("bdd", (x, 3.75, zz))
        V.lathe("bdd", [(0, .0), (.19, .0), (.20, .02), (.205, .11), (.195, .11), (.18, .02)], GLASS(.12), E, n=40)
        ball(S0.TOM(), E, (0, 0, .02), (.17, .17, .03))
        BD.append((E, Dab(par=E, bow=False), i not in (3, 5, 9)))
    hb(O.WOOD(1), None, (.38, 3.80, 1.34), (1.25, .24, .025), bevel=.008)
    for x in (-.85, 1.6):
        hb(O.WOOD(1), None, (x, 3.85, 1.05), (.03, .22, .32), bevel=.006)
    z = C0.ziad()
    TR = K.empty("try", (0, 0, 0))
    cyl(O.BRASS(), TR, (0, 0, 0), .20, .018, n=50)
    for i in range(5):
        ball((GREEN(1), MUST())[i % 2], TR, (.10 * math.cos(1.26 * i), .10 * math.sin(1.26 * i), .035), (.035, .035, .025))
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        for i, (E, d, al) in enumerate(BD):
            k = ease(seg(u, .10 + .055 * i, .24 + .055 * i)) if al else 0.
            s = math.sin(3.2 * t)
            d.put(t, (0, .02, .03), -.1 if al else -1.1, tun=1 - k, up=.95 * k, wave=.3, look=(.7 * s, .1), wide=1.2, brow=.6, s=.30, blink=lt - 2.2, tilt=.10 * s * k)
        z.location = (lerp(-1.35, -1.12, u), 3.05, 0)
        c = Vector(z.location) + Vector((.46, -.24, 1.15))
        TR.location = c + Vector((.02, -.02, .06))
        zi(T, t, z, (.44, -.24, 1.15, .1, .9), (-.30, -.19, .98, 1.05, .35), 1, yaw=.60, brows=.7, blink=lt - 1.)
        dolly(u, (-.35, .35, 1.45), (.45, .65, 1.30), (-.05, 3.8, 1.18), (.30, 3.8, 1.12), 29, (.04, -.04))
        return {}
    return anim


def s_touched(S, T):
    """Quieter: Burghi takes his hat off before a second shelf, the beds without lids; the light falls on them amber; he counts with one claw, slower and slower; one bow tie lies there."""
    _lab(.85)
    b = master(hat_=False)
    HT = K.empty("hts", (0, 0, 0))
    tophat(HT, .95)
    BD = []
    for i in range(8):
        x, y = -.10 + .42 * (i % 4), 3.55 + .32 * (i // 4)
        E = K.empty("bdd", (x, y, .74))
        V.lathe("bdd", [(0, .0), (.17, .0), (.18, .02), (.185, .10), (.175, .10), (.16, .02)], GLASS(.12), E, n=40)
        d = Dab(par=E, bow=False)
        d.put(0, (0, 0, .02), 0, tun=1., s=.27, rot=(0, 0, -1.1 + .2 * i))
        BD.append(E)
    BW = K.empty("bwt", (-.42, 3.50, .77))
    for q in (-1, 1):
        ball(S0.TOM(), BW, (q * .075, 0, 0), (.070, .046, .024), (0, 0, q * .2))
    ball(CREAM(), BW, (0, 0, .01), (.026, .026, .022))
    l = K.light("SPOT", (.6, 3.4, 2.7), 120, (1, .72, .36), .15)
    l.data.spot_size = 1.1
    l.visible_glossy = False
    keylight(.75, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .30))
        n = 6 * (1 - (1 - seg(u, .32, .95)) ** 2)
        p = abs(math.sin(PI * n)) * (u > .32)
        HT.location = Vector((-.95, 3.24, 1.70)).lerp(Vector((-1.36, 2.98, .92)), k)
        HT.rotation_euler = (-.12, lerp(.1, .35, k), 0)
        bu(T, t, lt, b, -.95, 3.2, .55, look=(lerp(.3, .75, seg(u, .3, .9)), -.55), wide=lerp(1.2, .85, k), brow=1.2, tilt=.06, nod=.12 * k, arms=(lerp(2.6, 1.45, k), 1.5 + .22 * p), blink=lt - 1.1)
        dolly(u, (.30, .35, 1.50), (.0, .75, 1.35), (.0, 3.7, 1.05), (.08, 3.7, .98), 29, (-.03, .02))
        return {}
    return anim


def s_died(S, T):
    """Dawn at the window; Ziad puts a small dry flower to each still bed; in the last one a paw twitches, a head rises slowly, tired; he holds his little finger to it."""
    _lab(.95)
    BD = []
    for i in range(6):
        x = -.40 + .42 * i
        E = K.empty("bdd", (x, 3.62, .74))
        V.lathe("bdd", [(0, .0), (.18, .0), (.19, .02), (.195, .11), (.185, .11), (.17, .02)], GLASS(.12), E, n=40)
        d = Dab(par=E, bow=False)
        F = K.empty("flw", (.0, -.23, .02), E)
        for j in range(5):
            ball(MUST(), F, (.034 * math.cos(1.257 * j), 0, .06 + .034 * math.sin(1.257 * j)), (.026, .010, .026))
        ball(LEATHER(), F, (0, -.008, .06), .016)
        BD.append((E, d, F))
    hb(glow("o_dwn", (1, .62, .26), .8), None, (1.7, 6.24, 3.0), (.75, .01, .62), bevel=0)
    for q in (-1, 0, 1):
        hb(O.WOOD(1), None, (1.7 + .75 * q, 6.2, 3.0), (.04, .04, .66), bevel=.01)
        hb(O.WOOD(1), None, (1.7, 6.2, 3.0 + .62 * q), (.78, .04, .035), bevel=.01)
    z = C0.ziad()
    l = K.light("SPOT", (1.7, 3.3, 2.6), 60, (1, .80, .46), .15)
    l.data.spot_size = .9
    l.visible_glossy = False
    keylight(.95, (0, 2.8, 1.3))

    def anim(t, lt, u):
        g = seg(u, .02, .48) * 5
        for i, (E, d, F) in enumerate(BD):
            k = ease(min(1, max(0, g - i))) if i < 5 else 0
            F.scale = (k + .001,) * 3
            a = ease(seg(u, .56, .84)) if i == 5 else 0.
            d.put(t * (i == 5), (0, .02, .03), lerp(-1.1, -.35, a), tun=1 - a, up=.7 * a, look=(-.6, .2), wide=.75, brow=.5, s=.34, blink=lt - 3.4)
        z.location = (lerp(-1.25, .55, ease(seg(u, .0, .56))), 4.35, 0)
        x = lerp(-.40, 1.36, min(1, g / 5)) if u < .5 else lerp(1.36, 1.55, ease(seg(u, .74, .84)))
        h = Vector((x, 3.50, .98 + .06 * abs(math.sin(PI * g)) * (u < .5))) - Vector(z.location)
        zi(T, t, z, (h.x if h.x > .1 else .1, max(-.62, h.y), h.z, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, pitch=.24, lean=.06, brows=.8, blink=lt - 1.2)
        dolly(u, (-.35, .45, 1.45), (.75, .85, 1.25), (.0, 3.9, 1.12), (.85, 3.8, .98), 29, (.04, -.03))
        return {}
    return anim


def s_parasol(S, T):
    """The two of them walk along the ring's edge in the evening: Burghi holds a tiny paper parasol over Dabdoub on his arm; he looks at the lamp, moves the parasol a finger to the left; the snail has one too."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    b = master()
    d = Dab()

    def para(s=1., par=None):
        U_ = K.empty("umb", (0, 0, 0), par)
        n, m = 49, 10
        a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        rr = .50 * f * (1 - .05 * np.abs(np.sin(4 * a)) * f)
        Q_ = np.stack([rr * np.cos(a), rr * np.sin(a), .16 * (1 - f)], -1).reshape(-1, 3)
        for g in range(2):
            K.mesh("umb", Q_, [q for i, q in enumerate(OK.grid(n, m)) if (((i % (n - 1)) // 6) % 2) == g], (S0.TOM(), MUST())[g], U_).modifiers.new("s", "SOLIDIFY").thickness = .008
        K.tube("umb", [(0, 0, .22), (0, 0, -.62)], .012, O.WOOD(1), U_)
        U_.scale = (s,) * 3
        return U_
    U1 = para(1.)
    SN = C0.snail("7", .8)
    U2 = para(.6, SN)
    U2.location = (0, 0, .95)
    LP = ball(glow("o_lon", (1, .72, .24), 1.1), None, (1.9, 4.8, 2.75), .20)
    assert LP
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        pu.put(t, .3, .8)
        x = lerp(-1.25, -.35, u)
        q = ease(seg(u, .56, .66))
        d.put(t, (x + .95, 3.25, .02), .75, walk=.8 * (u < .9) + .1, look=(-.2, .1), wide=1.05, brow=.4, s=.85, blink=lt - 1.2)
        U1.location, U1.rotation_euler = (x + .88 + .12 * q, 3.12, 1.38 + .02 * math.sin(5 * t)), (0, lerp(.10, .28, q), 0)
        SN.location, SN.rotation_euler = (lerp(1.05, 1.75, u) - .0, 3.95, 0), (0, 0, 0)
        bu(T, t, lt, b, x, 3.35, .40, look=(lerp(.7, .7, q), lerp(-.3, .5, seg(u, .42, .52)) if u < .6 else -.2), wide=1.1, brow=.5, tilt=.05 * math.sin(4 * t), arms=(1.4, 1.95 + .05 * q), blink=lt - 1.3)
        dolly(u, (-.75, -.15, 1.25), (.10, .10, 1.30), (-.35, 3.9, 1.10), (.15, 3.9, 1.08), 28, (-.04, .04))
        return {}
    return anim
