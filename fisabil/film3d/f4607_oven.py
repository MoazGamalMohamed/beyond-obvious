"""FILM 46, scene 7: the door of fire.

Lines: 0 B and now... we open the door of fire! | 1 Z a moment! first he has to dry! | 2 B why? will he wet the oven? | 3 Z because water boils... and in the dry one there is nothing to boil! | 4 B a hundred! a hundred and twenty! a hundred and fifty! | 5 Z he can bear it for a few minutes! | 6 B at this heat I bake cake! | 7 Z your cake is burnt... and he is fine! | 8 B repeat the show... but without cake!"""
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
SOURCES = [(5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_door)), dict(t0=w(1) - .3, f=live(s_dryer)), dict(t0=w(2) - .3, f=live(s_wet)), dict(t0=w(3) - .3, f=live(s_boil)),
            dict(t0=w(4) - .3, f=live(s_dial)), dict(t0=w(5) - .3, f=live(s_minutes)), dict(t0=w(6) - .3, f=live(s_cake)), dict(t0=w(7) - .3, f=live(s_burnt)),
            dict(t0=w(8) - .3, f=live(s_again))]


def _oven(loc=(0, 0, 0), s=1.):
    """An old iron stove with a face: brass rails, a round glass window in the door. (root, door hinged at the bottom, fire light, inner glow)."""
    E = K.empty("ovn", loc)
    E.scale = (s,) * 3
    im = K.pbr("o_irn", (.075, .060, .045), .45, coat=.35, bump=.3, bscale=14)
    for x in (-.86, .86):
        hb(im, E, (x, .55, .95), (.10, .52, .85), bevel=.04)
    hb(im, E, (0, .55, 1.84), (1.02, .60, .07), bevel=.03)
    hb(im, E, (0, .55, .18), (.96, .55, .12), bevel=.03)
    hb(im, E, (0, 1.02, .95), (.80, .04, .85), bevel=0)
    hb(im, E, (0, .02, 1.62), (.80, .05, .18), bevel=.02)
    for x in (-.8, .8):
        for y in (.1, 1.):
            ball(O.BRASS(), E, (x, y, .06), .08)
    hb(O.BRASS(), E, (0, -.10, 1.80), (1.0, .022, .022), bevel=.008)
    for i in range(4):
        cyl(S0.TOM() if i % 2 else MUST(), E, (-.50 + .33 * i, -.06, 1.62), .075, .06, (PI / 2, 0, 0), n=30)
    K.tube("ovn", [(.45, .75, 1.8), (.45, .75, 2.7), (.45, .80, 5.)], .15, im, E)
    for z_ in (2.3, 3.0):
        K.tube("ovn", [(.45, .755, z_), (.45, .755, z_ + .05)], .175, O.BRASS(), E)
    for i in range(7):
        cyl(O.BRASS(), E, (-.69 + .23 * i, .5, .62), .012, .9, (PI / 2, 0, 0))
    GL = hb(glow("o_ovg", (1, .30, .05), .7), E, (0, .96, .90), (.76, .01, .54), bevel=0)
    D = K.empty("ovd", (0, .0, .34), E)
    n = 48
    a = np.linspace(0, 2 * PI, n * 4 + 1)
    sq = np.maximum(np.abs(np.cos(a)) / .74, np.abs(np.sin(a)) / .53)
    pts_ = [np.stack([r_ * np.cos(a), 0 * a + y, .54 + r_ * np.sin(a)], -1) for r_, y in ((.30, 0), (1 / sq, 0), (1 / sq, -.09), (.30, -.09), (.30, 0))]
    K.mesh("ovd", np.concatenate(pts_), OK.grid(len(a), 5), im, D)
    ring(O.BRASS(), D, (0, -.095, .54), .31, .028, (PI / 2, 0, 0))
    ball(K.pbr("o_owg", (.95, .60, .25), .05, coat=1., alpha=.10), D, (0, -.05, .54), (.30, .02, .30))
    K.tube("ovd", [(-.40, -.10, .98), (-.40, -.17, .99), (.40, -.17, .99), (.40, -.10, .98)], .022, O.BRASS(), D)
    L = K.light("POINT", (0, 0, 0), 30, (1, .42, .12), .3)
    L.visible_glossy = False
    L.parent, L.location = E, (0, .35, 1.15)
    return E, D, L, GL


def _kitchen(k=1.15, look="eve46"):
    P.air(look, k)
    r = random.Random(2)
    n = 9
    for i in range(-n, n):
        for j in range(12):
            hb((CREAM(), S0.TOM())[(i + j) % 2] if j < 40 else None, None, (.62 * i + .31, .9 + .62 * j, -.03), (.306, .306, .03), bevel=.004)
    hb(K.pbr("o_wkt", (.66, .42, .16), .9), None, (0, 6.6, 2.6), (7, .05, 3), bevel=0)
    for i in range(24):
        hb((PETR(), MUST())[(i // 3) % 2], None, (-6.9 + .60 * i, 6.52, 1.35), (.28, .02, .28), bevel=.01)
    hb(O.WOOD(0), None, (0, 6.35, 2.55), (6, .22, .05), bevel=.01)
    for i in range(13):
        x = -4.8 + .8 * i + r.uniform(-.1, .1)
        V.lathe("pot", [(0, 0), (.15, 0), (.19, .10), (.16, .28), (.11, .31), (.13, .35), (.10, .35), (0, .33)], (S0.TOM(), PETR(), O.BRASS(), CREAM())[i % 4], None, n=30).location = (x, 6.32, 2.60)
    for i in range(5):
        K.tube("lad", [(-3.6 + 1.7 * i, 6.45, 2.45), (-3.6 + 1.7 * i, 6.42, 1.95)], .018, O.BRASS(), None)
        ball(O.BRASS(), None, (-3.6 + 1.7 * i, 6.40, 1.88), (.11, .05, .11))


def s_door(S, T):
    """Burghi in thick gloves pulls the stove's door down: a red breath, his bow tie flutters backwards, eyebrows smoke; he shuts it again politely."""
    _kitchen()
    E, D, L, GL = _oven((.62, 3.75, 0))
    b = master()
    FM = [K.prim("cone", "flm", glow("o_fla%d" % (i % 2), ((1, .42, .07), (1, .64, .16))[i % 2], 1.3), E, loc=(-.6 + .15 * i, .60, .5), radius1=.10, radius2=.004, depth=.5, vertices=16) for i in range(9)]
    PF = Puffs(16, (.52, .30, .13), .3)
    keylight(1.15, (0, 2.7, 1.3))

    def anim(t, lt, u):
        o = ease(seg(u, .34, .46)) * (1 - ease(seg(u, .86, .96)))
        D.rotation_euler = (1.45 * o, 0, 0)
        L.data.energy = 20 + 60 * o + 6 * math.sin(17 * t)
        for i, f in enumerate(FM):
            h = .5 + .5 * (1 + math.sin(11 * t + 2.3 * i)) / 2
            f.scale, f.location.z = (1, 1, h * (1 + .7 * o)), .42 + .25 * h * (1 + .7 * o)
            f.rotation_euler = (.12 * math.sin(7 * t + i), .15 * math.sin(6 * t + 2 * i), 0)
        PF.put(.9 * t, (.35, 3.1, .8), (-1.2, -.5, .9), .30 * o if o > .3 else 0.)
        q = ease(seg(u, .44, .52)) * (1 - .5 * ease(seg(u, .84, .92)))
        bu(T, t, lt, b, lerp(-.70, -1.02, q), 3.05, lerp(.45, .30, q), look=(.7, lerp(0, .1, q)), wide=lerp(1.1, 1.65, q), brow=lerp(.4, 1.3, q), tilt=lerp(.04 * math.sin(3 * t), -.18, q), nod=-.10 * q, arms=(lerp(2.4, 1.8, q), lerp(1.9, 2.5, q)), blink=lt - 1.)
        dolly(u, (-.55, .0, 1.35), (-.05, .35, 1.25), (-.02, 3.9, 1.12), (.0, 3.9, 1.10), 28, (-.04, .05))
        return {}
    return anim


def s_dryer(S, T):
    """Ziad stops them: a hair dryer as long as an arm on Dabdoub, ears and bow flap, he shrinks into the barrel, Ziad wipes the last drop with a brush."""
    _kitchen(1.2)
    d = Dab()
    cyl(O.WOOD(1), None, (.72, 3.30, .33), .58, .06, n=60)
    cyl(O.WOOD(1), None, (.72, 3.30, .16), .10, .34)
    HD = K.empty("hdr", (0, 0, 0))
    V.lathe("hdr", [(0, -.12), (.10, -.10), (.125, 0), (.10, .14), (.075, .34), (.070, .34), (.09, .12)], S0.TOM(), HD, n=50).rotation_euler = (0, PI / 2, 0)
    K.tube("hdr", [(-.02, 0, -.08), (-.05, 0, -.22), (-.06, 0, -.34)], .042, S0.TOM(), HD)
    ring(O.BRASS(), HD, (.34, 0, 0), .072, .012, (0, PI / 2, 0))
    WS = [K.tube("wnd", [(0, 0, 0)] * 9, .010, CREAM(), None, [.2, .6, 1, 1, 1, 1, .8, .5, .2]) for _ in range(6)]
    DR = [(ball(DROP(), None, (0, 0, -9), .03), random.Random(i)) for i in range(26)]
    DQ = [(r.random(), r.uniform(-.25, .25), r.uniform(.2, .8), r.uniform(.8, 1.5)) for _, r in DR]
    z = C0.ziad()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        on = u > .24
        k = ease(seg(u, .40, .84))
        sh = .02 * math.sin(33 * t) * on
        d.put(t, (.74, 3.28, .39), -.65 + sh, tun=k, look=(-.5, .2), wide=lerp(1.2, .6, seg(u, .25, .35)), brow=lerp(.5, 1.1, seg(u, .2, .3)), s=.86, tilt=.12 * math.sin(28 * t) * on * (1 - k), blink=9.)
        z.location = (-.85, 3.3, 0)
        c = Vector((-.26, 3.0, 1.18 + .5 * sh))
        HD.location, HD.rotation_euler = c, (0, .32 + .06 * math.sin(3 * t), 0)
        h = c + Vector((-.06, -.01, -.16)) - Vector(z.location)
        for i, o in enumerate(WS):
            f0 = (1.6 * t + i / 6) % 1
            y0 = .05 * (i - 2.5)
            A.pts(o, [(lerp(.12, .85, min(1, f0 + .10 * j)), 3.0 + y0 + .10 * f0, 1.08 - .42 * min(1.1, f0 + .06 * j) + .02 * math.sin(9 * j + 8 * t) - 12 * (not on)) for j in range(9)])
        for (o, _), (p, y, w, v) in zip(DR, DQ):
            f = (1.3 * t + p) % 1
            o.location = (.8 + v * f, 3.2 + y, .8 + w * f - 1.1 * f * f) if on and k < .85 else (0, 0, -9)
        zi(T, t, z, (h.x, h.y, h.z, .1, .2), (-.30, -.24, lerp(1.45, 1.0, seg(u, .1, .3)), -.1, .7), 1, yaw=.50, pitch=.08, brows=.6, blink=lt - 1.)
        dolly(u, (-.35, .25, 1.45), (.30, .45, 1.15), (.0, 3.6, 1.02), (.12, 3.6, .92), 29, (.05, -.04))
        return {}
    return anim


def s_wet(S, T):
    """Burghi squeezes a sponge, mops the oven's inside, wears a cook's hat over the top hat, puts an umbrella up inside the oven, looks out through the round window."""
    _kitchen(1.15)
    E, D, L, GL = _oven((.35, 3.55, 0), 1.05)
    b = master(hat_=False)
    H_ = bpy.data.objects["b_head"]
    CH = K.empty("chf", (0, .04, .30), H_)
    V.lathe("chf", [(.235, 0), (.245, .02), (.24, .20), (.34, .34), (.33, .50), (.20, .58), (0, .60)], CREAM(), CH, n=60)
    UM = K.empty("umb", (0, 0, 0))
    n, m = 49, 12
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .46 * f * (1 - .05 * np.abs(np.sin(4 * a)) * f)
    P_ = np.stack([rr * np.cos(a), rr * np.sin(a), .22 * (1 - f ** 2) - .02 * np.abs(np.sin(4 * a)) * f], -1).reshape(-1, 3)
    for g in range(2):
        K.mesh("umb", P_, [q for i, q in enumerate(OK.grid(n, m)) if (((i % (n - 1)) // 6) % 2) == g], (S0.TOM(), MUST())[g], UM).modifiers.new("s", "SOLIDIFY").thickness = .008
    K.tube("umb", [(0, 0, .25), (0, 0, -.35), (.03, 0, -.41), (.07, 0, -.37)], .012, O.WOOD(0), UM)
    SP = K.empty("spg", (0, 0, 0))
    hb(MUST(), SP, (0, 0, 0), (.12, .06, .07), bevel=.03)
    DR = [ball(DROP(), None, (0, 0, -9), .022) for _ in range(12)]
    keylight(1.2, (0, 2.6, 1.3))

    def anim(t, lt, u):
        D.rotation_euler = (1.45, 0, 0)
        L.data.energy = 12
        q = ease(seg(u, .46, .62))
        UM.location, UM.rotation_euler, UM.scale = (.72, 3.35 + .35 * (1 - q), lerp(.7, 1.02, q)), (-.25, .15 + .06 * math.sin(3 * t), 1.2 * t), (max(.05, q),) * 2 + (1,)
        s = math.sin(9 * t) * (u < .48)
        c = Vector((-.02 + .16 * s, 2.95, .88 + .04 * math.cos(9 * t)))
        c = c.lerp(Vector((-.18, 2.80, 1.18)), ease(seg(u, .50, .60)))
        sq = math.sin(PI * seg(u, .62, .84))
        SP.location, SP.scale = c, (1 - .35 * sq, 1, 1 + .2 * sq)
        for i, o in enumerate(DR):
            f = (1.4 * t + i / 12) % 1
            o.location = c + Vector((.03 * math.sin(5 * i), 0, -.08 - 1.0 * f * f)) if sq > .2 else (0, 0, -9)
        bu(T, t, lt, b, -.62, 3.12, lerp(.75, .20, ease(seg(u, .5, .6))), look=(lerp(.6, .1, seg(u, .5, .6)), lerp(-.4, 0, seg(u, .5, .6))), wide=1.1, brow=.8, tilt=.05 * s + .12 * q, nod=.12 * (1 - q), arms=(1.4, lerp(1.7 + .2 * s, 2.0, q)), blink=lt - 1.2)
        dolly(u, (.45, .05, 1.40), (-.15, .30, 1.30), (.0, 3.7, 1.12), (.0, 3.7, 1.15), 28, (-.04, .04))
        return {}
    return anim


def s_boil(S, T):
    """Two pots side by side: in one a wet balloon bear with bubbles, the lid dances, bang, steam; in the other a dry barrel sleeps, not one bubble; Ziad between them, fingers at both."""
    _kitchen(1.15)
    TB = O.WOOD(1)
    hb(TB, None, (.45, 3.55, .62), (1.55, .50, .05), bevel=.02)
    for x in (-.95, 1.85):
        for y in (3.15, 3.95):
            hb(TB, None, (x, y, .30), (.05, .05, .30), bevel=.01)
    PT = []
    for i, x in enumerate((-.15, 1.15)):
        E = K.empty("ptt", (x, 3.5, .74))
        cyl(INK(), E, (0, 0, -.04), .40, .05, n=50)
        V.lathe("ptt", [(0, .02), (.40, .02), (.44, .06), (.44, .72), (.46, .74)], GLASS(.10), E, n=70)
        ring(O.BRASS(), E, (0, 0, .74), .45, .018, (0, 0, 0))
        FL = [K.prim("cone", "flm", glow("o_fla%d" % (j % 2), ((1, .42, .07), (1, .64, .16))[j % 2], 1.2), E, loc=(.36 * math.cos(j * .7), .36 * math.sin(j * .7), -.02), radius1=.035, radius2=.002, depth=.12, vertices=8) for j in range(9)]
        PT.append((E, FL))
    WT = cyl(K.pbr("o_ptw", (.30, .50, .34), .05, coat=1., alpha=.35), PT[0][0], (0, 0, .30), .42, .54, n=60)
    LD = K.empty("lid", (0, 0, 0), PT[0][0])
    V.lathe("lid", [(.46, 0), (.44, .03), (.20, .10), (0, .11)], S0.TOM(), LD, n=60)
    ball(O.BRASS(), LD, (0, 0, .15), .05)
    r = random.Random(3)
    BB = [(ball(CREAM(), PT[0][0], (0, 0, -9), 1.), r.uniform(0, 6.28), .36 * math.sqrt(r.random()), r.random(), r.uniform(.015, .05)) for _ in range(40)]
    d1, d2 = Dab(par=PT[0][0]), Dab(par=PT[1][0])
    PF = Puffs(18, (.86, .84, .70), .35)
    z = C0.ziad()
    assert WT
    keylight(1.2, (0, 2.6, 1.3))
    bg = .46

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        for j, (E, FL) in enumerate(PT):
            for i, o in enumerate(FL):
                o.scale = (1, 1, 1 + .4 * math.sin(16 * t + 2 * i + j))
        k = ease(seg(u, .05, .40))
        for o, a, q, p, s in BB:
            f = ((.8 + 1.2 * k) * t + p) % 1
            o.location, o.scale = (q * math.cos(a), q * math.sin(a), .04 + .54 * f), (s * k * (1 if u < .8 else .6) + .0003,) * 3
        f = (u - bg) * dur
        LD.location = (.02 * math.sin(30 * t) * k, 0, .745 + .05 * k * abs(math.sin(19 * t))) if f < 0 else (.55 * f, .25 * f, .75 + 3.4 * f - 3.0 * f * f)
        LD.rotation_euler = (0, .12 * k * math.sin(27 * t), 0) if f < 0 else (0, 5 * f, 0)
        PF.put(.8 * t, (-.15, 3.5, 1.45), (.1, .1, 1.4), .36 if f > 0 else .10 * k)
        w = .03 * math.sin(30 * t) * k
        d1.put(t, (w, .02, .10), .55, up=.0, look=(.4, .4), wide=1.2 + .3 * k, brow=1., s=.52 * (1 + .10 * k), blink=lt - .7, tilt=2 * w)
        d1.E.location.z = .10 + .10 * k * abs(math.sin(5 * t))
        d2.put(0, (0, .02, .06), 0, tun=1., s=.80, rot=(0, 0, -.9))
        z.location = (.50, 4.45, .0)
        q = ease(seg(u, .60, .72))
        zi(T, t, z, (.42, -.36, 1.42 + .1 * q, .1, lerp(.7, .2, q)), (-.42, -.36, 1.42, -.1, .5), 1, yaw=lerp(-.3, .35, q), brows=lerp(1., .4, q), blink=lt - 1.1)
        dolly(u, (.05, .10, 1.55), (.65, .30, 1.45), (.35, 3.7, 1.18), (.60, 3.7, 1.15), 28, (.04, -.04))
        return {}
    return anim


def s_dial(S, T):
    """A temperature dial as large as a barn clock; its red needle climbs, numbers 100, 120, 150 light up one after another, steam from the rivets; Burghi hangs on the needle's end and is carried up."""
    P.air("eve46", 1.1)
    ground((.36, .18, .065))
    DL = K.empty("dal", (.20, 4.6, 1.45))
    cyl(O.BRASS(), DL, (0, .06, 0), 1.72, .14, (PI / 2, 0, 0), n=100)
    cyl(CREAM(), DL, (0, -.02, 0), 1.58, .06, (PI / 2, 0, 0), n=100)
    ang = lambda v: lerp(-2.2, 1.75, v / 160)                                             # clockwise from the top
    for v in range(0, 161, 5):
        g = ang(v)
        l = .10 if v % 20 == 0 else .05
        hb(INK(), DL, ((1.46 - l) * math.sin(g), -.06, (1.46 - l) * math.cos(g)), (.012, .006, l), (0, g, 0), bevel=0)
    n = 60
    for v0, v1, m in ((0, 100, PETR()), (100, 160, S0.TOM())):
        g = np.linspace(ang(v0), ang(v1), n)
        K.mesh("arc", np.stack([np.stack([r_ * np.sin(g), 0 * g - .058, r_ * np.cos(g)], -1) for r_ in (1.48, 1.55)]).reshape(-1, 3), OK.grid(n, 2), m, DL)
    NB = []
    for v in (0, 50, 100, 120, 150):
        g = ang(v)
        o = U.number(str(v), .25 if v < 100 else .27, INK() if v < 100 else S0.TOM(), DL, (1.12 * math.sin(g), -.075, 1.12 * math.cos(g)), (PI / 2, 0, 0), ext=.015)
        NB.append((v, o))
    ND = K.empty("ndl", (0, -.14, 0), DL)
    hb(S0.TOM(), ND, (0, 0, .62), (.035, .015, .72), bevel=.01)
    K.prim("cone", "ndl", S0.TOM(), ND, loc=(0, 0, 1.42), radius1=.055, radius2=.004, depth=.20, vertices=4)
    cyl(O.BRASS(), ND, (0, -.02, 0), .14, .08, (PI / 2, 0, 0), n=40)
    PF = Puffs(14, (.80, .66, .42), .3)
    b = master()
    keylight(1.2, (0, 2.8, 1.3))

    def anim(t, lt, u):
        v = 60 + 40 * ease(seg(u, .02, .18)) + 20 * ease(seg(u, .34, .46)) + 30 * ease(seg(u, .62, .76))
        g = ang(v + .8 * math.sin(24 * t))
        ND.rotation_euler = (0, g, 0)
        for w, o in NB:
            on = w >= 100 and abs(v - w) < 3
            o.scale = (1 + .35 * on * (1 + .15 * math.sin(16 * t)),) * 3
        PF.put(.8 * t, (.20 + 1.3 * math.sin(g), 4.4, 1.45 + 1.3 * math.cos(g)), (.2, 0, 1.0), .14 + .2 * seg(u, .3, .7))
        tip = Vector((.20 + 1.02 * math.sin(g), 4.0, 1.45 + 1.02 * math.cos(g)))
        x = lerp(-1.05, -.95, u)
        bu(T, t, lt, b, x, 3.25, .45, look=(.6, .3), wide=1.2 + .3 * seg(u, .3, .8), brow=.6 + .6 * u, tilt=.06 * math.sin(5 * t), z=.10 * abs(math.sin(6 * t)) * (u > .6), arms=(1.6 + .5 * math.sin(6 * t), lerp(1.8, 2.7, seg(u, .1, .7))), blink=lt - 1.3)
        dolly(u, (-.50, -.35, 1.10), (.15, .05, 1.35), (-.05, 4.2, 1.35), (.05, 4.2, 1.42), 27, (-.06, .05))
        assert tip
        return {}
    return anim


def s_minutes(S, T):
    """Through the round glass: the barrel lies in a deck chair on the oven rack in the glow, sunglasses and a paper drink; outside Ziad with a sand glass; the sand runs."""
    P.air("orb46", .9)
    im = K.pbr("o_irn", (.075, .060, .045), .45, coat=.35, bump=.3, bscale=14)
    n = 97
    a = np.linspace(0, 2 * PI, n)
    K.mesh("wal", np.concatenate([np.stack([r_ * np.cos(a), 0 * a + 3.55 + y, 1.18 + r_ * np.sin(a)], -1) for r_, y in ((1.02, .35), (1.02, 0), (6., 0))]), OK.grid(n, 3), im, None)
    ring(O.BRASS(), None, (0, 3.53, 1.18), 1.05, .085, (PI / 2, 0, 0))
    for i in range(12):
        ball(LEATHER(), None, (1.05 * math.cos(i * PI / 6), 3.43, 1.18 + 1.05 * math.sin(i * PI / 6)), .030)
    hb(glow("o_ovb", (1, .32, .06), .75), None, (0, 6.2, 1.2), (3, .02, 2.4), bevel=0)
    for i in range(13):
        cyl(O.BRASS(), None, (-1.5 + .25 * i, 4.9, .55), .018, 2.4, (PI / 2, 0, 0))
    FM = [K.prim("cone", "flm", glow("o_fla%d" % (i % 2), ((1, .42, .07), (1, .64, .16))[i % 2], 1.2), None, loc=(-1.6 + .27 * i, 5.8, .4), radius1=.14, radius2=.004, depth=.8, vertices=16) for i in range(13)]
    DC = K.empty("dck", (-.08, 4.55, .57))
    for q in (-.30, .30):
        K.tube("dck", [(-.75, q, .52), (.45, q, .02)], .022, O.WOOD(1), DC)
        K.tube("dck", [(.55, q, .36), (-.40, q, .02)], .022, O.WOOD(1), DC)
    g = np.linspace(0, 1, 20)
    K.mesh("dck", np.concatenate([np.stack([-.72 + 1.2 * g, 0 * g + q, .50 - .40 * g - .16 * np.sin(PI * g)], -1) for q in (-.29, .29)]), OK.grid(20, 2), S0.TOM(), DC).modifiers.new("s", "SOLIDIFY").thickness = .015
    d = Dab()
    SG = K.empty("sgl", (0, 0, 0))
    for q in (-1, 1):
        ball(INK(), SG, (q * .085, 0, 0), (.075, .02, .060))
    hb(INK(), SG, (0, 0, .03), (.05, .01, .010), bevel=.003)
    GB = K.empty("gbl", (.82, 4.45, .57))
    V.lathe("gbl", [(0, 0), (.08, 0), (.10, .26), (.09, .26)], GLASS(.25), GB, n=40)
    cyl(MUST(), GB, (0, 0, .10), .075, .18, n=30)
    K.tube("gbl", [(.02, 0, .05), (.06, 0, .30), (.12, 0, .36)], .012, CREAM(), GB)
    HG = K.empty("hgl", (0, 0, 0))
    for q in (-1, 1):
        cyl(O.WOOD(1), HG, (0, 0, q * .24), .13, .03, n=40)
        for i in range(3):
            cyl(O.BRASS(), HG, (.11 * math.cos(2.1 * i), .11 * math.sin(2.1 * i), 0), .010, .48)if q > 0 else None
    V.lathe("hgl", [(.0, -.22), (.10, -.20), (.10, -.10), (.012, 0), (.10, .10), (.10, .20), (0, .22)], GLASS(.16), HG, n=40)
    SU, SD = [K.prim("cone", "snd", MUST(), HG, loc=(0, 0, 0), radius1=.09, radius2=.012, depth=.16, vertices=30) for _ in range(2)]
    SU.rotation_euler = (PI, 0, 0)
    z = C0.ziad()
    keylight(1.0, (0, 2.2, 1.3))
    l = K.light("POINT", (0, 4.2, 1.9), 34, (1, .55, .22), .4)
    l.visible_glossy = False

    def anim(t, lt, u):
        for i, f in enumerate(FM):
            h = .6 + .4 * math.sin(10 * t + 2.3 * i)
            f.scale, f.location.z = (1, 1, h), .10 + .4 * h
        d.put(0, (-.16, 4.52, .62), 0, tun=1., s=1.0, rot=(0, .35, -1.35), wide=1.)
        SG.location, SG.rotation_euler = (-.60, 4.27, 1.09 + .01 * math.sin(3 * t)), (0, .10, .25)
        z.location = (.98, 2.70, -.25)
        c = Vector(z.location) + Vector((-.44, -.22, 1.25))
        HG.location, HG.rotation_euler = c, (0, PI * (1 - ease(seg(u, .06, .16))), 0)
        k = seg(u, .16, 1.)
        SU.scale, SU.location = (max(.05, 1 - k) ** .5,) * 2 + (max(.05, 1 - k),), (0, 0, .015 + .08 * (1 - k))
        SD.scale, SD.location = (max(.05, k) ** .5,) * 2 + (max(.05, k),), (0, 0, -.21 + .08 * k)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.44, -.24, 1.22, -.1, .3), 1, yaw=-.45, pitch=.02, brows=.7, blink=lt - 1.)
        dolly(u, (.35, -.35, 1.35), (.12, .05, 1.20), (.10, 3.7, 1.18), (.12, 3.9, 1.12), 29, (.05, -.04))
        return {}
    return anim


def s_cake(S, T):
    """Burghi slides a tall cake with cream roses into the same oven next to the barrel, blows a kiss, draws a chair up, knife and fork ready, bib on."""
    _kitchen(1.15)
    E, D, L, GL = _oven((.55, 3.70, 0), 1.05)
    b = master()
    CK = K.empty("cak", (0, 0, 0))
    cyl(CREAM(), CK, (0, 0, .01), .40, .025, n=60)
    for i, (r_, h, m) in enumerate(((.33, .18, K.pbr("o_spn", (.80, .50, .16), .8, bump=.6, bscale=20)), (.33, .05, CREAM()), (.31, .16, S0.TOM()), (.31, .05, CREAM()))):
        cyl(m, CK, (0, 0, (.11, .225, .33, .435)[i]), r_, h, n=60)
    for i in range(9):
        a = 2 * PI * i / 9
        for j in range(3):
            ball((CREAM(), S0.TOM())[i % 2], CK, (.24 * math.cos(a), .24 * math.sin(a), .47 + .035 * j), (.05 - .013 * j, .05 - .013 * j, .03))
    d = Dab()
    KN = K.empty("knf", (0, 0, 0))
    hb(K.pbr("o_slv", (.72, .68, .56), .15, metal=.9), KN, (0, 0, .20), (.022, .004, .16), bevel=.004)
    hb(O.WOOD(0), KN, (0, 0, -.02), (.020, .014, .07), bevel=.006)
    keylight(1.2, (0, 2.6, 1.3))

    def anim(t, lt, u):
        D.rotation_euler = (1.45 * (1 - ease(seg(u, .56, .68))), 0, 0)
        L.data.energy = 40 + 6 * math.sin(16 * t)
        k = ease(seg(u, .12, .46))
        CK.location = Vector((-.10, 2.72, 1.12)).lerp(Vector((.35, 4.05, .70)), k) + Vector((0, 0, .10 * math.sin(PI * k)))
        CK.rotation_euler = (0, .05 * math.sin(9 * t) * (1 - k), 0)
        d.put(0, (1.02, 4.05, .66), 0, tun=1., s=.72, rot=(0, 0, -.7))
        q = ease(seg(u, .70, .82))
        KN.location, KN.rotation_euler = Vector((-.12, 2.70, 1.35)) if q > .02 else Vector((0, 0, -9)), (0, .10 + .10 * math.sin(14 * t), 0)
        bu(T, t, lt, b, lerp(lerp(-.60, -.35, k), -.68, q), lerp(3.0, 3.1, q), lerp(.55, .30, q), look=(lerp(.6, .75, k), lerp(0, -.2, k)), wide=1.05, brow=.4, tilt=.08 * math.sin(3 * t), nod=lerp(.12 * k, 0, q), arms=(1.7 + .3 * q, lerp(1.9, 2.1 + .12 * math.sin(14 * t), q)), blink=lt - 1.3)
        dolly(u, (.45, .15, 1.45), (-.15, .25, 1.30), (.05, 3.7, 1.12), (.05, 3.7, 1.12), 28, (-.05, .04))
        return {}
    return anim


def s_burnt(S, T):
    """Smoke; Ziad pulls out a crooked dark crust with one sad cherry; next to it the barrel, golden as before, he puts it to his ear, taps it: fine; a flake of cake falls off: tick."""
    _kitchen(1.0)
    E, D, L, GL = _oven((.35, 4.15, 0), 1.05)
    cm = K.pbr("o_brt", (.060, .035, .020), .95, bump=1.6, bscale=16)
    TR = K.empty("try", (0, 0, 0))
    hb(K.pbr("o_trm", (.42, .36, .26), .35, metal=.8), TR, (0, 0, 0), (.70, .34, .018), bevel=.01)
    for q in (-1, 1):
        K.tube("try", [(q * .69, -.2, .01), (q * .78, -.2, .03), (q * .78, .2, .03), (q * .69, .2, .01)], .015, O.BRASS(), TR)
    CK = K.empty("cak", (-.34, 0, .02), TR)
    n, m = 60, 12
    a, f = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = (.27 - .05 * f) * (1 + .09 * np.sin(5 * a + 4 * f) + .05 * np.sin(11 * a))
    K.mesh("cak", np.stack([rr * np.cos(a) + .10 * f ** 2, rr * np.sin(a), .34 * f + .03 * np.sin(3 * a) * f], -1).reshape(-1, 3), OK.grid(n, m), cm, CK)
    ball(cm, CK, (.10, 0, .33), (.22, .22, .06))
    ball(S0.TOM(), CK, (.12, -.06, .42), .050)
    K.tube("cak", [(.12, -.06, .45), (.15, -.06, .54), (.21, -.06, .57)], .007, GREEN(0), CK)
    FK = ball(cm, None, (0, 0, -9), (.045, .02, .035))
    d = Dab()
    PF = Puffs(24, (.28, .19, .11), .40)
    z = C0.ziad()
    b = master()
    keylight(1.2, (0, 2.6, 1.3))

    def anim(t, lt, u):
        dur = lt / max(u, 1e-6)
        D.rotation_euler = (1.45, 0, 0)
        L.data.energy = 14
        k = ease(seg(u, .05, .28))
        TR.location = Vector((.35, 4.2, .90)).lerp(Vector((.42, 3.02, .92)), k)
        PF.put(.6 * t, TR.location + Vector((-.42, .05, .42)), (-.9, .1, 1.1), .22)
        z.location = (.40, 3.42, 0)
        q = ease(seg(u, .50, .64))
        p = Vector(TR.location) + Vector((.32, 0, .04))
        e = Vector((.80, 3.20, 1.52))
        d.put(0, p.lerp(e, q) + Vector((0, 0, .01 * math.sin(20 * t) * (q > .98))), 0, tun=1., s=lerp(.66, .5, q), rot=(0, .9 * q, -1.1))
        zi(T, t, z, (lerp(.58, .42, q), lerp(-.38, -.24, q), lerp(1.0, 1.46, q), .1, .3), (-.52, -.38, 1.0, -.1, .3), 1, yaw=.05, tilt=.10 * q, pitch=lerp(.10, 0, q), brows=lerp(.9, .5, q), blink=lt - 1.)
        f = (u - .78) * dur
        FK.location = Vector(TR.location) + Vector((-.52, -.22, .20 - 3.2 * f * f)) if f > 0 else (0, 0, -9)
        bu(T, t, lt, b, -.95, 3.3, .45, look=(.7, -.3), wide=1.5, brow=1.4, tilt=.12, nod=.05, arms=(2.6, 2.6), blink=lt - 1.5)
        dolly(u, (-.35, .15, 1.50), (.25, .45, 1.25), (.0, 3.6, 1.12), (.15, 3.6, 1.12), 28, (.04, -.04))
        return {}
    return anim


def s_again(S, T):
    """Curtain call: flowers rain on Dabdoub on the drum, Burghi bows beside him; behind his back a small funeral for the cake: a wreath, a candle, two folk with hats off."""
    P.air("tent46", 1.15)
    tent()
    pu = Public(56)
    DM = K.empty("drm", (.62, 3.45, 0))
    cyl(S0.TOM(), DM, (0, 0, .24), .56, .46, n=70)
    for zz in (.03, .47):
        ring(CREAM(), DM, (0, 0, zz), .57, .028, (0, 0, 0))
    cyl(CREAM(), DM, (0, 0, .475), .55, .02, n=70)
    d = Dab()
    fs = [Z.folk("clerk1", (0, 0, 0)), Z.folk("lady", (0, 0, 0))]
    CO = K.empty("cof", (-1.55, 4.6, 0))
    hb(O.WOOD(0), CO, (0, 0, .30), (.42, .28, .30), bevel=.02)
    cm = K.pbr("o_brt", (.060, .035, .020), .95, bump=1.6, bscale=16)
    ball(cm, CO, (0, 0, .70), (.24, .22, .16))
    ball(S0.TOM(), CO, (.03, -.08, .86), .045)
    ring(GREEN(1), CO, (0, -.31, .32), .17, .045, (PI / 2, 0, 0))
    r = random.Random(6)
    FW = []
    for i in range(26):
        F = K.empty("fwr", (0, 0, 0))
        for j in range(5):
            ball((MUST(), S0.TOM(), CREAM())[i % 3], F, (.045 * math.cos(j * 1.257), .045 * math.sin(j * 1.257), 0), (.034, .034, .014))
        ball(LEATHER(), F, (0, 0, .01), .022)
        FW.append((F, r.uniform(-.7, 2.0), r.uniform(2.6, 4.2), r.random(), r.uniform(2, 5)))
    b = master()
    keylight(1.2, (0, 2.7, 1.3))

    def anim(t, lt, u):
        pu.put(t, 1., .9)
        k = ease(seg(u, .05, .20))
        bw = math.sin(PI * seg(u, .30, .55))
        d.put(t, (.62, 3.42, .48), -.15, tun=1 - k, up=.95 * k * (1 - .5 * bw), wave=1., look=(-.1, .1), wide=1.2, brow=.7, s=.72, nod=.3 * bw, jaw=.5 * k * abs(math.sin(4 * t)), blink=lt - 1.2)
        for F, x, y, p, w in FW:
            f = (.42 * t + p) % 1
            F.location, F.rotation_euler = (x + .5 * (1 - f), y, max(.02, 3.0 * (1 - f * 1.15))), (w * t if f < .85 else 0, .5, w)
        for i, f in enumerate(fs):
            f.R.location, f.R.rotation_euler = (-2.15 + 1.15 * i, 4.75, 0), (0, 0, .5 - 1.0 * i)
            f.pose(t, look=(.2 - .4 * i, -.6), wide=.7, brow=-.2, nod=.18, blink=lt - .8 - .3 * i, a=(.16, -.26, .85), b=(-.16, -.26, .85))
        q = ease(seg(u, .60, .74))
        bu(T, t, lt, b, -.42, 3.15, lerp(.15, -.65, q), look=(lerp(.2, -.7, q), lerp(0, -.1, q)), wide=lerp(1.1, .9, q), brow=lerp(.4, 1.3, q), nod=.35 * bw, tilt=.10 * q, arms=(lerp(1.6, 1.4, q) + .5 * bw, lerp(2.2, 1.6, q)), blink=lt - 1.)
        dolly(u, (.40, .10, 1.40), (-.35, .05, 1.35), (.10, 3.8, 1.12), (-.25, 3.9, 1.10), 28, (-.04, .04))
        return {}
    return anim
