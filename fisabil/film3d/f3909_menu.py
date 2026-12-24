"""FILM 39, scene 9: the menu.

Lines: 0 B bring the menu! what did this lake eat? | 1 Z eleven big barges! | 2 B those are starters! and after them? | 3 Z lorries... and trees... and a car park! | 4 B and where shall I park?! | 5 Z and a big piece of a beautiful garden! | 6 B salad! and dessert? | 7 Z a small ship... it fought and fought... until its sailors jumped to the land! | 8 B it did not pay the bill!"""
import math
import random

try:
    import aqua as AQ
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
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from plug import Plug, whirl
    from punch import key
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Damn Interesting"), (5, 5, "Amusing Planet"), (7, 7, "Damn Interesting")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_menu)), dict(t0=w(1) - .3, f=live(s_barges)), dict(t0=w(2) - .3, f=live(s_starter)), dict(t0=w(3) - .3, f=live(s_cars)),
            dict(t0=w(4) - .3, f=live(s_park)), dict(t0=w(5) - .3, f=live(s_garden)), dict(t0=w(6) - .3, f=live(s_salad)), dict(t0=w(7) - .3, f=live(s_tug)),
            dict(t0=w(8) - .3, f=live(s_bill))]


class Eater:
    """The lake as a guest: a big soft drop of green water with two eyes, a wide mouth and a napkin; .95 wide, 1.3 high, sits at z = 0. set(t, look, mouth 0..1, chew, fat)."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("eat", loc)
        E.scale = (s,) * 3
        self.n, self.m = 72, 46
        n, m = self.n, self.m
        self.o = K.mesh("eat", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], mat("g_eat", (.030, .235, .135), .10, coat=1., col2=(.055, .33, .16), cscale=1.5), E)
        import sea5 as Z5
        self.Z5 = Z5
        self.ey = Z5.eyes(E, .105, .17, -.365, .98)
        self.mo = ball(mat("g_mth", (.010, .040, .028), .5), E, (0, -.47, .66), (.16, .05, .03))
        self.te = [ball(mat("g_foa", (.86, .82, .62), .7), E, (0, 0, 0), (.026, .02, .032)) for _ in range(5)]
        cr = mat("g_cre", (.86, .78, .58), .5, coat=.3)
        self.na = K.mesh("nap", [(-.30, -.40, .55), (0, -.505, .52), (.30, -.40, .55), (.20, -.54, .28), (0, -.60, .12), (-.20, -.54, .28)], [(0, 1, 4, 5), (1, 2, 3, 4)], cr, E)
        self.na.modifiers.new("s", "SOLIDIFY").thickness = .012
        self.fo = [ball(mat("g_foa", (.86, .82, .62), .7), E, (.10 * math.cos(1.05 * i) * (1.2 if i else 0), .10 * math.sin(1.05 * i), 1.27 + .03 * (i % 2)), (.075, .07, .055)) for i in range(7)]

    def set(self, t, look=(0, 0), mouth=.2, chew=0., fat=0., blink=9., wide=.5):
        n, m = self.n, self.m
        a = np.linspace(0, 2 * PI, n, endpoint=False)
        v = []
        c = chew * math.sin(11 * t)
        for j in range(m):
            f = j / (m - 1)
            z = 1.28 * f
            r = .50 * (1 - f ** 3.2) ** .5 * (1 + .10 * math.sin(PI * min(1, 1.6 * f))) * (1 + .28 * fat * math.sin(PI * min(1, 1.25 * f))) + .0005
            r = r * (1 + .012 * math.sin(9 * f - 4 * t) + .03 * c * math.exp(-((f - .5) / .15) ** 2))
            v.append(np.column_stack([r * np.cos(a) * (1 + .010 * np.sin(3 * a + 3 * t)), r * .86 * np.sin(a), 0 * a + z * (1 + .015 * math.sin(2 * t))]))
        A.put(self.o, np.concatenate(v))
        self.Z5.look(self.ey, look[0], look[1], .105, blink, wide)
        k = max(0, mouth + .10 * c)
        self.mo.scale = (.15 + .06 * k, .06, .022 + .15 * k)
        self.mo.location = (0, -.455 - .10 * fat, .68)
        for i, o in enumerate(self.te):
            o.location = (-.10 + .05 * i, -.50 - .10 * fat, .68 + .022 + .13 * k)


def terrace(k=1.1):
    """A restaurant on a wooden terrace over the lake: lanterns on a line, tables, the shore behind."""
    Q.shore("dus38", k, y=18.)
    L.key(1.1, (0, 2.6, .9))
    lk = whirl((0, 14, -.5), 1.)
    for i in range(16):
        box(O.WOOD(i % 2), None, (-3.75 + .5 * i, 3.0, -.05), (.485, 5.4, .10), bevel=.01)
    for x in (-3.4, 3.4):
        cyl(O.WOOD(0), None, (x, 5.4, 1.2), .06, 2.6, n=30)
    LP = []
    P_ = [(lerp(-3.4, 3.4, u), 5.4, 2.4 - .55 * 4 * u * (1 - u)) for u in np.linspace(0, 1, 30)]
    K.tube("lnl", P_, .010, IRON(), None)
    for i in range(9):
        x, y, z = P_[3 + 3 * i]
        LP.append(ball(glow("g_ln%d" % (i % 3), ((1, .52, .14), (1, .74, .28), (.75, .85, .25))[i % 3], 1.7), None, (x, y, z - .13), (.10, .10, .12)))
    return lk


def table_(y=2.0, w=1.5):
    """A round table with a cloth, a fork and a knife."""
    V.lathe("tcl", [(0, .70), (w / 2, .70), (w / 2 + .02, .69), (w / 2 + .05, .50), (w / 2 + .03, .30)], mat("g_cre", (.86, .78, .58), .8), None, n=120, wave=.05).location = (0, y, 0)
    cyl(O.WOOD(0), None, (0, y, .32), .06, .64, n=30)
    for x, k in ((-.34, 0), (.34, 1)):
        K.tube("ctl", [(x, y - .22, .712), (x, y + .02, .712)], .010, O.BRASS(), None)
        if k:
            box(O.BRASS(), None, (x, y + .10, .712), (.035, .18, .006), bevel=.002)
        else:
            for j in range(3):
                K.tube("ctl", [(x, y + .02, .712), (x + .022 * (j - 1), y + .05, .712), (x + .022 * (j - 1), y + .14, .712)], .005, O.BRASS(), None)


def waiter():
    """Burghi the waiter: a bow tie, a cloth over his arm."""
    b = Q.burghi(False, "none")
    B = bpy.data.objects["b_body"]
    m = mat("p_bow", (.95, .46, .035), .4, coat=.7)
    for s in (-1, 1):
        ball(m, B, (s * .072, -.258, .425), (.072, .024, .048), (0, s * .18, 0), "bow")
    ball(m, B, (0, -.272, .425), (.024, .022, .026), name="bow")
    return b


def s_menu(S, T):
    """A terrace under lanterns: at the best table sits the lake itself, a fat green drop with a napkin, and beats with the fork; Burghi in a bow tie opens a menu that unfolds down to the floor and out of the picture."""
    lk = terrace()
    table_(2.15)
    g = Eater((.30, 3.05, .0), 1.02)
    b = waiter()
    n = 40
    cd = K.mesh("mnu", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)], mat("g_mnu", (.80, .66, .40), .8), None)
    cd.modifiers.new("s", "SOLIDIFY").thickness = .008
    LN = [K.tube("mln", [(0, 0, 0)] * 6, .006, mat("g_ink", (.012, .040, .026), .5), None) for _ in range(22)]

    def anim(t, lt, u):
        lk(t, 0)
        g.set(t, (-.6, .1), .25 + .15 * abs(math.sin(6 * t)), 0, .1, lt - 1.8, .5)
        bu(T, t, lt, b, -1.05, 2.45, .45, z=0, wide=.5, look=(-.2, -.5 + .5 * math.sin(2 * t)), brow=.6, nod=.08, tilt=.06, arms=(1.5, 1.5), blink=lt - 1.2)
        L_ = lerp(.35, 2.4, ease(seg(lt, .4, 1.6)))
        x0, y0 = -.86, 2.00

        def P_(s, x):
            if s < .74:
                return (x0 + x, y0 - .02 * math.sin(6 * s), .80 - s)
            q = s - .74
            return (x0 + x + .15 * q, y0 - .06 - q, .06 + .04 * math.sin(9 * q - 3 * t) * min(1, 3 * q))
        v = []
        for i in range(n):
            s = L_ * i / (n - 1)
            v += [P_(s, -.17), P_(s, .17)]
        A.put(cd, np.array(v))
        for i, o in enumerate(LN):
            s = .07 + .095 * i
            on = s < L_ - .04
            o.hide_render = not on
            if on:
                w = .06 + .06 * ((i * 7) % 5) / 4
                A.pts(o, [tuple(Vector(P_(s, -.12 + 2 * w * j / 5)) + Vector((0, -.012 if s < .74 else 0, 0 if s < .74 else .012))) for j in range(6)])
        dolly(u, (.55, -.95, 1.35), (-.35, -.55, 1.15), (-.25, 2.6, .85), (-.30, 2.6, .82), 23, (.04, -.04))
        return {}
    return anim


def s_barges(S, T):
    """From above: eleven barges on a string, heavy with crates, slide along the spiral of the whirl, stand on their heads one after the other and are gone; a counter of bubbles comes up."""
    at = (0, 7, 0)
    Q.shore("hol39", 1.1, n=11, y=22., x=(-24, 24))
    lk = whirl(at, 4.0, 190, (22, 20), 2.0, 11)
    BG = [Q.Barge(i % 3, .52) for i in range(11)]
    sp = [U.spray(70, 90 + i) for i in range(3)]

    def anim(t, lt, u):
        lk(t, 1.)
        for i, g in enumerate(BG):
            s = 1.45 * lt - .46 * i + 2.5
            r = max(.0, 5.2 - .95 * s) if s > 0 else 5.2 - .95 * s
            a = -2.6 + (2.6 * math.log(7.5 / (r + .55)))
            dn = seg(1.0 - r, 0, .8)
            r_ = max(.35, r)
            x, y = at[0] + r_ * math.cos(a), at[1] + r_ * math.sin(a)
            z = lk.h(x, y, t, 1.)
            g.E.location = (x, y, z + .05 - 2.6 * dn)
            sl = (lk.h(x + .3 * math.cos(a), y + .3 * math.sin(a), t, 1.) - lk.h(x - .3 * math.cos(a), y - .3 * math.sin(a), t, 1.)) / .6
            g.E.rotation_euler = (min(.9, .8 * sl), .15 * math.sin(3 * t + i) + 1.2 * dn, a + PI / 2 + .25)
            g.E.hide_render = dn >= 1
            for c in g.E.children:
                c.hide_render = dn >= 1
        for i, f in enumerate(sp):
            f((lt * 1.2 + i / 3) % 1, (at[0] + .5 * math.cos(2 * i), at[1] + .5 * math.sin(2 * i), -1.0), 3.8, .8, r=.05)
        dolly(u, (3.8, -1.7, 5.2), (-1.6, -.8, 4.4), (0, 6.6, -.2), (0, 6.6, -.5), 23, (.10, -.12))
        return {}
    return anim


def s_starter(S, T):
    """The waiter bows and sets a silver... brass tray before the guest: three small barges on lettuce; one gulp, tray and all; the guest gets rounder and holds out the hand of its napkin for more."""
    lk = terrace()
    table_(2.05)
    g = Eater((0, 2.95, .0), 1.05)
    b = waiter()
    tr = K.empty("try", (0, 0, 0))
    V.lathe("try", [(0, 0), (.24, 0), (.29, .025), (.285, .035), (.24, .012), (0, .012)], O.BRASS(), tr, n=90)
    for i in range(3):
        q = Q.Barge(i, .115)
        q.E.parent, q.E.location, q.E.rotation_euler = tr, (-.06 + .07 * i, -.09 + .09 * i, .045), (0, 0, .4)
        ball(mat("g_let", (.17, .33, .055), .7, bump=1., bscale=30), tr, (-.10 + .10 * i, .02 - .08 * (i % 2), .025), (.11, .09, .025))

    def anim(t, lt, u):
        lk(t, 0)
        k = ease(seg(lt, .15, .6))
        e = ease(seg(lt, .95, 1.25))
        g.set(t, (.2 * (1 - e), -.7 * (1 - e)), .15 + 1.0 * seg(lt, .75, .95) * (1 - seg(lt, 1.25, 1.4)), seg(lt, 1.4, 1.5), .1 + .55 * ease(seg(lt, 1.3, 1.8)), lt - .6, .6)
        p = Vector((lerp(.90, .0, k), lerp(1.75, 1.98, k), lerp(.95, .73, k))).lerp(Vector((0, 2.75, .74)), e)
        tr.location, tr.rotation_euler, tr.scale = p, (.5 * e, 0, .3 * k), (max(.001, 1 - .75 * e),) * 3
        tr.hide_render = e >= 1
        for c in tr.children_recursive:
            c.hide_render = e >= 1
        bu(T, t, lt, b, 1.02, 2.35, -.55, z=0, wide=.4 + .6 * e, look=(-.6, -.2), brow=.8 - .8 * e, nod=.22 * k * (1 - e), tilt=-.10 * k, arms=(1.4 - .6 * e, .9), blink=lt - 1.45)
        dolly(u, (-.65, -.65, 1.15), (.35, -.45, 1.05), (.18, 2.6, .82), (.20, 2.6, .84), 23, (-.04, .04))
        return {}
    return anim


def s_cars(S, T):
    """The bank breaks off in one piece: a car park with lines, two lorries, a round car and three oaks slide down the slope towards the hole, headlamps on, wipers... leaves in the wind; the front lorry tips over the edge."""
    at = (0, 7.5, 0)
    Q.shore("hol39", 1.1, y=20.)
    L.key(.9, (0, 4, .6))
    lk = whirl(at, 3.6, 180, (20, 18), 2.1, 10)
    E = K.empty("lot", (0, 0, 0))
    n = 40
    sl = K.mesh("lot", [(-3.0 + 6. * (i % n) / (n - 1), -1.7 + 3.4 * (i // n) / 15, .10 * K.fbm(i * .11, i // n, 1, 2) * 0) for i in range(16 * n)], OK.grid(n, 16), mat("g_asp", (.075, .070, .055), .85, bump=.7, bscale=40), E)
    sl.modifiers.new("s", "SOLIDIFY").thickness = -.35
    for i in range(6):
        box(mat("g_rdm", (.80, .60, .26), .8), E, (-2.5 + 1.0 * i, .3, .01), (.05, 1.5, .012), bevel=0)
    CA = []
    for i, x in enumerate((-2.0, 0.0)):
        e, _ = Q.lorry(.52, True, i)
        e.parent, e.location, e.rotation_euler = E, (x, .35, .0), (0, 0, -PI / 2 + .05)
        CA.append(e)
    import grove as GR_
    r, _ = GR_.car((0, 0, 0), .75, (.62, .40, .045))
    r.parent, r.location, r.rotation_euler = E, (1.6, .4, 0), (0, 0, PI / 2)
    CA.append(r)
    for i in range(3):
        Q.tree((-2.2 + 2.2 * i, -1.25, 0), 1.7 + .3 * i, i, E)
    sp = [U.spray(110, 80 + i) for i in range(3)]

    def anim(t, lt, u):
        lk(t, 1.)
        k = ease(seg(u, .0, 1.05)) ** 1.3
        E.location = (lerp(-.5, 0, k), lerp(2.5, 5.6, k), lerp(.12, -.75, k))
        E.rotation_euler = (-lerp(.02, .62, k), .06 * math.sin(3 * t), lerp(.15, -.25, k))
        for i, c in enumerate(CA):
            s = max(0, k - .30 - .12 * i)
            c.location.y = .35 + 3.6 * s * s * 2.2
            c.location.z = -2.2 * max(0, c.location.y - 1.9)
        for i, f in enumerate(sp):
            f((lt * 1.1 + i / 3) % 1, (E.location.x - 2 + 2 * i, E.location.y + 1.5, -.3), 2.8, 1.0, r=.045)
        dolly(u, (-3.6, -1.6, 3.1), (-1.6, -1.9, 2.8), (0, 4.6, .15), (0, 5.8, -.35), 23, (-.07, .08))
        return {}
    return anim


def s_park(S, T):
    """Burghi in a tiny pedal car stands in the last parking place: his line ends in the air; the piece breaks off, he pedals backwards as fast as he can and stays exactly where he is."""
    at = (0, 7.6, -.5)
    Q.shore("hol39", 1.1, y=19.)
    L.key(1.15, (0, 2.6, .8))
    lk = whirl(at, 3.2, 170, (18, 16), 2.0, 10)
    asp = mat("g_asp", (.075, .070, .055), .85, bump=.7, bscale=40)
    box(asp, None, (0, 1.7, -.10), (5.4, 3.0, .20), bevel=.02)
    for x in (-.85, .85):
        box(mat("g_rdm", (.80, .60, .26), .8), None, (x, 2.1, .008), (.06, 2.1, .012), bevel=0)
    PC = [box(asp, None, (-2.3 + .92 * i, 3.5, -.10), (.88, .70, .20), bevel=.02) for i in range(6)]
    c = K.empty("pcr", (0, 0, 0))
    m = mat("g_pcr", (.62, .17, .030), .3, coat=.9)
    box(m, c, (0, -.42, .30), (.56, .50, .26), bevel=.08)
    box(m, c, (0, .22, .24), (.60, .80, .16), bevel=.05)
    for x in (-.31, .31):
        box(m, c, (x, .22, .36), (.05, .80, .16), bevel=.02)
        ball(glow("g_hl", (1, .80, .40), 4.), c, (x * .6, -.69, .33), .055)
    WH = []
    for x in (-.36, .36):
        for y in (-.42, .48):
            w_ = K.empty("pwh", (x, y, .16), c)
            cyl(Q.RUBBER(), w_, (0, 0, 0), .16, .09, (0, PI / 2, 0), 50, .03)
            for j in range(3):
                box(O.BRASS(), w_, (0, 0, 0), (.10, .035, .22), (1.047 * j, 0, 0), .005)
            WH.append(w_)
    b = Q.burghi(False)
    pf = R.puff(40, 3, (.62, .56, .42))

    def anim(t, lt, u):
        lk(t, 1.)
        j = .012 * math.sin(44 * t)
        c.location, c.rotation_euler = (j, 2.55, j), (.02 * math.sin(30 * t), .02 * math.sin(26 * t), PI + .0)
        c.rotation_euler.z = .06 * math.sin(3 * t)
        for w_ in WH:
            w_.rotation_euler.x = 40 * t
        bu(T, t, lt, b, j, 2.78, .0, z=.20 + abs(j), wide=1., look=(.8 * math.sin(2.6 * t), -.2), brow=-.9, yaw=.35 * math.sin(2.6 * t), tilt=.06 * math.sin(9 * t), arms=(1.3, 1.3), shake=.6, blink=lt - 1.0)
        for i, o in enumerate(PC):
            f = max(0, lt - .15 - .25 * abs(i - 5 * ((i * 3) % 6) / 5))
            o.location.z = -.10 - 4 * f * f
            o.rotation_euler.x = -1.3 * f
        pf((-.3, 2.1, .05), (lt * 1.6) % 1, .5)
        dolly(u, (1.1, -.75, 1.25), (-.4, -.65, 1.55), (0, 2.9, .72), (0, 3.0, .68), 22, (.05, -.06))
        return {}
    return anim


def s_garden(S, T):
    """A piece of garden drifts by on the green water like an island: a white... an ivory gate, a round bed of red and yellow flowers, a bench, a fountain that still runs, two surprised ducks; it turns and leans."""
    at = (.4, 9.5, 0)
    Q.shore("hol39", 1.15, y=22.)
    L.key(1.1, (0, 4.6, .7))
    lk = whirl(at, 3.4, 180, (20, 18), 2.0, 9)
    E = K.empty("grd", (0, 0, 0))
    V.lathe("grd", [(0, .10), (1.5, .10), (1.72, .06), (1.78, -.02), (1.5, -.30), (.9, -.70), (0, -.9)], mat("g_grs", (.135, .27, .045), .9, bump=.9, bscale=30, col2=(.21, .32, .060), cscale=3), E, n=90)
    q = random.Random(6)
    FL = [mat("g_fw%d" % i, c, .6) for i, c in enumerate(((.70, .090, .020), (.88, .50, .030), (.80, .26, .030), (.86, .78, .58)))]
    gr = mat("g_stg", (.075, .19, .035), .8)
    for i in range(120):
        a, r = q.uniform(0, 2 * PI), .42 + .95 * q.random()
        x, y, h = r * math.cos(a), r * math.sin(a), q.uniform(.12, .30)
        if abs(x) < .16 and y < 0:
            continue
        K.tube("stm", [(x, y, .08), (x + .02, y, .10 + h)], .008, gr, E)
        ball(FL[(i * 7) % 4], E, (x + .02, y, .12 + h), (.052, .052, .036))
    for i in range(9):
        a = 2 * PI * i / 9 + .3
        ball(gr, E, (1.25 * math.cos(a), 1.25 * math.sin(a), .18), (.24, .24, .20))
    iv = mat("g_cre", (.86, .78, .58), .7)
    for x in (-.34, .34):
        box(iv, E, (x, -1.35, .52), (.07, .07, .90), bevel=.01)
    K.tube("gat", [(-.34 + .68 * i / 14, -1.35, .96 + .22 * math.sin(PI * i / 14)) for i in range(15)], .030, iv, E)
    V.lathe("fnt", [(0, .10), (.30, .10), (.33, .24), (.29, .24), (.27, .18), (.05, .17), (.045, .50), (.20, .56), (.21, .60), (0, .57)], iv, E, n=70)
    J = W.Dots(70, (.72, .82, .50), .4, "g_ft")
    qn = np.random.default_rng(3).random((70, 3))
    DK = [O.duck(.9) for _ in range(2)]
    for i, d in enumerate(DK):
        d.parent, d.location = E, (.75 - 1.5 * i, -.95, .10)

    def anim(t, lt, u):
        lk(t, 1.)
        a = -2.35 + .95 * u
        r = lerp(4.9, 3.7, u)
        x, y = at[0] + r * math.cos(a), at[1] + r * math.sin(a)
        E.location = (x, y, lk.h(x, y, t, 1.) + .16 + .03 * math.sin(2 * t))
        E.rotation_euler = (-.05 - .18 * u + .03 * math.sin(2 * t), .05 * math.sin(1.6 * t) + .08 * u, .5 - .9 * u)
        v = (qn[:, 0] + 1.2 * t) % 1
        an = 2 * PI * qn[:, 1]
        P_ = np.column_stack([.30 * v * np.cos(an), .30 * v * np.sin(an), .60 + 1.3 * v - 1.75 * v * v])
        M_ = np.array(E.matrix_basis)
        J.set(P_ @ M_[:3, :3].T + M_[:3, 3], .012)
        for i, d in enumerate(DK):
            d.rotation_euler.z = .7 * math.sin(3 * t + 2 * i)
        dolly(u, (-1.7, -.6, 2.1), (.6, -.7, 1.85), (-.9, 4.8, .45), (.1, 5.2, .30), 24, (-.05, .06))
        return {}
    return anim


def s_salad(S, T):
    """The guest has flowers between its teeth and chews with half closed eyes; Burghi grinds pepper over it with a mill as long as himself, holds up the dessert card."""
    lk = terrace()
    table_(2.05)
    g = Eater((0.10, 2.95, .0), 1.08)
    b = waiter()
    V.lathe("bwl", [(0, .70), (.16, .70), (.34, .80), (.38, .92), (.36, .92), (.32, .81), (0, .74)], O.WOOD(1), None, n=90).location = (.05, 1.98, .0)
    q = random.Random(2)
    FL = [mat("g_fw%d" % i, c, .6) for i, c in enumerate(((.70, .090, .020), (.88, .50, .030), (.80, .26, .030), (.86, .78, .58)))]
    for i in range(46):
        a, r = q.uniform(0, 2 * PI), .30 * q.random() ** .5
        ball(FL[i % 4] if i % 2 else mat("g_let", (.17, .33, .055), .7, bump=1., bscale=30), None, (.05 + r * math.cos(a), 1.98 + r * math.sin(a), .86 + .10 * (1 - r / .3) + .02 * q.random()), (.055, .055, .032))
    fm = [(K.tube("fst", [(0, 0, 0), (.10 * s, -.08, .05), (.24 * s, -.12, .04)], .010, mat("g_stg", (.075, .19, .035), .8), K.empty("fse", (0, 0, 0), g.E)), s) for s in (-1, 1)]
    for o, s in fm:
        ball(FL[0 if s > 0 else 1], o.parent, (.27 * s, -.13, .04), (.060, .060, .040))
        o.parent.location = (.05 * s, -.53, .70)
    pm = K.empty("pml", (0, 0, 0))
    V.lathe("pml", [(0, -.5), (.055, -.5), (.06, -.38), (.035, -.25), (.05, 0), (.035, .30), (.055, .38), (.045, .45), (.02, .50), (.028, .54), (0, .57)], O.WOOD(0), pm, n=50)
    D = W.Dots(40, (.05, .04, .02), 0., "g_pp")
    qn = np.random.default_rng(3).random((40, 3))

    def anim(t, lt, u):
        lk(t, 0)
        g.set(t, (-.3, -.2 + .4 * seg(u, .5, .7)), .10, 1., .55, (lt - .5) % 1.0, .15)
        for o, s in fm:
            o.parent.rotation_euler = (0, .25 * math.sin(11 * t + s), .15 * math.sin(11 * t))
        q_ = math.sin(9 * t)
        bu(T, t, lt, b, -1.12, 2.35, .45, z=0, wide=.5, look=(.6, .1), brow=.9, tilt=.08 * q_, arms=(.6 + .9 * ease(seg(lt, .8, 1.1)), 1.9 + .12 * q_), blink=lt - 1.3)
        h = Q.hand(b, 1, (0, -.04, -.10))
        pm.location, pm.rotation_euler = (h[0] + .10, h[1] - .02, h[2] + .10), (0, 1.9, .3 + .6 * q_)
        v = (qn[:, 0] + 1.4 * t) % 1
        D.set(np.column_stack([h[0] + .58 + .25 * v * (qn[:, 1] - .3), h[1] + .05 * qn[:, 2], h[2] - .10 - .45 * v * v]), .007 * (v < .95))
        dolly(u, (.50, -.50, 1.10), (-.35, -.35, 1.18), (-.25, 2.6, .92), (-.25, 2.6, .94), 23, (.04, -.04))
        return {}
    return anim


def s_tug(S, T):
    """The small red-brown tug fights: engine at full steam, bow to us, stern in the hole; it wins a yard, loses two; the two sailors run over the deck and jump, one, two, on the bank; it looks after them and goes under."""
    at = (0, 8.6, 0)
    Q.shore("hol39", 1.1, y=20.)
    L.key(1.15, (0, 4, .8))
    lk = whirl(at, 3.4, 180, (20, 18), 2.2, 10)
    K.terrain("bk2", mat("g_bnk", (.150, .165, .050), .95, bump=.7, bscale=8, col2=(.27, .20, .080), cscale=1.2), (5, 4), 60, lambda x, y: .16 - .5 * max(0, x - 1.4) ** 1.3 - .4 * max(0, y - 1.2) ** 1.2 + .04 * K.fbm(x, y, 1, 3)).location = (-2.9, 2.6, 0)
    tg = Q.Tug(1.25)
    FF = [Q.miner(i, (0, 0, 0), 0, .62) for i in (3, 0)]
    for f in FF:
        f.hat.scale = (.001,) * 3
        f.cap = M.cap(f.H, .24)
        f.cap.location = (0, .01, .36)
    st = [ball(mat("g_smk%d" % (i % 2), ((.32, .27, .18), (.46, .40, .28))[i % 2], .95), None, (0, 0, -9), (.1,) * 3) for i in range(16)]
    sp = [U.spray(110, 95 + i) for i in range(3)]

    def anim(t, lt, u):
        lk(t, 1.)
        d = seg(u, .78, 1.)
        k = .5 * seg(u, 0, .75) + .10 * math.sin(4.2 * t) * (1 - d)
        x, y = .45 + .25 * math.sin(1.2 * t), lerp(4.1, 5.6, k) + 2.2 * d * d
        z = lk.h(x, y, t, 1.)
        tg.E.location = (x, y, z + .10 + .05 * math.sin(7 * t) - 1.5 * d * d)
        tg.E.rotation_euler = (.12 * math.sin(3.3 * t), -.16 - .30 * k - .75 * d + .07 * math.sin(5 * t), -PI / 2 - .30 + .15 * math.sin(1.5 * t))
        tg.set(t, (.25 * math.sin(2 * t), -.1), .6 + .3 * d, (lt - 1.2) % 2.1)
        for i, o in enumerate(st):
            v = (t * .9 + i / 16) % 1
            o.location = (x + .05 + 1.1 * v * v, y + .55 + 1.2 * v, z + 1.75 + 1.5 * v)
            r = .07 + .30 * v
            o.scale = (r * (1 - v ** 6),) * 3
        for i, f in enumerate(sp):
            f((lt * 1.5 + i / 3) % 1, (x - .2 + .2 * i, y - 1.1, z), 2.4, .9, r=.030)
        for i, f in enumerate(FF):
            a, b_ = .48 + .10 * i, .64 + .10 * i
            v = seg(u, a, b_)
            p0 = Vector((x - .20, y - .35 + .35 * i, z + .50))
            p1 = Vector((-1.75 - .55 * i, 2.75 + .35 * i, .16))
            p = p0.lerp(p1, v) + Vector((0, 0, 1.0 * math.sin(PI * v)))
            f.R.location = p
            f.R.rotation_euler.z = lerp(-.3, .4, v)
            on = 0 < v < 1
            f.pose(t, look=(.5 if v >= 1 else 0, .1), wide=.9, brow=.9, yaw=.6 if v >= 1 else 0, tilt=.10 * math.sin(6 * t + i), blink=lt - .8 - .4 * i, a=(.42, -.1, 1.5) if on or v == 0 else (.2, -.3, 1.0), b=(-.42, -.1, 1.5) if on or v == 0 else (-.2, -.3, 1.0))
        dolly(u, (1.3, -1.3, 1.15), (-.5, -1.1, 1.5), (.1, 4.2, .85), (-.15, 4.6, .45), 22, (.07, -.07))
        return {}
    return anim


def s_bill(S, T):
    """The chair is empty: a wet trail, a napkin, and out there the green guest tiptoes... slides away over the terrace edge and is gone; Burghi with a bill as long as the terrace: with his mouth open."""
    lk = terrace()
    table_(2.55, 1.2)
    g = Eater((0, 0, 0), 1.0)
    b = waiter()
    n = 40
    cd = K.mesh("bll", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n - 1)], mat("g_mnu", (.80, .66, .40), .8), None)
    cd.modifiers.new("s", "SOLIDIFY").thickness = .008
    WT = [ball(mat("g_wt2", (.030, .17, .10), .04, coat=1.), None, (.5 + .22 * i, 3.6 + .32 * i, .004), (.16 - .01 * i, .12, .006)) for i in range(6)]
    sp = U.spray(120, 13)

    def anim(t, lt, u):
        lk(t, 0)
        k = ease(seg(lt, .0, 1.15))
        v = seg(lt, 1.15, 1.5)
        g.E.location = (lerp(.65, 1.85, k) + .5 * v, lerp(3.9, 5.5, k) + .7 * v, .06 * abs(math.sin(9 * lt)) + .7 * math.sin(PI * v) * (v < 1) - 2.6 * v * v)
        g.E.rotation_euler.z = 2.4 - 1.9 * seg(lt, .35, .5) * (1 - seg(lt, .8, .95))
        g.set(t, (-.4, 0), .1, 0, .7, lt - .6, .8)
        sp(lt - 1.45, (2.35, 6.2, -.3), 3.6, 1., r=.045)
        bu(T, t, lt, b, -.55, 2.0, lerp(-.9, -.05, ease(seg(lt, 1.2, 1.5))), z=0, wide=1., look=(lerp(.7, 0, seg(lt, 1.2, 1.5)), 0), brow=-.9, tilt=.07 * math.sin(5 * t), arms=(1.5, 1.9), blink=lt - 1.55)
        h = Q.hand(b, 1, (0, -.04, -.10))
        w = []
        for i in range(n):
            s = 2.6 * i / (n - 1)
            zz = max(.015, h[2] + .05 - s)
            q = max(0, s - h[2] - .05)
            w += [(h[0] - .13 + .30 * q, h[1] - .06 - .75 * q, zz + .05 * abs(math.sin(5 * q))), (h[0] + .13 + .30 * q, h[1] - .06 - .75 * q, zz + .05 * abs(math.sin(5 * q)))]
        A.put(cd, np.array(w))
        dolly(u, (-1.1, -1.15, 1.25), (-.45, -.85, 1.05), (.15, 3.0, .85), (-.10, 2.8, .82), 23, (-.04, .04))
        return {}
    return anim
