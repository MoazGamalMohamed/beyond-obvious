"""FILM 39, scene 6: the dancing barrels.

Lines: 0 Z and under the ground... an electrician hears a strange noise. | 1 B music? a party? | 2 Z barrels! dancing and bumping... on a river of mud! | 3 B a river in a mine?! good heavens! | 4 Z and in the mine about fifty people... who know nothing! | 5 B how will he tell them?! no time for talk! | 6 Z he put the light out and on... three times! | 7 B and what does that mean? | 8 Z it means one thing... to the lift! now!"""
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
SOURCES = [(0, 0, "MSHA"), (2, 2, "Damn Interesting"), (4, 4, "MSHA"), (6, 6, "MSHA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_elec)), dict(t0=w(1) - .3, f=live(s_party)), dict(t0=w(2) - .3, f=live(s_drums)), dict(t0=w(3) - .3, f=live(s_river)),
            dict(t0=w(4) - .3, f=live(s_fifty)), dict(t0=w(5) - .3, f=live(s_far)), dict(t0=w(6) - .3, f=live(s_switch)), dict(t0=w(7) - .3, f=live(s_blink)),
            dict(t0=w(8) - .3, f=live(s_run))]


HD = dict(hat=False, helmet=True)


def dim(ls, m, k, e=95.):
    for l_ in ls:
        l_.data.energy = e * k
    OK.ES(m, 3.6 * k + .02)


def s_elec(S, T):
    """A man on a ladder screws a lamp into the salt ceiling; tok... tok-tok... from the dark end of the street; he stops, turns his head slowly, one hand at his ear; a round shadow wobbles over the far wall."""
    PL, m, LS = Q.city(.9, h=4.2)
    ld = O.ladder((.55, 3.3, 0), 2.5, .0, 0, .46)
    f = Q.miner(1, (.55, 3.02, 1.35), .0)
    lb = K.empty("blb", (.85, 2.75, 3.15))
    ball(glow("g_bl2", (1, .76, .36), 2.6), lb, (0, 0, 0), .075)
    cyl(O.BRASS(), lb, (0, 0, .09), .035, .08, n=24)
    K.tube("blb", [(0, 0, .1), (0, 0, 1.2)], .010, IRON(), lb)
    K.light("POINT", (.85, 2.45, 3.0), 26, (1, .78, .42), .2)
    K.light("AREA", (-1.2, .4, 2.6), 60, (1, .80, .50), 1., (.5, 3., 2.1)).visible_glossy = False
    d = [Q.drum((0, 0, -9), 1., i) for i in range(3)]

    def anim(t, lt, u):
        k = ease(seg(u, .35, .55))
        f.pose(t, look=(lerp(.2, -.9, k), lerp(.5, -.1, k)), wide=.2 + .7 * k, brow=.8 * k, yaw=lerp(.2, -.75, k), nod=lerp(-.22, .02, k), blink=lt - 2.4, a=(.30, -.22, lerp(1.72, 1.45, k)), b=(-.30 - .02 * k, lerp(-.30, -.10, k), lerp(.95, 1.28, k)))
        lb.rotation_euler = (.03 * math.sin(3 * t), .05 * math.sin(2.3 * t), 0)
        for i, o in enumerate(d):
            y = 15.5 - 1.1 * u + 1.2 * i
            o.location, o.rotation_euler = (-.9 + .9 * i, y, .35 + .08 * math.sin(3 * t + i)), (.3 * math.sin(2 * t + i), .4 * math.sin(2.6 * t + 2 * i), 0)
        dolly(u, (-1.5, -.7, 1.25), (-.75, .0, 1.75), (.35, 3.3, 2.15), (.30, 3.3, 2.35), 23, (-.05, .04))
        return {}
    return anim


def s_party(S, T):
    """Burghi's helmet lamp goes on: party? He dances in the empty street, turns round once on his wheel, snaps his fingers; behind him, in the dark, two drums already keep time."""
    PL, m, LS = Q.city(.95)
    b = Q.burghi(False, "lid")
    d = [Q.drum((-1.35, 6.4, .5), 1., 0), Q.drum((1.45, 7.2, .5), 1., 1)]
    K.light("POINT", (0, 5.2, 2.0), 60, (1, .66, .30), .4)

    def anim(t, lt, u):
        q = 2 * PI * 1.9 * lt
        r = 2 * PI * ease(seg(lt, .75, 1.35))
        bu(T, t, lt, b, .16 * math.sin(q / 2), 2.9, r, z=.05 * abs(math.sin(q / 2)), wide=.4, look=(.2 * math.sin(q / 2), .2), brow=1., tilt=.18 * math.sin(q / 2), arms=(1.6 + .8 * math.sin(q / 2), 1.6 - .8 * math.sin(q / 2)), blink=lt - 1.6)
        for i, o in enumerate(d):
            o.location.z = .46 + .22 * abs(math.sin(q / 2 + 1.6 * i))
            o.rotation_euler = (0, .22 * math.sin(q / 2 + 1.6 * i), 0)
        dolly(u, (.9, -.35, .60), (-.5, -.15, .85), (0, 3.4, .82), (0, 3.4, .88), 22, (.08, -.08))
        return {}
    return anim


def s_drums(S, T):
    """The whole street is a brown river: twenty drums in rust, ochre and green roll, bump, spin and jump on the mud towards us, clang against the pillars; the first one leaps over the camera."""
    PL, m, LS = Q.city(1.25, xs=(-3.9, 3.9), w=2.3, road=False)
    mf = Q.Mudflow(6.5, (-3, 34))
    q = np.random.default_rng(3).random((20, 5))
    d = [Q.drum((0, 0, -9), .95, i) for i in range(20)]
    sp = [U.spray(60, 50 + i, (.22, .13, .055)) for i in range(5)]
    K.light("AREA", (0, -1.5, 2.6), 120, (1, .80, .48), 2, (0, 4, .4)).visible_glossy = False

    def anim(t, lt, u):
        mf.set(t, .28)
        for i, o in enumerate(d):
            y = 1.6 + 17 * q[i, 0] - (1.15 + .5 * q[i, 1]) * lt
            x = -2.2 + 4.4 * ((q[i, 2] + .15 * math.sin(1.3 * t + 7 * q[i, 3])) % 1)
            h = mf.h(x, y, t, .28)
            j = max(0, math.sin(4.2 * t + 9 * q[i, 3])) ** 2 * .28
            if i == 0:
                v = seg(u, .55, 1.)
                y, x, j = lerp(4.2, -.9, u), lerp(-.8, -.15, u), 1.65 * math.sin(PI * min(1, .9 * v)) * (v > 0)
            o.location = (x, y, h + .16 + j)
            o.rotation_euler = (1.2 * math.sin(2.1 * t + 5 * q[i, 3]) + (4 * seg(u, .55, 1.) if i == 0 else 0), 1.3 * math.sin(1.7 * t + 8 * q[i, 4]), 2 * q[i, 1] + .8 * t)
        for i, f in enumerate(sp):
            v = (lt * 1.2 + i / 5) % 1
            y = 2.2 + 1.7 * i
            x = -2.0 + 1.0 * ((3 * i) % 5)
            f(v, (x, y, mf.h(x, y, t, .28)), 1.7, .9, r=.030)
        dolly(u, (-.5, -1.0, 1.05), (.35, -.7, .85), (0, 4.5, .80), (0, 4.5, .85), 19, (-.09, .09))
        return {}
    return anim


def s_river(S, T):
    """Burghi has climbed on one of the drums and rolls it under his wheel like a circus bear, arms out; the mud river runs past below; he looks at it, at us, at it."""
    PL, m, LS = Q.city(1.1, xs=(-3.9, 3.9), w=2.3, road=False)
    mf = Q.Mudflow(6.5, (-3, 34))
    b = Q.burghi(False, "lid")
    d = Q.drum((0, 0, 0), 1.15, 0)
    d2 = [Q.drum((0, 0, -9), .95, 1 + i) for i in range(4)]

    def anim(t, lt, u):
        mf.set(t, .22)
        x = .22 * math.sin(2.0 * t)
        h = mf.h(x, 3.0, t, .22)
        d.location, d.rotation_euler = (x, 3.0, h + .10), (PI / 2 + .04 * math.sin(3 * t), x / .33, 0)
        bu(T, t, lt, b, x + .02, 3.0, 0, z=h + .42, wide=1., look=(.1, -.9 if (lt % 1.5) < .8 else .1), brow=-.7, nod=.14 * ((lt % 1.5) < .8), tilt=-.35 * math.cos(2.0 * t) * .5, arms=(1.5 + .5 * math.sin(2 * t), 1.5 - .5 * math.sin(2 * t)), blink=lt - .8)
        for i, o in enumerate(d2):
            y = 9.5 + 1.2 * i - 2.2 * lt
            xx = (-1.7, 1.6, -1.2, 2.1)[i]
            o.location, o.rotation_euler = (xx, y, mf.h(xx, y, t, .22) + .15), (1.1 * math.sin(2 * t + i), 1.2 * math.sin(1.6 * t + 2 * i), t)
        dolly(u, (1.0, -.5, .75), (-.5, -.25, 1.0), (0, 3.2, 1.05), (0, 3.2, 1.10), 23, (.07, -.07))
        return {}
    return anim


def s_fifty(S, T):
    """The mine from above with its lid off: a dark honeycomb of streets, and in it fifty tiny lamps that walk, stand, carry, eat their bread; from one corner a brown tongue creeps along a street."""
    P.air("sal39", 1.)
    K.light("AREA", (-3, 0, 7), 240, (1, .80, .50), 3, (0, 5, 0)).visible_glossy = False
    K.light("AREA", (4, 8, 5), 90, (.70, 1, .60), 3, (0, 5, 0)).visible_glossy = False
    G = 1.0
    nx, ny = 9, 7
    for i in range(nx):
        for j in range(ny):
            o = K.prim("cube", "blk", Q.SALT((i + j) % 2), None, loc=((i - 4) * G, 2.2 + j * G, .16), scale=(.34, .34, .18), rot=(0, 0, .05 * math.sin(3 * i + j)), size=2, bevel=.05)
            o.name = "blk"
    K.terrain("flr", mat("g_fl2", (.20, .105, .035), .7, bump=.6, bscale=14, col2=(.13, .07, .024), cscale=2), (20, 18), 60, lambda x, y: 0).location = (0, 6, 0)
    q = np.random.default_rng(8).random((50, 5))
    lm = glow("g_ml", (1, .78, .36), 3.2)
    cl = [mat("g_mm%d" % i, c, .8) for i, c in enumerate(((.62, .20, .035), (.070, .20, .095), (.70, .46, .14)))]
    PP = []
    for i in range(50):
        e = K.empty("mnp", (0, 0, 0))
        V.lathe("mnp", [(.0, 0), (.040, 0), (.046, .05), (.030, .10), (0, .11)], cl[i % 3], e, n=20)
        ball(mat("g_skn", (.44, .24, .13), .6), e, (0, 0, .125), .026)
        ball(mat("g_lid.42", (.80, .42, .030), .35), e, (0, 0, .138), (.032, .032, .020))
        ball(lm, e, (0, -.032, .142), .0135)
        PP.append(e)
    PO = [K.light("POINT", ((i - 1.5) * 2 + .5 * (i % 2), 3.7 + 1.0 * (i % 3), .35), 5, (1, .76, .40), .05) for i in range(4)]
    n = 26
    mu = K.mesh("mdt", [(0, 0, 0)] * (3 * n), [(3 * i + k, 3 * i + 3 + k, 3 * i + 4 + k, 3 * i + 1 + k) for i in range(n - 1) for k in range(2)], Q.MUD(), None)
    pth = np.array([(4.5, 8.7), (3.5, 8.7), (2.5, 8.7), (1.5, 8.7), (1.5, 7.7), (1.5, 6.7), (.5, 6.7), (-.5, 6.7), (-.5, 5.7), (-.5, 4.7)])

    def anim(t, lt, u):
        for i, e in enumerate(PP):
            v = .16 * t * (.4 + q[i, 0]) + q[i, 1]
            gx, gy = -4.5 + int(q[i, 2] * 10), 1.7 + int(q[i, 3] * 7)
            w = 2 * abs((v % 1) - .5) if i % 4 else .5
            if i % 2:
                e.location = (gx + w * (1 if gx < 4 else -1), gy + .06 * math.sin(i), .012 * abs(math.sin(12 * t + i)) * (i % 4 > 0))
            else:
                e.location = (gx + .06 * math.sin(i), gy + w * (1 if gy < 8 else -1), .012 * abs(math.sin(12 * t + i)) * (i % 4 > 0))
            e.rotation_euler.z = 6 * q[i, 4]
        L_ = 9 * (.10 + .55 * ease(u))
        v_ = []
        for i in range(n):
            s = L_ * i / (n - 1)
            x, y = np.interp(s, range(10), pth[:, 0]), np.interp(s, range(10), pth[:, 1])
            x2, y2 = np.interp(min(9, s + .1), range(10), pth[:, 0]), np.interp(min(9, s + .1), range(10), pth[:, 1])
            dx, dy = x2 - x, y2 - y
            m = math.hypot(dx, dy) or 1
            wd = .19 * min(1, (n - 1 - i) / 3 + .15)
            for k in (-1, 0, 1):
                v_.append((x - dy / m * wd * k, y + dx / m * wd * k, .015 + (.075 if k == 0 else 0) * min(1, (n - 1 - i) / 3 + .3) + .01 * math.sin(6 * s - 5 * t)))
        A.put(mu, np.array(v_))
        dolly(u, (-2.4, -.9, 4.4), (1.2, .5, 3.2), (-.4, 4.8, 0), (.5, 5.6, 0), 25, (-.12, .12))
        return {}
    return anim


def s_far(S, T):
    """The electrician shouts with both hands at his mouth into an endless street; his voice runs away as thin rings and dies between the pillars; Burghi beside him throws his arms up."""
    PL, m, LS = Q.city(1., h=4.6)
    f = Q.miner(1, (-.55, 2.75, 0), -.15)
    b = Q.burghi(False, "lid")
    rg = [K.tube("vrg", [(math.cos(a), 0, math.sin(a)) for a in np.linspace(0, 2 * PI, 50)], .016, glow("g_vr%d" % i, (1, .72, .30), .7), None) for i in range(5)]
    f.R.rotation_euler.z = 2.45

    def anim(t, lt, u):
        h = .5 + .5 * math.sin(5 * t)
        f.pose(t, look=(0, 0), wide=.7, brow=-.3, lean=.12 * h, yaw=.35, blink=lt - 1.1, a=(.17, -.36, 1.13), b=(-.17, -.36, 1.13), talk=h)
        for i, o in enumerate(rg):
            v = (lt * .55 + i / 5) % 1
            o.location = (-.25 + .4 * v, 3.2 + 11 * v, 1.35 + .4 * v)
            r = .12 + 1.0 * v
            o.scale = (r, 1, r)
            OK.ES(o.active_material, .75 * (1 - v) ** 1.5)
            o.hide_render = v > .93
        bu(T, t, lt, b, .55, 2.55, -.25, wide=1., look=(-.5 + .5 * math.sin(3 * t), .2), brow=-.8, tilt=.09 * math.sin(5 * t), arms=(1.9 + .3 * math.sin(7 * t), 1.9 - .3 * math.sin(7 * t)), blink=lt - 1.5)
        dolly(u, (.55, -.75, 1.25), (.10, -.35, 1.05), (.05, 3.6, 1.12), (.05, 3.6, 1.18), 22, (.04, -.05))
        return {}
    return anim


def s_switch(S, T):
    """A great brass knife switch on the wall. The electrician's fist pulls it down: darkness; up: light. Once, twice, three times: the street behind him flashes to its far end like a sign."""
    PL, m, LS = Q.city(1.)
    f = Q.miner(1, (-.30, 2.95, 0), .62)
    bd = K.empty("swb", (.72, 2.75, 1.10))
    bd.rotation_euler.z = -.55
    box(mat("g_swb", (.030, .085, .050), .4, coat=.6), bd, (0, 0, 0), (.62, .06, .84), bevel=.02)
    box(O.WOOD(0), bd, (0, .06, 0), (.74, .06, .96), bevel=.02)
    for x in (-.13, .13):
        for z in (-.24, .0, .24):
            box(O.BRASS(), bd, (x, -.05, z), (.09, .06, .09), bevel=.008)
    lv = K.empty("lvr", (0, -.07, 0), bd)
    for x in (-.13, .13):
        box(O.BRASS(), lv, (x, 0, .15), (.045, .02, .32), bevel=.004)
    box(mat("g_dor", (.36, .10, .028), .6), lv, (0, 0, .32), (.34, .035, .05), bevel=.01)
    cyl(mat("g_dor", (.36, .10, .028), .6), lv, (0, -.09, .33), .032, .16, (PI / 2, 0, 0), 30, .008)
    lh = K.light("AREA", (-.9, .6, 1.8), 40, (1, .80, .50), .8, (.2, 2.8, 1.15))
    lh.visible_glossy = False
    sp = W.Dots(26, (1, .70, .24), 3.5, "g_zp")
    qn = np.random.default_rng(3).normal(size=(26, 3))
    W_ = [T.w(6, i) for i in range(len(T.lines[6]["words"]))]
    a0, a1 = T.w(6) + .1, T.we(6)
    FL = [lerp(a0, a1, (i + .35) / 3) for i in range(3)]
    t0 = T.w(6) - .3

    def anim(t, lt, u):
        a = t0 + lt
        k, near = 1., 9.
        for x in FL:
            if x < a < x + .27:
                k = 0.
            for y in (x, x + .27):
                if 0 <= a - y < near:
                    near = a - y
        th = ease(min([1.] + [abs(a - y) / .10 for x in FL for y in (x, x + .27)]))
        ang = 0. if k else 2.55
        dim(LS, m, k)
        lh.data.energy = 40 * (.10 + .90 * k)
        lv.rotation_euler.x = lerp(1.28, ang, th) if near < .1 or th < 1 else ang
        bpy.context.view_layer.update()
        h = f.B.matrix_world.inverted() @ (lv.matrix_world @ Vector((0, -.14, .33)))
        f.pose(t, look=(.5, .1), wide=.7, brow=-.2, yaw=-.25, lean=.05, blink=lt - .6, a=tuple(h), b=(-.34, -.24, .82))
        c = bd.matrix_world @ Vector((0, -.12, .24))
        sp.set(np.array(c) + qn * (.05 + .9 * near) * np.array([1, .6, 1]) - np.array([0, 0, 2.5 * near * near]), .008 * (near < .28))
        dolly(u, (-.35, .35, 1.25), (-.10, .62, 1.20), (.30, 3.0, 1.12), (.32, 3.0, 1.12), 22, (-.05, .05))
        return {}
    return anim


def s_blink(S, T):
    """Four miners at their bread: the lamp over them goes out, on, out, on; all four look up with full cheeks; Burghi sits among them and does not get it."""
    PL, m, LS = Q.city(1., h=3.4)
    M.table((0, 2.55, 0), 1.9, .7, .56, False)
    FF = [Q.miner(i, ((-1.25, -.62, .72, 1.32)[i], (2.95, 3.35, 3.35, 2.95)[i], 0), (.35, .1, -.1, -.35)[i]) for i in range(4)]
    br = []
    for i in range(4):
        e = K.empty("brd", (0, 0, 0))
        ball(mat("g_brd", (.52, .27, .080), .85, bump=.5, bscale=30), e, (0, 0, 0), (.095, .055, .045))
        br.append(e)
    b = Q.burghi(False, "lid")
    sh = K.empty("shd", (0, 2.55, 2.25))
    V.lathe("shd", [(.04, .20), (.14, .12), (.36, -.08), (.375, -.10)], mat("g_shd", (.050, .15, .080), .4, coat=.5), sh, n=60)
    K.tube("shd", [(0, 0, .2), (0, 0, 1.4)], .012, IRON(), sh)
    bm = glow("g_bb", (1, .76, .36), 3.6)
    ball(bm, sh, (0, 0, -.06), .10)
    lt_ = K.light("POINT", (0, 2.5, 2.0), 90, (1, .76, .42), .2)

    def anim(t, lt, u):
        off = .22 < lt < .42 or .78 < lt < .98
        k = 0. if off else 1.
        dim(LS, m, k)
        lt_.data.energy = 90 * k + 1.5
        OK.ES(bm, 3.6 * k + .02)
        g = ease(seg(lt, .30, .55))
        for i, f in enumerate(FF):
            s = 1 if i < 2 else -1
            f.pose(t, look=(.2 * s, .9 * g), wide=.3 + .6 * g, brow=.9 * g, nod=-.28 * g, tilt=.03 * math.sin(2 * t + i), blink=lt - .2 - .1 * i, a=(.17, -.34, .98 - .10 * g), b=(-.20, -.32, .62), talk=0)
            c = f.B.matrix_world @ Vector((.17, -.40, .98 - .10 * g))
            br[i].location = c
        bu(T, t, lt, b, .05, 3.25, 0, z=.10, wide=.7, look=(.7 * math.sin(3.2 * t), .5 * g), brow=.3, tilt=.12 * math.sin(2 * t), arms=(.9, 1.5 + .2 * math.sin(5 * t)), blink=lt - 1.2)
        sh.rotation_euler.y = .06 * math.sin(2.4 * t)
        dolly(u, (-.9, -.7, 1.25), (.5, -.45, 1.05), (0, 2.9, 1.10), (0, 2.9, 1.10), 23, (-.04, .04))
        return {}
    return anim


def s_run(S, T):
    """Now! Everybody runs: helmets, lamps, a loaf in the air, straight at the camera, Ziad in front pointing over our heads; behind them the brown river takes the corner."""
    PL, m, LS = Q.city(1.15, h=4.8, xs=(-3.6, 3.6), w=2.2)
    mf = Q.Mudflow(6.5, (-4, 24), (80, 110))
    z = Q.ziad((0, 0, 0), 0, **HD)
    b = Q.burghi(False, "lid")
    FF = [Q.miner(i, (0, 0, 0), 0) for i in range(5)]
    X_ = (-1.35, 1.25, -.75, .75, .05)
    DY = (.8, 1.1, 2.0, 2.3, 3.0)
    d = [Q.drum((0, 0, -9), .95, i) for i in range(4)]

    def anim(t, lt, u):
        y0 = lerp(6.2, 2.1, u)
        f0 = y0 + 5.2
        zz = np.where(mf.Y > f0, .40 * np.tanh((mf.Y - f0) * 1.6), -.4)
        A.put(mf.o, np.stack([mf.X, mf.Y, zz + mf.f(mf.X, mf.Y, t) * (mf.Y > f0)], -1).reshape(-1, 3))
        q = 11 * lt
        z.location = (.05, y0, .05 * abs(math.sin(q)))
        zi(T, t, z, (.36, -.40, 1.50 + .05 * math.sin(q), 1.1, .2), (-.34, -.10 - .22 * math.sin(q), 1.10, .5, .5), 1, lean=.13, yaw=.08 * math.sin(q), brows=.6, blink=lt - 1.2)
        for i, f in enumerate(FF):
            p = q + 1.7 * i
            f.R.location = (X_[i] + .04 * math.sin(p), y0 + DY[i], .08 * abs(math.sin(p)))
            f.pose(t, look=(0, .1), wide=.9, brow=.9, lean=.20, tilt=.07 * math.sin(p), blink=lt - .7 - .2 * i, a=(.32, -.34 * math.sin(p) - .05, .78 + .1 * math.cos(p)), b=(-.32, .34 * math.sin(p) - .05, .78 - .1 * math.cos(p)))
        bu(T, t, lt, b, -.62, y0 + .25, .1, z=.03 * abs(math.sin(q)), wide=1., look=(.2, .1), brow=-.9, tilt=.12 * math.sin(q), arms=(2.3, 2.3), shake=.8, blink=lt - .9)
        for i, o in enumerate(d):
            y = f0 + .9 + .7 * i
            x = (-1.6, 1.5, -.3, 2.2)[i]
            o.location, o.rotation_euler = (x, y, .55 + .16 * abs(math.sin(5 * t + i))), (1.2 * math.sin(2.4 * t + i), 1.2 * math.sin(2 * t + 2 * i), t)
        dolly(u, (.35, -2.4, 1.25), (-.25, -2.0, .85), (0, 4.0, 1.35), (0, 3.5, 1.15), 20, (.06, -.06))
        return {}
    return anim
