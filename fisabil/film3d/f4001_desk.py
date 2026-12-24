"""FILM 40, scene 1: a complaint at the night post office.

Lines: 0 B this is the post of space! who complains tonight? | 1 Z me! a postman left with a parcel... and never arrived! | 2 B easy! when did he leave? yesterday? | 3 Z about fifty years ago! | 4 B fifty years?! did he stop to drink tea?! | 5 Z he did not stop one second! but today he fell silent! | 6 B silent?! I'll call him! hello? hello? | 7 Z what do you hear, Burghi? | 8 B I hear a hum... and not one word!"""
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
    from post import Letters, Postman, hb, keylight
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "NASA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_desk)), dict(t0=w(1) - .3, f=live(s_claim)), dict(t0=w(2) - .3, f=live(s_ledger)), dict(t0=w(3) - .3, f=live(s_receipt)),
            dict(t0=w(4) - .3, f=live(s_tea)), dict(t0=w(5) - .3, f=live(s_ride)), dict(t0=w(6) - .3, f=live(s_dial)), dict(t0=w(7) - .3, f=live(s_ask)),
            dict(t0=w(8) - .3, f=live(s_hum))]


def s_desk(S, T):
    """Straight out of the stars: we fly with a flock of envelopes over the edge of a wooden deck, past a red letter box, up to the counter; Burghi stamps as fast as he can, then looks up."""
    st, LS = S0.office(1.1)
    C_, bl = S0.counter((0, 2.0, 0), 2.6)
    S0.mailbox((-2.15, 1.5, 0), .95, .3)
    b = S0.burghi()
    lt_ = [S0.letter(None, (.10 + .015 * i, 1.86, .88 + .008 * i), .9, i % 3, (-PI / 2, 0, .2 * math.sin(3 * i))) for i in range(7)]
    LB = Letters(26, 3, .8)
    q = np.random.default_rng(4).random((26, 4))
    sp = K.empty("spm", (0, 0, 0))
    V.lathe("spm", [(0, 0), (.055, 0), (.058, .03), (.020, .05), (.018, .12), (.035, .15), (0, .175)], S0.WALN(1), sp, n=40)

    def fly(i, t):
        k = (t * .22 + q[i, 0]) % 1
        a = 2 * PI * q[i, 1]
        return ((1 - k) * 3.2 * math.cos(a) - 1.0 * k, lerp(-4.5, 3.0, k), lerp(1.5 + 1.8 * q[i, 2], .9 + 2.0 * q[i, 3], k) + .15 * math.sin(3 * t + i))

    def anim(t, lt, u):
        st(t)
        LB.set(t, fly)
        k = abs(math.sin(5.2 * t)) if T.amp(t, "B") < .05 and lt < 2.2 else 1.
        bu(T, t, lt, b, 0, 2.55, 0, z=.18, look=(0, -.45 if k < 1 else .05), wide=.4, brow=.3, arms=(.5, .35 + .9 * k), blink=lt - 2.4)
        sp.location = (.12, 1.90, .94 + .26 * k)
        dolly(u, (1.9, -4.2, 2.5), (.35, -.55, 1.45), (-.2, 2.2, 1.0), (.05, 2.4, 1.15), 22, (.10, -.02))
        return {}
    return anim


def s_claim(S, T):
    """From behind the counter, past Burghi's cap: Ziad comes out of the starry night to the desk and slams a yellow form on it, dust jumps out of it."""
    st, LS = S0.office(1., y=9., look="amb40", lamps=((-1.3, 1.0, 2.6), (1.3, 1.0, 2.6)), tgt=(0, 1.2, 1.2))
    C_, bl = S0.counter((0, .55, 0), 2.6)
    C_.rotation_euler.z = PI
    S0.mailbox((1.7, 2.6, 0), .95, -.3)
    b = S0.burghi()
    z = S0.ziad((.2, 1.45, 0), .0)
    f = S0.letter(None, (0, 0, 0), 1.1, 1, (-PI / 2, 0, 0))
    pf = R.puff(40, 5, (.62, .46, .22))
    keylight(.8, (.2, 1.4, 1.4))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(lt, .15, .55))
        z.location.y = lerp(2.6, 1.32, ease(seg(lt, 0, .35)))
        h = lerp(1.45, .93, k * k)
        zi(T, t, z, (.20, -.42, h, .5, .2), (-.34, -.34, 1.05 + .06 * math.sin(4 * t), .8, .2), 1, yaw=-.10, pitch=.12 - .1 * u, brows=-.3 + .8 * u, blink=lt - 1.5)
        f.location = (.30, .80, lerp(1.38, .872, k * k))
        pf((.30, .75, .88), seg(lt, .50, 1.4), .55)
        bu(T, t, lt, b, -1.02, -.30, PI - .45, z=.02, look=(.2, .3), wide=1., brow=.5, blink=9)
        dolly(u, (.05, -2.0, 1.60), (.30, -1.55, 1.42), (-.05, 1.6, 1.12), (.05, 1.5, 1.28), 24, (-.05, .04))
        return {}
    return anim


def s_ledger(S, T):
    """Easy! Burghi heaves a book as thick as a mattress on the desk, licks his claw and opens it at the last page: yesterday."""
    st, LS = S0.office(1.1, seed=4)
    C_, bl = S0.counter((0, 2.0, 0), 2.6)
    b = S0.burghi()
    B = K.empty("ldg", (0, 1.88, .86))
    hb(S0.TOM(), B, (0, 0, .015), (.44, .27, .015), bevel=.01)
    hb(S0.PAPER(0), B, (0, 0, .13), (.41, .25, .115), bevel=.01)
    PG = [K.empty("pg", (-.41, 0, .246 + .004 * i), B) for i in range(5)]
    for i, e in enumerate(PG):
        hb(S0.PAPER(0) if i < 4 else S0.TOM(), e, (.42 if i == 4 else .41, 0, 0), (.43 if i == 4 else .41, .26, .002 if i < 4 else .012), bevel=0)
        if i < 4:
            for j in range(6):
                hb(S0.INK(), e, (.41, .17 - .06 * j, .004), (.30 - .05 * (j % 3), .006, .001), bevel=0)

    def anim(t, lt, u):
        st(t)
        k = ease(seg(lt, .05, .40))
        B.location.z = lerp(1.5, .86, k * k) + .02 * math.sin(40 * lt) * math.exp(-9 * max(0, lt - .4)) * (lt > .4)
        for i, e in enumerate(PG):
            e.rotation_euler.y = -2.9 * ease(seg(lt, .55 + .16 * (4 - i), .95 + .16 * (4 - i)))
        bu(T, t, lt, b, .16, 2.60, 0, z=.44, look=(.1, -.7 if .4 < lt < 1.4 else .1), wide=.6, brow=.4, tilt=.06, arms=(.95 + .15 * math.sin(9 * t), 1.15 - .5 * seg(lt, .5, .9)), blink=lt - 1.6)
        dolly(u, (-1.5, -.35, 1.85), (-.55, -.10, 1.62), (0, 2.2, 1.0), (.05, 2.3, 1.12), 24, (-.08, .03))
        return {}
    return anim


def s_receipt(S, T):
    """About fifty years ago! Ziad lets a receipt fall open: the strip runs over the desk, over the edge, down the steps of the deck and out among the stars; every hand's breadth a year."""
    P.air("amb40", 1.)
    st = O.stars(800, 6, 60., 1.)
    U.planks(-1.2, 3.6, 5., 0)
    S0.pigeonholes(7.6, 3.3, seed=9).location = (0, 3.8, 0)
    S0.lamp((-1.3, 2.4, 2.6), 50)
    S0.lamp((1.5, 2.4, 2.6), 50)
    keylight(1., (0, 2.4, 1.2))
    z = S0.ziad((.05, 2.3, 0), .0)
    n, m = 200, 2
    sh = K.mesh("rcp", [(0, 0, 0)] * (n * m), OK.grid(m, n), S0.PAPER(0), None)
    TK = [hb(S0.INK(), None, (0, 0, -9), (.10, .010, .002), bevel=0) for _ in range(44)]
    pa = [(0, 1.86, 1.22), (.02, 1.70, 1.10), (.03, 1.62, .55), (.02, 1.45, .10), (-.1, 1.0, .022), (-.25, .2, .022), (-.1, -.9, .022), (.1, -1.30, -.1), (.35, -1.6, -.9), (.8, -1.9, -2.0), (1.3, -2.2, -3.)]
    PP = np.array(pa)
    kk = np.linspace(0, 1, len(pa))

    def at(q):
        return np.array([np.interp(q, kk, np.convolve(PP[:, j], [1], "same")) for j in range(3)])

    def anim(t, lt, u):
        st(t)
        e = .10 + .90 * ease(seg(lt, .15, 1.5))
        v = []
        for i in range(n):
            p = at(e * i / (n - 1))
            c = .035 * math.sin(40 * e * i / n - 8 * t) * (1 - ease(seg(lt, 1.2, 1.8)))
            v += [(p[0] - .13, p[1], p[2] + c), (p[0] + .13, p[1], p[2] + c)]
        A.put(sh, v)
        for i, o in enumerate(TK):
            q = (i + 1) / 46
            if q < e:
                p, p2 = at(q), at(q + .01)
                d = p2 - p
                o.location, o.rotation_euler = (p[0], p[1] - .004, p[2] + .006), (math.atan2(d[2], d[1]), 0, 0)
            else:
                o.location = (0, 0, -9)
        zi(T, t, z, (.16, -.42, 1.24, .4, .3), (-.42, -.30, 1.12 + .10 * u, .9, .2), 1, yaw=.08, pitch=.18 - .25 * seg(u, .5, .7), brows=.8, blink=lt - 1.3)
        dolly(u, (-.75, -.35, 1.45), (.95, -2.3, .75), (.0, 2.0, 1.15), (-.05, 1.2, .72), 23, (-.04, .06))
        return {}
    return anim


def s_tea(S, T):
    """What Burghi imagines: far out in the night the postman sits on his letter bag at a tiny table, one leg over the other, stirs his tea with a small spoon; the pot has a spider's web, the wheel of the bicycle too."""
    P.air("nit40", 1.)
    st = O.stars(1000, 12, 60., 1.1)
    R.rock((0, 3.0, -.62), (2.0, 1.3, .62), 3, (.16, .105, .050), (.10, .115, .050))
    keylight(1.2, (0, 2.9, .9))
    v = Postman(False, bag=False)
    v.E.location, v.E.rotation_euler = (.55, 3.0, -.42), (0, 0, -.18)
    hb(S0.LEATHER(), None, (.55, 3.12, .20), (.26, .20, .20), bevel=.06)
    tb = K.empty("ttb", (-.42, 2.75, 0))
    V.lathe("ttb", [(0, .50), (.34, .50), (.35, .515), (.33, .53), (0, .53)], S0.CREAM(), tb, n=70)
    cyl(O.BRASS(), tb, (0, 0, .26), .022, .50)
    V.lathe("tpt", [(0, 0), (.09, 0), (.125, .06), (.11, .13), (.05, .17), (.055, .18), (.012, .20), (0, .215)], S0.TOM(), tb, n=60).location = (-.10, .06, .53)
    K.tube("tpt", [(.0, .06, .60), (.06, .06, .64), (.075, .06, .70)], .018, S0.TOM(), tb, [1.3, 1, .7])
    cp = K.empty("tcp", (0, 0, 0))
    V.lathe("tcp", [(0, 0), (.035, 0), (.060, .05), (.064, .085), (.058, .085), (.050, .03), (0, .012)], S0.CREAM(), cp, n=50)
    V.lathe("tcp", [(0, .066), (.055, .065)], mat("g_tea", (.34, .085, .010), .10, coat=1.), cp, n=40)
    sp_ = K.tube("tsp", [(0, 0, .03), (.012, 0, .10), (.03, 0, .15)], .005, GOLD(), cp)
    w1 = mat("s_web", (.70, .66, .50), .8)
    for k in range(3):
        K.tube("web", [(-.52 + (.09 + .055 * k) * math.cos(a), 2.80, .72 + (.07 + .05 * k) * math.sin(a)) for a in np.linspace(.2, 1.7, 7)], .0022, w1, None)
    for a in (.2, .7, 1.2, 1.7):
        K.tube("web", [(-.52, 2.80, .72), (-.52 + .22 * math.cos(a), 2.80, .72 + .19 * math.sin(a))], .0022, w1, None)
    sd = [W.Dots(12, (.80, .76, .62), .3, "s_stm")]
    q = np.random.default_rng(3).random((12, 2))

    def anim(t, lt, u):
        st(t)
        sip = ease(seg(u, .45, .62)) * (1 - ease(seg(u, .85, .97)))
        h = (lerp(-.40, -.10, sip), -.36, lerp(.98, 1.05, sip))
        v.pose(t, look=(-.7 + .8 * sip, -.4 + .3 * sip), wide=.1, brow=.4, lids=.35 + .3 * sip, blink=lt - .7, hum=.2, dish=(0, .10 * math.sin(1.4 * t)),
               hands=(h, (.42, -.20, .82)), feet=((-.30, -.52, .62 + .03 * math.sin(5 * t)), (.18, -.30, .46)))
        c, s = math.cos(-.18), math.sin(-.18)
        cp.location = (.55 + c * h[0] - s * h[1] - .02, 3.0 + s * h[0] + c * h[1] - .03, -.42 + h[2] - .03)
        cp.rotation_euler = (.0, -.35 * sip, 2.5 * t if sip < .02 else 0)
        k = (.5 * t + q[:, 0]) % 1
        sd[0].set(np.column_stack([-.36 + .05 * np.sin(6 * k + 6 * q[:, 1]), 0 * k + 2.78, .76 + .45 * k]), .014 * np.sin(PI * k))
        dolly(u, (-1.2, .1, 1.15), (-.55, .55, .95), (.1, 3.0, .72), (.18, 3.0, .85), 22, (-.05, .05))
        return {}
    return anim


def s_ride(S, T):
    """The truth: he has not stopped for one second. He rides through the stars towards us, letter bag flying, bell shining, past the camera; his small lamp blinks once, and goes low."""
    P.air("nit40", 1.1)
    st = O.stars(1100, 21, 60., 1.2)
    keylight(1.35, (0, 3.2, 1.2))
    v = Postman(True)
    q = np.random.default_rng(8).random((70, 4))
    D = W.Dots(70, (1, .72, .36), 3.2, "s_dst")

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, 0, .55))
        v.E.location = (lerp(-2.6, .05, k) + .12 * u, lerp(8.0, 3.0, k), .15 + .05 * math.sin(3 * t))
        v.E.rotation_euler = (.03 * math.sin(2 * t), -.05 + .02 * math.sin(6 * t), lerp(-.75, -.12, k))
        off = seg(u, .66, .80)
        v.pose(t, go=7. * t, look=(.4 * (1 - k), .1 - .4 * off), wide=.5 - .3 * off, brow=.2, lids=.30 * off, blink=lt - 1.1, hum=off, dish=(.05 * math.sin(5 * t), .06 * math.sin(4 * t)), smile=1 - 1.3 * off, k=1 - .8 * off)
        y = 9 - (9.5 * q[:, 1] + 9 * t) % 13
        D.set(np.column_stack([8 * q[:, 0] - 4, y, 4.5 * q[:, 2] - .8]), .006 + .010 * q[:, 3])
        dolly(u, (1.35, -.9, .75), (.45, -.55, 1.15), (-.6, 3.5, 1.1), (.10, 3.0, 1.20), 23, (.10, -.04))
        return {}
    return anim


def s_dial(S, T):
    """I'll call him! Close on the brass telephone: Burghi's claw turns the dial, it whirs back; he snatches the hand piece and shouts into the wrong end."""
    st, LS = S0.office(1.1, seed=12)
    C_, bl = S0.counter((0, 2.0, 0), 2.6)
    b = S0.burghi()
    ph, H, D = S0.phone(None, (-.42, 1.86, .86), 1.25)
    cd = K.tube("crd", [(0, 0, 0)] * 30, .008, S0.INK(), None)

    def anim(t, lt, u):
        st(t)
        a = seg(lt, .1, .45) * (1 - seg(lt, .5, .95)) + seg(lt, 1.0, 1.25) * (1 - seg(lt, 1.3, 1.6))
        D.rotation_euler.z = -4.2 * a
        k = ease(seg(u, .50, .60))
        x = .10
        bu(T, t, lt, b, x, 2.52, -.12 * (1 - k), z=.24, look=(-.6 * (1 - k), -.6 * (1 - k)), wide=.5 + .8 * k, brow=.2 + .6 * k, tilt=.14 * k * (1 if u > .8 else -.6), arms=(lerp(.75, 1.75, k), .5), blink=lt - 1.9)
        p = Vector((-.42, 1.86, .86 + .306)).lerp(Vector((x - .33, 2.14, 1.38)), k)
        H.parent = None
        H.location, H.scale = p, (1.25,) * 3
        H.rotation_euler = (0, 1.15 * k * (1 if u < .80 else -1), 0)
        c = np.linspace(0, 1, 30)
        A.pts(cd, [(lerp(-.60, p.x - .12, q_) + .03 * math.sin(30 * q_), lerp(1.86, p.y, q_) + .03 * math.cos(30 * q_), lerp(.92, p.z - .18, q_) - .12 * math.sin(PI * q_)) for q_ in c])
        dolly(u, (-.95, .35, 1.35), (-.30, -.15, 1.42), (-.35, 1.9, 1.0), (-.02, 2.3, 1.22), 25, (-.06, .05))
        return {}
    return anim


def s_ask(S, T):
    """Ziad leans over the desk, a hand behind his ear, closer and closer; between the two faces the black end of the hand piece fills the middle of the picture."""
    st, LS = S0.office(1., seed=15)
    b = S0.burghi()
    z = S0.ziad((-.55, 2.5, 0), .45)
    C_, bl = S0.counter((.1, 3.3, 0), 3.2)
    ph, H, D = S0.phone(None, (2.2, 3.3, .86), 1.)
    H.parent = None
    keylight(.7, (0, 2.4, 1.3))

    def anim(t, lt, u):
        st(t)
        k = ease(seg(u, .05, .6))
        zi(T, t, z, (.22, -.16, 1.58, .7, .4), (-.20, -.24, 1.02, .5, .1), ease(seg(lt, 0, .3)), yaw=.30 + .15 * k, lean=.14 * k, tilt=-.12 * k, brows=.8, blink=lt - .9)
        bu(T, t, lt, b, .52, 2.45, -.55, z=.42, look=(-.4, .1), wide=1.1, brow=.6, tilt=.12, arms=(1.7, .6), blink=lt - 1.4)
        H.location, H.rotation_euler, H.scale = (.16, 2.10, 1.42 + .01 * math.sin(31 * t)), (0, 1.25, .2), (1.3,) * 3
        dolly(u, (.25, -.15, 1.35), (.02, .15, 1.45), (0, 2.4, 1.32), (.02, 2.4, 1.40), 26, (.04, -.04))
        return {}
    return anim


def s_hum(S, T):
    """The hum: soft golden rings swell out of the ear piece; Burghi's eyes follow them, his cap lifts a little with every one; he looks at us."""
    st, LS = S0.office(.95, seed=18, look="nit40")
    b = S0.burghi()
    ph, H, D = S0.phone(None, (3, 3.3, .86), 1.)
    H.parent = None
    RG = [K.tube("hrg", [(math.cos(a), 0, math.sin(a)) for a in np.linspace(0, 2 * PI, 60)], .010, glow("s_hr%d" % i, (1, .66, .26), 1.2), None) for i in range(6)]
    cp = next(o for o in bpy.data.objects if o.name.startswith("pcp") and o.type == "EMPTY")
    z0 = cp.location.z

    def anim(t, lt, u):
        st(t)
        bu(T, t, lt, b, .10, 2.35, .10, z=.40, look=(-.9 + 1.1 * seg(u, .55, .75), .1), wide=.7 + .3 * math.sin(4 * t), brow=.7 - 1.0 * seg(u, .6, .8), tilt=.10, arms=(1.8, .45), blink=lt - 1.2)
        H.location, H.rotation_euler, H.scale = (-.32, 2.10, 1.34 + .008 * math.sin(47 * t)), (0, 1.35, .25), (1.3,) * 3
        cp.location.z = z0 + .035 * max(0, math.sin(2 * PI * 1.1 * t))
        for i, o in enumerate(RG):
            k = (1.1 * t / 2 + i / 6) % 1
            r = .05 + .62 * k
            o.location, o.scale, o.rotation_euler = (-.38 - 1.25 * k, 2.04 - .45 * k, 1.50 + .25 * k), (r, r, r), (0, 0, 1.1)
            OK.ES(o.data.materials[0], 1.6 * math.sin(PI * min(1, k * 1.02)) ** .8 + .02)
        dolly(u, (-.95, -.75, 1.35), (-.20, .10, 1.42), (-.15, 2.3, 1.28), (0, 2.3, 1.36), 25, (.05, -.04))
        return {}
    return anim
