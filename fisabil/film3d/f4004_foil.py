"""FILM 40, scene 4: kitchen foil.

Lines: 0 B it says here... the postman is wrapped in kitchen foil?! | 1 Z true! they feared for him because of al-mushtari (Jupiter / the buyer)! | 2 B the buyer?! and who sold him?! | 3 Z the planet Jupiter! with dangerous electricity all round it! | 4 B and the trip is in a few months! what did they do? | 5 Z they went to the shop... and bought aluminium foil! | 6 B sandwich paper?! for a craft that flies to the planets?! | 7 Z they wrapped the cables with it... and he was saved! | 8 B then I'll wrap myself! from the cap to the wheel!"""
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
    import post as S0
    from post import TOM, Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Business Insider"), (5, 5, "Salt Lake Tribune"), (7, 7, "Business Insider")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_read)), dict(t0=w(1) - .3, f=live(s_fear)), dict(t0=w(2) - .3, f=live(s_buyer)), dict(t0=w(3) - .3, f=live(s_storm)),
            dict(t0=w(4) - .3, f=live(s_hall)), dict(t0=w(5) - .3, f=live(s_shop)), dict(t0=w(6) - .3, f=live(s_bite)), dict(t0=w(7) - .3, f=live(s_wrap)),
            dict(t0=w(8) - .3, f=live(s_self))]


def s_read(S, T):
    """Burghi in a kitchen chair with the brown folder, feet... wheel on the table; he turns the page round, turns his head round, holds a magnifying glass on it: his eye fills the glass."""
    S0.kitchen(1.05, y=3.3)
    b = S0.burghi()
    tb = K.empty("tbl", (.1, 1.75, 0))
    hb(S0.WALN(1), tb, (0, 0, .74), (.95, .42, .03), bevel=.012)
    for x in (-.85, .85):
        hb(S0.WALN(0), tb, (x, 0, .36), (.035, .30, .36), bevel=.006)
    fd = K.empty("fdr", (0, 0, 0))
    for s in (-1, 1):
        hb(S0.PAPER(1), fd, (s * .19, .03 * 0, 0), (.185, .006, .25), (0, 0, s * .16), .004)
    mg = K.empty("mgn", (0, 0, 0))
    ring(O.BRASS(), mg, (0, 0, 0), .16, .016, (PI / 2, 0, 0))
    K.tube("mgn", [(.11, 0, -.12), (.24, 0, -.30)], .020, S0.TOM(), mg)
    import sea5 as Z5
    EY = K.empty("bge", (0, .01, 0), mg)
    ey = Z5.eyes(EY, .135, 0, 0, 0)
    for o in O.under(ey[0][0]):
        o.hide_render = True
    ey[0][0].hide_render = True

    def anim(t, lt, u):
        k = ease(seg(u, .52, .62))
        a = .55 * math.sin(1.6 * t) * (1 - k)
        bu(T, t, lt, b, .06, 2.32, 0, z=.32, look=(0, -.55 * (1 - k)), wide=.5 + .5 * k, brow=.7 * k, tilt=a * .5, arms=(1.05, 1.05 + .55 * k), blink=lt - 1.0)
        fd.location, fd.rotation_euler = (-.10 - .15 * k, 1.78, 1.02 - .06 * k), (-.45, -a, 0)
        mg.location = (lerp(.9, .24, k), 1.72, lerp(.9, 1.36, k))
        mg.rotation_euler = (0, .1 * math.sin(2 * t), 0)
        Z5.look(ey, .5 * math.sin(3 * t), -.2, .135, lt - 2.3, .3)
        for o in O.under(mg):
            o.hide_render = k < .05 or o in O.under(ey[0][0])
        dolly(u, (-.75, -.55, 1.55), (.18, .05, 1.42), (.0, 2.1, 1.08), (.05, 2.1, 1.26), 24, (-.06, .05))
        return {}
    return anim


def s_fear(S, T):
    """Ziad holds a small model of the postman in his hand; behind his shoulder, out of the dark, a striped giant as large as the room comes up and swallows the light; the model hides behind his thumb."""
    P.air("drk40", 1.3)
    st = O.stars(700, 51, 60., 1.)
    J = S0.planet("jup", 4.4, (6.5, 12, .6), 460, 230)
    J.rotation_euler = (.12, .10, .5)
    K.light("SUN", (0, 0, 0), 3.2, (1, .82, .56), .01, (.62, .72, -.18))
    keylight(1.0, (0, 2.3, 1.3))
    z = S0.ziad((-.25, 2.35, 0), .12)
    v = Postman(False, s=.20, bag=False)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .08, .8))
        J.location = (lerp(9.5, 2.9, k), 12, lerp(-1.6, 1.7, k))
        J.rotation_euler.z = .5 + .10 * t
        f = seg(u, .55, .75)
        hx, hz = .24, 1.40 + .02 * math.sin(3 * t)
        zi(T, t, z, (hx + .02, -.46, hz - .02, .4, .8), (-.34, -.30, 1.02 + .10 * k, .7, .2), ease(seg(lt, 0, .35)), yaw=.30 - .55 * seg(u, .45, .6), pitch=.05, brows=.3 + .6 * f, blink=lt - 1.3)
        v.E.location, v.E.rotation_euler = (.07 - .02 * f, 1.89, hz - .02 + .012 * math.sin(3 * t)), (0, 0, .5 - .8 * f)
        v.pose(t, look=(.6 - 1.2 * f, .2), wide=1. * f, brow=.6 + .4 * f, dish=(0, .15 * math.sin(19 * t) * f), hum=f, hands=((-.36, -.34, 1.12 + .2 * f), (.36, -.34, 1.12 + .2 * f)) if f > .1 else None)
        dolly(u, (.55, .10, 1.20), (-.10, -.25, 1.42), (.0, 2.2, 1.32), (.25, 2.4, 1.48), 26, (.05, -.04))
        return {}
    return anim


def tophat(par, loc, s=1.):
    E = K.empty("thp", loc, par)
    E.scale = (s,) * 3
    m = mat("s_tht", (.022, .030, .022), .35, coat=.6)
    V.lathe("thp", [(0, 0), (.56, 0), (.60, .02), (.56, .04), (.36, .05), (.34, .30), (.38, .66), (.36, .68), (0, .69)], m, E, n=80)
    V.lathe("thp", [(.360, .06), (.366, .065), (.352, .20), (.346, .20)], S0.TOM(), E, n=80)
    return E


def s_buyer(S, T):
    """What Burghi understands: a shop; the postman on a pedestal with a price tag; the buyer is as fat as a planet, striped, in a top hat with an eyeglass, and lays a sack of coins on the desk; the postman shakes his head."""
    st, LS = S0.office(1.1, seed=53, window=(-1.0, 1.0))
    C_, bl = S0.counter((-.75, 2.0, 0), 1.7)
    J = S0.planet("jup", .78, (1.0, 2.75, 1.05), 300, 150)
    J.rotation_euler = (0, 0, 1.0)
    F = K.empty("jfc", (1.0, 2.75, 1.05))
    import sea5 as Z5
    ey = Z5.eyes(F, .13, .17, -.71, .20)
    ring(O.BRASS(), F, (.17, -.83, .20), .155, .013, (PI / 2, 0, 0))
    K.tube("mch", [(.33, -.76, .16), (.42, -.70, -.10), (.36, -.72, -.38)], .006, O.BRASS(), F)
    ms = K.tube("mst", [(-.30, -.70, -.02), (-.14, -.79, -.10), (0, -.80, -.06), (.14, -.79, -.10), (.30, -.70, -.02)], .035, S0.INK(), F, [.1, 1.3, .7, 1.3, .1])
    mo = K.tube("jmo", [(0, 0, 0)] * 5, .016, S0.INK(), F)
    tophat(F, (.10, 0, .70), .78).rotation_euler = (0, .16, 0)
    for s in (-1, 1):
        V.lathe("sho", [(0, 0), (.13, 0), (.12, .06), (.05, .10), (0, .10)], S0.INK(), None, n=40, sy=1.5).location = (1.0 + s * .24, 2.55, .0)
        K.tube("jlg", [(1.0 + s * .24, 2.65, .08), (1.0 + s * .22, 2.7, .42)], .035, S0.INK(), None)
    ar = K.tube("jar", [(0, 0, 0)] * 6, .035, S0.INK(), None)
    gl = ball(S0.CREAM(), None, (0, 0, 0), .075)
    sk = K.empty("sck", (0, 0, 0))
    V.lathe("sck", [(0, 0), (.12, 0), (.19, .08), (.17, .20), (.06, .28), (.05, .30), (.11, .37), (0, .35)], S0.LEATHER(), sk, n=50)
    K.tube("sck", [(.062 * math.cos(a), .062 * math.sin(a), .29) for a in np.linspace(0, 2 * PI, 20)], .012, GOLD(), sk)
    v = Postman(False, s=.52)
    v.E.location = (-1.0, 2.0, .86)
    tg = K.empty("tag", (-1.0 + .16, 1.80, 1.25))
    hb(S0.PAPER(1), tg, (.06, 0, -.10), (.075, .004, .048), (0, .35, 0), .008)
    K.tube("tag", [(-.02, 0, .02), (0, 0, -.06)], .004, S0.TOM(), tg)
    b = S0.burghi()

    def anim(t, lt, u):
        st(t)
        j = .03 * math.sin(4 * t)
        F.location.z = J.location.z = 1.05 + j
        Z5.look(ey, -.8, .1 + .3 * math.sin(2 * t), .13, lt - 1.4, .2)
        A.pts(mo, [(-.12 + .06 * i, -.80, -.20 - .03 * math.sin(PI * i / 4)) for i in range(5)])
        k = ease(seg(u, .15, .40))
        hp = (lerp(.35, -.32, k), 1.95, lerp(1.25, 1.24, k) + .35 * math.sin(PI * k))
        A.pts(ar, [S0._bez((.36, 2.45, 1.05 + j), (.1, 2.1, 1.0), hp, i / 5) for i in range(6)])
        gl.location = hp
        dn = ease(seg(u, .34, .42))
        sk.location = (lerp(hp[0], -.32, dn), lerp(1.95, 1.92, dn), lerp(hp[2] - .38, .86, dn))
        v.pose(t, look=(.8, .1), wide=.9, brow=.8, dish=(0, .10 * math.sin(9 * t)), blink=lt - 1.1, smile=-.8)
        v.E.rotation_euler.z = .35 * math.sin(8 * t) * seg(u, .5, .6)
        tg.rotation_euler.y = .3 * math.sin(5 * t)
        bu(T, t, lt, b, -.52 - .0, 2.62, .15, z=.36, look=(.6, .2), wide=1., brow=.8, tilt=.10, arms=(1.6, 1.3), blink=lt - 1.6)
        dolly(u, (.55, -1.15, .95), (-.15, -.75, 1.35), (.1, 2.3, 1.05), (.02, 2.3, 1.12), 22, (.06, -.05))
        return {}
    return anim


def s_storm(S, T):
    """The real one: the giant fills half the sky; round it arcs of current crackle; the small postman rides in between, one spark after the other jumps at his cables; his dish-hat rattles."""
    P.air("nit40", 1.)
    st = O.stars(900, 55, 70., 1.1)
    J = S0.planet("jup", 7.5, (-4.2, 17, -1.6), 520, 260, seed=5)
    J.rotation_euler = (.25, .1, 0)
    K.light("SUN", (0, 0, 0), 3.4, (1, .82, .56), .01, (-.55, .75, -.25))
    keylight(1.2, (0, 3.2, 1.1))
    v = Postman(True)
    BT = [S0.bolt(12, name="s_blt%d" % i, r=.010 + .004 * (i % 3)) for i in range(7)]
    fl = K.light("POINT", (0, 2.2, 1.4), 1, (1, .84, .5), .3)
    AR_ = []
    for i in range(7):
        r_ = 8.3 + .9 * i
        AR_.append(K.tube("fld", [(r_ * math.cos(a) * math.sin(a) ** 2 * 1.2, 0, r_ * .62 * math.sin(a) ** 2 * math.sin(a) * math.cos(a) * 0 + 7.8 * math.cos(a) * (.7 + .1 * i)) for a in np.linspace(.25, PI - .25, 60)], .012, glow("s_fld", (.62, .80, .30), .55), None))
        AR_[-1].location = (-4.2, 17, -1.6)

    def anim(t, lt, u):
        st(t)
        J.rotation_euler.z = .12 * t
        for i, o in enumerate(AR_):
            o.rotation_euler = (.25, .1, .25 * t + .9 * i)
        x = lerp(-1.4, .55, ease(u))
        v.E.location, v.E.rotation_euler = (x, 3.2, .22 + .10 * math.sin(2.7 * t)), (.05 * math.sin(7 * t), .06 * math.sin(5 * t), -.25)
        q = int(t * 11)
        g = np.random.default_rng(q)
        n_ = 0
        for i, f in enumerate(BT):
            on = g.random() > .55
            n_ += on
            a = g.uniform(0, 6.28)
            p = (x + .3 * math.cos(a), 3.0, 1.45 + .35 * math.sin(a))
            f((x + (1.5 + g.random()) * math.cos(a), 3.4, 1.4 + (1.3 + g.random()) * math.sin(a)), p, q * 7 + i, .16, on)
        fl.location, fl.data.energy = (x, 2.3, 1.6), 26 * n_
        v.pose(t, go=6 * t, look=(.4 * math.sin(6 * t), .4), wide=1.1, brow=.9, blink=9, hum=.8, dish=(.07 * math.sin(31 * t), .08 * math.sin(27 * t)), smile=-1.)
        dolly(u, (.6, -1.5, .60), (-.55, -1.15, 1.25), (-.5, 3.2, 1.25), (.15, 3.2, 1.25), 22, (.10, -.08))
        return {}
    return anim


def s_hall(S, T):
    """The workshop, a few months before the start: the postman stands on a trestle, everybody in the hall runs in circles with papers over their heads; Burghi in the middle turns with them, claws on his cheeks."""
    M.people()
    P.air("arc40", 3.)
    U.planks(-3, 8, 6., 0)
    K.terrain("wlp", mat("s_hwl", (.11, .17, .10), .8, bump=.2, bscale=6), (18, 8), 10, lambda x, y: 0).rotation_euler = (PI / 2, 0, 0)
    bpy.data.objects["wlp"].location = (0, 7.2, 3)
    for x in (-3.6, 0, 3.6):
        S0.lamp((x, 4.6, 3.1), 90, 1.4)
    keylight(1.3, (0, 3.6, 1.1))
    hb(S0.WALN(1), None, (0, 4.6, .55), (.75, .40, .04), bevel=.01)
    for x in (-.6, .6):
        hb(S0.WALN(0), None, (x, 4.6, .26), (.04, .34, .26), bevel=.006)
    v = Postman(False, bag=False)
    v.E.location = (0, 4.6, .59)
    F_ = [folk(k, (0, 0, 0), 0) for k in ("clerk1", "expert1", "mason", "clerk2", "captain")]
    PP_ = [hb(S0.PAPER(i % 3), None, (0, 0, -9), (.15, .20, .003), bevel=0) for i in range(5)]
    b = S0.burghi()
    CL = K.empty("cal", (1.9, 7.1, 2.5))
    hb(S0.TOM(), CL, (0, 0, .62), (.55, .03, .13), bevel=.01)
    hb(S0.CREAM(), CL, (0, 0, 0), (.52, .02, .55), bevel=.004)
    U.number("90", .55, S0.INK(), CL, (0, -.03, -.02))

    def anim(t, lt, u):
        v.pose(t, look=(math.sin(2.4 * t), 0), wide=.7, brow=.5, blink=lt - 1.2, dish=(0, .06 * math.sin(6 * t)))
        for i, f in enumerate(F_):
            a = 1.75 * t + 2 * PI * i / 5
            x, y = 1.75 * math.cos(a), 4.3 + 1.25 * math.sin(a)
            f.R.location = (x, y, .05 * abs(math.sin(9 * t + i)))
            f.R.rotation_euler = (0, .06 * math.sin(9 * t + i), a + PI)
            f.pose(t, look=(0, 0), wide=1., brow=.9, talk=.5 + .5 * math.sin(13 * t + i), a=(.20, -.12, 1.62), b=(-.20, -.12, 1.62)) if False else f.pose(t, wide=1., brow=.9, talk=.5 + .5 * math.sin(13 * t + i))
            PP_[i].location, PP_[i].rotation_euler = (x, y - .05, 1.72 + .08 * math.sin(9 * t + i)), (.3 * math.sin(7 * t + i), .2, a)
        bu(T, t, lt, b, -1.0, 2.35, .9 * math.sin(3.2 * t) * (1 - seg(u, .5, .7)), z=.10, look=(.3 * math.sin(3 * t), .1), wide=1.4, brow=.95, tilt=.08 * math.sin(9 * t), arms=(1.85, 1.85), blink=lt - .9)
        dolly(u, (-1.7, -1.6, 2.35), (.65, -1.25, 1.45), (-.15, 3.9, 1.05), (-.25, 3.6, 1.25), 23, (-.09, .05))
        return {}
    return anim


def s_shop(S, T):
    """A shop aisle as long as a street, foil up to the ceiling; Ziad shoots along it behind a trolley full of rolls, the cap of Burghi looks out of the middle; one roll falls off and unwinds a silver road behind them."""
    P.air("ktc40", .7)
    hb(mat("s_shf", (.42, .30, .13), .25, coat=.8), None, (0, 12, -.02), (1.6, 16, .02), bevel=0)
    for s in (-1, 1):
        for j in range(6):
            hb(S0.WALN(1), None, (s * 1.75, 12, .12 + .46 * j), (.30, 15, .018), bevel=0)
            for i in range(30):
                if (i * 7 + j * 3 + (s > 0)) % 11 == 0:
                    continue
                e = S0.carton(None, (s * 1.62, -1.6 + .88 * i, .24 + .46 * j), (i + 2 * j) % 4, 1.15)
                e.rotation_euler.z = -s * PI / 2
        hb(S0.WALN(0), None, (s * 2.05, 12, 1.4), (.02, 15, 1.5), bevel=0)
    for i in range(6):
        S0.lamp((0, 1.5 + 4 * i, 2.9), 70, 1.3)
    keylight(.7, (0, 3, 1.0))
    TR = K.empty("try", (0, 0, 0))
    br = O.BRASS()
    for z_, w_, l_ in ((.38, .30, .42), (.60, .34, .47), (.82, .38, .52)):
        K.tube("trl", [(-w_, -l_, z_), (w_, -l_, z_), (w_, l_, z_), (-w_, l_, z_), (-w_, -l_, z_)], .013, br, TR)
    for i in range(9):
        q = -1 + 2 * i / 8
        for s in (-1, 1):
            K.tube("trl", [(s * .30, q * .42, .38), (s * .38, q * .52, .82)], .007, br, TR)
            K.tube("trl", [(q * .30, s * .42, .38), (q * .38, s * .52, .82)], .007, br, TR)
    K.tube("trl", [(-.30, .62, .98), (.30, .62, .98)], .020, S0.TOM(), TR)
    for s in (-1, 1):
        K.tube("trl", [(s * .36, .50, .82), (s * .30, .62, .98)], .012, br, TR)
        K.tube("trl", [(s * .28, -.38, .38), (s * .28, -.38, .12)], .014, br, TR)
        K.tube("trl", [(s * .28, .38, .38), (s * .28, .38, .12)], .014, br, TR)
        for y in (-.38, .38):
            ring(Q.RUBBER(), TR, (s * .28, y, .07), .050, .022, (0, PI / 2, 0))
    r = random.Random(4)
    for i in range(15):
        S0.roll(TR, (r.uniform(-.10, .10), -.34 + .17 * (i % 5), .50 + .16 * (i // 5)), .82, (0, r.uniform(-.1, .1), r.uniform(-.3, .3)))
    b = S0.burghi()
    z = S0.ziad((0, 0, 0), 0)
    LR = S0.roll(None, (0, 0, 0), .9)
    rb = K.mesh("rbn", [(0, 0, 0)] * 80, OK.grid(2, 40), S0.FOIL(), None)

    def anim(t, lt, u):
        y = lerp(11, 1.9, ease(seg(u, -.15, .95)))
        w_ = .16 * math.sin(2.6 * t)
        TR.location, TR.rotation_euler = (w_, y, .01 * abs(math.sin(23 * t))), (0, .05 * math.cos(2.6 * t), .10 * math.cos(2.6 * t))
        bu(T, t, lt, b, w_ + .13, y - .05, .1 * math.cos(2.6 * t), z=.30, look=(.2 * math.sin(3 * t), 0), wide=1.1, brow=.8, tilt=.08 * math.cos(2.6 * t), arms=(2.5 + .2 * math.sin(9 * t), 2.5 - .2 * math.sin(9 * t)), blink=lt - 1.2)
        z.location = (w_ * .9 - .34, y + .95, .03 * abs(math.sin(8 * t)))
        zi(T, t, z, (.42, -.36, .99, .5, .3), (.12, -.36, .99, .5, .3), 1, yaw=.25 * math.sin(2 * t), lean=.10, brows=.7, blink=lt - 1.0)
        k = seg(u, .30, .95)
        y1 = lerp(y + 1.8, y + 2.6 + 3 * k, k)
        LR.location, LR.rotation_euler = (.95, y + 1.0 + 2.2 * k, .09 + (1 - seg(u, .25, .36)) * .8), (-9 * t, 0, 0)
        L0 = y + 1.0 + 2.2 * k
        A.put(rb, [(.95 + s * .25, lerp(L0, L0 + 5 * k, j / 39), .010 + .012 * math.sin(9 * j + s)) for j in range(40) for s in (-1, 1)])
        rb.hide_render = k <= 0
        j_ = .01 * math.sin(29 * t)
        dolly(u, (.55, -1.6, .55), (-.55, -1.35, 1.10), (0, 5, .95), (0, 2.4, 1.05 + j_), 21, (.10, -.05))
        return {}
    return anim


def s_bite(S, T):
    """On the kitchen table two silver parcels of the same size: in one a sandwich, in the other a small postman; Burghi weighs them, sniffs, bites... clonk; the parcel opens two eyes."""
    S0.kitchen(1.05, y=3.3, seed=5)
    b = S0.burghi()
    tb = K.empty("tbl", (.0, 1.75, 0))
    hb(S0.WALN(1), tb, (0, 0, .74), (1.1, .42, .03), bevel=.012)
    PK = []
    for i in range(2):
        e = K.empty("pkt", (0, 0, 0))
        g_ = np.random.default_rng(i).random(3000)
        o = K.prim("cube", "pkf", S0.FOIL(), e, size=1, scale=(.36, .20, .22), bevel=.05)
        for s in (-1, 1):
            V.lathe("pkt", [(.02, 0), (.055, .05), (.085, .12), (.05, .10), (0, .05)], S0.FOIL(), e, n=12).rotation_euler = (0, s * PI / 2, 0)
            e.children[-1].location = (s * .165, 0, .04)
        PK.append(e)
    import sea5 as Z5
    ey = Z5.eyes(PK[1], .045, .055, -.105, .035)
    ds = K.empty("mds", (0, 0, .13), PK[1])
    V.lathe("mds", [(0, -.02), (.09, .0), (.13, .035), (.09, .01), (0, -.01)], S0.CREAM(), ds, n=50)

    def anim(t, lt, u):
        k = ease(seg(u, .42, .56))
        bt = seg(u, .56, .60)
        aft = u > .60
        w_ = .05 * math.sin(4 * t) * (1 - k)
        bu(T, t, lt, b, 0, 2.30, 0, z=.32, look=(.8 * math.sin(3.2 * t) * (1 - k) + (.5 if aft else 0), -.35), wide=.3 + 1.1 * aft, brow=.9 * aft, tilt=.12 * math.sin(3.2 * t) * (1 - k), nod=.16 * bt * (1 - seg(u, .62, .66)), arms=(1.15 + 1.4 * w_, 1.15 + .45 * k - 1.4 * w_), blink=lt - 1.2)
        PK[0].location, PK[0].rotation_euler = (-.44, 1.88, 1.10 + w_), (0, .1, .1)
        PK[1].location, PK[1].rotation_euler = (lerp(.44, .10, k), lerp(1.88, 1.78, k), lerp(1.10, 1.20, k) - w_), (0, -.1 + .1 * math.sin(40 * t) * aft * (1 - seg(u, .66, .75)), -.1)
        for e, p in ey:
            for o in O.under(e):
                o.hide_render = not aft
        Z5.look(ey, -.2, .8, .045, lt - 99, 1.)
        ds.scale = (max(.001, ease(seg(u, .60, .68))),) * 3
        dolly(u, (-.65, -.35, 1.45), (.30, .20, 1.28), (0, 2.0, 1.08), (.05, 2.0, 1.20), 24, (-.05, .05))
        return {}
    return anim


def s_wrap(S, T):
    """A turning stool in a pool of light: the postman turns, the silver ribbon winds up round his arms and booms; click, he is ready; out in the dark a bolt strikes him, slides off, and he shrugs."""
    P.air("drk40", 1.4)
    st = O.stars(600, 57, 60., 1.)
    keylight(3., (0, 2.8, 1.2))
    K.light('AREA', (0, -.4, 2.6), 90, (1, .88, .66), 1.4, (0, 2.9, 1.2))
    V.lathe("stl", [(0, 0), (.55, 0), (.56, .03), (.50, .06), (.10, .08), (.09, .30), (.42, .32), (.43, .36), (0, .37)], S0.WALN(1), None, n=80).location = (0, 2.9, -.05)
    v = Postman(False, bag=False)
    v.E.location = (0, 2.9, .30)
    n = 220
    rb = K.mesh("rbn", [(0, 0, 0)] * (2 * n), OK.grid(2, n), S0.FOIL(), None)
    rl = S0.roll(None, (0, 0, 0), .55)
    FB = [cyl(S0.FOIL(), v.E, (.42 + .11 * i, .01, 1.135 + .010 * i), .045 + .006 * (i % 2), .12, (0, PI / 2 - .10, 0), 24, .01) for i in range(6)]
    BT = [S0.bolt(14, name="s_blw%d" % i, r=.013) for i in range(3)]
    fl = K.light("POINT", (0, 1.8, 2.), 1, (1, .84, .5), .3)
    sp = [U.spray(60, 40 + i, (1, .80, .40)) for i in range(1)]

    def anim(t, lt, u):
        st(t)
        k = seg(u, .02, .55)
        a0 = 13 * ease(k)
        v.E.rotation_euler.z = a0 if k < 1 else 13 + (4 * PI - 13) * ease(seg(u, .55, .62))
        P2, m = [], 6.2 * k
        for i in range(n):
            q = i / (n - 1) * m
            a = -2 * PI * q + a0 * 1.0 - PI / 2
            r_ = .355 + .01 * math.sin(7 * q)
            zz = 1.18 + .30 * q / 6.2
            for s in (-1, 1):
                P2.append((r_ * math.cos(a), 2.9 + r_ * math.sin(a) * .98, zz + s * .035))
        A.put(rb, P2)
        rb.hide_render = k <= .01
        e = P2[-1]
        rl.location, rl.rotation_euler = (lerp(e[0], .9, .75 if k < 1 else 1), 2.2, e[2]), (0, PI / 2, 0)
        for o in O.under(rl):
            o.hide_render = k >= 1
        for i, o in enumerate(FB):
            o.hide_render = u < .12 + .07 * i
        hit = .70 < u < .90
        q_ = int(t * 13)
        for i, f in enumerate(BT):
            f((-1.9 + .5 * i, 3.4, 3.6), (-.10 + .10 * i, 2.75, 1.95) if i else (1.6, 2.6, .3), q_ * 5 + i, .10, hit and (q_ + i) % 3 != 0)
        fl.data.energy = 90 * hit * ((q_ % 3) != 0)
        sh = .06 * math.sin(PI * seg(u, .88, .98))
        v.pose(t, look=(0, .3) if u < .92 else (.1, 0), wide=.4 + .8 * hit, brow=.5 * hit, blink=lt - .7, smile=1.4, dish=(.05 * math.sin(37 * t) * hit, 0), hands=((-.50, -.14, .95 + 2 * sh), (.50, -.14, .95 + 2 * sh)))
        dolly(u, (-.95, -1.0, 1.05), (.45, -1.25, 1.45), (0, 2.9, 1.15), (0, 2.9, 1.30), 29, (-.06, .05))
        return {}
    return anim


def s_self(S, T):
    """Burghi spins on his wheel in the kitchen while the roll dances round him; stops: silver from cap to tyre, only the eyes look out; he bows, crackles, and cannot come up again."""
    S0.kitchen(1.1, y=3.3, seed=8)
    b = S0.burghi()
    SK = []
    for r0, r1, z0, z1, seed in ((.34, .33, .08, .72, 1), (.30, .31, .78, 1.40, 2)):
        n, m = 60, 22
        g_ = np.random.default_rng(seed).random((m, n))
        v_ = []
        for j in range(m):
            q = j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                r_ = (lerp(r0, r1, q) * (1 - .45 * abs(2 * q - 1) ** 5) + .018 * g_[j, i])
                v_.append((r_ * math.cos(a), r_ * math.sin(a), lerp(z0, z1, q)))
        SK.append((v_, n, m))
    n = 200
    rb = K.mesh("rbn", [(0, 0, 0)] * (2 * n), OK.grid(2, n), S0.FOIL(), None)
    rl = S0.roll(None, (0, 0, 0), .75)
    LS_ = []
    tn = 26
    for j in range(tn):
        LS_.append(K.tube("wrp", [(0, 0, 0)] * 40, .046, S0.FOIL(), None))

    def anim(t, lt, u):
        k = seg(u, .0, .62)
        sp = 15 * ease(k)
        bow = .55 * ease(seg(u, .74, .84))
        bu(T, t, lt, b, 0, 2.3, (sp if k < 1 else 0), z=.10, look=(0, .1), wide=.9, brow=.6 + .4 * (u > .86), arms=(.25, .25), blink=lt - 2.2 if k >= 1 else 9)
        b.rotation_euler.x = bow + .02 * math.sin(31 * t) * (u > .86)
        c, s = math.cos(bow), math.sin(bow)
        for j, o in enumerate(LS_):
            on = k > j / tn * .96 + .02
            o.hide_render = not on
            if not on:
                continue
            zz = 1.40 - 1.22 * j / (tn - 1)
            nk = .55 + .45 * min(1, abs(zz - .80) / .16)
            r_ = (.315 if zz > .80 else .325) * nk * (1 - .35 * max(0, (.35 - zz) / .25))
            face = .98 < zz < 1.46
            p = []
            for i in range(40):
                a = -PI / 2 + (1.02 if face else 0) + (2 * PI - (2.04 if face else -.2)) * i / 39
                x, y, z_ = r_ * math.cos(a), r_ * math.sin(a), zz + .012 * math.sin(5 * a + j) - .03 * (i / 39)
                p.append((x, 2.3 + y * c + (z_ - .0) * s * -1 * 1., .10 + z_ * c + y * s))
            A.pts(o, p)
        zz = 1.40 - 1.22 * k
        a = 21 * k + 1
        rl.location, rl.rotation_euler = (.72 * math.cos(a), 2.3 + .55 * math.sin(a), .10 + zz), (0, PI / 2, 0)
        for o in O.under(rl):
            o.hide_render = k >= 1
        rb.hide_render = True
        dolly(u, (.85, -.85, .75), (-.35, -.65, 1.25), (0, 2.3, .85), (0, 2.25, .98), 23, (.06, -.05))
        return {}
    return anim
