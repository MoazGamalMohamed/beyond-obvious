"""FILM 7, scene 6: the accused violin. Three experts, four opinions, one very quiet suspect behind glass.

Lines: 0 B a violin?! | 1 Z not just any violin. they say Stradivari made it! | 2 B they say? | 3 Z a famous expert said: it is a fake! | 4 B a scandal! | 5 Z and one said: genuine. and another said: made after the maker's death! | 6 B three experts... and four opinions! |
7 Z and the violin, behind the glass... is silent | 8 B speak, violin! | 9 Z do not shout. it is made of wood. so let us read it | 10 B and where are the rings? | 11 Z these lines! a hundred and nine years, on its face
"""
import math
import random

try:
    import bpy
    import cast as C
    import fiddle as D
    import kit as K
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_scandal",)
SOURCES = [(1, 1, "University of Arkansas"), (3, 3, "University of Arkansas"), (5, 7, "University of Arkansas"), (9, 11, "University of Arkansas")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_nose)), dict(t0=w(1) - .3, f=live(s_strad)), dict(t0=w(2) - .3, f=live(s_say)), dict(t0=w(3) - .3, f=live(s_fake)), dict(t0=w(4) - .3, f=live(s_scandal)), dict(t0=w(5) - .3, f=live(s_two)),
            dict(t0=w(6) - .3, f=live(s_four)), dict(t0=w(7) - .3, f=live(s_silent)), dict(t0=w(8) - .3, f=live(s_speak)), dict(t0=w(9) - .3, f=live(s_read)), dict(t0=w(10) - .3, f=live(s_where)), dict(t0=w(11) - .3, f=live(s_lines))]


def shown(loc=(0, 0, 0), glass=True, s=.225, h=.72):
    """The violin, standing in its glass box. Returns (plinth, turning part, strings)."""
    P, B = D.plinth(loc, h, glass)
    R = K.empty("rt", (0, 0, 0), B)
    E, SR, _ = D.violin(R)
    E.scale, E.location, E.rotation_euler = (s,) * 3, (0, .02, .06 + D.HL * s), (PI / 2, 0, 0)
    K.prim("cylinder", "st", K.pbr("gol", (1, .66, .22), .22, 1.), R, loc=(0, .03, .03), radius=.10, depth=.05, vertices=40, bevel=.01)
    return P, R, SR


def s_nose(S, T):
    """From inside the glass box: a violin, and behind it a nose that leaves a mark."""
    D.hall(1., 5., 1)
    P, R, _ = shown((0, 0, 0), True, .225, .62)
    b = O.burghi()
    K.light("AREA", (-.8, -2.0, 2.6), 50, (1, .88, .68), .7, (0, 0, 1.2))

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .30))
        R.rotation_euler.z = -.35 + .5 * u
        place(b, lerp(1.6, .74, k), lerp(.3, .22, k), 0, -.95 + .08 * math.sin(lt * 6))
        C.act(t, T.amp(t, "B"), look=(-.7, .1), wide=1, brow=.7, tilt=.15, nod=-.02, arms=(1.8, 1.8), blink=lt - 1.0)
        cam((lerp(-1.5, -.3, ease(u)), lerp(-2.5, -3.0, u), lerp(1.8, 1.25, u)), (lerp(.12, .28, u), 0, lerp(1.15, 1.20, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_strad(S, T):
    """The best-guarded shoebox in the world: green beams everywhere, and he leans on one that is not there."""
    D.hall(.9, 4.2, 2)
    P, R, _ = shown((.0, .7, 0))
    q = random.Random(4)
    L = D.lasers([((-3.2, q.uniform(-.6, 1.4), q.uniform(.2, 2.4)), (3.2, q.uniform(-.6, 1.4), q.uniform(.2, 2.4))) for _ in range(9)])
    z, b = O.ziad((-1.15, -.45, 0), .5), O.burghi()
    K.light("SPOT", (0, -.6, 4.4), 330, (1, .86, .60), .1, (0, .7, 1.1)).data.spot_size = .55
    G = K.light("AREA", (0, .4, 2.6), 20, (1, .8, .5), .4, (0, .7, 1.2))

    def anim(t, lt, u):
        R.rotation_euler.z = -.6 + 1.2 * u
        for i, o in enumerate(L):
            o.location.z += .0
            o.scale = (1, 1, 1) if math.sin(lt * (3 + i * .3) + i) > -.96 else (.01, .01, 1)
        k = ease(seg(lt, .2, .7))
        hands(z, HANG, ((lerp(.36, .60, k), -.30, lerp(1.05, 1.36, k), .1, .8), (-.36, -.32, 1.1, .1, .6)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(.3, -.05, ease(u)), blink=lt - 1.5)
        S3.wear(z)
        place(b, 1.15, -.35, 0, -.6)
        C.act(t, 0, look=(-.6, .1), wide=.8, brow=.4, tilt=.10, arms=(1.1, 1.0), blink=lt - 1.9)
        q_ = ease(u)
        cam((lerp(2.2, -.7, q_), lerp(-3.0, -4.6, q_), lerp(2.7, 1.3, q_)), (lerp(.0, .0, q_), .3, lerp(1.25, 1.20, q_)), 26, roll=lerp(-.09, .04, u))
        return {}
    return anim


def s_say(S, T):
    """One eyebrow, slowly, between two laser beams."""
    D.hall(.9, 4.2, 3)
    b = O.burghi()
    D.lasers([((-3, -.62, .52), (3, -.50, .80)), ((-3, -.4, 1.72), (3, -.55, 1.60)), ((-1.6, .4, 0), (-.7, .3, 3)), ((.75, .3, 0), (1.2, .4, 3))])

    def anim(t, lt, u):
        place(b, .02 * math.sin(lt * 3), -.05, 0, .30)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 2 - .5), .15), wide=.15, brow=lerp(-.2, 1, ease(seg(lt, .2, .7))), tilt=lerp(0, .22, ease(seg(lt, .1, .8))), arms=(.6, .6), blink=lt - 1.1)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.5, -2.1, u), lerp(1.0, 1.25, u)), (0, 0, lerp(1.12, 1.20, u)), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim


def photo(par, w=.34, h=.52, tone=1.):
    """A big photograph of the suspect."""
    E = K.empty("ph", (0, 0, 0), par)
    K.prim("cube", "p", K.pbr("php", (.96, .94, .88), .5), E, scale=(w, .012, h), size=2, bevel=.006)
    K.prim("cube", "p", K.pbr("phb", (.05, .24, .26), .6), E, loc=(0, -.012, .02), scale=(w * .88, .006, h * .86), size=2)
    I, _, _ = D.violin(E, False, False, tone)
    I.scale, I.location, I.rotation_euler = (h * .30, h * .30, .06), (0, -.045, -h * .22), (PI / 2, 0, 0)
    return E


def s_fake(S, T):
    """The first expert owns a rubber stamp the size of a cake."""
    D.hall(1., 3.6, 4)
    F = O.person("expert1", (.42, .25, 0), -.25, 1.06)
    z = O.ziad((-1.25, .10, 0), .55)
    TB = K.prim("cube", "tb", K.pbr("trs", (.30, .14, .06), .4, coat=.5), None, loc=(.35, -.55, .66), scale=(.85, .34, .04), bevel=.02, size=2)
    for x in (-.35, 1.05):
        K.prim("cube", "tb", K.pbr("trs", (.30, .14, .06), .4), None, loc=(x, -.55, .32), scale=(.05, .28, .32), bevel=.02, size=2)
    PH = photo(None, .40, .56)
    PH.location, PH.rotation_euler = (.38, -.60, .72), (-1.15, 0, .08)
    rd = K.pbr("rdk", (.90, .03, .03), .5, emit=(1, .05, .03), es=.5)
    X = D.tick("no", rd, PH, 2.3, .020)
    X.location = (0, -.05, .02)
    ST = K.empty("stm", (0, 0, 0))
    gn, br = K.pbr("smp", (.02, .16, .12), .3, coat=.7), K.pbr("smb", (.85, .60, .22), .25, metal=1)   # a wide block with a bridge handle, held from above
    K.prim("cube", "s", gn, ST, loc=(0, 0, .055), scale=(.23, .17, .045), bevel=.025, size=2)
    K.prim("cube", "s", rd, ST, loc=(0, 0, -.002), scale=(.21, .15, .010), size=2)
    for q in (-1, 1):
        K.prim("cube", "s", br, ST, loc=(.15 * q, 0, .16), scale=(.022, .035, .075), bevel=.008, size=2)
    K.prim("cube", "s", gn, ST, loc=(0, 0, .235), scale=(.185, .036, .028), bevel=.02, size=2)
    n = len(T.lines[3]["words"])
    a = T.w(3, n - 1) - T.w(3) + .3

    def anim(t, lt, u):
        up = ease(seg(lt, .3, a - .25))
        dn = seg(lt, a - .10, a) ** 2
        bk = ease(seg(lt, a + .25, a + .7))
        zz = lerp(lerp(.98, 1.46, up), .86, dn) + .32 * bk
        ST.location, ST.rotation_euler = (.38 + .30 * bk, -.62, zz), (.42 * dn * (1 - bk), .5 * bk, 0)
        X.scale = (2.3 * (lt > a) + 1e-3,) * 3
        h = math.exp(-max(0, lt - a) * 7) * (lt > a)
        TB.location.z = .66 - .02 * h
        F.pose(t, look=(-.1, -.6 * dn), wide=.3 + .4 * dn, brow=-.7, nod=-.10 * up + .22 * dn - .16 * bk, tilt=.05, lean=.10 * dn, a=(.12 + .33 * bk, -.80, (zz + .22 - .03 * bk) / 1.06), b=(-.30, -.46, .74), blink=lt - .9)
        hands(z, HANG, ((lerp(.36, .54, up), -.40, lerp(1.05, 1.30, up), .1, .8), (-.36, -.30, 1.05, .1, .6)), ease(seg(lt, .1, .4)))
        K.face(z, brows=lerp(.3, 1, dn), lids=lerp(.12, 0, dn), jaw=T.amp(t, "Z"), yaw=lerp(-.25, .3, dn), blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.5, .55, ease(u)), lerp(-3.3, -3.6, u), lerp(1.2, 1.95, u) + .02 * h * math.sin(lt * 70)), (-.10, -.1, lerp(1.20, 1.10, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_scandal(S, T):
    """Flash! Flash! Extra! Extra!"""
    K.world((.10, .22, .34), .9)
    L = [K.light("AREA", p, 0, (1, .96, .9), .4, (0, 0, 1.1)) for p in ((-1.8, -2.6, 1.8), (1.8, -2.8, 1.5), (0, -3.0, 2.8))]
    K.light("AREA", (-3.4, -3.4, 3.2), 130, (1, .76, .48), 1.1, (0, 0, 1))
    K.light("AREA", (2.4, 2.8, 3.2), 190, (1, .40, .24), 1.1, (0, 0, 1))
    bk = K.pbr("brw7", (.46, .13, .07), .9, bump=.7, bscale=5)
    for r in range(13):
        for c in range(17):
            K.prim("cube", "br", bk, None, loc=(-4.2 + .52 * c + .26 * (r % 2), 2.0, .14 + .27 * r), scale=(.245, .06, .12), bevel=.015, size=2)
    K.prim("cube", "fl", K.pbr("ast", (.10, .11, .13), .35, bump=.5, bscale=30), None, loc=(0, 0, -.05), scale=(8, 4, .05), size=2)
    pp, ik = K.pbr("nwp", (.93, .90, .80), .8), K.pbr("nwi", (.08, .07, .07), .8)

    def page(par=None):
        E = K.empty("pg", (0, 0, 0), par)
        K.prim("cube", "n", pp, E, scale=(.30, .005, .40), size=2)
        K.prim("cube", "n", K.pbr("phb", (.05, .24, .26), .6), E, loc=(0, -.007, .06), scale=(.25, .003, .20), size=2)
        I, _, _ = D.violin(E, False, False)
        I.scale, I.location, I.rotation_euler = (.095, .095, .012), (-.03, -.014, .06), (PI / 2, 0, -1.2)
        K.prim("cube", "n", ik, E, loc=(0, -.007, .325), scale=(.25, .003, .032), size=2)
        for i in range(8):
            for x in (-.13, .13):
                K.prim("cube", "n", ik, E, loc=(x, -.007, -.175 - .025 * i), scale=(.11 - .02 * ((i * 3) % 4 == 0), .003, .005), size=2)
        return E
    HP = page()
    HP.scale = (1.15,) * 3
    q = random.Random(6)
    FL = [(page(), [q.random() for _ in range(6)]) for _ in range(9)]
    b = O.burghi()

    def anim(t, lt, u):
        for i, o in enumerate(L):
            o.data.energy = 420 * max(math.exp(-((lt - s) % 1.15) * 22) for s in (.15 + .37 * i, .75 + .29 * i))
        for E, r in FL:
            k = (lt * (.42 + .2 * r[0]) + r[1]) % 1
            E.location = (lerp(-2.3, 2.3, r[2]) + .3 * math.sin(k * 9 + r[3] * 6), lerp(.4, 1.5, r[4]), 3.3 - 3.4 * k)
            E.rotation_euler = (1.2 * math.sin(lt * 3 + r[3] * 9), .8 * math.cos(lt * 2.4 + r[5] * 9), lt * 2 * (r[0] - .5) + r[5] * 6)
        h = abs(math.sin(lt * 8))
        place(b, 0, -.05, .16 * h, .30 * math.sin(lt * 4))
        C.act(t, T.amp(t, "B"), look=(0, .2), wide=1, brow=-.5, tilt=.14 * math.sin(lt * 8), arms=(2.25, 1.6 + .5 * h), blink=9)
        O.hold(HP, .30, .15 * math.sin(lt * 9), 1)
        HP.rotation_euler.z = .1
        cam((lerp(-.9, .8, ease(u)), lerp(-2.7, -3.2, u), lerp(.7, 1.2, u)), (.08, 0, lerp(1.18, 1.25, u)), 27, roll=lerp(-.13, .09, u))
        return {}
    return anim


def bust(loc, s=1.):
    """The maker, in marble, with nothing to add."""
    E = K.empty("bs", loc)
    E.scale = (s,) * 3
    m = K.pbr("mrb", (.86, .84, .80), .18, coat=.7, col2=(.62, .62, .64), cscale=2.5)
    K.prim("cube", "b", m, E, loc=(0, 0, .42), scale=(.26, .22, .42), bevel=.02, size=2)
    V.lathe("b", [(.14, .84), (.12, .92), (.30, 1.08), (.24, 1.22), (.10, 1.27), (.09, 1.36)], m, E, n=60, sy=.75)
    K.prim("uv_sphere", "b", m, E, loc=(0, -.01, 1.52), scale=(.19, .20, .235))
    K.prim("uv_sphere", "b", m, E, loc=(0, -.215, 1.49), scale=(.036, .055, .055))
    for q in (-1, 1):
        K.prim("uv_sphere", "b", m, E, loc=(.075 * q, -.165, 1.545), scale=(.045, .035, .035))
        K.tube("b", [(.03 * q, -.205, 1.60), (.08 * q, -.205, 1.62), (.13 * q, -.17, 1.60)], .014, m, E)
        K.prim("uv_sphere", "b", m, E, loc=(.185 * q, .02, 1.50), scale=(.03, .05, .06))
    for i in range(16):
        a = 2 * PI * i / 16
        K.prim("ico_sphere", "b", m, E, loc=(.19 * math.cos(a), .03 + .17 * math.sin(a), 1.62 + .07 * math.sin(a) + .03 * (i % 2)), subdivisions=3, radius=.07)
    return E


def s_two(S, T):
    """Expert two loves it. Expert three points at the maker, who is made of marble and cannot have done it."""
    D.hall(1., 3.6, 5)
    A, B = O.person("expert2", (-.98, .10, 0), .45, 1.02), O.person("expert3", (.80, .10, 0), -.35, 1.08)
    bust((1.72, .42, 0), 1.0)
    P, R, _ = shown((-.10, .75, 0), True)
    gn = K.pbr("gnk", (.05, .75, .25), .5, emit=(.05, 1, .3), es=.6)
    OK_ = D.tick("yes", gn, None, 1.7, .026)
    CN = V.candle((1.25, -.02, .0), .16, None, 0) if False else None
    n = len(T.lines[5]["words"])
    a = T.w(5, min(3, n - 1)) - T.w(5)

    def anim(t, lt, u):
        R.rotation_euler.z = .4 * math.sin(lt)
        k, g = ease(seg(lt, .25, .6)), ease(seg(lt, a, a + .4))
        A.pose(t, look=(.4, .3), wide=.4, brow=.7 if g < .5 else -.9, nod=-.05, tilt=-.06, a=(.40, -.40, lerp(1.0, 1.55, k * (1 - g)) + .02 * math.sin(lt * 8)), b=(-.26, -.38, .98), blink=lt - 1.0)
        OK_.location, OK_.scale = (-.62, -.55, 2.02), (1.7 * ease(seg(lt, .4, .65)) * (1 - g) + 1e-3,) * 3
        B.pose(t, look=(lerp(-.5, .7, g), .2), wide=lerp(.1, .9, g), brow=lerp(-.4, -.8, g), nod=-.04, tilt=.06 * g, a=(lerp(.32, .62, g), lerp(-.30, -.12, g), lerp(.80, 1.18, g)), b=(-.24, -.38, .98), blink=lt - a - .8)
        q = ease(seg(lt, a - .3, a + .7))
        cam((lerp(-1.7, .9, q) + .2 * u, lerp(-2.9, -3.3, u), lerp(1.55, 1.30, q)), (lerp(-.62, 1.05, q), .1, lerp(1.32, 1.24, q)), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_four(S, T):
    """He counts again. There are three people and four signs."""
    D.hall(1., 3.6, 6)
    E = [O.person("expert%d" % (i + 1), (x, .75, 0), -.12 * x, 1.02) for i, x in enumerate((-1.35, 0, 1.35))]
    rd, gn, ye = K.pbr("rdk", (.90, .03, .03), .5, emit=(1, .05, .03), es=.5), K.pbr("gnk", (.05, .75, .25), .5, emit=(.05, 1, .3), es=.6), K.pbr("yek", (1, .70, .05), .5, emit=(1, .6, .05), es=.6)
    wd, pp = K.pbr("axw", (.62, .34, .12), .6), K.pbr("php", (.96, .94, .88), .5)
    SG = []
    for x, k, m in ((-1.62, "no", rd), (-.30, "yes", gn), (.30, "ask", ye), (1.62, "no", rd)):
        s = K.empty("sg", (x, .42, 0))
        K.prim("cylinder", "s", wd, s, loc=(0, .03, 1.45), radius=.018, depth=1.2, vertices=16)
        K.prim("cylinder", "s", pp, s, loc=(0, 0, 2.18), rot=(PI / 2, 0, 0), radius=.235, depth=.03, vertices=60, bevel=.008)
        D.tick(k, m, s, 1.15, .024).location = (0, -.035, 2.18)
        SG.append(s)
    b = O.burghi()

    def anim(t, lt, u):
        for i, F in enumerate(E):
            F.pose(t, look=(.7 * math.sin(lt * 3 + i * 2), .1), wide=.4, brow=-.9, yaw=.30 * math.sin(lt * 2.6 + i * 2), nod=.02, a=(.28 if i != 0 else .26, -.36, 1.0 + .04 * math.sin(lt * 7 + i)), b=(-.28, -.36, 1.0 + .04 * math.sin(lt * 7 + i + 1)), blink=lt - 1 - .3 * i)
        for i, s in enumerate(SG):
            s.location.z = .07 * abs(math.sin(lt * 6 + i)) + .10 * math.exp(-((lt - .35 * i - .4) * 6) ** 2)
            s.rotation_euler.y = .08 * math.sin(lt * 6 + i * 1.5)
        place(b, .05, -1.05, 0, lerp(-.5, .1, ease(seg(u, .5, .75))))
        x = lerp(-.8, .8, seg(u, .05, .55))
        C.act(t, T.amp(t, "B"), look=(x if u < .6 else 0, .9 if u < .6 else 0), wide=.6, brow=-.5, tilt=.12 * math.sin(lt * 4), nod=-.12 if u < .6 else .02, arms=(1.8 + .3 * math.sin(lt * 9) * (u < .6), 1.1), blink=lt - 2.2)
        cam((lerp(1.6, -.5, ease(u)), lerp(-4.0, -4.5, u), lerp(.8, 1.4, u)), (0, 0, lerp(1.38, 1.32, u)), 26, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_silent(S, T):
    """Midnight. Blue light, dust, and a cricket that plays better than nobody."""
    D.hall(.45, 4.2, 7)
    P, R, _ = shown((0, 0, 0), True)
    K.light("SPOT", (-1.6, -1.6, 4.2), 300, (.55, .78, 1), .08, (0, 0, 1.1)).data.spot_size = .6
    K.light("AREA", (1.6, .9, 2.0), 40, (1, .55, .22), .5, (0, 0, 1.2))
    du = K.pbr("dst", (1, .92, .75), .6, emit=(1, .85, .6), es=.8)
    q = random.Random(8)
    DU = [(K.prim("ico_sphere", "du", du, None, subdivisions=1, radius=q.uniform(.004, .010)), [q.uniform(-1, 1) for _ in range(4)]) for _ in range(70)]
    G = K.empty("ck", (0, 0, 0))
    gn, bk = K.pbr("crg", (.05, .16, .06), .3, coat=.8), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("uv_sphere", "c", gn, G, loc=(0, 0, .07), scale=(.12, .045, .045))
    K.prim("uv_sphere", "c", gn, G, loc=(-.12, 0, .085), scale=(.045, .042, .045))
    for s in (-1, 1):
        K.prim("uv_sphere", "c", bk, G, loc=(-.145, .025 * s, .10), scale=(.012, .012, .014))
        K.tube("c", [(-.14, .02 * s, .12), (-.20, .05 * s, .20), (-.12, .09 * s, .26)], .004, bk, G)
        K.tube("c", [(.03, .04 * s, .06), (.12, .09 * s, .19), (.17, .10 * s, 0)], .010, gn, G, [1.6, 1, .4])

    def anim(t, lt, u):
        R.rotation_euler.z = -.5 + .5 * u
        for o, r in DU:
            o.location = (1.5 * r[0] + .1 * math.sin(lt * .6 + r[3] * 9), .9 * r[1], 1.3 + 1.1 * r[2] + .08 * math.sin(lt * .5 + r[0] * 9))
        j = lt * 1.3
        h = math.sin(PI * (j % 1)) if (j % 1) < .5 or 1 else 0
        G.scale = (.8,) * 3
        G.location = (.36 - .16 * (math.floor(j) + ease(j % 1)), -.05, 2.01 + .10 * h)
        G.rotation_euler = (0, .4 * math.cos(PI * (j % 1)), 0)
        cam((lerp(1.5, .15, ease(u)), lerp(-3.6, -2.5, ease(u)), lerp(.5, 1.35, ease(u))), (lerp(.1, 0, u), 0, lerp(1.15, 1.45, u)), 26, roll=lerp(.06, -.02, u))
        return {}
    return anim


def s_speak(S, T):
    """He has brought a horn. The glass has never been so insulted."""
    D.hall(1., 4.2, 8)
    P, R, SR = shown((.85, .15, 0), True)
    b = O.burghi()
    HN = K.empty("mg", (0, 0, 0))
    V.lathe("m", [(.05, 0), (.06, .12), (.12, .36), (.25, .56), (.29, .60), (.27, .60), (.11, .36), (.045, .12)], K.pbr("hrn", (.95, .50, .14), .3, .7, coat=.4), HN, n=60)
    rg = K.pbr("rng", (1, .85, .4), .3, emit=(1, .7, .2), es=1.0)
    RG = [K.prim("torus", "rg", rg, None, rot=(0, PI / 2, 0), major_radius=.2, minor_radius=.010, major_segments=50) for _ in range(4)]

    def anim(t, lt, u):
        a = T.amp(t, "B")
        s = math.sin(lt * 70) * (.3 + a)
        P.location.x = .85 + .012 * s
        P.rotation_euler = (0, .012 * s, 0)
        for i, o in enumerate(SR):
            o.location.x = .02 * math.sin(lt * (80 + 9 * i)) * a
        place(b, -.80, -.10, 0, 1.15)
        C.act(t, a, look=(.6, .1), wide=.7, brow=-1, tilt=.03 * s, nod=-.03, arms=(1.75, 1.75), blink=9)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_head"].matrix_world.translation
        HN.location, HN.rotation_euler = (e.x + .30, e.y - .16, e.z - .14), (0, 1.52 + .02 * s, .10)
        HN.scale = (1 + .06 * a,) * 3
        for i, o in enumerate(RG):
            k = (lt * 1.9 + i / 4) % 1
            o.location, o.scale = (e.x + .92 + .45 * k, e.y - .10, e.z - .12), (1 + 1.1 * k,) * 2 + (1 - k,)
            o.hide_render = a < .1
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.5, -3.0, u), lerp(1.7, 1.25, u)), (.02, 0, lerp(1.12, 1.18, u)), 27, roll=lerp(.09, -.06, u) + .008 * s)
        return {}
    return anim


def s_read(S, T):
    """He takes the horn away, turns a small gold key, and the glass box opens like a book."""
    D.hall(.9, 4.2, 9)
    P, B = D.plinth((.35, .15, 0), .72, True)
    E, SR, _ = D.violin(None)
    s0 = .225
    z, b = O.ziad((-.62, -.05, 0), .45), O.burghi()
    K.light("SPOT", (0, -1.2, 4.4), 260, (1, .86, .60), .1, (.35, .1, 1.1)).data.spot_size = .6
    n = len(T.lines[9]["words"])
    a = T.w(9, min(2, n - 1)) - T.w(9)

    def anim(t, lt, u):
        k, o = ease(seg(lt, .1, .4)), ease(seg(lt, a, a + .7))
        B.location.z = .75 + 1.9 * o
        E.scale, E.location, E.rotation_euler = (s0,) * 3, (.35 - .12 * o, .15 - .55 * o, .81 + D.HL * s0 + .10 * o), (PI / 2 - .25 * o, 0, .25 * math.sin(lt * .8))
        hands(z, HANG, ((lerp(.30, .52, o), lerp(-.30, -.50, o), lerp(1.45, 1.22, o), .1, lerp(.1, .8, o)), (-.36, -.30, lerp(1.30, 1.05, k), .1, .6)), k)
        K.face(z, brows=lerp(-.3, .4, o), lids=.12, jaw=.8 * T.amp(t, "Z"), yaw=lerp(-.1, .25, o), blink=lt - 1.4)
        S3.wear(z)
        place(b, 1.30, -.30, 0, -.75)
        C.act(t, 0, look=(-.6, .1), wide=lerp(.2, .9, o), brow=lerp(.9, .2, o), tilt=-.12, nod=.06, arms=(.7, .7), blink=lt - .9)
        cam((lerp(1.4, -.1, ease(u)), lerp(-3.4, -3.8, u), lerp(1.9, 1.35, u)), (.25, 0, lerp(1.22, 1.20, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def island(light=1.):
    """The violin, 9 m long, for people of our size. Its belly is a varnished desert. Origin = beside the f hole."""
    K.world((.07, .045, .060), 1.)
    G = K.empty("isl", (0, 0, 0))
    E, SR, BR = D.violin(G, True, False)
    E.scale = (3.4,) * 3
    ve = K.pbr("vlv9", (.36, .015, .05), .85, sss=.1, bump=.2, bscale=40)
    K.terrain("vv", ve, (44, 44), 170, lambda x, y: -3.3 + 1.0 * K.fbm(x * .16, y * .10, 3, 3) + .35 * math.sin(x * .8 + 2.2 * K.fbm(x * .1, y * .12, 1, 3)))
    K.light("AREA", (-4.5, -4.5, 5.0), 480 * light, (1, .78, .50), 1.8, (0, 0, .6))
    K.light("AREA", (5.0, -3.0, 3.4), 200 * light, (.36, .62, 1), 1.8, (0, 0, .6))
    K.light("AREA", (.5, 6.0, 4.2), 620 * light, (1, .48, .18), 2., (0, 0, .6))
    return G, E


def s_where(S, T):
    """Small as a thumb, on the belly of the violin, he shouts into the f-shaped hole. The hole does not know either."""
    G, E = island()
    D.grain(D.rings109(), K.pbr("vgr", (.30, .055, .008), .3, coat=.8), E)
    E.location = (1.15, .10, -3.4 * D.arch(.55, -.03))
    b = O.burghi()
    TR = O.glass(None, .15)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .5))
        place(b, -.72, -.05, .10, .95)
        b.rotation_euler = (.10, .20 * k, .95)
        C.act(t, T.amp(t, "B"), look=(.5, -.9), wide=.9, brow=.3, nod=.22, tilt=.14 * math.sin(lt * 4), arms=(1.75, 1.2), blink=lt - 1.3)
        O.hold(TR, .16, .2)
        cam((lerp(-2.4, -.2, ease(u)), lerp(-3.4, -3.9, u), lerp(1.7, 2.9, u)), (lerp(-.45, -.25, u), .0, lerp(.95, .72, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_lines(S, T):
    """These lines! One after the other, 109 summers catch fire under his feet, and the camera climbs until it is a violin again."""
    G, E = island(.9)
    X = D.rings109()
    m = [K.pbr("vgl%d" % i, (1, .55, .10), .4, emit=(1, .42, .05), es=.75) for i in range(1)]
    D.grain(X, K.pbr("vgr", (.30, .055, .008), .3, coat=.8), E)
    N_ = 22
    GL = [D.grain(X[i * 5:i * 5 + 5], m[0], E, .0042, .0052, -D.HL, D.HL, 110, "gl%d" % i) for i in range(N_)]
    y0 = -.72
    E.location = (0, -y0 * 3.4, -3.4 * D.arch(0, y0) + .0)
    z, b = O.ziad((-.45, -.1, .03), .1), O.burghi()
    n = len(T.lines[11]["words"])
    a, c = .35, T.we(11) - T.w(11) - .2

    def anim(t, lt, u):
        for i, o in enumerate(GL):
            o.hide_render = lt < lerp(a, c, i / N_)
        k = ease(seg(lt, .05, .4))
        x = lerp(-.62, .62, seg(lt, a, c))
        hands(z, HANG, ((lerp(.36, .58, k), -.32, lerp(1.05, 1.22, k), .1, .8), (lerp(-.36, -.58, k), -.32, lerp(1.05, 1.22, k), .1, .8)), k)
        K.face(z, brows=.8, lids=.03, jaw=T.amp(t, "Z"), yaw=.5 * x, pitch=.06, blink=lt - 1.6)
        S3.wear(z)
        place(b, .75, .1, .03 + .08 * abs(math.sin(lt * 5)), -.3)
        C.act(t, 0, look=(x, -.6), wide=1, brow=.6, tilt=.1 * math.sin(lt * 3), nod=.12, arms=(1.5, 1.5), blink=lt - 2.)
        q = ease(seg(u, .05, 1))
        cam((lerp(-1.2, .0, q), lerp(-3.5, -5.6, q), lerp(1.5, 10.5, q ** 1.4)), (lerp(.0, .0, q), lerp(.1, 1.9, q), lerp(1.05, .3, q)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim
