"""FILM 45, scene 15: the boat of newspapers, and what was in the parcel.

Lines: 0 Z and after many years... they made a boat of ice and newspapers! | 1 B forty kilometres an hour! the fastest news in history! | 2 Z then it began to leak... so they came back quickly! | 3 B I learned the secret, Ziad! ice alone breaks... | 4 Z and wood alone is crumbs... and together they turn a bullet back! | 5 B and now open the secret parcel! what were you carrying all this time? | 6 Z a sweet of ice! and it did not melt... for in it are crumbs of wood! | 7 B ouch! my teeth! | 8 Z follow us. for in the next film, thousands of bears... fell on the Moon!"""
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
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Sea, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (1, 1, "Wikipedia"), (2, 2, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_paper)), dict(t0=w(1) - .3, f=live(s_fast)), dict(t0=w(2) - .3, f=live(s_leak)), dict(t0=w(3) - .3, f=live(s_alone)),
            dict(t0=w(4) - .3, f=live(s_together)), dict(t0=w(5) - .3, f=live(s_parcel)), dict(t0=w(6) - .3, f=live(s_lolly)), dict(t0=w(7) - .3, f=live(s_teeth)),
            dict(t0=w(8) - .3, f=live(s_moon))]


def _print(par, x, y, z_, w, h, rot=(0, 0, 0), seed=1):
    """A bit of printed news: a head line and grey rows, no letters."""
    r = random.Random(seed)
    E = K.empty("prt", (x, y, z_), par)
    E.rotation_euler = rot
    hb(CREAM(), E, (0, 0, 0), (w, .004, h), bevel=0)
    hb(INK(), E, (0, -.006, h * .68), (w * .82, .002, h * .13), bevel=0)
    for i in range(5):
        for q in (-1, 1):
            hb(INK(), E, (q * w * .44, -.006, h * (.38 - .27 * i)), (w * .36 * r.uniform(.8, 1), .002, h * .035), bevel=0)
    if seed % 2:
        hb(LEATHER(), E, (w * .44, -.008, -h * .30), (w * .36, .002, h * .30), bevel=0)
    return E


class Boat:
    """The boat of frozen news: hull in ice with sheets inside, an outboard motor at the stern, bow at -y. put(t, loc, yaw, pitch, roll)."""

    def __init__(self, s=1., hole=False):
        self.E = E = K.empty("bot", (0, 0, 0))
        E.scale = (s,) * 3
        n, k = 40, 9
        f = np.linspace(0, 1, n)
        w = .50 * np.minimum(1, (f / .55)) ** .62
        yy = -1.35 + 2.5 * f
        P_ = []
        for j in range(k):
            a = PI * j / (k - 1)
            P_.append(np.stack([-w * math.cos(a), yy, .42 - (.40 * math.sin(a) ** .6) * (.35 + .65 * np.minimum(1, f / .4)) + .16 * (1 - f) ** 3], -1))
        im = K.pbr("i_nws", (.56, .60, .46), .25, bump=1.2, bscale=6, coat=.7, col2=(.36, .42, .33), cscale=7)
        o = K.mesh("bot", np.concatenate(P_), OK.grid(n, k), im, E)
        o.modifiers.new("s", "SOLIDIFY").thickness = .05
        hb(im, E, (0, 1.15, .24), (.46, .03, .20), bevel=.02)
        for q in (-1, 1):
            K.tube("rim", [(q * (w[i] + .01), yy[i], .43 + .16 * (1 - f[i]) ** 3) for i in range(0, n, 3)] + [(q * w[-1], yy[-1], .43)], .035, WICE(), E)
        r = random.Random(3)
        for i in range(12):
            q = 1 if i % 2 else -1
            y = -.35 + .27 * (i // 2)
            _print(E, q * (.50 * min(1, ((y + 1.35) / 2.5 / .55)) ** .62 + .035), y, .27 + .04 * (i % 3), .13, .13, (0, r.uniform(-.3, .3), q * (PI / 2 - .05)), i)
        for y in (-.1, .62):
            hb(O.WOOD(1), E, (0, y, .33), (.44, .11, .022), bevel=.01)
        self.M = M = K.empty("mtr", (0, 1.24, .42), E)
        hb(S0.TOM(), M, (0, .06, .16), (.12, .16, .14), bevel=.05)
        hb(INK(), M, (0, .05, -.22), (.035, .07, .28), bevel=.02)
        K.tube("mtr", [(0, -.05, .16), (0, -.38, .22)], .022, INK(), M)
        self.P = K.empty("prp", (0, .15, -.46), M)
        for i in range(3):
            hb(O.BRASS(), self.P, (.06 * math.cos(2.1 * i), 0, .06 * math.sin(2.1 * i)), (.06, .01, .028), (0, -2.1 * i, 0), .008)

    def put(self, t, loc, yaw=0., pitch=0., roll=0.):
        self.E.location, self.E.rotation_euler = loc, (pitch, roll, yaw)
        self.P.rotation_euler = (0, 30 * t, 0)
        self.M.rotation_euler = (0, 0, .12 * math.sin(2 * t))


def s_paper(S, T):
    """A yard by the sea: newspapers fly out of a stack, dive into a trough of water in the form of a boat, layer after layer; frost runs over it; two makers in overalls clap their hands: there lies a boat covered with news."""
    P.air("sun44", 1.15)
    hb(O.WOOD(1), None, (0, 4.2, -.05), (5, 2.6, .05), bevel=0)
    for i in range(20):
        hb(O.WOOD(i % 3), None, (-3.4 + .36 * i, 4.2, .004), (.175, 2.6, .006), bevel=0)
    sea = Sea(None) if False else None
    BO = Boat(1.0)
    BO.E.rotation_euler = (0, 0, 1.15)
    r = random.Random(4)
    for i in range(16):
        hb(CREAM() if i % 3 else LEATHER(), None, (-1.55, 4.9, .05 + .055 * i), (.30, .24, .024), (0, 0, r.uniform(-.2, .2)), .004)
    PG = []
    for i in range(16):
        PG.append(_print(None, 0, 0, -9, .22, .28, (0, 0, 0), i))
    for q in (-1, 1):
        hb(O.WOOD(0), None, (.35 + .55 * q, 4.4 + .25 * q, .12), (.10, .60, .12), (0, 0, 1.15), .02)
    ff = [Z.folk("mason", (0, 0, 0), 0, .88), Z.folk("lady", (0, 0, 0), 0, .86)]
    z = D0.ziad()
    fm = K.pbr("i_frs", (.70, .78, .60), .5, sss=.3, bump=1., bscale=20)
    FR = []
    for i in range(60):
        o = K.prim("cone", "fro", fm, BO.E, loc=(r.choice((-1, 1)) * r.uniform(.38, .50), r.uniform(-.7, 1.1), .46), rot=(r.uniform(-.6, .6), r.uniform(-.6, .6), 0), radius1=.022, radius2=.002, depth=.11, vertices=6)
        FR.append((o, r.random()))
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        BO.put(t, (.35, 4.4, .20), 1.15)
        BO.E.scale = (1, 1, max(.12, .15 + .85 * k))
        BO.M.scale = (max(.001, ease(seg(u, .72, .80))),) * 3
        for i, E in enumerate(PG):
            f = seg(u, .02 + .034 * i, .16 + .034 * i)
            if not 0 < f < 1:
                E.location = (0, 0, -9)
                continue
            a, c = Vector((-1.55, 4.9, .95)), Vector((.35 + .4 * math.sin(3 * i), 4.4 + .2 * math.cos(3 * i), .40))
            E.location = a.lerp(c, f) + Vector((0, -.5 * math.sin(PI * f), (1.1 + .3 * math.sin(i)) * 4 * f * (1 - f) * .55))
            E.rotation_euler = (5 * f + i, 3 * f, 4 * f * math.sin(i))
        for o, q in FR:
            o.scale = (max(.001, ease(seg(u, .50 + .16 * q, .58 + .16 * q))),) * 3
        c = .10 * abs(math.sin(9 * t)) * (u > .70)
        for i, f in enumerate(ff):
            f.R.location, f.R.rotation_euler = ((1.55, 4.9, 0) if i == 0 else (-.35, 5.7, 0)), (0, 0, (-.6, .1)[i])
            s = math.sin(7 * t + 2 * i) * (u < .6)
            f.pose(t, look=((-.4, .2)[i], -.3), wide=1.1, brow=.7, yaw=0, nod=.08, tilt=0, lean=.06, talk=0, blink=lt - .9 - .5 * i, a=(.10 + c, -.40, 1.05 + .12 * s), b=(-.10 - c, -.40, 1.05 - .12 * s), bob=.01)
        z.location = (-.98, 3.2, 0)
        zi(T, t, z, (.44, -.14, 1.22 + .03 * math.sin(3 * t), .2, .8), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.5, brows=.9, blink=lt - .8)
        dolly(u, (-.55, -1.05, 1.65), (.25, -1.15, 1.50), (-.10, 4.4, 1.02), (.12, 4.4, .92), 26, (-.05, .04))
        return {}
    return anim


def s_fast(S, T):
    """Full speed: the boat stands on its tail, spray like wings, the newspapers' pages flutter; Burghi at the bow, coat flat behind, moustache over his eyes, reads the news from the bow; a gull with a bag cannot keep up."""
    P.air("sea45", 1.3)
    sea = Sea()
    BO = Boat(1.05)
    b, ts = agent(hat_=False)
    z = D0.ziad()
    r = random.Random(4)
    sm = K.pbr("i_spr", (.80, .88, .72), .2)
    SP = [(ball(sm, None, (0, 0, -9), 1), (-1, 1)[i % 2], r.random(), r.uniform(.7, 1.5), r.uniform(.03, .10)) for i in range(120)]
    ICB = [(K.prim("ico_sphere", "brg", WICE(), None, loc=(0, 0, 0), radius=1, subdivisions=1, scale=(r.uniform(.4, .9), .5, r.uniform(.3, .8))), r.uniform(-9, 9), r.uniform(8, 13)) for _ in range(9)]
    PG = [_print(None, 0, 0, -9, .16, .20, (0, 0, 0), i) for i in range(8)]
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(3.2 * t)
        for o, x, y in ICB:
            o.location = ((x + 4.5 * t + 9) % 18 - 9, y, .05)
        w = .05 * abs(math.sin(7 * t))
        BO.put(t, (.25, 4.1, .12 + w), -1.15, -.16 + .05 * math.sin(7 * t), .06 * math.sin(3 * t))
        yaw = -1.15
        d = Vector((math.sin(yaw), -math.cos(yaw), 0))
        n_ = Vector((-d.y, d.x, 0))
        c = Vector((.25, 4.1, 0))
        for o, q, p, v, s in SP:
            f = (1.9 * t + p) % 1
            o.location = c + d * (.55 - 2.2 * f) + n_ * q * (.45 + .9 * v * f) + Vector((0, 0, .12 + 2.0 * v * f * (1 - f)))
            o.scale = (s * (.5 + f),) * 3
        p = c + d * .55
        bu(T, t, lt, b, p.x, p.y, -.65, z=.40 + w, look=(-.5, .1), wide=1.5, brow=1., tilt=-.10 + .04 * math.sin(9 * t), arms=(2.3, 1.9 + .2 * math.sin(9 * t)), blink=lt - 1.2)
        ts.put(t, .8 + .2 * math.sin(20 * t))
        z.location = tuple(c - d * .45 + Vector((0, 0, -.05 + w)))
        s = .02 * math.sin(16 * t)
        zi(T, t, z, (.40, .08, .92 + s, .2, .3), (-.34, -.28, 1.05 + s, -.2, .5), 1, yaw=-.55, lean=.10, brows=1., blink=lt - .8)
        for i, E in enumerate(PG):
            f = (.9 * t + i / 8) % 1
            E.location = c - d * (.4 + 3.2 * f) + Vector((0, .2 * math.sin(4 * i), .8 + .9 * f + .2 * math.sin(6 * f + i)))
            E.rotation_euler = (4 * f + i, 5 * f, 3 * f)
        dolly(u, (-.65, -1.15, 1.05), (.15, -1.35, 1.35), (-.05, 4.2, .98), (-.05, 4.2, 1.02), 25, (-.10, .08))
        return {}
    return anim


def s_leak(S, T):
    """A fountain comes through the headline, a second one through the weather; Ziad's hand on one, foot... Burghi's hat on the other, he bails with a tea cup; the boat, half under, turns on the spot and hops back to the pier like a frog."""
    P.air("sea45", 1.2)
    sea = Sea()
    BO = Boat(1.05)
    b, ts = agent(hat_=False)
    z = D0.ziad()
    wm = K.pbr("i_bwt", (.05, .34, .27), .04, coat=1.)
    r = random.Random(4)
    JT = [(ball(wm if i % 3 else CREAM(), None, (0, 0, -9), 1), i % 2, r.random(), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.02, .05)) for i in range(110)]
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, .01), (.05, .01), (.075, .10), (.07, .10), (.045, .02)], CREAM(), CP, n=36)
    CD = [(ball(wm, None, (0, 0, -9), .022), random.Random(i).uniform(-.1, .1), i / 9) for i in range(9)]
    for i in range(6):
        hb(O.WOOD(i % 3), None, (2.05 + .26 * i, 4.4, .28), (.12, .9, .03), bevel=.01)
    for y in (3.7, 5.1):
        cyl(O.WOOD(0), None, (2.0, y, .1), .06, .9)
    keylight(1.2, (0, 2.9, 1.3))

    def anim(t, lt, u):
        sea.put(1.4 * t)
        k = ease(seg(u, .55, .98))
        hp = abs(math.sin(3 * PI * seg(u, .55, .98)))
        yaw = lerp(1.35, 1.35 + 2 * PI, ease(seg(u, .42, .66))) if u < .66 else 1.35
        c = Vector((lerp(-.25, .85, k), 4.1, lerp(.06, -.02, seg(u, .1, .5)) + .35 * hp * (u > .55)))
        BO.put(t, c, yaw, -.05 + .10 * math.sin(6 * t) * .3, .08 * math.sin(4 * t))
        d = Vector((math.sin(yaw), -math.cos(yaw), 0))
        P1, P2 = c + d * .15 + Vector((0, 0, .35)), c - d * .62 + Vector((0, 0, .35))
        for o, j, p, a, h, s in JT:
            f = (1.7 * t + p) % 1
            src = (P1, P2)[j]
            on = u > (.04, .20)[j]
            w = (2.6 + .5 * h) * (.9 if j else 1.)
            zz = w * f - 2.6 * f * f * 1.1
            o.location = src + Vector((a * .32 * f, h * .25 * f, max(0, zz * .55))) if on else (0, 0, -9)
            o.scale = (s * (.8 + .5 * f),) * 3
        p = c + d * .55
        s = math.sin(8 * t)
        bu(T, t, lt, b, p.x, p.y, .25, z=.32 + c.z, look=(-.5 * s, -.2), wide=1.5, brow=1.1, tilt=.12 * s, arms=(1.9 + .5 * s, 1.3), blink=9)
        ts.put(t, .9)
        CP.location, CP.rotation_euler = (p.x + .48, p.y - .30, 1.05 + c.z + .14 * s), (0, 1.2 * max(0, s), 0)
        for o, x, q in CD:
            f = (1.3 * t + q) % 1
            o.location = (p.x + .56 + .7 * f, p.y - .3 + x, 1.12 + c.z + .8 * f * (1 - f) - .9 * f * f)
        z.location = tuple(c - d * .50 + Vector((0, 0, -.10)))
        zi(T, t, z, (.20, -.36, .92 + .04 * s, .1, .1), (-.22, -.34, .92 - .04 * s, -.1, .1), 1, yaw=.15 * s, pitch=.12, lean=.10, brows=.2, blink=lt - .8)
        dolly(u, (.45, -1.25, 1.65), (.15, -1.35, 1.45), (-.10, 4.2, 1.02), (.40, 4.2, .95), 25, (.08, -.07))
        return {}
    return anim


def s_alone(S, T):
    """On the pier in the evening, two stools: Burghi as a professor with a small cube on his claw; he lays it down, knocks it with one spoon: it is snow; he bows his hat, a tear freezes."""
    P.air("warm45", 1.2)
    sea = Sea()
    for i in range(16):
        hb(O.WOOD(i % 3), None, (-2.9 + .36 * i, 3.4, .28), (.175, 1.1, .03), bevel=.01)
    cyl(O.WOOD(0), None, (.62, 3.2, .62), .30, .62, n=50)
    for zz in (.42, .82):
        ring(O.BRASS(), None, (.62, 3.2, zz), .305, .016)
    CU = K.empty("cub", (.62, 3.15, 1.08))
    block(CU, (0, 0, 0), (.15, .14, .15))
    ey = Eyes(CU, (0, -.155, .03), .62)
    D_ = Shards(70, WICE(), (.010, .040), 3)
    SPN = K.empty("spn", (0, 0, 0))
    sm = K.pbr("i_slv", (.62, .60, .46), .18, metal=.9)
    cyl(sm, SPN, (0, 0, -.12), .012, .34)
    ball(sm, SPN, (0, 0, .10), (.055, .018, .075))
    b, ts = agent()
    keylight(1.2, (0, 2.8, 1.3))
    hit = .62

    def anim(t, lt, u):
        sea.put(t)
        c = 1 - abs(u - hit) / .05 if abs(u - hit) < .05 else 0
        up = ease(seg(u, .40, .56))
        d = (u - hit) * lt / max(u, 1e-6)
        D_.put(d, (.62, 3.15, 1.05), .75, .33)
        CU.scale = (1 if d <= 0 else .001,) * 3
        ey.put(look=(-.7, .1 + .5 * up), wide=lerp(.95, 1.5, up), brow=lerp(.5, 1.2, up), blink=lt - .9 if up <= 0 else 9)
        bu(T, t, lt, b, -.32, 3.05, .35, z=.30, look=(.6, lerp(0, -.3, up)), wide=lerp(1., .85, seg(u, .7, .8)), brow=lerp(.6, -.4, seg(u, .7, .8)), tilt=.05 * math.sin(2.4 * t), nod=.12 * seg(u, .72, .85), arms=(lerp(1.5 + .2 * math.sin(4 * t), 2.0, up) - .65 * c, lerp(1.0, 1.6, seg(u, .1, .2))), blink=lt - 1.2)
        ts.put(t, 0)
        SPN.location, SPN.rotation_euler = (.22 + .10 * c, 2.72, 1.42 + .16 * up - .28 * c), (.1, .3 + .9 * c, 0)
        dolly(u, (-.35, -.55, 1.55), (.15, -.45, 1.55), (.0, 3.3, 1.18), (.12, 3.3, 1.18), 27, (-.04, .04))
        return {}
    return anim


def s_together(S, T):
    """Ziad lets crumbs of wood run through his fingers: the wind takes them; he claps ice and crumbs together: a block with a grin; ping: the bullet with the face comes, bounces off, holds its head, salutes and flies off."""
    P.air("warm45", 1.2)
    sea = Sea()
    for i in range(16):
        hb(O.WOOD(i % 3), None, (-2.9 + .36 * i, 3.4, .28), (.175, 1.1, .03), bevel=.01)
    cyl(O.WOOD(0), None, (.55, 3.35, .62), .34, .62, n=50)
    BL = K.empty("cub", (.55, 3.30, 1.16))
    block(BL, (0, 0, 0), (.25, .22, .23), True)
    ey = Eyes(BL, (0, -.235, .06), .95)
    MO = K.tube("bmo", [(-.09 + .0225 * i, -.226, -.07 - .045 * (1 - (i / 4 - 1) ** 2)) for i in range(9)], .013, INK(), BL)
    gm = K.pbr("i_crb", (.52, .30, .095), .8)
    r = random.Random(5)
    FC = [(hb(gm, None, (0, 0, -9), [r.uniform(.006, .018) for _ in range(3)], (r.random() * 3, r.random() * 3, 0), 0), r.uniform(-.04, .04), r.random(), r.uniform(.4, 1.2)) for _ in range(90)]
    B_ = K.empty("bul", (0, 0, 0))
    B_.scale = (1.25,) * 3
    V.lathe("bul", [(0, -.10), (.055, -.10), (.055, .04), (.045, .09), (.02, .125), (0, .13)], O.BRASS(), B_, n=40).rotation_euler = (PI / 2, 0, 0)
    be = Eyes(B_, (0, -.105, .03), .34)
    RN = [ring(MUST(), None, (0, 0, -9), 1., .05, (0, PI / 2 - .5, 0)) for _ in range(3)]
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))
    hit = .72

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .34, .46))
        z.location = (-.62, 3.25, .31)
        cl = seg(u, .40, .46)
        zi(T, t, z, (lerp(.30, .66, k), lerp(-.34, -.06, k), lerp(1.30, 1.05, k), .1, .6), (lerp(-.26, -.24, k), -.28, lerp(1.0, 1.0, k), -.1, .3), 1, yaw=lerp(.15, .5, k), brows=.9, blink=lt - .8)
        for o, x, p, v in FC:
            f = (1.1 * t + p) % 1
            o.location = (-.32 + x + .9 * v * f * f, 2.90 + .2 * x, 1.60 - .9 * f) if u < .34 else (0, 0, -9)
            o.rotation_euler = (9 * f, 7 * f, 0)
        s = max(.001, ease(seg(u, .42, .50)))
        BL.scale = (s * (1 + .25 * math.sin(PI * s)),) * 3
        d = (u - hit) * lt / max(u, 1e-6)
        ey.put(look=(.7, .1) if u < hit else (.3, .3), wide=1.0, blink=lt - 2.1, brow=.5)
        BL.location = (.55 - .03 * math.exp(-6 * max(0, d)) * (d > 0), 3.30, 1.16)
        P0 = Vector((.88, 3.22, 1.20))
        if u < .58:
            B_.location = (0, 0, -9)
        elif d < 0:
            f = seg(u, .58, hit)
            B_.location = Vector((2.6, 2.7, 1.45)).lerp(P0, f)
            B_.rotation_euler = (0, 0, -1.15)
        else:
            f = min(1, d / .35)
            hv = Vector((1.28, 2.85, 1.55 + .03 * math.sin(6 * t)))
            q = seg(u, .92, 1.)
            B_.location = P0.lerp(hv, ease(f)) + Vector((2.2 * q * q, 0, .6 * q))
            B_.rotation_euler = (0, 3 * (1 - f), -.45 + .15 * math.sin(9 * t) * (1 - q))
        be.put(look=(-.3, -.1) if d < 0 else (.4 * math.cos(9 * t), .4 * math.sin(9 * t)), wide=1.2, brow=-.8 if d < 0 else 1., blink=9)
        for i, o in enumerate(RN):
            q = d - .08 * i
            o.location, o.scale = (P0 if 0 < q < .5 else (0, 0, -9)), (.04 + .8 * max(0, q),) * 3
        dolly(u, (.35, -.55, 1.55), (.05, -.75, 1.55), (-.15, 3.4, 1.25), (.12, 3.4, 1.22), 27, (.04, -.04))
        return {}
    return anim


def s_parcel(S, T):
    """The parcel on the barrel, steaming, tied; Burghi with a stethoscope, then with a bomb disposal shield, a very long stick with a hook; pulls the string from three metres; Ziad beside it, arms... hands calmly folded, blinks."""
    P.air("warm45", 1.2)
    sea = Sea()
    for i in range(18):
        hb(O.WOOD(i % 3), None, (-3.1 + .36 * i, 3.4, .28), (.175, 1.1, .03), bevel=.01)
    cyl(O.WOOD(0), None, (.70, 3.15, .62), .30, .62, n=50)
    for zz in (.42, .82):
        ring(O.BRASS(), None, (.70, 3.15, zz), .305, .016)
    pc = parcel(None, (.70, 3.12, 1.18), 1.45)
    SM = Puffs(12, (.80, .84, .66), .12)
    b, ts = agent()
    SD = K.empty("shl", (0, 0, 0))
    n = 24
    x, y = np.meshgrid(np.linspace(-.36, .36, n), np.linspace(-.52, .52, n))
    K.mesh("shl", np.stack([x, .5 * x * x - .0, y], -1).reshape(-1, 3), OK.grid(n, n), PETR(), SD).modifiers.new("s", "SOLIDIFY").thickness = .03
    hb(K.pbr("i_gla", (.80, .84, .62), .03, coat=1., alpha=.25), SD, (0, -.03, .28), (.22, .03, .09), bevel=.01)
    ball(O.BRASS(), SD, (0, -.03, -.08), (.09, .04, .09))
    SK = K.tube("stc", [(0, 0, 0)] * 6, .016, O.WOOD(2), None)
    HK = K.tube("hok", [(0, 0, 0)] * 6, .012, O.BRASS(), None)
    ST = K.tube("str", [(0, 0, 0)] * 6, .010, CREAM(), None)
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        SM.put(t, (.70, 3.10, 1.45), (.05, 0, .35), .07)
        k = ease(seg(u, .20, .50))
        s = .012 * math.sin(21 * t) * k
        bx = lerp(-.35, -1.15, k)
        bu(T, t, lt, b, bx, 3.25, .75, z=.30 - .10 * k, look=(.6, 0), wide=lerp(1.1, 1.5, k), brow=lerp(.5, 1.1, k), tilt=.05 * math.sin(3 * t), arms=(1.75, 1.3), blink=lt - 1.2)
        ts.put(t, 0)
        g = ease(seg(u, .10, .22))
        SD.location, SD.rotation_euler = (bx + .22, 2.75, lerp(-.9, .92, g)), (-.08, 0, .55)
        a = Vector((bx + .42, 2.72, 1.18))
        tp = Vector((.52, 2.92, 1.30 + s * 3))
        e = a.lerp(tp, ease(seg(u, .40, .62)))
        pl = ease(seg(u, .74, .90))
        e = e + Vector((-.5 * pl, 0, .10 * pl))
        A.pts(SK, [a.lerp(e, i / 5) + Vector((0, 0, -.05 * math.sin(PI * i / 5) + s)) for i in range(6)])
        A.pts(HK, [e + Vector((.05 * math.sin(q), 0, .05 * math.cos(q) - .05)) for q in np.linspace(0, 4, 6)])
        c0 = Vector((.70, 2.99, 1.42))
        A.pts(ST, [c0.lerp(e + Vector((.04, 0, -.06)), i / 5) if u > .62 else c0 + Vector((.004 * i, 0, 0)) for i in range(6)])
        pc.rotation_euler = (0, .10 * math.sin(26 * t) * (u > .62) * (1 - pl) - .10 * pl, 0)
        z.location = (1.32, 3.5, .31)
        zi(T, t, z, (.10, -.34, 1.0, .1, .1), (-.08, -.36, 1.0, -.1, .1), 1, yaw=-.45, tilt=.05, brows=.5, blink=(lt * .9) % 1.7 - .8)
        dolly(u, (.35, -1.05, 1.55), (-.05, -1.15, 1.50), (.10, 3.5, 1.20), (.05, 3.5, 1.18), 26, (.04, -.04))
        return {}
    return anim


def s_lolly(S, T):
    """The paper falls open like a flower: on a stick stands a mustard and cream ice lolly, crumbs glittering in it, a halo of cold; not one drop; Ziad lifts it into the evening sun like a cup; the sun gives up and sets."""
    P.air("warm45", 1.25)
    sea = Sea()
    for i in range(18):
        hb(O.WOOD(i % 3), None, (-3.1 + .36 * i, 3.4, .28), (.175, 1.1, .03), bevel=.01)
    cyl(O.WOOD(0), None, (.60, 3.15, .62), .32, .62, n=50)
    LP = lolly(None, (0, 0, 0), 1.5)
    pm = K.pbr("i_ppr", (.42, .26, .11), .85, bump=.6, bscale=18)
    PT = []
    for i in range(4):
        E = K.empty("ptl", (.60, 3.12, .95))
        E.rotation_euler = (0, 0, i * PI / 2)
        J = K.empty("ptj", (.12, 0, 0), E)
        K.mesh("ptl", np.array([(0, -.13, 0), (0, .13, 0), (.42, .16, 0), (.52, 0, .02), (.42, -.16, 0)]), [(0, 4, 3, 2, 1)], pm, J).modifiers.new("s", "SOLIDIFY").thickness = .008
        PT.append(J)
    hb(pm, None, (.60, 3.12, .945), (.13, .13, .006), bevel=0)
    SU = ball(glow("i_sn5", (1, .50, .10), 1.1), None, (-.4, 13, 2.2), .85)
    r = random.Random(4)
    SPK = [(K.prim("ico_sphere", "spk", CREAM(), None, loc=(0, 0, -9), radius=.018, subdivisions=1), r.uniform(0, 2 * PI), r.uniform(.22, .5), r.random()) for _ in range(26)]
    SM = Puffs(12, (.80, .84, .66), .12)
    b, ts = agent()
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .02, .20))
        for i, J in enumerate(PT):
            q = max(0, min(1, 1.3 * k - .1 * i))
            J.rotation_euler = (0, lerp(-1.5, .30, q) + .15 * math.sin(PI * q), 0)
        g = ease(seg(u, .34, .52))
        a = Vector((.60, 3.10, 1.155))
        z.location = (-.42, 3.35, .31)
        h = (lerp(.62, .34, g), lerp(-.34, -.32, g), lerp(.86, 1.45, g))
        zi(T, t, z, (*h, .1, .6), (-.26, -.26, 1.0, -.1, .1), 1, yaw=lerp(.5, .1, g), pitch=-.10 * g, brows=1., blink=lt - .8)
        c = Vector(z.location) + Vector(h) + Vector((.0, -.08, .26))
        LP.location = a.lerp(c, g) if g > 0 else a
        LP.rotation_euler = (0, .06 * math.sin(3 * t) * g, .5 * math.sin(1.3 * t))
        c = Vector(LP.location)
        SM.put(t, tuple(c), (.10, 0, .15), .07)
        for o, an, R, p in SPK:
            f = (.8 * t + p) % 1
            o.location = c + Vector((R * math.cos(an + t), -.05, R * math.sin(an + t)))
            o.scale = (math.sin(PI * f) + .001,) * 3
        SU.location = (-.4, 13, lerp(2.3, .1, ease(seg(u, .45, 1.))))
        bu(T, t, lt, b, 1.28, 3.3, -.50, z=.30, look=(-.6, lerp(-.1, .4, g)), wide=1.45, brow=1., tilt=.06 * math.sin(2 * t), arms=(1.4, 1.9), blink=lt - 1.3)
        ts.put(t, .4)
        dolly(u, (.45, -.55, 1.50), (-.05, -.85, 1.60), (.45, 3.4, 1.12), (.12, 3.6, 1.40), 27, (.04, -.04))
        return {}
    return anim


def s_teeth(S, T):
    """Burghi bites heartily: krrr: his jaw rings, the whole robot vibrates, a spring jumps out, the hat turns; the lolly has not even a scratch... a tooth mark; Ziad holds out the headless hammer from the kitchen: want to try?"""
    P.air("warm45", 1.2)
    sea = Sea()
    for i in range(18):
        hb(O.WOOD(i % 3), None, (-3.1 + .36 * i, 3.4, .28), (.175, 1.1, .03), bevel=.01)
    LP = lolly(None, (0, 0, 0), 1.6)
    b, ts = agent(hat_=False)
    H_ = bpy.data.objects["b_head"]
    HT = hat(H_)
    SPR = K.tube("spr", [(0, 0, 0)] * 40, .010, O.BRASS(), None)
    NT = ring(O.BRASS(), None, (0, 0, -9), .035, .016)
    RN = [ring(MUST(), None, (0, 0, -9), 1., .03, (PI / 2, 0, 0)) for _ in range(4)]
    HN = cyl(O.WOOD(1), None, (0, 0, 0), .034, .62)
    z = D0.ziad()
    keylight(1.2, (0, 2.8, 1.3))
    hit = .20

    def anim(t, lt, u):
        sea.put(t)
        k = ease(seg(u, .0, .12))
        d = (u - hit) * lt / max(u, 1e-6)
        v = math.sin(75 * d) * math.exp(-1.7 * d) if d > 0 else 0
        rl = seg(u, .50, .62)
        bu(T, t, lt, b, .35 + .03 * v, 3.15, -.10 + .10 * v, z=.30, look=(0, lerp(-.3, .3, rl)), wide=lerp(.7, 1.6, seg(u, hit, hit + .03)), brow=lerp(-.4, 1.2, seg(u, hit, hit + .03)), tilt=.16 * v + .08 * rl, nod=.10 * (d < 0), arms=(1.95 - .5 * rl, 1.1), blink=9 if d < 1 else d - 1.5)
        ts.put(t, 1 * (d > .1))
        HT.rotation_euler = (-.16, .08 + .2 * v, 9 * math.exp(-1.2 * max(0, d)) * (d > 0))
        LP.location = Vector((.95, 2.7, 1.0)).lerp(Vector((.40, 2.72, 1.30)), k).lerp(Vector((.98, 2.72, 1.18)), rl) + Vector((.02 * v, 0, 0))
        LP.rotation_euler = (0, lerp(.5, -.2, k) + .3 * rl + .1 * v, 0)
        q = max(0, d - .10)
        p0 = Vector((.72, 3.10, 1.72))
        e = p0 + Vector((.55 * min(1, 2 * q), -.1, .35 * min(1, 2 * q) + .10 * math.sin(16 * q) * math.exp(-2 * q)))
        A.pts(SPR, [p0.lerp(e, i / 39) + Vector((.045 * math.cos(1.1 * i), 0, .045 * math.sin(1.1 * i))) for i in range(40)] if q > 0 else [(0, 0, -9 - .001 * i) for i in range(40)])
        NT.location = e + Vector((0, -.05, 0)) if q > 0 else (0, 0, -9)
        for i, o in enumerate(RN):
            f = d - .13 * i
            o.location, o.scale = ((.40, 2.9, 1.42) if 0 < f < .7 else (0, 0, -9)), (.35 + 1.1 * max(0, f),) * 3
        g = ease(seg(u, .60, .74))
        z.location = (-.72, 3.3, .31)
        s = math.sin(7 * t)
        zi(T, t, z, (lerp(.26, .50, g), -.32, lerp(1.0, 1.20, g) + .02 * s * g, .1, .7), (lerp(-.26, -.16, g), lerp(-.26, -.34, g), lerp(1.0, 1.32, g), -.1, .6), 1, yaw=.45, tilt=.05 * g, brows=1., blink=lt - .8)
        HN.location, HN.rotation_euler = (-.20, 2.92, lerp(.6, 1.58, g) + .02 * s), (0, .25 + .05 * s, 0)
        if g < .05:
            HN.location = (0, 0, -9)
        dolly(u, (.25, -.35, 1.50), (-.15, -.75, 1.55), (.32, 3.3, 1.30), (.02, 3.4, 1.22), 27, (.05, -.04))
        return {}
    return anim


def s_moon(S, T):
    """The Moon, black sky, the blue Earth: a small golden lander comes down much too fast, a grey dust flower; out of it hop round little bears with eight legs, sleep caps, by the dozen, rolling, one stands up, waves: next film."""
    P.air("moon45" if "moon45" in P.AIRS else "noir45", 1.0) if hasattr(P, "AIRS") else P.air("noir45", 1.0)
    hb(K.pbr("i_blk", (.004, .006, .008), 1.), None, (0, 24, 6), (30, .05, 16), bevel=0)
    r = random.Random(4)
    for i in range(150):
        ball(glow("i_str", (1, .96, .82), 1.2), None, (r.uniform(-12, 12), 23, r.uniform(1.2, 12)), r.uniform(.012, .038))
    n = 90
    x, y = np.meshgrid(np.linspace(-9, 9, n), np.linspace(.5, 20, n))
    z_ = .10 * np.sin(.9 * x + .6 * y) + .05 * np.sin(2.1 * y - 1.3 * x)
    for i in range(16):
        cx, cy, R = r.uniform(-6, 6), r.uniform(5.5, 17), r.uniform(.4, 1.3)
        if abs(cx) < 1.2 and cy < 7:
            continue
        q = np.hypot(x - cx, y - cy) / R
        z_ = z_ + R * (.16 * np.exp(-((q - 1) / .22) ** 2) - .20 * np.exp(-(q / .75) ** 4))
    K.mesh("mon", np.stack([x, y, z_ - .05], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("i_mon", (.34, .33, .27), .95, bump=1.2, bscale=14, col2=(.24, .23, .19), cscale=3), None)
    EA = K.empty("ear", (-2.9, 18, 5.3))
    ball(K.pbr("i_eb", (.020, .15, .27), .35, coat=.6), EA, (0, 0, 0), 1.15)
    for i in range(11):
        a, b_ = r.uniform(-1.2, 1.2), r.uniform(-1.1, 1.1)
        ball(K.pbr("i_eg", (.09, .28, .06), .9) if i % 2 else CREAM(), EA, (1.10 * math.sin(a) * math.cos(b_), -1.08 * math.cos(a) * math.cos(b_), 1.10 * math.sin(b_)), (.30, .10, .18 if i % 2 else .07))
    LN = K.empty("lnd", (0, 0, 0))
    gm = K.pbr("i_gld2", (.80, .48, .10), .22, metal=.85, bump=1.6, bscale=14)
    cyl(gm, LN, (0, 0, .42), .42, .34, n=8)
    ball(gm, LN, (0, 0, .62), (.30, .30, .16))
    for i in range(4):
        a = i * PI / 2 + PI / 4
        K.tube("lnd", [(.34 * math.cos(a), .34 * math.sin(a), .34), (.62 * math.cos(a), .62 * math.sin(a), .02)], .022, O.BRASS(), LN)
        cyl(O.BRASS(), LN, (.62 * math.cos(a), .62 * math.sin(a), .02), .09, .02)
    DU = Puffs(40, (.42, .41, .34), .5)
    BE = []
    bm = K.pbr("i_tdg", (.36, .17, .055), .6, bump=.8, bscale=12, sss=.15)
    mz = K.pbr("i_tdm", (.66, .44, .20), .6)
    for i in range(26):
        E = K.empty("trd", (0, 0, -9))
        for j in range(3):                                                                    # a round loaf of a bear, eight short legs
            ball(bm, E, (0, .12 * j - .08, .155), (.150 - .010 * j, .12, .135))
        for j in range(4):
            for q in (-1, 1):
                ball(mz, E, (q * .13, .10 * j - .14, .045), (.050, .045, .055))
        ball(bm, E, (0, -.23, .24), (.125, .105, .115))
        ball(mz, E, (0, -.325, .205), (.060, .035, .045))
        ball(INK(), E, (0, -.358, .222), (.020, .012, .014))
        for q in (-1, 1):
            ball(INK(), E, (q * .050, -.325, .270), .017)
            ball(bm, E, (q * .095, -.21, .335), (.042, .025, .042))
        if i % 2:
            K.prim("cone", "cap", (S0.TOM(), MUST())[i // 2 % 2], E, loc=(0, -.21, .40), rot=(.2, .25, 0), radius1=.085, radius2=.010, depth=.18, vertices=20)
            ball(CREAM(), E, (.025, -.20, .50), .028)
        BE.append((E, r.uniform(PI, 2 * PI) if i % 4 else r.uniform(0, PI), r.uniform(.9, 2.6), r.uniform(1.1, 2.4), i))
    sl = K.light("SUN", (3, 0, 5), 2.2, (1, .92, .74))
    sl.rotation_euler = (.75, .55, 0)
    keylight(1.0, (0, 3.2, 1.0))
    hit = .30

    def gz(px, py):
        return .10 * math.sin(.9 * px + .6 * py) + .05 * math.sin(2.1 * py - 1.3 * px) - .05

    def anim(t, lt, u):
        EA.rotation_euler = (0, 0, .15 * t)
        d = (u - hit) * lt / max(u, 1e-6)
        c = Vector((.45, 6.0, gz(.45, 6.0)))
        f = seg(u, 0, hit)
        if d < 0:
            LN.location = Vector((-1.6, 8.5, 4.4)).lerp(c, f ** 1.5)
            LN.rotation_euler = (.2 * math.sin(6 * t), .5 + .3 * math.sin(5 * t), t)
        else:
            LN.location, LN.rotation_euler = c + Vector((0, 0, -.12)), (.10, .38, .5)
        DU.put(t, tuple(c + Vector((0, 0, .15))), (.5 * math.sin(3 * t), -.5, .45), .42 * (d > 0) * math.exp(-.7 * max(0, d)) + .001)
        for E, a, v, w, i in BE:
            e = d - .10 - .075 * i
            if e <= 0:
                E.location = (0, 0, -9)
                continue
            g = 1.62 * 2                                                                      # the pull of the Moon, a little quicker for the film
            te = 2 * w / g
            q = min(e, te)
            vx = v * .62
            px, py = c.x + vx * q * math.cos(a), c.y - .25 - vx * q * abs(math.sin(a)) * 1.35
            E.location = (px, py, max(gz(px, py) + .06, c.z + .3 + w * q - g / 2 * q * q))
            if e < te:
                E.rotation_euler = (.5 * math.sin(3 * q + i), 2 * PI * q / te * (1 if i % 2 else -1) * (i % 3 > 0), 1.2 * math.sin(i) * .6)
            else:
                E.rotation_euler = (0, .12 * math.sin(5 * t + i), 1.2 * math.sin(i) * .6)
        H = BE[0][0]
        hk = ease(seg(u, .55, .70))
        s = math.sin(8 * t)
        H.location = (-.42, lerp(5.2, 3.25, hk), gz(-.42, 3.3) + .10 + .10 * abs(math.sin(6 * t)) * (hk < 1)) if d > .1 else (0, 0, -9)
        H.rotation_euler = (lerp(0, 1.05, seg(u, .70, .78)), .22 * s * seg(u, .72, .8), .15)
        H.scale = (1.5,) * 3
        dolly(u, (.25, -.35, 1.25), (-.10, .45, .95), (-.25, 9, 1.75), (-.02, 6, .82), 26, (.05, -.04))
        return {}
    return anim
