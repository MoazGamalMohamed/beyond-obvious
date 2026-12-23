"""FILM 5, scene 13: a century without an answer.

Lines: 0 B did people know who did it? | 1 Z no, nobody knew | 2 B not even the scientists? | 3 Z not even them: the mountain was very far away | 4 B so they lived inside the riddle and did not know the answer |
5 Z a hundred years passed until scientists gathered the threads of the story | 6 B a hundred years? and nobody told Mary? | 7 Z then came the witness: the ice | 8 B does ice talk? |
9 Z at the two poles the ice kept the gas of the mountain, until today | 10 B this fridge is two hundred years old, and it still works
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f408_play import earth
    from f409_hit import vapour
    from f415_snow import flakes, snowcap, snowfall
    from f503_spots import redsun
    from f504_door import Porch
    from f505_contest import warm
    from f508_tenth import stars
    from f510_monster import Gas
    from f511_world import space
    from f512_horse import oak
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_lineup",)
SOURCES = [(5, 5, "Canada's History"), (9, 9, "Smithsonian")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_lineup)), dict(t0=w(1) - .3, f=live(s_shrug)), dict(t0=w(2) - .3, f=live(s_wigs)), dict(t0=w(3) - .3, f=live(s_far)), dict(t0=w(4) - .3, f=live(s_riddle)),
            dict(t0=w(5) - .3, f=live(s_threads)), dict(t0=w(6) - .3, f=live(s_letter)), dict(t0=w(7) - .3, f=live(s_penguins)), dict(t0=w(8) - .3, f=live(s_mic)), dict(t0=w(9) - .3, f=live(s_layers)), dict(t0=w(10) - .3, f=live(s_fridge))]


def snowm():
    return K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)


def icem(a=.55, n="icm"):
    return K.pbr(n, (.45, .78, .95), .06, coat=1., alpha=a, bump=.25, bscale=5, emit=(.25, .6, .9), es=.10)


def s_lineup(S, T):
    """Who stole the summer? Four suspects against the wall. The fifth is passing by the window, whistling."""
    K.world((.02, .025, .04), 1)
    wl, st = K.pbr("lwl", (.34, .42, .40), .8, bump=.2, bscale=20), K.pbr("lst", (.12, .18, .18), .8)
    K.prim("cube", "w0", wl, None, loc=(-1.75, 1.2, 1.6), scale=(2.65, .05, 1.8), size=2)
    K.prim("cube", "w0", wl, None, loc=(3.55, 1.2, 1.6), scale=(1.05, .05, 1.8), size=2)
    K.prim("cube", "w0", wl, None, loc=(1.7, 1.2, .55), scale=(.82, .05, .75), size=2)
    K.prim("cube", "w0", wl, None, loc=(1.7, 1.2, 3.0), scale=(.82, .05, .45), size=2)
    for x in (.90, 2.50):
        K.prim("cube", "w2", oak(), None, loc=(x, 1.16, 1.92), scale=(.05, .08, .68), size=2)
    for z in (1.28, 2.56):
        K.prim("cube", "w2", oak(), None, loc=(1.7, 1.16, z), scale=(.85, .08, .05), size=2)
    for i in range(7):
        K.prim("cube", "w1", st, None, loc=(-1.75, 1.14, .4 + .38 * i), scale=(2.65, .006, .010 if i % 2 else .022), size=2)
    K.prim("cube", "fl", K.pbr("lfl", (.16, .13, .12), .5, coat=.3), None, loc=(0, 0, -.05), scale=(6, 5, .05), size=2)
    Q.dusk(top=(.12, .30, .55), mid=(.40, .60, .72), low=(.90, .80, .60), sun=None, k=1.)
    SU = redsun((-3.1, .55, .72), .55, True, .9)                # the Sun, very offended
    se = Z5.eyes(SU, .085, .13, -.52, .18)
    CL = K.empty("cl", (-1.85, .55, 1.15))                      # a cloud, crying already
    cm = K.pbr("clm", (.86, .90, .96), .95, sss=.5)
    for x, z, r in ((-.32, -.05, .24), (.0, .06, .34), (.32, -.05, .25), (-.12, -.14, .24), (.16, -.14, .24)):
        K.prim("ico_sphere", "c0", cm, CL, loc=(x, 0, z), scale=(r, r * .8, r), subdivisions=4)
    ce = Z5.eyes(CL, .075, .11, -.27, .06)
    DR = [K.prim("ico_sphere", "c1", K.pbr("tea", (.35, .7, 1), .05, coat=1.), CL, subdivisions=3, radius=.028) for _ in range(5)]
    SN = K.empty("sn", (-.75, .55, 0))                          # a snowman with an alibi
    for z, r in ((.33, .36), (.84, .27), (1.24, .20)):
        K.prim("ico_sphere", "s0", snowm(), SN, loc=(0, 0, z), subdivisions=5, radius=r)
    ne = Z5.eyes(SN, .045, .075, -.17, 1.30)
    K.prim("cone", "s1", K.pbr("crt", (1, .32, .02), .6), SN, loc=(0, -.28, 1.22), rot=(PI / 2, 0, 0), radius1=.035, radius2=0, depth=.24)
    for q in (-1, 1):
        K.tube("s2", [(q * .22, 0, .92), (q * .42, -.05, 1.12), (q * .50, -.05, 1.36)], .016, oak(), SN)
        K.tube("s2", [(q * .44, -.05, 1.18), (q * .52, -.05, 1.20), (q * .60, -.05, 1.24)], .010, oak(), SN)
    SF = V.sunflower((.25, .60, 0), 1.0)[0]
    b = V.burghi(False)
    MO = K.empty("mo", (0, 0, 0))                               # the real one
    m = K.terrain("mt", TB.painted("mtm"), (2.2, 2.2), 90, lambda x, y: max(0, .95 * (1 - math.hypot(x, y) / 1.05)) if math.hypot(x, y) > .28 else .95 * (1 - .28 / 1.05) - .12)
    TB.paint(m, lambda c, n: TB.mix(TB.JUNGLE, TB.ROCK, seg(c.z, .25, .6)))
    m.parent = MO
    mm = Z5.eyes(MO, .075, .115, -.66, .48)
    WM = K.prim("torus", "wm", K.pbr("gmo", (.22, .01, .015), .4), MO, loc=(0, -.80, .27), rot=(PI / 2, 0, 0), major_radius=.035, minor_radius=.018)
    PF = [K.prim("ico_sphere", "pf", K.pbr("pfm", (.55, .50, .48), 1., alpha=.7), MO, subdivisions=3, radius=.09) for _ in range(4)]
    LM = K.light("SPOT", (-1, -3.4, 3.6), 520, (1, .92, .74), .3, (-1.3, .6, .8), angle=52)
    K.light("AREA", (3, -3, 3), 130, (.6, .75, 1), 2, (0, 0, 1))
    K.light("AREA", (1.7, 4.0, 3.2), 200, (1, .9, .7), 1.4, (1.7, 2.2, 1.6))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        Z5.look(se, .8, .1, .085, lt - .9)
        for e, p in se:
            e.scale.z *= .7
        SU.rotation_euler = (0, .05 * s, 0)
        CL.location.z = 1.15 + .05 * math.sin(lt * 2)
        Z5.look(ce, .6, -.4, .075, lt - 1.3, .4)
        for i, d in enumerate(DR):
            p = (lt * 1.1 + i / 5) % 1
            d.location = ((-.12 if i % 2 else .10), -.30, .0 - 1.0 * p * p)
        SN.rotation_euler = (0, .03 * math.sin(lt * 9), 0)
        Z5.look(ne, .7 * math.sin(lt * 4), .1, .045, lt - .6, .5)
        SF.rotation_euler = (0, .06 * math.sin(lt * 2.3), 0)
        x = lerp(.55, 2.75, u)
        MO.location = (x, 2.1, 1.18 + .06 * abs(math.sin(lt * 5)))
        MO.rotation_euler = (0, .06 * math.sin(lt * 5), 0)
        Z5.look(mm, -.4 + .8 * (lt % 1.2 > .6), .8, .075, lt - 1.1)
        for i, p_ in enumerate(PF):
            q = (lt * .9 + i / 4) % 1
            p_.location, p_.scale = (-.35 * q, 0, .72 + .55 * q), (.4 + 1.2 * q * (1 - .4 * q),) * 3
        place(b, lerp(-2.9, -.9, ease(u)), -.75, 0, PI - .55 + .25 * s)
        b.rotation_euler.y = .05 * s
        C.act(t, T.amp(t, "B"), look=(.2, .1), wide=.2, brow=-.6, tilt=.06, arms=(.6, 1.6), blink=lt - .8)
        cam((lerp(-1.6, .35, ease(u)), lerp(-4.4, -5.0, u), lerp(1.0, 1.6, u)), (lerp(-.95, -.55, u), .4, lerp(1.05, 1.18, u)), 27, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_shrug(S, T):
    """Three guests, three shrugs."""
    H = V.Hall(21)
    A = [V.Guest("doctor", (-1.05, .35, 0), .25), V.Guest("mary", (0, .10, 0), 0), V.Guest("poet", (1.05, .35, 0), -.25)]
    cn = [V.candle((x, -.65, 0), .16) for x in (-.55, .55)]
    warm(.8)
    K.light("AREA", (0, -2.6, .4), 45, (1, .62, .32), .8, (0, 0, 1.1))

    def anim(t, lt, u):
        H.move(t, (.9,))
        for i, g in enumerate(A):
            k = ease(seg(lt, .10 + .14 * i, .36 + .14 * i))
            s = .02 * math.sin(lt * 3 + i)
            g.pose(t, look=((i - 1) * -.7 * math.sin(lt * 2.4), .15), brow=.9 * k, smile=-.35, wide=.3, roll=(i - 1) * .14 * k, blink=(lt - .8 - .2 * i), hands=[(lerp(-.20, -.44, k), -.26, lerp(.85, 1.08, k) + s), (lerp(.20, .44, k), -.26, lerp(.85, 1.08, k) + s)])
            g.R.location.z = .035 * k * (1 - ease(seg(lt, .9, 1.3)))
        for c in cn:
            V.flick(c, t)
        cam((lerp(1.5, -.3, ease(u)), lerp(-3.0, -3.7, u), lerp(.65, 1.15, u)), (0, .1, lerp(.95, 1.0, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def scholar(loc, rot, col, s=1.35):
    """A learned person: a white wig with rolls, round glasses, great certainty."""
    F = TB.Farmer(loc, rot, col, s, False)
    wg, go = K.pbr("wig", (.88, .86, .80), .9, sss=.3, bump=.6, bscale=30), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("ico_sphere", "g0", wg, F.H, loc=(0, .035, .22), scale=(.185, .165, .165), subdivisions=5)
    for q in (-1, 1):
        for k in range(3):
            K.prim("cylinder", "g1", wg, F.H, loc=(q * .19, .0 + .01 * k, .20 - .068 * k), rot=(PI / 2, 0, 0), radius=.036, depth=.15, vertices=24, bevel=.012)
        K.prim("torus", "g2", go, F.H, loc=(q * .058, -.175, .185), rot=(PI / 2, 0, 0), major_radius=.052, minor_radius=.006, major_segments=36)
    return F


def s_wigs(S, T):
    """The academy in session. Everybody is sure that it was somebody else."""
    K.world((.02, .018, .03), 1)
    K.prim("cylinder", "fl", K.pbr("hfl", (.20, .085, .035), .28, coat=.6, bump=.25, bscale=4, col2=(.13, .05, .022), cscale=1.5), None, loc=(0, 0, -.05), radius=6, depth=.1, vertices=80)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    r = random.Random(4)
    BX = {}                                                  # a round library, one mesh for each colour
    def box(m, a, R, x, z, sx, sy, sz, y=0.):
        v, f = BX.setdefault(m, ([], []))
        n0 = len(v)
        ux, uy = Vector((-math.sin(a), math.cos(a), 0)), Vector((math.cos(a), math.sin(a), 0))
        for i in range(8):
            v.append(uy * (R - y + sy * (1 if i & 2 else -1)) + ux * (x + sx * (1 if i & 1 else -1)) + Vector((0, 0, z + sz * (1 if i & 4 else -1))))
        f += [tuple(n0 + k for k in q) for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    CO = ((.42, .05, .04), (.05, .18, .30), (.08, .26, .14), (.52, .34, .08), (.26, .08, .22))
    for i in range(22):
        a = lerp(-.25, PI + .25, i / 21)
        for j in range(5):
            box("w", a, 4.0, 0, .3 + .62 * j, .31, .15, .025)
            x = -.27
            while x < .24:
                w = r.uniform(.022, .042)
                h = r.uniform(.17, .25)
                box(r.randrange(5), a, 4.0, x + w, .33 + .62 * j + h, w * .92, .10, h, .02)
                x += 2 * w
        box("w", a, 4.0, .30, 1.6, .02, .16, 1.6)
    for m, (v, f) in BX.items():
        K.mesh("bx", v, f, wd if m == "w" else K.pbr("bk%d" % m, CO[m], .6), smooth=False)
    n = 5
    FS = []
    for i in range(n):
        a = lerp(-.12, PI + .12, i / 4)
        FS.append((scholar((1.25 * math.cos(a), 1.25 * math.sin(a), 0), a - PI / 2, ((.30, .04, .06), (.04, .16, .32), (.06, .24, .14), (.40, .22, .05), (.22, .06, .22))[i]), a, i))
    b = V.burghi(False)
    G = earth(.30)
    G.location = (0, 0, 2.15)
    K.light("AREA", (0, 0, 4.4), 230, (1, .74, .44), 1.0, (0, 0, 0))
    K.light("AREA", (-3, -4, 3), 170, (1, .80, .6), 1.4, (0, 0, .8))
    K.light("AREA", (3, -3, 2), 80, (.5, .7, 1), 1.6, (0, 0, .8))

    def anim(t, lt, u):
        for F, a, i in FS:
            q = 1 if (lt + .15 * i) % 1.5 < .85 else -1            # to the left... no, to the right
            F.pose(t, look=(.8 * q, .1), wide=.4, mouth=.5 + .5 * math.sin(lt * 11 + i * 2), arms=(1.45, .2) if q < 0 else (.2, 1.45), yaw=.7 * q, hop=.04 * abs(math.sin(lt * 9 + i)), blink=(lt + .5 * i) % 2.1)
            F.arms[0 if q < 0 else 1][1].rotation_euler.z = q * 1.1
        place(b, 0, -.35, 0, .9 * math.sin(lt * 2.4))
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 5), .1), wide=.6, brow=-.4, tilt=.08, arms=(.8, .8), blink=lt - .7)
        G.rotation_euler.z = lt
        cam((3.7 * math.cos(-PI / 2 + lerp(-.35, .25, ease(u))), 3.7 * math.sin(-PI / 2 + lerp(-.35, .25, ease(u))) - .3, lerp(1.5, 2.3, u)), (0, 0, lerp(1.05, .95, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_far(S, T):
    """The question lives on this side of the world, and the answer on the other."""
    space(110)
    P = K.empty("pl")
    g = K.prim("uv_sphere", "p0", TB.painted("plm", .8, .5, 4), P, scale=(1.5,) * 3, segments=160, ring_count=100)
    for w in g.data.vertices:
        n = K.fbm(w.co.x * 1.6 + 4, w.co.y * 1.6, w.co.z * 1.6, 4)
        w.co *= 1 + .035 * max(0, n)
    TB.paint(g, lambda c, n: TB.mix((.01, .10, .26), TB.mix(TB.GREEN, (.55, .62, .60), seg(abs(c.z), .7, .95)), seg(K.fbm(c.x * 1.6 + 4, c.y * 1.6, c.z * 1.6, 4), -.02, .04)))
    def on(a, h=1.50):                                       # a place on the front rim, a = angle from the top
        E = K.empty("on", (h * math.sin(a), 0, h * math.cos(a)), P)
        E.rotation_euler.y = a
        return E
    A = on(-.85)
    F = scholar((0, 0, .03), 0, (.04, .16, .32), .62)
    F.E.parent = A
    F.E.rotation_euler.z = PI / 2 - .5
    TS = K.empty("ts", (.07, -.10, .40), F.E)
    for i, (rr, l) in enumerate(((.030, .28), (.040, .26), (.050, .28))):
        K.prim("cylinder", "t%d" % i, K.pbr("gol", (1, .66, .22), .22, 1.), TS, loc=(0, -.28 - .22 * i, 0), rot=(PI / 2, 0, 0), radius=rr, depth=l, vertices=36, bevel=.005)
    H = V.farm((0, 0, 0), .30, .3)
    B2 = on(-1.30)
    H.parent = B2
    M = on(1.15, 1.42)
    m = K.terrain("mt", TB.painted("mtm"), (1.5, 1.5), 90, lambda x, y: max(0, .62 * (1 - math.hypot(x, y) / .72)) if math.hypot(x, y) > .24 else .62 * (1 - .24 / .72) - .10)
    TB.paint(m, lambda c, n: TB.mix(TB.JUNGLE, TB.ROCK, seg(c.z, .14, .36)))
    m.parent = M
    mm = Z5.eyes(M, .055, .085, -.40, .30)
    HD = K.tube("wv", [(.30, -.20, .18), (.46, -.26, .28), (.52, -.26, .46)], .035, TB.painted("mtm"), M)
    PF = [K.prim("ico_sphere", "pf", K.pbr("pfm", (.55, .50, .48), 1., alpha=.7), M, subdivisions=3, radius=.10) for _ in range(6)]
    K.light("AREA", (0, -5, 1.5), 170, (1, .92, .8), 2, (0, 0, .4))

    def anim(t, lt, u):
        P.rotation_euler = (.12, lerp(-.10, .10, ease(u)), 0)
        F.pose(t, look=(.3, .1), wide=.4, mouth=.2, arms=(1.3, 1.5), yaw=.1, blink=lt - 1.)
        F.E.rotation_euler.z = PI / 2 - .5 + .5 * math.sin(lt * 2.0)
        Z5.look(mm, -.8, .5, .055, lt - .8)
        HD.rotation_euler = (0, .25 * math.sin(lt * 7), 0)
        for i, o in enumerate(PF):
            q = (lt * .7 + i / 6) % 1
            o.location, o.scale = (.10 * math.sin(q * 5 + i), 0, .42 + .75 * q), (.35 + 1.3 * q * (1 - .4 * q),) * 3
        cam((lerp(-1.6, 1.4, ease(u)), lerp(-5.4, -6.0, u), lerp(.4, 1.3, u)), (.05, 0, .42), 29, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_riddle(S, T):
    """A village inside a glass question mark. The robot knocks from the inside."""
    K.world((.006, .012, .035), 1)
    Q.dusk(top=(.015, .03, .10), mid=(.05, .10, .24), low=(.20, .16, .30), sun=None, k=.9)
    V.snowfield(71)
    gl = K.pbr("rgl", (.62, .85, 1), .03, coat=1., alpha=.16, emit=(.35, .7, 1), es=.10)
    rim = K.pbr("rrm", (.55, .85, 1), .15, emit=(.35, .75, 1), es=1.1)
    # the Arabic mark: the hook opens to the right
    pts = [(.62, 0, 3.05), (.44, 0, 3.52), (-.02, 0, 3.72), (-.50, 0, 3.52), (-.66, 0, 3.05), (-.44, 0, 2.66), (-.10, 0, 2.38), (0, 0, 1.98)]
    K.tube("h0", pts, .20, gl, None, taper=(.9, 1, 1, 1, 1, 1, .95, .8))
    K.tube("h1", pts, .035, rim, None, taper=(.3, 1, 1, 1, 1, 1, 1, .3))
    BL = K.prim("uv_sphere", "b0", gl, None, loc=(0, 0, .88), scale=(.90,) * 3, segments=100, ring_count=70)
    K.prim("torus", "b1", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(0, 0, .16), major_radius=.56, minor_radius=.07, major_segments=80)
    fl = K.prim("cylinder", "b2", snowm(), None, loc=(0, 0, .27), radius=.66, depth=.12, vertices=70, bevel=.03)
    fm = V.farm((.36, .34, .32), .20, -.35)
    for i, (x, y, h) in enumerate(((-.44, .30, .42), (-.24, .46, .50), (.02, .50, .36), (.56, .02, .32))):
        for k in range(3):
            K.prim("cone", "tr", K.pbr("trg", (.03, .20, .12), .9), None, loc=(x, y, .33 + h * (.25 + .27 * k)), radius1=.13 - .033 * k, radius2=.01, depth=h * .42, vertices=20)
        snowcap(None, (x, y, .33 + h * .95), (.035, .035, .04), i)
    b = V.burghi()
    b.scale = (.46,) * 3
    r = random.Random(3)
    FL = [(K.prim("ico_sphere", "fl", snowm(), None, subdivisions=2, radius=.012), r.uniform(0, 2 * PI), r.uniform(.05, .72), r.random(), r.uniform(.3, .8)) for _ in range(110)]
    CU = [(K.prim("ico_sphere", "cu", K.pbr("cud", (.75, .82, .92), 1., alpha=.4), None, subdivisions=3, radius=.10), i / 26) for i in range(26)]
    F = flakes(200, 72)
    K.light("AREA", (-2.6, -3.4, 3), 190, (.7, .85, 1), 1.6, (0, 0, 1.2))
    K.light("AREA", (2.6, 2.6, 3), 260, (1, .55, .75), 1.6, (0, 0, 1.6))
    K.light("POINT", (.1, -.2, 1.45), 10, (1, .75, .45), .1)

    def anim(t, lt, u):
        kn = abs(math.sin(lt * 6)) * (lt % 1.6 < .8)
        place(b, -.10, -.22, .33, .10 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.1, -.05), wide=.6, brow=-.7, tilt=.08 * math.sin(lt * 2), arms=(1.2 + .5 * kn, 1.6 - .4 * kn), blink=lt - .9)
        for o, a, d, p, v in FL:
            q = (p + lt * .22 * v) % 1
            z = lerp(1.62, .34, q)
            m = math.sqrt(max(.02, .80 ** 2 - (z - .88) ** 2))
            o.location = (min(d, m) * math.cos(a + lt * v), min(d, m) * math.sin(a + lt * v), z)
        P = [Vector(p) for p in pts]
        for o, p in CU:
            q = (p + lt * .10) % 1 * (len(P) - 1.001)
            i = int(q)
            o.location = P[i].lerp(P[i + 1], q % 1) + Vector((.03 * math.sin(9 * p + lt), .05 * math.cos(7 * p + lt), 0))
            o.scale = (.7 + .4 * math.sin(20 * p),) * 3
        snowfall(F, t, .3, .15)
        cam((lerp(-1.5, .7, ease(u)), lerp(-3.2, -7.8, ease(u)), lerp(.7, 1.6, u)), (0, 0, lerp(1.0, 2.05, ease(u))), 27, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_threads(S, T):
    """A hundred years of red wool."""
    K.world((.012, .010, .016), 1)
    ck = K.pbr("crk", (.46, .27, .12), .95, bump=1., bscale=40, col2=(.34, .19, .08), cscale=9)
    K.prim("cube", "b0", ck, None, loc=(0, 1.0, 1.75), scale=(2.55, .05, 1.42), size=2)
    for x, z, a, c in ((-2.6, 1.75, .07, 1.52), (2.6, 1.75, .07, 1.52), (0, .28, 2.66, .07), (0, 3.22, 2.66, .07)):
        K.prim("cube", "b1", oak(), None, loc=(x, .97, z), scale=(a, .09, c), bevel=.02, size=2)
    K.prim("cube", "b2", K.pbr("lwl2", (.10, .16, .20), .9, bump=.3, bscale=20), None, loc=(0, 1.3, 2), scale=(7, .05, 3), size=2)
    K.prim("cube", "b3", K.pbr("hfl", (.20, .085, .035), .28, coat=.6, bump=.25, bscale=4, col2=(.13, .05, .022), cscale=1.5), None, loc=(0, -1, -.05), scale=(7, 4, .05), size=2)
    pp, rd = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), K.pbr("wol", (.85, .02, .03), .8, bump=.6, bscale=60)
    spots = [(-1.95, 2.60), (-.75, 2.75), (.75, 2.70), (1.95, 2.45), (-2.0, 1.15), (1.95, 1.05), (-.95, .85), (.95, .80)]
    cen = Vector((0, .84, 1.72))
    CD = []
    for i, (x, z) in enumerate(spots):
        E = K.empty("cd", (x, .92, z))
        E.rotation_euler.y = .12 * math.sin(i * 2.4)
        K.prim("cube", "c0", pp, E, scale=(.38, .008, .30), size=2)
        CD.append(E)
    # each card holds one small clue
    s0 = redsun((0, -.05, 0), .17, True, .8)
    s0.parent = CD[0]
    ic = K.empty("sn", (0, -.03, 0), CD[1])
    for k in range(6):
        a = PI / 3 * k
        K.prim("cube", "i0", K.pbr("icb", (.25, .60, .90), .3, coat=.5), ic, loc=(.10 * math.cos(a), 0, .10 * math.sin(a)), rot=(0, -a, 0), scale=(.10, .015, .012), size=2)
        for q in (-1, 1):
            K.prim("cube", "i1", K.pbr("icb", (.25, .60, .90), .3, coat=.5), ic, loc=(.14 * math.cos(a) + .025 * math.cos(a + q * 1.1), 0, .14 * math.sin(a) + .025 * math.sin(a + q * 1.1)), rot=(0, -a - q * .9, 0), scale=(.032, .012, .009), size=2)
    um = CD[2]
    for k in range(9):
        K.tube("r0", [(-.24 + .06 * k, -.03, .20), (-.26 + .06 * k, -.03, .02), (-.28 + .06 * k, -.03, -.18)], .008, K.pbr("rnb", (.05, .25, .60), .3), um)
    wheat = CD[3]
    K.tube("w0", [(-.02, -.03, -.24), (0, -.03, 0), (.03, -.03, .10)], .010, K.pbr("wht", (.36, .24, .10), .9), wheat)
    for k in range(9):
        K.prim("ico_sphere", "w1", K.pbr("whh", (.44, .28, .10), .9), wheat, loc=(.03 + (.03 if k % 2 else -.03), -.04, .02 + .022 * k), rot=(0, .5 if k % 2 else -.5, 0), scale=(.018, .018, .04), subdivisions=2)
    B = K.empty("bw", (0, -.03, -.02), CD[4])                    # the machine
    for x in (-.13, .13):
        K.prim("torus", "k0", oak(), B, loc=(x, 0, -.05), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.012, major_segments=40)
    K.tube("k1", [(-.13, 0, -.05), (-.05, 0, .09), (.08, 0, .09), (.13, 0, -.05)], .012, oak(), B)
    CN = CD[5]                                                 # a cannon that answered nobody
    K.prim("cylinder", "n0", K.pbr("bir", (.06, .05, .05), .35, .9), CN, loc=(.02, -.06, .02), rot=(0, 1.1, 0), radius=.055, depth=.36, vertices=30, bevel=.012)
    K.prim("torus", "n1", oak(), CN, loc=(-.03, -.12, -.09), rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.018, major_segments=30)
    V.lathe("p0", [(.0, -.20), (.10, -.20), (.12, -.06), (.05, .02), (.05, .10), (0, .10)], K.pbr("ink", (.01, .012, .05), .15, coat=1.), CD[6], n=30, sy=.4).location = (0, -.05, 0)   # Mary's ink
    K.tube("p1", [(.0, -.06, .05), (.08, -.07, .16), (.16, -.08, .24)], .012, pp, CD[6], taper=(.4, 1.6, .3))
    SH = CD[7]
    K.prim("ico_sphere", "s0", oak(), SH, loc=(0, -.05, -.10), scale=(.20, .05, .07), subdivisions=4)
    for x, h in ((-.07, .20), (.07, .26)):
        K.prim("cube", "s1", pp, SH, loc=(x, -.05, .08), scale=(.055, .008, h / 2), size=2)
    ME = K.empty("me", (0, .72, 1.40))                           # and in the middle...
    m = K.terrain("mt", TB.painted("mtm"), (1.5, 1.5), 90, lambda x, y: max(0, .80 * (1 - math.hypot(x, y) / .62)) if math.hypot(x, y) > .20 else .80 * (1 - .20 / .62) - .10)
    TB.paint(m, lambda c, n: TB.mix(TB.JUNGLE, TB.ROCK, seg(c.z, .2, .45)))
    m.parent = ME
    m.scale = (1, .45, 1)
    me = Z5.eyes(ME, .060, .09, -.22, .36)
    TH = []
    for i, (x, z) in enumerate(spots):
        K.prim("uv_sphere", "pn", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(x, .86, z + .24), scale=(.035,) * 3)
        a, c = Vector((x, .84, z + .24)), cen + Vector((.10 * math.cos(i * .8), -.02, .10 * math.sin(i * .8) + .16))
        o = K.mesh("th", [(0, 0, 0)] * (24 * 8), [(j * 8 + q, j * 8 + (q + 1) % 8, (j + 1) * 8 + (q + 1) % 8, (j + 1) * 8 + q) for j in range(23) for q in range(8)], rd)
        TH.append((o, a, c, i))
    F = scholar((-1.55, -.35, 0), PI - .75, (.45, .10, .08), 1.25)    # the one who pulled the last thread
    z, sc, A = V.ziad((1.55, -.35, 0), -.75)
    K.light("SPOT", (0, -3.6, 4.2), 1700, (1, .84, .58), .4, (0, 1, 1.7), angle=60)
    K.light("AREA", (-3, -3.4, 1.8), 190, (.6, .75, 1), 1.6, (0, 0, 1.2))
    LM = K.light("POINT", (0, .25, 1.75), 0, (1, .32, .08), .15)

    def anim(t, lt, u):
        W = T.we(5) - T.w(5) + .3
        for o, a, c, i in TH:
            k = ease(seg(lt, .15 + .22 * i, .55 + .22 * i))
            for j in range(24):
                q = j / 23 * k
                p = a.lerp(c, q)
                p.z -= .16 * math.sin(PI * q) * (1.4 - k)
                p.y -= .05 * math.sin(PI * q)
                for w in range(8):
                    b_ = 2 * PI * w / 8
                    o.data.vertices[j * 8 + w].co = p + Vector((.012 * math.cos(b_), .012 * math.sin(b_), .012 * math.sin(b_ + 1)))
            o.data.update()
        g = ease(seg(lt, 2.1, 2.5))
        ME.scale = (max(.001, g * (1 + .12 * math.sin(lt * 18) * math.exp(-4 * max(0, lt - 2.4)))),) * 3
        Z5.look(me, .8 * math.sin(lt * 5), -.1, .060, lt - 3.1, .6)
        LM.data.energy = 26 * g
        F.pose(t, look=(0, .4), arms=(1.1, 2.3 + .15 * math.sin(lt * 5)), yaw=.2, nod=-.1, turn=.1 * math.sin(lt * 2))
        hands(z, HANG, ((.36, -.30, 1.0, .1, .5), (-.52, -.10, 1.50, .4, .2)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.3, lids=0, jaw=T.amp(t, "Z"), yaw=-.25, pitch=.0, blink=lt - 1.)
        sc.rotation_euler = (.05, .1 * math.sin(lt * 2), 0)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.4, -4.4, u), lerp(1.2, 1.75, u)), (lerp(-.35, .05, u), .5, lerp(1.70, 1.62, u)), 26, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_letter(S, T):
    """The post arrives. The spider has been waiting longer."""
    P = Porch(47)
    b = V.burghi()
    LT = K.empty("lt")
    K.prim("cube", "l0", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), LT, scale=(.20, .008, .13), size=2)
    for q in (-1, 1):
        K.tube("l1", [(q * .19, -.012, .12), (q * .09, -.012, .05), (0, -.012, -.01)], .005, K.pbr("bxw", (.50, .26, .10), .65), LT)
    K.prim("cylinder", "l2", K.pbr("wax", (.70, .02, .03), .3, coat=.8), LT, loc=(0, -.016, -.01), rot=(PI / 2, 0, 0), radius=.036, depth=.014, vertices=24, bevel=.004)
    wb = K.pbr("web", (.85, .88, .92), .6, alpha=.75, emit=(.7, .8, 1), es=.12)
    for x0, z0, q in ((-.74, 2.40, 1), (.74, 2.40, -1)):         # a century of webs on the door
        rays = [(q * .95 * math.cos(a), -.95 * math.sin(a)) for a in (0.02, .42, .82, 1.2, 1.55)]
        for x, z in rays:
            K.tube("w0", [(x0, -.10, z0), (x0 + x * .5, -.13, z0 + z * .5 - .01), (x0 + x, -.09, z0 + z)], .0035, wb)
        for k in range(1, 7):
            K.tube("w1", [(x0 + x * k / 7, -.10 - .02 * math.sin(PI * k / 7), z0 + z * k / 7) for x, z in rays], .0028, wb)
    iv = K.pbr("ivy", (.03, .16, .05), .6, sss=.2)
    r = random.Random(7)
    for i in range(170):
        q, k = r.choice((-1, 1)), r.random()
        x = q * (.98 + .55 * r.random() * (1 - .4 * k))
        K.prim("ico_sphere", "iv", iv, None, loc=(x, -.10 - .04 * r.random(), 2.7 * k), rot=(r.uniform(-.6, .6), r.uniform(-1, 1), r.uniform(-.6, .6)), scale=(.075, .016, .060), subdivisions=2)
    SP = K.empty("sp")
    bk = K.pbr("spb", (.05, .03, .06), .5, coat=.4)
    K.prim("ico_sphere", "s0", bk, SP, scale=(.075, .07, .085), subdivisions=4)
    se = Z5.eyes(SP, .026, .034, -.055, .03)
    for q in (-1, 1):
        for k in range(4):
            K.tube("s1", [(q * .05, 0, .02 - .02 * k), (q * .13, -.02, .07 - .035 * k), (q * .17, -.03, -.03 - .035 * k)], .007, bk, SP)
    TH = K.prim("cylinder", "s2", wb, None, radius=.003, depth=1, vertices=8)
    K.light("AREA", (-2.4, -3.6, 2.8), 210, (.72, .84, 1), 1.4, (0, 0, 1.2))
    K.light("AREA", (2.4, -3.2, 1.2), 70, (1, .75, .5), 1., (0, 0, 1.2))

    def anim(t, lt, u):
        P.move(t, lt, 0., ())
        P.ring.rotation_euler.x = 0
        s = math.sin(lt * 3)
        place(b, -.42, -1.05, -.10, .35 + .1 * s)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.5, brow=-.6, tilt=.10, arms=(.9, 1.7), blink=lt - .8)
        LT.location, LT.rotation_euler = (.20, -1.38, 1.18 + .03 * s), (.10, .10 * s, .15)
        z = lerp(1.95, 1.50, ease(seg(lt, .2, 1.4))) + .02 * s
        SP.location = (.34, -.42, z)
        SP.rotation_euler = (0, 0, .3 * s - .3)
        Z5.look(se, -.6, -.4, .026, lt - 1.2, .4)
        TH.location, TH.scale = (.34, -.42, (z + 2.42) / 2), (1, 1, 2.42 - z)
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.7, -4.0, u), lerp(.9, 1.35, u)), (0, -.3, lerp(1.22, 1.28, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


class Penguin:
    N = 0

    def __init__(self, loc, rot=0., s=1.):
        E = self.E = K.empty("pen", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        B = self.B = K.empty("pb", (0, 0, 0), E)
        bk, wh, og = K.pbr("pbk", (.02, .025, .05), .45, coat=.4), K.pbr("pwh", (.95, .95, .92), .7, sss=.3), K.pbr("bkk", (1, .50, .04), .5)
        K.prim("ico_sphere", "p0", bk, B, loc=(0, 0, .42), scale=(.24, .22, .38), subdivisions=5)
        K.prim("ico_sphere", "p1", wh, B, loc=(0, -.06, .38), scale=(.19, .19, .31), subdivisions=5)
        H = self.H = K.empty("ph", (0, 0, .82), B)
        K.prim("ico_sphere", "p2", bk, H, scale=(.165, .165, .16), subdivisions=5)
        for q in (-1, 1):
            K.prim("ico_sphere", "p3", wh, H, loc=(q * .055, -.055, .01), scale=(.085, .115, .10), subdivisions=4)
            K.prim("ico_sphere", "p4", K.pbr("pgl", (1, .62, .10), .6), H, loc=(q * .115, -.02, -.09), scale=(.05, .09, .06), subdivisions=4)
        K.prim("cone", "p5", og, H, loc=(0, -.20, -.02), rot=(PI / 2, 0, 0), radius1=.042, radius2=.005, depth=.14)
        self.eyes = Z5.eyes(H, .034, .060, -.145, .035)
        self.w = []
        for q in (-1, 1):
            A = K.empty("pw", (q * .20, 0, .60), B)
            K.prim("ico_sphere", "p6", bk, A, loc=(q * .035, 0, -.17), scale=(.035, .09, .20), subdivisions=4)
            self.w.append((q, A))
            K.prim("ico_sphere", "p7", og, E, loc=(q * .10, -.09, .03), scale=(.085, .13, .03), subdivisions=3)

    def pose(self, t, look=(0, 0), wide=0., arms=(.2, .2), roll=0., yaw=0., nod=0., hop=0., blink=9.):
        self.B.rotation_euler, self.B.location.z = (0, roll, 0), hop
        self.H.rotation_euler = (nod, -roll * .7, yaw)
        Z5.look(self.eyes, look[0], look[1], .034, blink, wide)
        for (q, A), a in zip(self.w, arms):
            A.rotation_euler = (0, -q * a, 0)


def icecube(par, s=1., name="ic"):
    """The witness: a block of old ice with a face and a few bubbles."""
    E = K.empty(name, (0, 0, 0), par)
    E.scale = (s,) * 3
    o = K.prim("cube", "i0", icem(.50), E, loc=(0, 0, .45), scale=(.42, .36, .45), bevel=.09, size=2)
    K.prim("cube", "i1", K.pbr("icn", (.70, .90, 1), .3, sss=.4, alpha=.55), E, loc=(0, .02, .43), scale=(.32, .26, .34), bevel=.10, size=2)
    r = random.Random(3)
    for i in range(26):
        K.prim("ico_sphere", "i2", K.pbr("icd", (.97, 1, 1), .05, coat=1., alpha=.7), E, loc=(r.uniform(-.34, .34), r.uniform(-.30, -.10), r.uniform(.10, .80)), subdivisions=3, radius=r.uniform(.010, .030))
    e = Z5.eyes(E, .085, .135, -.36, .56)
    m = K.prim("uv_sphere", "i3", K.pbr("icq", (.02, .10, .25), .3), E, loc=(0, -.37, .30), scale=(.07, .02, .03), segments=30, ring_count=20)
    br = [K.tube("i4", [(q * .06, -.40, .72), (q * .14, -.41, .75), (q * .21, -.39, .71)], .016, K.pbr("icq", (.02, .10, .25), .3), E) for q in (-1, 1)]
    return E, e, m, br


def s_penguins(S, T):
    """The witness takes the ice road, on a red cushion, with its own guard."""
    Q.dusk(top=(.02, .08, .24), mid=(.18, .36, .56), low=(.95, .62, .56), sun=None, k=1.)
    V.snowfield(73)
    im = icem(.92, "ibg")
    r = random.Random(8)
    for i in range(11):                                      # icebergs
        x = -9 + 1.8 * i
        o = K.prim("ico_sphere", "bg", K.pbr("ibw", (.62, .84, .96), .35, coat=.6, sss=.3, bump=.4, bscale=2), None, loc=(x, 9 + r.uniform(-1, 2), .2), scale=(r.uniform(.8, 1.5), .9, r.uniform(1.0, 2.6)), subdivisions=2)
        for w in o.data.vertices:
            w.co *= 1 + r.uniform(-.18, .18)
        for f in o.data.polygons:
            f.use_smooth = False
    ST = K.empty("st")
    for y in (-.30, .30):
        K.prim("cylinder", "s0", oak(), ST, loc=(0, y, .50), rot=(0, PI / 2, 0), radius=.028, depth=2.5, vertices=16)
    K.prim("cube", "s1", K.pbr("vlv", (.36, .01, .04), .9, sss=.1, bump=.3, bscale=60), ST, loc=(0, 0, .56), scale=(.52, .40, .07), bevel=.06, size=2)
    for x in (-.48, .48):
        for y in (-.36, .36):
            K.prim("uv_sphere", "s2", K.pbr("gol", (1, .66, .22), .22, 1.), ST, loc=(x, y, .56), scale=(.045,) * 3)
    E, e, m, br = icecube(ST, .80)
    E.location.z = .62
    PG = [(Penguin((-1.05, 0, 0), PI / 2, 1.05), 0), (Penguin((1.05, 0, 0), PI / 2, 1.05), 1), (Penguin((2.1, .1, 0), PI / 2, .9), 2)]
    FG = K.empty("fg", (.0, -.10, .42), PG[2][0].E)
    K.prim("cylinder", "f0", oak(), FG, loc=(0, -.10, .35), radius=.016, depth=1.5, vertices=12)
    fl = K.mesh("f1", [(0, 0, 0)] * (13 * 6), [(j * 13 + i, j * 13 + i + 1, (j + 1) * 13 + i + 1, (j + 1) * 13 + i) for j in range(5) for i in range(12)], K.pbr("flg", (.10, .45, .75), .8, sss=.3), FG)
    LT_ = [Penguin((x, y, 0), -.2 * x, .55) for x, y in ((-1.9, 2.0), (-.4, 2.3), (1.2, 2.1))]
    F = flakes(160, 74)
    V.snowlight(1.1, (0, 0, .8))
    K.light("AREA", (2.5, 3.5, 3), 240, (1, .60, .50), 1.6, (0, 0, .8))

    def anim(t, lt, u):
        v = lerp(-.9, .45, u)
        s = math.sin(lt * 6)
        ST.location, ST.rotation_euler = (v, 0, .03 * abs(s)), (.05 * s, .02 * s, 0)
        for p, i in PG:
            p.E.location.x = v + (-1.12, 1.12, 2.15)[i]
            p.pose(t, look=(.2, .1), arms=(.5, .5), roll=.13 * math.sin(lt * 6 + i * PI), yaw=-.45 * (i < 2), blink=(lt + .7 * i) % 2.2, hop=.02 * abs(math.cos(lt * 6)))
        for i, p in enumerate(LT_):
            p.pose(t, look=(0, .3), wide=.6, arms=(1.8 + .4 * math.sin(lt * 12 + i),) * 2, hop=.12 * abs(math.sin(lt * 7 + i)), blink=(lt + .3 * i) % 1.9)
        for j in range(6):
            for i in range(13):
                fl.data.vertices[j * 13 + i].co = (.05 * math.sin(i * .7 - lt * 8) * i / 12, -.10 + .045 * i, 1.08 - .07 * j)
        fl.data.update()
        E.rotation_euler = (0, .04 * s, 0)
        Z5.look(e, .5 * math.sin(lt * 1.6), .1, .085, lt - 1.2)
        for q in e:
            q[0].scale.z *= .72
        m.scale = (.06, .02, .012)
        snowfall(F, t, .5, .15)
        cam((lerp(1.6, -.6, ease(u)), lerp(-3.6, -4.2, u), lerp(.55, 1.2, u)), (.15, 0, lerp(.78, .88, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_mic(S, T):
    """An exclusive interview. The witness is melting under the lights."""
    K.world((.008, .010, .022), 1)
    Q.dusk(top=(.02, .02, .09), mid=(.10, .05, .22), low=(.34, .10, .30), sun=None, k=.8)
    K.prim("cylinder", "fl", K.pbr("stg", (.05, .04, .09), .15, coat=1.), None, loc=(0, 0, -.05), radius=3.4, depth=.1, vertices=100, bevel=.03)
    K.prim("torus", "f1", K.pbr("nen", (.3, .8, 1), .3, emit=(.2, .75, 1), es=2.), None, loc=(0, 0, .0), major_radius=3.4, minor_radius=.03, major_segments=120)
    CH = V.armchair((.80, .15, 0), -.45, (.05, .10, .34), 1.)
    E, e, m, br = icecube(None, .78)
    b = V.burghi(False)
    MC = K.empty("mc")
    K.prim("cylinder", "m0", K.pbr("bir", (.06, .05, .05), .35, .9), MC, loc=(0, 0, -.14), radius=.022, depth=.28, vertices=20)
    K.prim("uv_sphere", "m1", K.pbr("mch", (.45, .46, .50), .4, 1., bump=1., bscale=120), MC, loc=(0, 0, .04), scale=(.055, .055, .065))
    K.prim("torus", "m2", K.pbr("gol", (1, .66, .22), .22, 1.), MC, major_radius=.050, minor_radius=.010)
    dm = K.pbr("drp", (.55, .85, 1), .03, coat=1., alpha=.7)
    DR = [(K.prim("ico_sphere", "dr", dm, None, subdivisions=3, radius=.022), i / 6) for i in range(6)]
    PU = K.prim("cylinder", "pu", dm, None, loc=(.80, -.42, .006), radius=.30, depth=.010, vertices=50, bevel=.004)
    LS = []
    for i, x in enumerate((-1.5, 0, 1.5)):
        S_ = K.empty("ls", (x, 1.7, 3.1))
        V.lathe("l0", [(.05, .22), (.14, .16), (.17, -.10), (.15, -.12), (.10, .10)], K.pbr("bir", (.06, .05, .05), .35, .9), S_, n=36)
        K.prim("uv_sphere", "l1", K.pbr("lgl", (1, .8, .4), .3, emit=(1, .50, .13), es=3.), S_, loc=(0, 0, -.02), scale=(.10, .10, .06))
        LS.append(S_)
    K.light("SPOT", (0, -3.2, 3.8), 560, (1, .84, .62), .3, (.1, .1, .8), angle=48)
    K.light("AREA", (-2.8, 2, 2.4), 170, (.9, .3, .8), 1.4, (0, 0, .9))
    K.light("AREA", (2.8, 2, 2.4), 170, (.2, .7, 1), 1.4, (0, 0, .9))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        place(b, -.70, .05, 0, .62)
        C.act(t, T.amp(t, "B"), look=(.7, -.1), wide=.3, brow=-.5, tilt=.12, arms=(.7, 1.6), blink=lt - .9)
        MC.location, MC.rotation_euler = (.03, -.33, 1.06 + .02 * s), (0, .75, -.1)
        E.location, E.rotation_euler = (.80, .08, .52), (0, .03 * math.sin(lt * 14), -.40)
        E.scale = (.78 * (1 + .03 * u), .78 * (1 + .03 * u), .78 * lerp(1, .93, u))
        Z5.look(e, -.7 + 1.2 * (lt % 1.6 > 1.1), .2, .085, lt - .7, .6)
        for o in br:
            o.location.z = .03 + .01 * s
        m.scale = (.05, .02, .02 + .012 * abs(s))
        for o, p in DR:
            q = (lt * .7 + p) % 1
            h = int(p * 6)
            o.location = (.80 + (-.26 + .11 * h), -.26 + .02 * h - .10, lerp(1.10, .02, q * q))
            o.scale = (1, 1, 1 + .6 * q)
        PU.scale = (lerp(.5, 1.1, u), lerp(.4, .8, u), 1)
        for i, o in enumerate(LS):
            o.rotation_euler = (.4, .3 * math.sin(lt * 1.5 + i), 0)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.3, -3.6, u), lerp(.75, 1.25, u)), (.05, 0, lerp(.95, 1.0, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_layers(S, T):
    """Down through two centuries of snow, year after year, to somebody asleep."""
    Q.dusk(top=(.03, .10, .28), mid=(.24, .42, .58), low=(.95, .75, .60), sun=None, k=1.)
    sn = snowm()
    K.terrain("tp", sn, (24, 14), 110, lambda x, y: .10 * K.fbm(x * .5, y * .5, 1, 3) * seg(y, -.0, 1)).location = (0, 7.0, 0)
    r = random.Random(12)
    z = 0
    n = 64
    for i in range(38):                                      # the cut face of the ice, one band for every winter
        h = r.uniform(.11, .20) * lerp(1, .8, i / 25)
        q = i / 25
        c = TB.mix((.66, .84, .94), (.01, .10, .30), min(1, q * 1.35) ** .7)
        if i == 19:
            c = (.90, .36, .05)                               # one winter has the wrong colour
        elif i % 2:
            c = TB.mix(c, (.10, .42, .66), .30)
        m = K.pbr("ly%d" % i, c, .28, coat=.7, sss=.25, bump=.35, bscale=4, emit=(.9, .5, .15) if i == 19 else c, es=.35 if i == 19 else .05)
        v = []
        for zz, dy in ((z, 0), (z - h * .5, -.05), (z - h, 0)):
            for k in range(n + 1):
                x = lerp(-7, 7, k / n)
                v.append((x, dy + .05 * K.fbm(x * 1.3, i * 3.1, 0, 3), zz + .035 * K.fbm(x * .9, i * 1.3 + (zz == z) * 0, 2, 3) * (0 if i == 0 else 1)))
        K.mesh("ly", v, [(j * (n + 1) + k, (j + 1) * (n + 1) + k, (j + 1) * (n + 1) + k + 1, j * (n + 1) + k + 1) for j in range(2) for k in range(n)], m)
        if i == 19:
            zt = z - h / 2
        z -= h
    K.prim("cube", "bk", K.pbr("icb2", (.02, .16, .38), .5), None, loc=(0, .30, z / 2 - .1), scale=(9, .05, -z / 2), size=2)
    gb = K.pbr("icd", (.97, 1, 1), .05, coat=1., alpha=.7)
    for i in range(120):
        K.prim("ico_sphere", "bb", gb, None, loc=(r.uniform(-2.6, 2.6), -.07, r.uniform(z, -.4)), subdivisions=2, radius=r.uniform(.008, .026))
    CV = K.prim("ico_sphere", "cv", K.pbr("cvm", (.04, .14, .28), .4, emit=(.95, .45, .12), es=.10), None, loc=(.10, .02, zt), scale=(.62, .10, .44), subdivisions=5)
    G = Gas((.10, -.30, zt - .34), .34, (1, .80, .45), 1.5)
    NC = K.empty("nc", (0, 0, .24), G.F)                         # his night cap
    V.lathe("n0", [(.42, 0), (.44, .06), (.40, .10), (.26, .30), (.10, .46), (0, .50)], K.pbr("wol2", (.16, .30, .70), .9, bump=.8, bscale=30), NC, n=40)
    K.prim("ico_sphere", "n1", sn, NC, loc=(.10, 0, .50), subdivisions=4, radius=.10)
    z_, sc, A = V.ziad((-.62, .55, 0), .35)
    DL = K.empty("dl", (.30, -.16, 0))                           # the drill
    ir = K.pbr("dlm", (.80, .10, .05), .35, .3, coat=.6)
    K.prim("cylinder", "d0", ir, DL, loc=(0, 0, .55), radius=.10, depth=.75, vertices=40, bevel=.02)
    K.prim("cylinder", "d1", K.pbr("gol", (1, .66, .22), .22, 1.), DL, loc=(0, 0, 1.0), radius=.14, depth=.16, vertices=40, bevel=.03)
    K.tube("d2", [(-.32, 0, 1.0), (0, 0, 1.0), (.32, 0, 1.0)], .025, oak(), DL)
    RD = K.prim("cylinder", "d3", K.pbr("bir", (.06, .05, .05), .35, .9), None, radius=.045, depth=1, vertices=24)
    HX = K.tube("d4", [(.085 * math.cos(a * .9), .085 * math.sin(a * .9), -.022 * a) for a in range(0, 170)], .012, K.pbr("dls", (.75, .78, .82), .25, 1.), None)
    ZZ = [K.prim("ico_sphere", "zz", K.pbr("zzz", (1, .85, .55), .4, emit=(1, .65, .25), es=.6), None, subdivisions=3, radius=.03) for _ in range(4)]
    V.snowlight(1., (0, 0, .8))
    LD = K.light("AREA", (0, -3, 0), 55, (.75, .9, 1), 1.6, (0, 0, 0))
    K.light("POINT", (.10, -.55, zt + .2), 4, (1, .65, .3), .2)

    def anim(t, lt, u):
        W = T.we(9) - T.w(9) + .3
        d = ease(seg(lt, .9, W - .7))
        zc = lerp(1.05, zt + .10, d)
        k = ease(seg(lt, .1, .5))
        hands(z_, HANG, ((.52, -.52, 1.05, .2, .8), (-.12 + .3, -.56, 1.05, .2, .8)), k)
        K.face(z_, brows=.3, lids=0, jaw=T.amp(t, "Z"), yaw=.1, pitch=.1, blink=lt - .8)
        sc.rotation_euler = (.1, .15 * math.sin(lt * 3), 0)
        dp = max(.3, -lerp(-.2, zt + .62, d))
        RD.location, RD.scale = (.30, -.16, -dp / 2 + .2), (1, 1, dp + .2)
        HX.location, HX.rotation_euler.z = (.30, -.16, -dp + 3.74 * .0 + .0 + 1.1), lt * 14
        HX.scale = (1, 1, .30)
        G.pose(t, look=(0, 0), smile=.9, lids=.93, arms=(.35, .35), roll=.12 + .04 * math.sin(lt * 1.5))
        for i, o in enumerate(ZZ):
            q = (lt * .5 + i / 4) % 1
            o.location, o.scale = (.36 + .20 * q + .03 * math.sin(9 * q), -.42, zt + .16 + .30 * q), (.4 + 1.1 * q * (1 - .5 * q),) * 3
        LD.location.z, LD.rotation_euler = zc + .8, (PI / 2 - .25, 0, 0)
        e = ease(seg(lt, W - 1.4, W))
        cam((lerp(1.1, .05, ease(u)), lerp(-4.0, -2.35, e), zc + lerp(.45, .05, d)), (lerp(-.05, .10, u), 0, zc), 27, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_fridge(S, T):
    """Two hundred years, no electricity, no complaints."""
    Q.dusk(top=(.005, .02, .08), mid=(.02, .10, .20), low=(.10, .26, .30), sun=None, k=.9)
    stars(110, 75)
    V.snowfield(76)
    r = random.Random(5)
    AU = []                                                  # northern lights
    for i, (c, y, h) in enumerate((((.05, 1, .45), 17, 4.6), ((.25, .4, 1), 19, 5.8))):
        n = 90
        o = K.mesh("au", [(0, 0, 0)] * (2 * (n + 1)), [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)], K.pbr("aum%d" % i, c, 1., alpha=.22, emit=c, es=.55))
        o.visible_shadow = False
        AU.append((o, i, y, h, n))
    im = K.pbr("ibw", (.62, .84, .96), .35, coat=.6, sss=.3, bump=.4, bscale=2)
    BG = K.prim("ico_sphere", "bg", im, None, loc=(.65, 1.25, 1.05), scale=(1.55, .95, 1.75), subdivisions=4)
    for w in BG.data.vertices:
        w.co *= 1 + .14 * K.fbm(w.co.x * 2.2, w.co.y * 2.2, w.co.z * 2.2, 3)
    F0 = K.empty("fr", (.65, .16, .12))
    wh, bl = K.pbr("frw", (.92, .94, .96), .25, coat=.8), K.pbr("frb", (.55, .82, .95), .4, emit=(.5, .85, 1), es=.45)
    for x, z, a, c in ((-.52, .95, .05, .95), (.52, .95, .05, .95), (0, .03, .56, .05), (0, 1.88, .56, .05)):
        K.prim("cube", "f0", wh, F0, loc=(x, 0, z), scale=(a, .30, c), bevel=.025, size=2)
    K.prim("cube", "f1", bl, F0, loc=(0, .26, .95), scale=(.48, .02, .90), size=2)
    for z in (.62, 1.22):
        K.prim("cube", "f2", icem(.45), F0, loc=(0, 0, z), scale=(.47, .25, .015), size=2)
    D = K.empty("dr", (.57, -.30, 0), F0)
    K.prim("cube", "f3", wh, D, loc=(-.57, -.04, .95), scale=(.57, .045, .95), bevel=.04, size=2)
    K.prim("cylinder", "f4", K.pbr("gol", (1, .66, .22), .22, 1.), D, loc=(-1.02, -.13, 1.05), radius=.020, depth=.42, vertices=20)
    snowcap(F0, (0, 0, 1.96), (.60, .34, .13), 6)
    G = Gas((.65, .02, .80), .30, (1, .80, .45), 1.4)            # on the middle shelf
    for i, x in enumerate((-.26, .0, .27)):                    # old supper
        E, e, m, br = icecube(F0, .20, "q%d" % i)
        E.location = (x, -.08, 1.24)
    FI = K.empty("fi", (0, -.08, .20), F0)
    K.prim("ico_sphere", "x0", K.pbr("fsh", (.35, .55, .70), .3, .5, coat=.5), FI, scale=(.26, .06, .09), subdivisions=4)
    K.prim("cone", "x1", K.pbr("fsh", (.35, .55, .70), .3, .5, coat=.5), FI, loc=(.30, 0, 0), rot=(0, -PI / 2, 0), radius1=.10, radius2=.01, depth=.14).scale = (1, .3, 1)
    Z5.eyes(FI, .03, .02, -.06, .02)
    b = V.burghi()
    P = Penguin((-1.55, .15, 0), .5, .85)
    LI = K.light("AREA", (.65, .0, 1.75), 0, (.75, .92, 1), .6, (.3, -.8, .7))
    LF = K.light("POINT", (.65, -.05, 1.70), 0, (.8, .95, 1), .1)
    F = flakes(140, 77)
    K.light("AREA", (-2.6, -3.6, 3), 150, (.62, .85, 1), 1.6, (0, 0, 1))
    K.light("AREA", (2.4, -3.2, 1.4), 60, (1, .75, .55), 1.2, (0, 0, 1))

    def anim(t, lt, u):
        k = ease(seg(lt, .25, .85))
        D.rotation_euler.z = 1.95 * k + .04 * math.sin(lt * 3) * k
        LI.data.energy, LF.data.energy = 70 * k, 9 * k
        for o, i, y, h, n in AU:
            for q in range(n + 1):
                x = lerp(-16, 16, q / n)
                w = 1.2 * math.sin(x * .35 + lt * .6 + i * 2) + .5 * math.sin(x * .9 - lt * .9)
                o.data.vertices[q].co = (x, y + w, h + .5 * math.sin(x * .3 + i))
                o.data.vertices[n + 1 + q].co = (x + .3, y + w, h + 2.6 + .8 * math.sin(x * .55 + lt + i))
            o.data.update()
        G.pose(t, look=(-.5, .1), smile=1.1, lids=lerp(.93, .55, ease(seg(lt, .9, 1.3))), arms=(.4, 1.7 + .4 * math.sin(lt * 7) * (lt > 1.4)), blink=9)
        s = math.sin(lt * 3)
        place(b, -.55, -.62, 0, .60)
        C.act(t, T.amp(t, "B"), look=(.6, .05), wide=.6, brow=-.5, tilt=.08 * s, arms=(.8, lerp(1.6, .9, k)), blink=lt - 1.2)
        P.pose(t, look=(.6, .2), wide=.4, arms=(.4 + .3 * abs(math.sin(lt * 8)),) * 2, roll=.08 * math.sin(lt * 5), blink=lt - .8)
        snowfall(F, t, .3, .15)
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.8, -4.1, u), lerp(.8, 1.35, u)), (.30, 0, lerp(1.0, 1.08, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim
