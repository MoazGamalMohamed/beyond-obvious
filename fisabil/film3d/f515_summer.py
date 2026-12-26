"""FILM 5, scene 15: summer comes back, a year late. Then a telegraph with a cut wire begins to write.

Lines: 0 B and did summer come back? | 1 Z yes: the drops fell, and the sun came back | 2 B and can it get lost one more time? | 3 Z yes, but today we watch the mountains, from the ground and from space | 4 B did you hear, mountain? we can see you! |
5 Z look, the flower has taken off its hat! | 6 B welcome, summer. you are a year late! | 7 Z and you: if your summer were lost, what would you write?   (the telegraph begins) | 8 B Ziad... who is writing? |
9 Z nobody. and the wire is cut! | 10 B and why did the sky turn red? | 11 Z follow us. tonight the Sun is the one that speaks!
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
    from f415_snow import birds, fly
    from f502_colours import cone, scoop
    from f503_spots import lakehouse
    from f505_contest import warm
    from f508_tenth import stars
    from f510_monster import Gas
    from f511_world import space
    from f512_horse import oak
    from f514_monster import quill
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_key",)
SOURCES = [(1, 1, "Robock 2000")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_pane)), dict(t0=w(1) - .3, f=live(s_melt)), dict(t0=w(2) - .3, f=live(s_chain)), dict(t0=w(3) - .3, f=live(s_watch)), dict(t0=w(4) - .3, f=live(s_shout)), dict(t0=w(5) - .3, f=live(s_hat)),
            dict(t0=w(6) - .3, f=live(s_late)), dict(t0=w(7) - .3, f=live(s_you)), dict(t0=T.we(7) + .55, f=live(s_key)), dict(t0=w(8) - .3, f=live(s_who)), dict(t0=w(9) - .3, f=live(s_wire)), dict(t0=w(10) - .3, f=live(s_red)), dict(t0=w(11) - .3, f=live(s_speak))]


def summer(k=1., tgt=(0, 0, 1)):
    """Gold light, a clean blue sky. After fourteen scenes of grey, this is the prize."""
    Q.dusk(top=(.03, .22, .62), mid=(.24, .58, .88), low=(1., .84, .52), sun=None, k=1.05)
    K.light("AREA", (-4, -4, 5), 520 * k, (1, .84, .55), 1.6, tgt)
    K.light("AREA", (4, -3, 3), 130 * k, (.65, .85, 1), 2.4, tgt)
    K.light("AREA", (2.5, 5, 4), 330 * k, (1, .76, .40), 1.6, tgt)


def meadow(seed=1, n=170, box=((-7, 7), (.9, 9)), col=None):
    """Green hills and a few hundred flowers, one mesh for each colour."""
    g = K.terrain("gd", TB.painted("gdm"), (30, 26), 130, lambda x, y: .10 * K.fbm(x * .5 + seed, y * .5, 2, 4) + 1.0 * max(0, K.fbm(x * .16 + seed, y * .16, 5, 3) + .1) * seg(y, 2, 11))
    TB.paint(g, lambda c, n_: TB.mix(TB.GREEN, TB.LIME, .5 + K.fbm(c.x * 1.2, c.y * 1.2, 0, 3)))
    r = random.Random(seed)
    cs = col or ((.85, .07, .02), (1, .66, .06), (.95, .90, .74), (1, .36, .02), (.95, .80, .40))
    MS = [([], []) for _ in cs]
    ST = ([], [])
    def add(M, v, f):
        k = len(M[0])
        M[0].extend(v)
        M[1].extend(tuple(k + i for i in q) for q in f)
    for i in range(n):
        x, y = r.uniform(*box[0]), r.uniform(*box[1])
        z = .10 * K.fbm(x * .5 + seed, y * .5, 2, 4) + 1.0 * max(0, K.fbm(x * .16 + seed, y * .16, 5, 3) + .1) * seg(y, 2, 11)
        h, s, a = r.uniform(.18, .42), r.uniform(.055, .095), r.uniform(0, 6)
        add(ST, [(x - .008, y, z - .05), (x + .008, y, z - .05), (x + .006, y, z + h), (x - .006, y, z + h)], [(0, 1, 2, 3)])
        c = Vector((x, y - .01, z + h))
        for k in range(6):
            b = a + PI / 3 * k
            d, e = Vector((math.cos(b), -.25, math.sin(b))), Vector((-math.sin(b), 0, math.cos(b)))
            add(MS[i % len(cs)], [c, c + d * s * .6 + e * s * .30, c + d * s * 1.15, c + d * s * .6 - e * s * .30], [(0, 1, 2, 3)])
        add(MS[(i + 1) % len(cs)], [c + Vector((s * .25 * math.cos(q), -.02, s * .25 * math.sin(q))) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.2)], [(0, 1, 2, 3, 4, 5)])
    for c, (v, f) in zip(cs, MS):
        K.mesh("fl", v, f, K.pbr("fl%.2f%.2f" % (c[0], c[2]), c, .7, sss=.3), smooth=False)
    K.mesh("fs", *ST, K.pbr("fst", (.08, .30, .06), .7), smooth=False)
    return g


def goldsun(loc, r=1., es=1.1, face=True):
    E = K.empty("gsn", loc)
    K.prim("uv_sphere", "g0", K.pbr("gsm", (1, .60, .08), .8, emit=(1, .46, .03), es=es, col2=(1, .74, .16), cscale=3), E, scale=(r,) * 3, segments=80, ring_count=56)
    R = K.empty("gr", (0, .05 * r, 0), E)
    m = K.pbr("gry", (1, .70, .12), .8, emit=(1, .56, .05), es=es * .8)
    for k in range(16):
        a = 2 * PI * k / 16
        K.prim("cone", "g1", m, R, loc=((1.30 + .06 * (k % 2)) * r * math.cos(a), 0, (1.30 + .06 * (k % 2)) * r * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.105 * r, radius2=0, depth=(.40 if k % 2 else .26) * r, vertices=20)
    e = Z5.eyes(E, .14 * r, .24 * r, -.90 * r, .20 * r) if face else None
    mo = K.tube("gm", [(-.26 * r, .05 * r, .06 * r), (-.12 * r, -.03 * r, -.05 * r), (.12 * r, -.03 * r, -.05 * r), (.26 * r, .05 * r, .06 * r)], .028 * r, K.pbr("gmk2", (.40, .08, .01), .6), E) if face else None
    if mo:
        mo.location = (0, -.96 * r, -.18 * r)
    return E, R, e, mo


def s_pane(S, T):
    """From the garden: a frozen window, and somebody wipes a hole in it with his nose."""
    K.world((.05, .08, .14), 1)
    wl = K.pbr("pwl", (.20, .22, .28), .85, bump=.6, bscale=5, col2=(.13, .15, .20), cscale=1.5)
    for x, z, a, c in ((-1.95, 1.4, 1.10, 2.2), (1.95, 1.4, 1.10, 2.2), (0, .10, .86, .62), (0, 2.85, .86, .75)):
        K.prim("cube", "w0", wl, None, loc=(x, .12, z), scale=(a, .12, c), size=2)
    fr = K.pbr("wfr", (.88, .82, .70), .5, coat=.3, bump=.2, bscale=20)
    for x, z, a, c in ((-.86, 1.42, .05, .72), (.86, 1.42, .05, .72), (0, .72, .90, .06), (0, 2.12, .90, .05), (0, 1.42, .018, .70)):
        K.prim("cube", "w1", fr, None, loc=(x, -.02, z), scale=(a, .07, c), bevel=.012, size=2)
    n, m = 120, 26                                              # frost: rings from the wiped hole out to the frame
    FR = K.mesh("fr", [(0, 0, 0)] * (n * (m + 1)), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], K.pbr("frs", (.86, .94, 1), .9, sss=.3, alpha=.93, bump=.8, bscale=24))
    SI = K.prim("cube", "si", fr, None, loc=(0, -.16, .62), scale=(1.05, .20, .05), bevel=.015, size=2)
    from f415_snow import snowcap
    snowcap(None, (0, -.18, .70), (.95, .15, .08), 5)
    dm = K.pbr("drp", (.55, .85, 1), .03, coat=1., alpha=.7)
    IC = [(V.lathe("ic", [(.035, 0), (.026, -.10), (.012, -.24 - .10 * (i % 3)), (0, -.30 - .10 * (i % 3))], dm, None, n=16), -.85 + .19 * i) for i in range(10)]
    for o, x in IC:
        o.location = (x, -.10, 2.10)
    DR = [(K.prim("ico_sphere", "dr", dm, None, subdivisions=2, radius=.018), x, i * .37 % 1) for i, (o, x) in enumerate(IC)]
    b = V.burghi()
    K.light("AREA", (.4, 1.6, 2.2), 60, (1, .62, .30), 1., (0, .2, 1.3))
    SU = K.light("AREA", (-3, -4, 3), 60, (1, .80, .46), 1.4, (0, 0, 1.4))
    K.light("AREA", (2.5, -3, 2), 90, (.62, .80, 1), 1.6, (0, 0, 1.4))

    def anim(t, lt, u):
        SU.data.energy = lerp(40, 520, ease(u))                     # the sun is coming back
        s = math.sin(lt * 9)
        k = ease(seg(lt, .25, 1.2))
        cx, cz = .10 * math.sin(lt * 7) * (1 - .5 * k), 1.52 + .07 * math.cos(lt * 7)
        for i in range(n):
            a = 2 * PI * i / n
            ca, sa = math.cos(a), math.sin(a)
            h = .43 * k * (1 + .07 * K.fbm(ca * 2.2, sa * 2.2, 0, 3)) + 1e-3
            q = min((.84 - cx * (1 if ca > 0 else -1)) / max(abs(ca), 1e-4), ((2.09 - cz) if sa > 0 else (cz - .75)) / max(abs(sa), 1e-4))
            for j in range(m + 1):
                f = j / m
                r_ = lerp(min(h, q), q, f)
                FR.data.vertices[j * n + i].co = (cx + ca * r_, .02 - .05 * k * math.exp(-f * 16), cz + sa * r_)
        FR.data.update()
        place(b, .02 * s, .50, .02, .06 * s)
        b.rotation_euler.x = .10
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 2.2), .4), wide=.6, brow=-.5, tilt=.10 * math.sin(lt * 2), arms=(1.9 + .2 * s, .6), blink=lt - 1.5)
        for o, x, p in DR:
            q = (lt * .9 + p) % 1
            o.location = (x, -.10, 1.75 - 1.1 * q * q)
        cam((lerp(-1.5, .25, ease(u)), lerp(-2.7, -2.0, u), lerp(1.75, 1.50, u)), (0, 0, lerp(1.42, 1.48, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_melt(S, T):
    """The monster gets tired, and falls as rain on a garden that has waited two years."""
    summer(.9)
    meadow(3, 240)
    G = Gas((.95, 1.6, 1.0), .95, (.60, .85, 1), 1.2)
    SU, R, e, mo = goldsun((-2.6, 9, 4.2), 1.35, 1.0)
    r = random.Random(6)
    dm = K.pbr("drg", (.45, .85, 1), .03, coat=1., emit=(.4, .8, 1), es=.35)
    DR = [(K.prim("ico_sphere", "dr", dm, None, scale=(.026, .026, .050), subdivisions=3), r.uniform(-.55, .55), r.uniform(-.4, .4), r.random(), r.uniform(.8, 1.3)) for _ in range(120)]
    B = birds(9, 5, .9)
    z, sc, A = V.ziad((-.95, .1, 0), .35, False)

    def anim(t, lt, u):
        k = ease(seg(lt, .3, T.we(1) - T.w(1) + .3))                  # it rains itself away
        G.E.location = (.95, 1.6, lerp(1.0, 1.55, u))
        G.E.scale = (.95 * lerp(1, .72, k), .95 * lerp(1, .72, k), .95 * lerp(1, .42, k))
        G.pose(t, look=(-.5, .1), lids=lerp(.1, .6, k), smile=lerp(.6, 1.2, k), arms=(.5, 1.6 + .5 * math.sin(lt * 6)), blink=lt - 1.2)
        for o, x, y, p, v in DR:
            q = (lt * 1.1 * v + p) % 1
            on = lt > .3 * p
            top = lerp(1.9, 2.0, u)
            o.location = (.95 + x * .9, 1.6 + y, top - 1.95 * q * (q + .25) / 1.25) if on else (0, 0, -9)
        s = .10 * lt
        SU.location.z = lerp(3.3, 4.5, ease(u))
        R.rotation_euler.y = .5 * lt
        Z5.look(e, .5, -.5, .14 * 1.35, lt - 1.4)
        fly(B, t, (lerp(-3, 2, u), 7, 4.4), 0, .5, -PI / 2 + .3)
        hands(z, HANG, ((.40, -.36, 1.30, .4, .3), (-.40, -.36, 1.24, .4, .3)), ease(seg(lt, .15, .6)))
        K.face(z, brows=.4, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(.35, .1, u), pitch=-.10, blink=lt - .8)
        cam((lerp(1.5, -.3, ease(u)), lerp(-4.0, -4.4, u), lerp(.8, 1.5, u)), (0, .4, lerp(1.30, 1.50, u)), 26, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_chain(S, T):
    """Never again: a padlock for the Sun."""
    summer(1.)
    meadow(4, 200)
    SU, R, e, mo = goldsun((.75, 1.1, 1.75), .78, .9)
    b = V.burghi(False)
    go, ir = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("chn", (.55, .58, .62), .3, 1.)
    CH = K.empty("ch", (.75, 1.1, 1.72))
    n = 30
    for i in range(n):
        a = 2 * PI * i / n
        o = K.prim("torus", "c0", ir, CH, loc=(.86 * math.cos(a), .86 * math.sin(a), .16 * math.sin(a * 2)), rot=(PI / 2 if i % 2 else 0, 0, a + PI / 2), scale=(1.5, 1, 1), major_radius=.062, minor_radius=.018, major_segments=24, minor_segments=10)
    LK = K.empty("lk", (0, -.93, -.10), CH)
    K.prim("cube", "l0", go, LK, loc=(0, 0, -.16), scale=(.15, .055, .125), bevel=.03, size=2)
    K.tube("l1", [(-.09, 0, -.05), (-.09, 0, .07), (0, 0, .13), (.09, 0, .07), (.09, 0, -.05)], .022, ir, LK)
    K.prim("cylinder", "l2", K.pbr("5k", (.01, .01, .02), .04, coat=1.), LK, loc=(0, -.058, -.14), rot=(PI / 2, 0, 0), radius=.026, depth=.01, vertices=24)
    K.prim("cube", "l3", K.pbr("5k", (.01, .01, .02), .04, coat=1.), LK, loc=(0, -.058, -.19), scale=(.010, .006, .035), size=2)
    PG = K.prim("cone", "pg", oak(), None, loc=(-.35, .5, .10), radius1=.06, radius2=.05, depth=.35)
    TL = [K.prim("torus", "tl", ir, None, rot=(PI / 2 if i % 2 else 0, .6, 0), scale=(1.5, 1, 1), major_radius=.050, minor_radius=.014, major_segments=20, minor_segments=8) for i in range(13)]

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        SU.location = (.75, 1.1, 1.75 + .06 * s)
        CH.location = (.75, 1.1, 1.72 + .06 * s)
        CH.rotation_euler = (.12, .06 * s, .12 * s)
        R.rotation_euler.y = .4 * lt
        SU.rotation_euler = (.10, .04 * s, -.12)
        Z5.look(e, -.7, -.7, .14 * .78, lt - 1., .5)
        a, c = Vector((-.33, .5, .27)), Vector((.10, .55, 1.45 + .06 * s))
        for i, o in enumerate(TL):
            q = i / 12
            o.location = a.lerp(c, q) - Vector((0, 0, .14 * math.sin(PI * q)))
        k = ease(seg(lt, .1, .5))
        place(b, lerp(-1.2, -.42, k), -.10, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=.4, brow=-.6, nod=-.10, tilt=.08 * s, arms=(.9, 1.9 + .12 * math.sin(lt * 13)), blink=lt - .9)
        cam((lerp(-1.6, .6, ease(u)), lerp(-3.4, -3.8, u), lerp(.8, 1.4, u)), (.15, .2, lerp(1.25, 1.35, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def satellite(par=None):
    E = K.empty("sat", (0, 0, 0), par)
    go, wh, pn = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("swt", (.90, .92, .94), .35, coat=.5), K.pbr("spn", (.02, .07, .34), .12, .3, coat=1.)
    K.prim("cube", "s0", go, E, scale=(.13, .13, .17), bevel=.02, size=2)
    for q in (-1, 1):
        K.prim("cylinder", "s1", wh, E, loc=(q * .20, 0, 0), rot=(0, PI / 2, 0), radius=.012, depth=.16, vertices=12)
        for k in range(3):
            K.prim("cube", "s2", pn, E, loc=(q * (.38 + .22 * k), 0, 0), scale=(.10, .012, .15), size=2)
    K.prim("cylinder", "s3", wh, E, loc=(0, -.15, -.02), rot=(PI / 2, 0, 0), radius=.10, depth=.08, vertices=40, bevel=.01)
    e = K.empty("ey", (0, -.18, -.02), E)
    K.prim("uv_sphere", "s4", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), e, scale=(.085, .05, .085))
    p = K.empty("pu", (0, -.040, 0), e)
    K.prim("uv_sphere", "s5", K.pbr("5k", (.01, .01, .02), .04, coat=1.), p, scale=(.040, .022, .040))
    K.tube("s6", [(0, 0, .16), (.02, 0, .26), (.05, 0, .32)], .008, wh, E)
    K.prim("uv_sphere", "s7", K.pbr("rlt", (1, .05, .02), .3, emit=(1, .05, .01), es=2.5), E, loc=(.05, 0, .33), scale=(.022,) * 3)
    return E, p


def s_watch(S, T):
    """A mountain in hospital: a stethoscope below, three eyes above."""
    Q.dusk(top=(.01, .03, .12), mid=(.10, .26, .48), low=(.96, .66, .46), sun=None, k=1.)
    stars(70, 91)
    g, h = TB.island(2.3, 2.6, 4.4, (13, 13), 190, 5, 0., .34)
    g.location = (0, 3.4, -.1)
    TB.sea((.0, .22, .34), -.05)
    e = Z5.eyes(K.empty("me", (0, 3.4, 1.25)), .17, .26, -1.42, .25)
    SA = [satellite() for _ in range(3)]
    bm = K.pbr("bem", (.3, .9, 1), .5, alpha=.10, emit=(.3, .9, 1), es=.35)
    BM = [K.prim("cone", "bm", bm, s[0], loc=(0, -1.55, -.02), rot=(PI / 2, 0, 0), radius1=.55, radius2=.05, depth=2.7, vertices=50) for s in SA]
    for o in BM:
        o.visible_shadow = False
    z, sc, A = V.ziad((-1.25, .10, .02), .75, False)
    ST = K.empty("st", (-.10, 1.25, .55))                           # a very large stethoscope
    ir, rb = K.pbr("chn", (.55, .58, .62), .3, 1.), K.pbr("rbt", (.60, .03, .05), .5, coat=.3)
    TK = K.empty("tk", (1.35, .10, 0))                             # the needle that writes when the mountain shivers
    K.prim("cube", "t0", K.pbr("swt", (.90, .92, .94), .35, coat=.5), TK, loc=(0, 0, .42), scale=(.40, .24, .42), bevel=.04, size=2)
    DR = K.prim("cylinder", "t1", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), TK, loc=(0, -.02, 1.02), rot=(0, PI / 2, 0), radius=.20, depth=.66, vertices=60)
    n = 120
    WV = K.mesh("wv", [(0, 0, 0)] * (n * 2), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("rlt2", (.9, .02, .02), .6), TK)
    ND = K.tube("nd", [(0, -.36, .80), (0, -.30, .95), (0, -.225, 1.05)], .010, ir, TK)
    K.prim("cylinder", "s0", ir, ST, rot=(PI / 2 - .5, 0, 0), radius=.19, depth=.09, vertices=50, bevel=.02)
    K.tube("s1", [(-.10, 1.18, .50), (-.45, .70, .35), (-.80, .25, .75), (-1.10, .02, 1.25)], .030, rb)
    TB.day(k=.9, tgt=(0, 1, 1))
    K.light("AREA", (0, -4, 3), 160, (1, .85, .65), 1.6, (0, 0, 1))

    def anim(t, lt, u):
        br = 1 + .012 * math.sin(lt * 2)
        g.scale.z = br
        sc_ = math.sin(lt * 1.7)
        Z5.look(e, .8 * sc_, .8, .17, lt - 1.6)
        for i, (s, p) in enumerate(SA):
            a = lt * .55 + i * 1.15 - .9
            P = Vector((-1.75 + 1.75 * i + .35 * math.sin(a), 1.5 - .3 * (i == 1), 2.62 + .30 * (i == 1) + .10 * math.sin(lt * 1.3 + i * 2)))
            s.location = P
            d = Vector((0, 3.4, 1.9)) - P
            s.rotation_euler = d.to_track_quat("-Y", "Z").to_euler()
            s.scale = (1.05,) * 3
            BM[i].scale = (1 + .06 * math.sin(lt * 5 + i),) * 2 + (min(1.0, d.length / 3.0),)
            p.location.x = .014 * math.sin(lt * 4 + i)
        for i in range(n):
            q = i / (n - 1)
            x = lerp(-.32, .32, q)
            y = .055 * math.sin(q * 60 - lt * 14) * (.25 + .75 * math.exp(-((q - .5) / .12) ** 2)) * (.6 + .4 * math.sin(lt * 5))
            a = PI / 2 + .10 + y * 7
            for w in (0, 1):
                WV.data.vertices[2 * i + w].co = (x, -.02 - .204 * math.sin(a - .09 * w), 1.02 - .204 * math.cos(a - .09 * w) * -1)
        WV.data.update()
        ND.rotation_euler.y = .10 * math.sin(lt * 14)
        DR.rotation_euler = (lt * .8, PI / 2, 0)
        hands(z, HANG, ((.44, -.44, 1.34, .5, .2), (-.20, -.16, 1.52, .3, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.35, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(.10, -.45, ease(seg(lt, 1.4, 2.2))), pitch=lerp(0, -.12, u), blink=lt - .9)
        cam((lerp(-1.5, .5, ease(u)), lerp(-4.4, -4.9, u), lerp(.8, 1.5, u)), (lerp(-.1, .05, u), .8, lerp(1.50, 1.70, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_shout(S, T):
    """He tells the mountain, politely, from very near."""
    summer(1., (0, 0, 1.2))
    g, h = TB.island(3.0, 3.0, 4.8, (13, 13), 200, 9, 0., .34)
    g.location = (1.5, 4.4, -.35)
    me = K.empty("me", (1.5, 4.4, 1.15))
    e = Z5.eyes(me, .30, .42, -1.75, .30)
    TB.sea((.0, .30, .40), -.40)
    ld = K.terrain("cl", TB.painted("clf"), (5.5, 4.4), 90, lambda x, y: (0 if math.hypot(x * .7, y) < 1.4 else -1.6 * ease(seg(math.hypot(x * .7, y), 1.4, 2.0))) + .05 * K.fbm(x * 2, y * 2, 1, 4))
    TB.paint(ld, lambda c, n: TB.mix(TB.mix(TB.GREEN, TB.LIME, .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)), TB.ROCK, seg(1 - n.z, .15, .5)))
    ld.location = (-1.1, .2, 0)
    b = V.burghi(False)
    MG = K.empty("mg")
    rd, wh = K.pbr("mgr", (.90, .08, .05), .35, coat=.8), K.pbr("swt", (.90, .92, .94), .35, coat=.5)
    o = V.lathe("m0", [(.035, 0), (.05, .02), (.075, .20), (.16, .42), (.27, .56), (.285, .56), (.17, .40), (.085, .18), (.03, .02)], rd, MG, n=60)
    o.rotation_euler = (PI / 2, 0, 0)
    K.prim("torus", "m1", wh, MG, loc=(0, -.56, 0), rot=(PI / 2, 0, 0), major_radius=.278, minor_radius=.018, major_segments=60)
    K.tube("m2", [(0, -.16, -.06), (0, -.16, -.18), (0, -.24, -.18), (0, -.26, -.08)], .016, wh, MG)
    RG = [K.prim("torus", "rg", K.pbr("wvs", (1, 1, 1), .5, alpha=.55, emit=(1, .95, .8), es=.6), None, major_radius=1., minor_radius=.035, major_segments=60, minor_segments=10) for _ in range(5)]
    for o in RG:
        o.visible_shadow = False
    PF = [K.prim("ico_sphere", "pf", K.pbr("pfm", (.55, .50, .48), 1., alpha=.7), None, subdivisions=3, radius=.16) for _ in range(5)]

    def anim(t, lt, u):
        am = T.amp(t, "B")
        place(b, -1.05, -.05, 0, .95)
        C.act(t, am, look=(.7, .3), wide=.3, brow=-.7, nod=-.12 - .05 * am, tilt=-.05, arms=(.8, 1.75), blink=lt - 1.2)
        M = Vector((-.62, -.32, 1.40 + .02 * math.sin(lt * 9)))
        d = Vector((1.0, .85, .10)).normalized()
        MG.location, MG.rotation_euler = M, d.to_track_quat("-Y", "Z").to_euler()
        for i, o in enumerate(RG):
            q = (lt * 1.5 + i / 5) % 1
            o.location = M + d * (.65 + 2.1 * q)
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            o.scale = ((.25 + .55 * q) * (.4 + .6 * min(1, am * 2.5)) * (1 - q ** 4) + 1e-3,) * 3
        k = ease(seg(lt, .25, .5))
        Z5.look(e, -.7, lerp(.2, -.3, k), .30, lt - .25, lerp(-.6, .9, k))                # it was asleep; now it is not
        me.location = (1.5 + .012 * math.sin(lt * 40) * (lt > .5), 4.4, 1.15)
        g.location.x = me.location.x
        for i, o in enumerate(PF):
            q = (lt * 1.2 + i / 5) % 1
            on = lt > .5
            o.location, o.scale = (1.5 + .25 * math.sin(6 * q + i), 4.4, 2.55 + .9 * q), ((.4 + 1.2 * q * (1 - .6 * q)) * on + 1e-3,) * 3
        cam((lerp(-2.2, -.9, ease(u)), lerp(-3.7, -4.1, u), lerp(1.1, 1.7, u)), (lerp(.0, .15, u), .8, lerp(1.25, 1.35, u)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_hat(S, T):
    """The first flower of the film takes off its hat. Everybody else follows."""
    summer(1.1)
    meadow(7, 260, ((-7, 7), (1.6, 9)))
    E, H, HT, e = V.sunflower((.62, .30, 0), 1.10)
    z, sc, A = V.ziad((-.62, .05, 0), .35, False)
    r = random.Random(4)
    pc = (K.pbr("p1", (1, .52, .015), .5, sss=.3), K.pbr("p2", (1, .45, .75), .5, sss=.3), K.pbr("p3", (.95, .93, .88), .5, sss=.3))
    PT = [(K.prim("ico_sphere", "pt", pc[i % 3], None, scale=(.030, .007, .020), subdivisions=2), r.uniform(0, 2 * PI), r.uniform(.3, 1.2), r.uniform(.7, 1.6), r.uniform(0, 6)) for i in range(70)]
    B = []
    for i in range(6):                                              # butterflies
        q = K.empty("bf")
        m = K.pbr("bf%d" % (i % 3), ((.10, .55, .95), (1, .45, .05), (.85, .20, .60))[i % 3], .6, sss=.3)
        w = [K.mesh("bw", [(0, -.02, 0), (s * .10, -.09, 0), (s * .13, -.01, 0), (s * .07, .02, 0), (s * .10, .08, 0), (0, .03, 0)], [(0, 1, 2, 3, 4, 5)], m, q, smooth=False) for s in (-1, 1)]
        B.append((q, w, i))

    def anim(t, lt, u):
        W = T.w(5, min(1, len(T.lines[5]["words"]) - 1)) - T.w(5) + .3
        k = ease(seg(lt, W + .1, W + .7))
        q = max(0, lt - W - .1)
        HT.location = (.34 * k, -.05 * k, .16 + 1.0 * q - .9 * q * q if q < 1.6 else -9)
        HT.rotation_euler = (0, 2.2 * q, 0)
        H.rotation_euler = (lerp(.18, -.12, k), .10 * math.sin(lt * 3), -.18 + .1 * math.sin(lt * 2))
        H.scale = (lerp(.94, 1.10, k) + .05 * math.sin(lt * 14) * math.exp(-3 * q) * (q > 0),) * 3
        Z5.look(e, -.5, lerp(-.3, .5, k), .055, lt - W + .05, .5 * k)
        E.rotation_euler.y = .03 * math.sin(lt * 2)
        for o, a, d, v, p in PT:
            on = q > 0
            c = 1 - math.exp(-2.2 * q)
            o.location = (.62 + d * c * math.cos(a), .2 + .4 * d * c * math.sin(a), 1.75 + v * c - .35 * q * q) if on else (0, 0, -9)
            o.rotation_euler = (3 * q + p, 2 * q, p)
        for g, w, i in B:
            a = lt * 1.1 + i
            g.location = (-.3 + 1.5 * math.sin(a * .8 + i), .7 + .6 * math.cos(a), 1.5 + .35 * math.sin(a * 1.7 + i) + .1 * i)
            g.rotation_euler = (.3, 0, a)
            for s, o in zip((-1, 1), w):
                o.rotation_euler.y = -s * (.3 + .9 * math.sin(lt * 22 + i))
        hands(z, HANG, ((.60, -.36, 1.36, .4, .2), (-.32, -.26, 1.0, .1, .5)), ease(seg(lt, .05, .35)))
        K.face(z, brows=.5, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(.0, .45, ease(seg(lt, .5, .9))), pitch=-.05, blink=lt - .9)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.7, -3.4, u), lerp(1.0, 1.45, u)), (.02, .1, lerp(1.22, 1.35, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_late(S, T):
    """The robot shows the Sun his watch. The Sun has an excuse, but no words."""
    summer(1.1, (0, 0, 1))
    K.terrain("bh", TB.painted("snd"), (16, 9), 90, lambda x, y: .05 * K.fbm(x, y, 1, 4) - .14 * seg(y, 1.6, 3)).location = (0, -.4, 0)
    TB.paint(bpy.data.objects["bh"] if "bh" in bpy.data.objects else [o for o in bpy.data.objects if o.name.startswith("bh")][0], lambda c, n: TB.mix(TB.SAND, (.62, .40, .17), .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)))
    TB.sea((.0, .34, .46), -.09)
    SU, R, e, mo = goldsun((1.25, 7.0, 1.75), 1.75, .95)
    CK = [K.prim("ico_sphere", "ck", K.pbr("gck2", (1, .22, .10), .6, emit=(1, .12, .04), es=.5), SU, loc=(q * .92, -1.42, -.22), scale=(.24, .05, .15), subdivisions=4) for q in (-1, 1)]
    b = V.burghi(False)
    WT = K.empty("wt")
    go, wh, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("swt", (.90, .92, .94), .35, coat=.5), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("cylinder", "w0", go, WT, rot=(PI / 2, 0, 0), radius=.21, depth=.06, vertices=70, bevel=.015)
    K.prim("cylinder", "w1", wh, WT, loc=(0, -.028, 0), rot=(PI / 2, 0, 0), radius=.180, depth=.012, vertices=70)
    for k in range(12):
        a = PI / 6 * k
        K.prim("cube", "w2", bk, WT, loc=(.150 * math.cos(a), -.036, .150 * math.sin(a)), rot=(0, -a, 0), scale=(.018 if k % 3 == 0 else .010, .003, .005), size=2)
    HA = [K.prim("cube", "w3", bk, K.empty("wh", (0, -.040, 0), WT), loc=(0, 0, l / 2), scale=(.007, .003, l / 2), size=2).parent for l in (.09, .135)]
    K.prim("torus", "w4", go, WT, loc=(0, 0, .245), rot=(PI / 2, 0, 0), major_radius=.036, minor_radius=.010)
    CN = cone(None, (0, 0, 0), .9)
    scoop(CN, (0, 0, .06), .12, (.62, .28, .07), "st", 3)
    scoop(CN, (.01, 0, .20), .10, (.98, .90, .70), "vn", 5)
    from f501_june import s_june  # noqa: F401  (the beach of scene 1, seen again in the right weather)

    def anim(t, lt, u):
        s = math.sin(lt * 10)
        place(b, -.85, .10, .03, lerp(.9, .2, ease(seg(u, .55, .9))))
        C.act(t, T.amp(t, "B"), look=(.6, .4), wide=.2, brow=-.8, nod=-.10, tilt=-.06, arms=(.9, 2.0 + .06 * s), blink=lt - 1.)
        WT.location, WT.rotation_euler = (-.33, -.30, 1.52 + .015 * s), (0, .05 * s, .10)
        HA[0].rotation_euler.y, HA[1].rotation_euler.y = lt * .9, lt * 9
        CN.location, CN.rotation_euler = (-1.28, -.34, 1.10), (.1, .15, 0)
        SU.location.z = 1.75 + .06 * math.sin(lt * 1.6)
        k = ease(seg(lt, .7, 1.3))
        R.rotation_euler.y = .3 * lt
        Z5.look(e, lerp(-.5, .8, k), lerp(-.2, .5, k), .14 * 1.75, lt - .6)                # looks away, embarrassed
        for o in CK:
            o.scale = (.24 * k + 1e-3, .05, .15 * k + 1e-3)
        mo.scale = (lerp(1, .55, k), 1, lerp(1, -.4, k))
        cam((lerp(-1.7, .2, ease(u)), lerp(-3.4, -3.8, u), lerp(.8, 1.35, u)), (lerp(-.05, .05, u), .4, lerp(1.18, 1.25, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def key(par=None):
    """An old telegraph key and its sounder, on a mahogany base."""
    E = K.empty("key", (0, 0, 0), par)
    go, wd, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("mhg", (.24, .05, .02), .25, coat=.9, bump=.3, bscale=6), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("cube", "k0", wd, E, loc=(0, 0, .03), scale=(.16, .30, .03), bevel=.012, size=2)
    for x in (-.055, .055):
        K.prim("cube", "k1", go, E, loc=(x, .06, .095), scale=(.014, .022, .045), bevel=.004, size=2)
    K.prim("cylinder", "k2", go, E, loc=(0, .06, .115), rot=(0, PI / 2, 0), radius=.010, depth=.15, vertices=20)
    A = K.empty("ka", (0, .06, .115), E)
    K.prim("cube", "k3", go, A, loc=(0, -.06, 0), scale=(.016, .20, .009), bevel=.003, size=2)
    K.prim("cylinder", "k4", bk, A, loc=(0, -.235, .030), radius=.052, depth=.022, vertices=40, bevel=.008)
    K.prim("cylinder", "k5", go, A, loc=(0, -.235, .010), radius=.012, depth=.04, vertices=16)
    K.prim("cylinder", "k6", go, E, loc=(0, -.17, .075), radius=.018, depth=.035, vertices=20)
    for x in (-.09, .09):
        K.prim("cylinder", "k7", K.pbr("cop", (.80, .28, .10), .35, 1., bump=1., bscale=60), E, loc=(x, .20, .12), radius=.036, depth=.12, vertices=30, bevel=.006)
        K.prim("cylinder", "k8", go, E, loc=(x, .20, .19), radius=.016, depth=.03, vertices=16)
    return E, A


MORSE = "... --- ..  -. "


def tap(t):
    """1 while the key is down."""
    x = (t * 9.5) % 26
    for ch in MORSE:
        d = {".": 1, "-": 3}.get(ch, 0)
        if d and 0 <= x < d:
            return 1
        x -= d + 1 if d else 2
    return 0


def table(dark=False):
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    for i in range(5):
        K.prim("cube", "tb", wd, None, loc=(0, -.36 + .30 * i, -.03), scale=(2.6, .147, .03), bevel=.006, size=2)


def s_you(S, T):
    """The last page is empty. The quill is for you."""
    H = V.Hall(51, fire=False, rain=False)
    n = H.sky.node_tree.nodes.get("Principled BSDF")
    V.desk((0, -.25, 0), 0)
    z, sc, A = V.ziad((0, .42, 0), 0)
    QL = quill()
    E, KA = key()
    E.scale, E.location, E.rotation_euler.z = (.62,) * 3, (-.44, -.14, .728), .3
    K.light("AREA", (0, 2.4, 2.8), 260, (1, .80, .42), 1.1, (0, 0, .8))
    warm(1.3)
    r = random.Random(2)
    PT = [(K.prim("ico_sphere", "du", K.pbr("mot2", (1, .85, .5), .5, emit=(1, .72, .30), es=1.), None, subdivisions=1, radius=.006), r.uniform(-1.6, 1.6), r.uniform(-.4, 2), r.uniform(.4, 2.6), r.uniform(0, 6)) for _ in range(60)]

    def anim(t, lt, u):
        H.move(t, ())
        n.inputs["Emission Color"].default_value = (.35, .62, 1, 1)
        n.inputs["Emission Strength"].default_value = 1.1
        W = T.we(7) - T.w(7) + .3
        k = ease(seg(lt, .2, 1.0))
        q = ease(seg(lt, W - 1.2, W - .3))                               # he offers the quill, feather first
        p = Vector((.30, -.42, 1.12)).lerp(Vector((.16, -.62, 1.22)), q)
        hands(z, HANG, ((p.x, p.y, p.z, .5, .7), (-.26, -.42, .98, .2, .5)), k)
        QL.location, QL.rotation_euler = p + Vector((.0, .30, -.04)), (lerp(.2, .9, q), .15, 0)
        QL.scale = (k * 1.05 + 1e-3,) * 3
        K.face(z, brows=.35, lids=0, jaw=T.amp(t, "Z"), yaw=0, pitch=lerp(.05, .0, u), blink=lt - 1.)
        sc.rotation_euler = (.03, .06 * math.sin(lt * 2), 0)
        for o, x, y, h, a in PT:
            o.location = (x + .12 * math.sin(lt * .6 + a), y, h + .08 * math.sin(lt * .8 + 2 * a))
        cam((lerp(1.2, .05, ease(u)), lerp(-2.7, -2.0, ease(u)), lerp(1.7, 1.5, u)), (0, .1, lerp(1.22, 1.30, u)), 29, roll=lerp(.07, 0, u))
        return {}
    return anim


def s_key(S, T):
    """Tap. Tap tap. Nobody is near it."""
    K.world((.006, .008, .02), 1)
    table()
    E, KA = key()
    V.lathe("cu", [(.03, 0), (.055, .02), (.068, .09), (.062, .09), (.048, .025), (0, .02)], K.pbr("tpc", (.92, .94, .96), .15, coat=1.), None, n=40).location = (.42, .20, 0)
    cn = V.candle((-.50, .30, 0), .15)
    SP = [(K.prim("ico_sphere", "sp", K.pbr("spk3", (1, .5, .3), .4, emit=(1, .30, .10), es=6.), None, subdivisions=2, radius=.0045), i) for i in range(14)]
    K.light("AREA", (-.7, -.8, .7), 16, (1, .70, .40), .3, (0, 0, .08))
    RL = K.light("AREA", (.9, .9, .9), 9, (1, .22, .10), .4, (0, 0, .08))
    HL = K.light("POINT", (0, -.17, .11), 0, (1, .4, .15), .02)

    def anim(t, lt, u):
        d = tap(lt)
        KA.rotation_euler.x = .085 * d
        V.flick(cn, t, 1, .4)
        RL.data.energy = lerp(3, 16, u)
        HL.data.energy = .25 * d
        for o, i in SP:
            q = (lt * 5 + i / 14) % 1
            a = i * 2.4
            o.location = (.09 * q * math.cos(a), -.17 + .09 * q * math.sin(a), .10 + .10 * q * (1.4 - q)) if d else (0, 0, -3)
            o.scale = (1 - q,) * 3
        cam((lerp(.75, -.25, ease(u)), lerp(-.95, -.70, u), lerp(.62, .22, ease(u))), (0, -.05, lerp(.06, .10, u)), 34, roll=lerp(-.14, .08, u))
        return {}
    return anim


def s_who(S, T):
    """A pair of robot eyes rises over the edge of the table."""
    H = V.Hall(52, fire=False, rain=False)
    n = H.sky.node_tree.nodes.get("Principled BSDF")
    b = V.burghi(False)
    TT = K.empty("tt", (0, -.55, 1.22))
    E, KA = key(TT)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    K.prim("cube", "tb", wd, TT, loc=(0, .05, -.03), scale=(1.8, .42, .03), bevel=.01, size=2)
    E.scale, E.rotation_euler.z = (.85,) * 3, .5
    E.location = (.30, .0, 0)
    warm(.7, (0, -.2, 1.4))
    RD = K.light("AREA", (.6, 2.6, 2.6), 0, (1, .10, .05), 1., (0, 0, 1.4))

    def anim(t, lt, u):
        H.move(t, ())
        n.inputs["Emission Color"].default_value = (.75, .05, .06, 1)
        n.inputs["Emission Strength"].default_value = lerp(.35, .9, u)
        RD.data.energy = lerp(60, 240, u)
        d = tap(lt + 2.1)
        KA.rotation_euler.x = .085 * d
        k = ease(seg(lt, .0, .5))
        place(b, -.18, .02, lerp(-.55, .16, k), .10)
        C.act(t, T.amp(t, "B"), look=(lerp(.7, -.6, ease(seg(lt, 1., 1.2))), -.4), wide=.9, brow=-.6, nod=.08 + .03 * d, tilt=.06, arms=(.5, .5), blink=lt - .8)
        cam((lerp(.9, -.2, ease(u)), lerp(-2.3, -1.9, u), lerp(1.50, 1.62, u)), (.03, 0, lerp(1.42, 1.46, u)), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_wire(S, T):
    """He pulls the wire. It is short, and at its end there is nothing."""
    H = V.Hall(53, fire=False, rain=False)
    n = H.sky.node_tree.nodes.get("Principled BSDF")
    z, sc, A = V.ziad((.10, .30, 0), .0)
    warm(.8)
    RD = K.light("AREA", (.4, 2.6, 2.8), 260, (1, .10, .05), 1., (0, 0, 1.2))
    cp = K.pbr("cop", (.80, .28, .10), .35, 1., bump=1., bscale=60)
    m = 40
    WR = K.mesh("wr", [(0, 0, 0)] * (m * 8), [(j * 8 + q, j * 8 + (q + 1) % 8, (j + 1) * 8 + (q + 1) % 8, (j + 1) * 8 + q) for j in range(m - 1) for q in range(8)], K.pbr("wrb", (.04, .10, .06), .6, coat=.2))
    ST = [K.tube("st", [(0, 0, 0), (.02 * math.cos(a), .02 * math.sin(a), .05), (.05 * math.cos(a), .05 * math.sin(a), .10)], .004, cp) for a in (0, 1.2, 2.5, 3.8, 5.1)]
    SP = [(K.prim("ico_sphere", "sp", K.pbr("spk3", (1, .5, .3), .4, emit=(1, .30, .10), es=6.), None, subdivisions=2, radius=.007), i) for i in range(20)]
    HL = K.light("POINT", (0, 0, 0), 0, (1, .4, .15), .03)
    GR = K.prim("cylinder", "wgr", K.pbr("wrg", (.03, .03, .03), .6, coat=.3), None, radius=.019, depth=.15, vertices=28)      # the insulated end: what he holds (grips.json)

    def anim(t, lt, u):
        H.move(t, ())
        n.inputs["Emission Color"].default_value = (.85, .04, .05, 1)
        n.inputs["Emission Strength"].default_value = 1.0
        k = ease(seg(lt, .15, .9))
        p = Vector((.40, .02, lerp(.92, 1.24, k)))
        hands(z, HANG, ((p.x, p.y, p.z, .5, .6), (-.34, -.30, 1.10, .3, .3)), min(1, k * 1.6))
        K.face(z, brows=.7, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(-.05, -.22, k), pitch=.02, blink=lt - .7)
        sc.rotation_euler = (.05, .08 * math.sin(lt * 2), 0)
        a, c = Vector((-1.7, -.35, .30)), p + Vector((0, -.07, .06))
        P = []
        for j in range(m):
            q = j / (m - 1)
            x = a.lerp(c, q) + Vector((0, 0, -.35 * math.sin(PI * q) * (1.2 - .5 * k)))
            P.append(x)
        tipd = Vector((.10, -.05, .16))
        for j in range(m):
            x = P[j] if j < m - 4 else P[m - 5].lerp(c + tipd, (j - m + 5) / 4)
            for q in range(8):
                b_ = 2 * PI * q / 8
                WR.data.vertices[j * 8 + q].co = x + Vector((0, .012 * math.cos(b_), .012 * math.sin(b_)))
        WR.data.update()
        dr = P[m - 5] - P[m - 9]
        GR.location, GR.rotation_euler = P[m - 7], dr.to_track_quat('Z', 'Y').to_euler()
        tip = c + tipd
        for o in ST:
            o.location, o.rotation_euler = tip, (.2, .5, 0)
        d = tap(lt + 4)
        HL.location, HL.data.energy = tip + Vector((0, -.08, .08)), 2.5 * d
        for o, i in SP:
            q = (lt * 4 + i / 20) % 1
            a_ = i * 2.4
            o.location = tip + Vector((.22 * q * math.cos(a_), .10 * q * math.sin(a_), .08 + .22 * q * (1.2 - 1.6 * q))) if d else (0, 0, -3)
            o.scale = (1 - q,) * 3
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.9, -2.3, u), lerp(1.0, 1.45, u)), (.16, 0, lerp(1.20, 1.38, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def redlights(n=110):
    """Curtains of red light, the kind that comes down to the tropics once in a lifetime."""
    O = []
    for i, (c, y, h, w) in enumerate((((1, .03, .05), 17, 1.6, 5.2), ((1, .10, .06), 20, 2.6, 6.2), ((.75, .035, .02), 23, 4.4, 6.8))):
        ms = [K.pbr("rlm%d%d" % (i, j), c, 1., alpha=al, emit=c, es=1.0) for j, al in enumerate((.05, .16, .30, .26, .20, .15, .10, .06, .03))]
        N = len(ms) + 1
        o = K.mesh("rl", [(0, 0, 0)] * (N * (n + 1)), [(k + j * (n + 1), k + 1 + j * (n + 1), n + 2 + k + j * (n + 1), n + 1 + k + j * (n + 1)) for j in range(N - 1) for k in range(n)], ms[0])
        for m in ms[1:]:
            o.data.materials.append(m)
        for q, pl in enumerate(o.data.polygons):
            pl.material_index = q // n
        o.visible_shadow = False
        O.append((o, i, y, h, w))

    def move(lt):
        for o, i, y, h, w in O:
            for q in range(n + 1):
                x = lerp(-20, 20, q / n)
                d = 1.4 * math.sin(x * .33 + lt * .7 + i * 2) + .6 * math.sin(x * .9 - lt * 1.1 + i)
                b = .6 * math.sin(x * .27 + i) + .25 * math.sin(x * 1.7 + lt * 1.5)
                for j in range(10):
                    f = j / 9
                    o.data.vertices[q + j * (n + 1)].co = (x + .5 * f, y + d, h + b * (1 - .5 * f) + w * f ** 1.3 * (1 + .18 * math.sin(x * .6 + lt + i) + .10 * math.sin(x * 4.7 + i)))
            o.data.update()
    return move


def s_red(S, T):
    """The sky over the lake turns the colour of a warning."""
    Q.dusk(top=(.05, .005, .03), mid=(.22, .015, .05), low=(.55, .08, .07), sun=None, k=.9)
    stars(130, 95)
    mv = redlights()
    g = K.terrain("gd", K.pbr("ngr2", (.05, .07, .07), .95, bump=.5, bscale=10), (26, 7), 90, lambda x, y: .06 * K.fbm(x, y, 1, 4) - .25 * seg(y, 1.5, 3))
    W = K.terrain("lk", K.pbr("hlk", (.01, .025, .05), .08, coat=1., bump=1., bscale=3), (44, 16), 120, lambda x, y: .03 * K.fbm(x * 1.4, y * 1.4, 1, 3))
    W.location = (0, 10.5, -.10)
    K.terrain("mt", K.pbr("hmt2", (.035, .012, .03), .95), (50, 5), 120, lambda x, y: 1.9 * max(0, K.fbm(x * .22 + 3, .4, 0, 4) + .32) * math.exp(-y * y / 2)).location = (0, 18.5, -.1)
    HS = lakehouse((-3.6, 5.0, -.05), .62)
    z, sc, A = V.ziad((.52, .20, 0), PI - .35)
    b = V.burghi(False)
    K.light("AREA", (0, 7, 6), 700, (1, .08, .06), 3, (0, 0, 1))
    K.light("AREA", (-2.5, -4, 2.6), 90, (.55, .62, 1), 1.6, (0, 0, 1))
    K.light("AREA", (2.6, -3, 1.6), 40, (1, .55, .35), 1.4, (0, 0, 1))

    def anim(t, lt, u):
        mv(lt)
        hands(z, HANG, ((.34, -.36, 1.10, .2, .5), (-.34, -.36, 1.10, .2, .5)), ease(seg(lt, .4, 1.)))
        K.face(z, brows=.6, lids=0, jaw=.1, yaw=.35 * math.sin(lt * .9), pitch=-.25, blink=9)
        sc.rotation_euler = (.05, .2 * math.sin(lt * 3), 0)
        k = ease(seg(lt, .4, .9))
        place(b, -.50, .05, 0, lerp(PI - .4, 1.0, k))
        C.act(t, T.amp(t, "B"), look=(lerp(0, -.2, k), .8), wide=.8, brow=-.8, nod=-.15, tilt=.08, arms=(.9, 2.3), blink=lt - 1.3)
        cam((lerp(1.6, -.4, ease(u)), lerp(-3.8, -4.6, u), lerp(.5, 1.0, u)), (0, 1, lerp(1.55, 2.05, u)), 24, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_speak(S, T):
    """The face that has been quiet in the whole film opens its mouth."""
    K.world((.004, .002, .006), 1)
    stars(170, 96, 9, (34, 24), .035)
    R0 = 3.3
    SM = K.pbr("sns", (.85, .16, .01), .9, emit=(1, .13, .005), es=.62, col2=(1, .42, .03), cscale=2.4, bump=1., bscale=6)
    SU = K.empty("su", (0, 6, 0))
    o = K.prim("uv_sphere", "s0", SM, SU, scale=(R0,) * 3, segments=200, ring_count=130)
    base = [w.co.copy() for w in o.data.vertices]
    e = Z5.eyes(SU, .42, .85, -3.02, .75)
    MO = K.prim("uv_sphere", "mo", K.pbr("smo", (.10, .008, .004), .8), SU, loc=(0, -3.15, -.75), scale=(.5, .10, .1), segments=50, ring_count=30)
    BR = [K.tube("br", [(q * .45, -3.05, 1.42), (q * .90, -2.95, 1.62), (q * 1.35, -2.72, 1.45)], .075, K.pbr("sbr", (.30, .03, .01), .8), SU, taper=(.7, 1.2, .5)) for q in (-1, 1)]
    fm = [K.pbr("flr%d" % i, c, .6, emit=c2, es=e_) for i, (c, c2, e_) in enumerate((((1, .3, .05), (1, .08, .003), 1.0), ((1, .5, .1), (1, .24, .015), 1.3)))]
    LP = []
    for i, (a, w, h) in enumerate(((.55, .20, 1.3), (1.05, .13, .8), (2.15, .22, 1.7), (2.75, .12, .7), (-.35, .15, .9), (3.6, .17, 1.1))):       # loops of fire on the rim
        E = K.empty("lp", (0, 0, 0), SU)
        for k in range(4):
            s = 1 - .16 * k
            pts = [Vector(((R0 - .12) * math.cos(a + w * s * q) + h * s * (1 - q * q) * math.cos(a), -.25 + .12 * k, (R0 - .12) * math.sin(a + w * s * q) + h * s * (1 - q * q) * math.sin(a))) for q in (-1, -.8, -.4, 0, .4, .8, 1)]
            K.tube("l", pts, .055 - .008 * k, fm[k % 2], E, taper=(1.5, 1, .8, .7, .8, 1, 1.5))
        LP.append((E, a, i))
    G = earth(.17)
    G.location = (-2.05, -.9, -1.05)
    MN = K.prim("uv_sphere", "mn", K.pbr("mnm2", (.80, .80, .74), .9, bump=.9, bscale=3, emit=(.8, .86, 1), es=.35), None, scale=(.045,) * 3)
    r = random.Random(3)
    PR = [(K.prim("ico_sphere", "pr", fm[1], None, subdivisions=2, radius=.022), r.uniform(-.55, .55), r.uniform(-.5, .5), r.random()) for _ in range(90)]
    K.light("AREA", (0, -5, 2.5), 60, (.5, .6, 1), 2, (0, 0, 0))
    K.light("POINT", (.3, 1.3, -.3), 260, (1, .40, .10), 1.)

    def anim(t, lt, u):
        W = T.we(11) - T.w(11) + .3
        s1 = T.w(11, min(2, len(T.lines[11]["words"]) - 1)) - T.w(11) + .3
        k = ease(seg(lt, s1, s1 + .5))                                      # it wakes
        for i, c in enumerate(base):
            q = 1 + .012 * math.sin(c.x * 9 + 2.5 * lt) * math.sin(c.z * 8 - 2 * lt) + .010 * K.fbm(c.x * 4 + .4 * lt, c.y * 4, c.z * 4, 2)
            o.data.vertices[i].co = c * q
        o.data.update()
        sp = max(0, math.sin(lt * 10)) * (lt > W - 1.6) * k
        Z5.look(e, lerp(.2, -.55, ease(seg(lt, s1 + .5, s1 + .9))), lerp(-.4, -.45, k), .42, 9, .3 * k)
        for x, _ in e:
            x.scale.z *= lerp(.05, 1, k)
        MO.scale = (.55 + .10 * sp, .10, .07 + .42 * sp + .10 * k)
        for q, x in zip((-1, 1), BR):
            x.rotation_euler.y = q * .10 * k
            x.location.z = lerp(-.25, 0, k)
        for E, a, i in LP:
            g = .72 + .28 * math.sin(lt * 1.7 + i * 1.3) + .25 * k
            E.scale = (1 + .10 * (g - 1), 1, 1 + .10 * (g - 1))
        G.rotation_euler = (.25, 0, lt)
        MN.location = G.location + Vector((.36 * math.cos(lt * 1.4), .36 * math.sin(lt * 1.4), .06))
        d = Vector((-2.05, -.9, -1.05)) - Vector((-.2, 2.9, -.8))
        for x, a, b, p in PR:                                               # what it says travels to us
            q = (lt * .55 + p) % 1
            on = lt > s1 + .5 + .6 * p
            x.location = Vector((-.2, 2.9, -.8)) + d * q * .93 + Vector((a, 0, b)) * (.25 + q * .8) if on else (0, 0, -30)
            x.scale = (.7 + .8 * (1 - q),) * 3
        cam((lerp(-2.5, -.5, ease(u)), lerp(-3.2, -7.6, ease(u)), lerp(-1.1, .5, ease(u))), (lerp(-1.6, 0, ease(u)), 1.0, lerp(-.75, .10, ease(u))), 27, roll=lerp(.12, -.05, u))
        return {}
    return anim
