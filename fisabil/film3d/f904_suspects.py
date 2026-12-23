"""FILM 9, scene 4: an identity parade. A visitor from space, a giant magnet, a ghost with a shopping trolley; and at the end a real suspect, who dances.

Lines: 0 Z let us begin with the strangest suspects | 1 B number one: visitors from space! | 2 Z they cross the galaxy to push a stone? | 3 B maybe they were cleaning the place | 4 B number two: a giant magnet! | 5 Z a magnet does not pull this stone, it is dolomite | 6 B but it pulls me! Ziad! help! | 7 Z all of these are tales without proof | 8 B everybody out! with the red card! | 9 Z we want a real suspect. and here it is, dancing
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import race as R
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(5, 5, "Wikipedia: Sailing stones"), (7, 7, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_parade)), dict(t0=w(1) - .3, f=live(s_aliens)), dict(t0=w(2) - .3, f=live(s_galaxy)), dict(t0=w(3) - .3, f=live(s_clean)), dict(t0=w(4) - .3, f=live(s_magnet)), dict(t0=w(5) - .3, f=live(s_nopull)),
            dict(t0=w(6) - .3, f=live(s_help)), dict(t0=w(7) - .3, f=live(s_noproof)), dict(t0=w(8) - .3, f=live(s_redcard)), dict(t0=w(9) - .3, f=live(s_dancer))]


def alien(par=None, s=1.):
    """A small three-eyed visitor, green, polite. Returns (root, head, arms). Height .75 s."""
    E = K.empty("al", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, m2 = K.pbr("alg", (.22, .62, .06), .35, coat=.5, sss=.3, bump=.2, bscale=25), K.pbr("alb", (.62, .84, .20), .4, sss=.3)
    K.prim("uv_sphere", "al", m, E, loc=(0, 0, .22), scale=(.13, .11, .17), segments=40, ring_count=26)
    K.prim("uv_sphere", "al", m2, E, loc=(0, -.045, .20), scale=(.095, .08, .13), segments=30, ring_count=20)
    H = K.empty("alh", (0, 0, .42), E)
    K.prim("uv_sphere", "al", m, H, loc=(0, 0, .10), scale=(.21, .16, .15), segments=48, ring_count=30)
    for i, x in enumerate((-.11, 0, .11)):
        K.tube("al", [(x, -.02, .20), (x * 1.3, -.03, .30)], .020, m, H)
        K.prim("uv_sphere", "al", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), H, loc=(x * 1.35, -.04, .33), radius=.052, segments=26, ring_count=18)
        K.prim("uv_sphere", "al", K.pbr("5k", (.012, .012, .02), .3, coat=.6), H, loc=(x * 1.35, -.085, .335), scale=(.024, .014, .028), segments=16, ring_count=10)
    K.tube("al", [(-.07, -.145, .07), (0, -.165, .045), (.07, -.145, .07)], .008, K.pbr("5k", (.012, .012, .02), .3, coat=.6), H)
    AR = []
    for q in (-1, 1):
        a = K.empty("ala", (q * .11, -.01, .30), E)
        K.tube("al", [(0, 0, 0), (q * .08, -.03, -.05), (q * .13, -.07, -.02)], .020, m, a)
        for j in (-1, 0, 1):
            K.tube("al", [(q * .13, -.07, -.02), (q * .155, -.10, .015 + .025 * j), (q * .16, -.12, .02 + .04 * j)], .009, m, a)
        AR.append(a)
        K.tube("al", [(q * .05, 0, .08), (q * .06, -.01, .03), (q * .065, -.06, .012)], .026, m, E)
    return E, H, AR


def saucer(par=None, s=1.):
    """Their car. Returns (root, ring of lamps)."""
    E = K.empty("ufo", (0, 0, 0), par)
    E.scale = (s,) * 3
    st = K.pbr("ufs", (.50, .56, .55), .20, .95)
    V.lathe("uf", [(0, -.20), (.35, -.18), (.75, -.06), (1.0, .02), (.98, .06), (.62, .15), (.36, .20)], st, E, n=90)
    K.keep(K.prim("uv_sphere", "uf", K.pbr("ufg", (.55, 1, .75), .03, coat=1., alpha=.28), E, loc=(0, 0, .17), scale=(.38, .38, .34), segments=50, ring_count=30), lambda c: c.z > 0)
    K.prim("uv_sphere", "uf", K.pbr("ufl", (.45, 1, .5), .3, emit=(.25, 1, .35), es=3), E, loc=(0, 0, -.19), scale=(.24, .24, .05), segments=40, ring_count=16)
    L = []
    for i in range(14):
        a = 2 * PI * i / 14
        L.append(K.prim("uv_sphere", "uf", K.pbr("ufa%d" % (i % 2), ((1, .55, .05), (.9, .08, .02))[i % 2], .3, emit=((1, .45, .03), (1, .05, .01))[i % 2], es=4), E, loc=(.88 * math.cos(a), .88 * math.sin(a), -.03), radius=.055, segments=16, ring_count=10))
    return E, L


def magnet(par=None, s=1.):
    """A red horseshoe with cream ends, the opening downwards. Radius .5 s, origin at the opening."""
    E = K.empty("mag", (0, 0, 0), par)
    E.scale = (s,) * 3
    rd, cr = K.pbr("mgr", R.RED, .3, coat=.8), K.pbr("mgc", (.80, .74, .62), .2, .9)
    for m, pts in ((rd, [(-.42, 0, .22), (-.42, 0, .55)] + [(-.42 * math.cos(a), 0, .55 + .42 * math.sin(a)) for a in np.linspace(.2, PI - .2, 9)] + [(.42, 0, .55), (.42, 0, .22)]), (cr, [(-.42, 0, 0), (-.42, 0, .22)]), (cr, [(.42, 0, 0), (.42, 0, .22)])):
        K.tube("mg", pts, .145, m, E)
    for x in (-.42, .42):
        K.prim("cylinder", "mg", cr, E, loc=(x, 0, 0), radius=.145, depth=.012, vertices=50)
    return E


def trolley(par=None):
    """A ghost with a shopping trolley."""
    G = K.empty("gh", (0, 0, 0), par)
    m, bk, st = K.pbr("shw", (.95, .90, .76), .7, bump=.15, bscale=8, sss=.2), K.pbr("5k", (.012, .012, .02), .3, coat=.6), K.pbr("5s", (.75, .78, .80), .15, 1.)
    n, prof = 72, [(.0, 1.05), (.12, 1.03), (.20, .95), (.24, .80), (.28, .50), (.34, .22), (.40, .06)]
    v = []
    for j, (r, z_) in enumerate(prof):
        for i in range(n):
            a = 2 * PI * i / n
            k = 1 + .13 * max(0, j - 2) / 4 * math.sin(a * 8)
            v.append((r * k * math.cos(a), r * k * math.sin(a), z_ + .03 * max(0, j - 4) * math.sin(a * 5)))
    K.mesh("gh", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, G)
    for s in (-1, 1):
        K.prim("uv_sphere", "gh", bk, G, loc=(s * .075, -.185, .86), scale=(.035, .025, .050), segments=20, ring_count=14)
        K.tube("gh", [(s * .20, 0, .72), (s * .26, -.18, .66), (s * .20, -.36, .66)], .05, m, G, [1.2, 1, .7])
    TR = K.empty("tr", (0, -.62, 0), G)
    for i in range(7):
        x = -.21 + .07 * i
        K.tube("tr", [(x, .24, .62), (x, .20, .30), (x * .8, -.24, .34), (x * .8, -.30, .60)], .007, st, TR)
    for z_ in (.38, .46, .54, .62):
        K.tube("tr", [(-.21, .23, z_), (-.17, -.27, z_)], .007, st, TR)
        K.tube("tr", [(.21, .23, z_), (.17, -.27, z_)], .007, st, TR)
        K.tube("tr", [(-.17, -.27, z_), (.17, -.27, z_)], .007, st, TR)
    K.tube("tr", [(-.21, .26, .68), (0, .27, .68), (.21, .26, .68)], .018, K.pbr("trr", R.RED, .4), TR)
    for x in (-.16, .16):
        for y in (-.20, .20):
            K.tube("tr", [(x, y, .30), (x, y, .10)], .010, st, TR)
            K.prim("torus", "tr", bk, TR, loc=(x, y, .055), rot=(0, PI / 2, 0), major_radius=.038, minor_radius=.016, major_segments=24)
    o = R.stone(.17, 5, name="ts")
    o.parent, o.location = TR, (0, -.02, .36)
    return G


def stage(seed=40):
    """The identity parade: a wall with height lines, a wooden step, three spots from above."""
    R.lake("night", seed=seed)
    wl = K.pbr("prw", (.80, .50, .20), .7, bump=.1, bscale=20)
    K.prim("cube", "wl", wl, None, loc=(0, 1.55, 1.25), scale=(3.0, .06, 1.25), size=2, bevel=.02)
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    for i in range(1, 9):
        K.prim("cube", "wl", bk if i % 2 else K.pbr("prr", R.RED, .6), None, loc=(0, 1.485, .28 * i), scale=(3.0, .004, .008), size=2)
        for x in (-2.75, 2.75):
            V.digits(R.ar(i * 30), bk, .22, .004, .004, None, (x, 1.48, .28 * i + .02))
    K.prim("cube", "wl", K.pbr("bnc", (.30, .11, .03), .6, bump=.3, bscale=8), None, loc=(0, 1.0, .08), scale=(3.0, .55, .08), size=2, bevel=.015)
    for x in (-1.7, 0, 1.7):
        K.light("SPOT", (x * .8, -.6, 4.6), 420, (1, .82, .50), .10, (x, 1.0, .4), angle=24, blend=.35)
        K.prim("cone", "lp", K.pbr("fst", (.10, .13, .14), .4, .8), None, loc=(x * .8, -.6, 4.65), radius1=.30, radius2=.08, depth=.3, vertices=40)


def s_parade(S, T):
    """Let us begin with the strangest ones. Spot, spot, spot: a visitor from space, a magnet as big as a cow, a ghost with a shopping trolley. All of them look very innocent."""
    stage(40)
    A_, AH, AA = alien(None, 1.45)
    A_.location = (-1.25, .85, .16)
    M = magnet(None, .95)
    M.location = (0, 1.0, .17)
    G = trolley()
    G.location, G.rotation_euler.z = (1.25, 1.25, .16), .2
    z = R.ziad((-2.15, -.10, 0), .75)
    b = R.burghi()
    SP = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SPOT"]

    def anim(t, lt, u):
        for i, o in enumerate(SP):
            o.data.energy = 420 * seg(lt, .25 + .45 * i, .32 + .45 * i)
        AH.rotation_euler = (0, .12 * math.sin(lt * 2), .5 * math.sin(lt * 1.3))
        M.rotation_euler.z = .25 * math.sin(lt * 1.1)
        G.location.z = .20 + .04 * math.sin(lt * 2.5)
        place(b, 2.15, -.25, 0, -.75)
        C.act(t, 0, look=(-.7, .2), wide=.3, brow=.5, yaw=-.2 + .2 * math.sin(lt * 1.2), arms=(.5, .9), blink=lt - 1.0)
        hands(z, HANG, ((.48, -.34, 1.24, .1, .9), HANG[1]), ease(seg(lt, .2, .7)))
        K.face(z, brows=.5, lids=.2, jaw=T.amp(t, "Z"), yaw=lerp(-.2, .6, seg(lt, .7, 1.4)), blink=lt - 1.8)
        S3.wear(z)
        cam((lerp(2.0, -.4, ease(u)), lerp(-3.9, -4.6, u), lerp(.9, 1.5, u)), (lerp(.2, .0, u), .6, lerp(1.0, 1.05, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_aliens(S, T):
    """Number one: visitors from space! A saucer stands over the lake, a green light, and in the light an alien with both hands up, in front of a very serious commentator."""
    R.lake("night", seed=41, key=.7)
    U, L = saucer(None, 1.25)
    A_, AH, AA = alien(None, 1.5)
    K.prim("cone", "bm", K.pbr("ufb", (.4, 1, .5), .5, alpha=.10, emit=(.25, 1, .40), es=.5), None, loc=(.70, .9, 1.35), radius1=.85, radius2=.28, depth=2.7, vertices=60, end_fill_type="NOTHING")
    SP = K.light("SPOT", (.70, .9, 2.65), 900, (.35, 1, .50), .1, (.70, .9, 0), angle=36, blend=.2)
    b = R.burghi()
    ST = R.stone(.22, 5)
    ST.location = (1.35, .30, 0)

    def anim(t, lt, u):
        U.location = (.70 + .06 * math.sin(lt * 1.7), .9, 2.85 + .05 * math.sin(lt * 2.3))
        U.rotation_euler = (.12 * math.sin(lt * 1.3), .10 * math.sin(lt * 1.9), lt * 1.2)
        for i, o in enumerate(L):
            o.hide_render = int(lt * 6 + i) % 3 == 0
        A_.location, A_.rotation_euler = (.70, .75, lerp(1.5, .02, ease(seg(lt, .0, .7)))), (0, 0, -.35)
        AH.rotation_euler = (-.05, .1 * math.sin(lt * 3), -.3)
        for i, a in enumerate(AA):
            a.rotation_euler = (0, (2 * i - 1) * -(1.1 + .1 * math.sin(lt * 9)), 0)
        place(b, -.70, -.05, 0, .60)
        C.act(t, T.amp(t, "B"), look=(.6, .1), wide=.4, brow=.8, yaw=.25, arms=(.7, 1.65 + .1 * math.sin(lt * 7)), blink=lt - 1.2)
        cam((lerp(-1.8, .1, ease(u)), lerp(-3.4, -4.0, u), lerp(.5, 1.0, u)), (lerp(.0, .15, u), .4, lerp(1.25, 1.35, u)), 24, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_galaxy(S, T):
    """They cross a galaxy, to push a stone? A spiral of a hundred thousand lamps, a dotted line right through it, a very small saucer; and at the end of the line a button: 'stone, 15 kg, 4 m to the left'."""
    K.world((.004, .012, .016), 1)
    import nerves as W
    q = random.Random(7)
    N = 900
    D1, D2 = W.Dots(N, (1, .45, .08), 1.8, "ga"), W.Dots(N, (.02, .50, .28), 1.1, "gb")
    P = [[], []]
    for k in range(2):
        for i in range(N):
            r = .15 + 3.0 * q.random() ** .8
            a = r * 1.55 + PI * k + q.gauss(0, .28) + (PI if q.random() < .5 and r < .6 else 0)
            P[k].append((r * math.cos(a), r * math.sin(a), q.gauss(0, .07) * (1.6 - .4 * r)))
    P = [np.array(p) for p in P]
    RR = [np.array([q.choice((.007, .010, .014, .020)) for _ in range(N)]) for _ in range(2)]
    CO = K.prim("uv_sphere", "co", K.pbr("cor", (1, .75, .4), .5, emit=(1, .60, .22), es=3.5), None, scale=(.30, .30, .20), segments=40, ring_count=24)
    E = K.empty("tilt", (.1, 1.0, 1.25))
    E.rotation_euler = (.95, .18, 0)
    for o in (D1.o, D2.o, CO):
        o.parent = E
    U, L = saucer(None, .16)
    ds = K.pbr("dsh", (1, .84, .5), .4, emit=(1, .72, .3), es=2.)
    path = lambda s: Vector((lerp(-2.7, 2.15, s), lerp(2.0, -.9, s), lerp(2.6, .62, s) + .55 * math.sin(PI * s) + .10 * math.sin(s * 14)))
    DS = [K.prim("uv_sphere", "ds", ds, None, loc=path(i / 34), radius=.017, segments=10, ring_count=8) for i in range(35)]
    G = K.prim("ico_sphere", "gd", K.pbr("gdm", (.62, .30, .10), .9, bump=.6, bscale=9, col2=(.32, .14, .05)), None, loc=(2.25, -.95, -.02), radius=.62, subdivisions=5)
    ST = R.bolt(.17)
    ST.location = (2.17, -1.05, .56)
    K.light("AREA", (.6, -4, 3.4), 160, (1, .84, .6), 1.5, (1.8, -.8, .5))

    def anim(t, lt, u):
        for D_, p, r, k in ((D1, P[0], RR[0], .16), (D2, P[1], RR[1], .16)):
            a = lt * k
            c, s = math.cos(a), math.sin(a)
            D_.set(np.stack([p[:, 0] * c - p[:, 1] * s, p[:, 0] * s + p[:, 1] * c, p[:, 2]], 1), r)
        v = ease(seg(lt, .1, 2.4)) * .97
        U.location = path(v) + Vector((0, 0, .02 * math.sin(lt * 9)))
        U.rotation_euler = (.2, .25 * math.cos(lt * 3), lt * 4)
        for i, o in enumerate(DS):
            o.hide_render = i / 34 > v
        cam((lerp(-1.0, .9, ease(u)), lerp(-4.4, -4.1, u), lerp(1.9, 1.35, u)), (lerp(-.2, .55, u), .2, lerp(1.35, 1.10, u)), 26, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_clean(S, T):
    """Maybe they were cleaning up. The alien wears an apron; he lifts the stone, dusts underneath, puts it down again; a little further to the left."""
    R.lake("night", seed=42)
    R.groove([(x, .30) for x in np.linspace(-9, .2, 60)], .16)
    A_, AH, AA = alien(None, 1.75)
    ap = K.pbr("apr", (1, .56, .06), .7, bump=.2, bscale=50)
    K.mesh("ap", [(x * .115, -.135 - .012 * math.cos(x * 1.4) - (.02 if j == 0 else 0), .06 + .30 * j) for j in range(2) for x in np.linspace(-1, 1, 14)], [(i, i + 1, 15 + i, 14 + i) for i in range(13)], ap, A_).modifiers.new("t", "SOLIDIFY").thickness = .008
    ST = R.bolt(.27)
    HD = K.empty("dst", (0, 0, 0))
    K.tube("ds", [(0, 0, 0), (0, 0, .30)], .012, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), HD)
    FE = [K.tube("ds", [(0, 0, .28), (.06 * math.cos(a), .06 * math.sin(a), .36), (.10 * math.cos(a + .4), .10 * math.sin(a + .4), .44 + .03 * (i % 3))], .016, K.pbr("fe%d" % (i % 2), ((.80, .05, .02), (1, .55, .05))[i % 2], .9), HD, [.6, 1.5, .5]) for i, a in enumerate(np.linspace(0, 2 * PI, 14, endpoint=False))]
    b = R.burghi()
    D = R.Dust(16, seed=6, size=.05)

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        A_.location, A_.rotation_euler.z = (.55, .62, .02 * abs(s)), -.20
        AH.rotation_euler = (.12, .06 * s, -.2)
        up = ease(seg(lt, .1, .5)) * (1 - ease(seg(lt, 1.8, 2.3)))
        ST.location = (.30 - .40 * ease(seg(lt, .8, 1.9)), .15, .52 * up)
        ST.rotation_euler = (0, .10 * math.sin(lt * 6) * up, 0)
        AA[0].rotation_euler = (-.4 - .6 * up, .2, 0)
        AA[1].rotation_euler = (-.7 + .3 * s, -.2, 0)
        HD.location = (.62 + .15 * s, .10, .42)
        HD.rotation_euler = (PI * .92, .35 * s, 0)
        D.move(t, (.45, .05), (.2, -.2), .8, 1.2)
        place(b, -1.0, .15, 0, .50)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=.2, brow=.7, yaw=.2, tilt=.10, arms=(.6, 1.2 + .1 * s), blink=lt - 1.0)
        cam((lerp(1.5, -.2, ease(u)), lerp(-3.0, -3.6, u), lerp(1.5, 1.0, u)), (lerp(.05, -.10, u), .2, lerp(.72, .78, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def bigmag(seed):
    R.lake("dusk", seed=seed)
    M = magnet(None, 1.45)
    ch = K.pbr("fst", (.10, .13, .14), .4, .8)
    K.tube("cr", [(3.6, 2.6, 0), (3.6, 2.6, 4.4), (.4, 1.2, 4.6)], .09, ch)
    CB = K.tube("cr", [(.4, 1.2, 4.6), (.4, 1.0, 3.0)], .022, ch)
    return M, CB


def arcs(n=7, col=(1, .55, .05)):
    m = K.pbr("arc", col, .4, alpha=.5, emit=(1, .42, .04), es=1.4)
    return [K.prim("torus", "ac", m, None, major_radius=1, minor_radius=.020, major_segments=70) for _ in range(n)]


def s_magnet(S, T):
    """Number two: a giant magnet! It hangs from a crane over the lake, hums, and everything that has a screw in it stands up: tins, spoons, a bicycle bell."""
    M, CB = bigmag(43)
    b = R.burghi()
    st = K.pbr("5s", (.75, .78, .80), .15, 1.)
    q = random.Random(9)
    IT = []
    for i in range(14):
        E = K.empty("it", (0, 0, 0))
        k = i % 4
        if k == 0:
            K.prim("cylinder", "it", K.pbr("tin", (.80, .16, .03), .3, .6), E, radius=.06, depth=.15, vertices=30, bevel=.006)
        elif k == 1:
            K.tube("it", [(0, 0, -.10), (0, 0, .08)], .009, st, E)
            K.prim("uv_sphere", "it", st, E, loc=(0, 0, .12), scale=(.030, .010, .045), segments=20, ring_count=12)
        elif k == 2:
            K.prim("cylinder", "it", st, E, radius=.055, depth=.03, vertices=6, bevel=.004)
        else:
            V.lathe("it", [(0, .06), (.05, .05), (.07, .0), (.075, -.01)], K.pbr("gol", (1, .66, .22), .22, 1.), E, n=40)
        IT.append((E, q.uniform(-1.6, 1.8), q.uniform(-.2, 1.6), q.uniform(.3, 1.1), q.uniform(-.55, .55), q.uniform(0, 6)))

    def anim(t, lt, u):
        s = .10 * math.sin(lt * 1.9)
        M.location, M.rotation_euler = (.4 + s, 1.0, 1.75), (0, -s, .15 * math.sin(lt))
        for E, x, y, t0, dx, a in IT:
            v = lt - t0
            k = min(1, max(0, v)) ** 2
            E.location = (lerp(x, .4 + s + (.61 if dx > 0 else -.61) + dx * .25, k), lerp(y, 1.0 + .1 * dx, k), lerp(.06, 1.62 - .10 * abs(dx), k))
            E.rotation_euler = (a + (lt * 5) * (0 < v < 1), a * 2, a)
        k = seg(lt, 1.2, 1.8)
        place(b, -.95, -.30, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, .6), wide=.6, brow=.6, yaw=.15, nod=-.12, tilt=.10 * k, arms=(.9 + .8 * k, 2.1), blink=lt - .8)
        cam((lerp(1.9, .2, ease(u)), lerp(-3.4, -4.1, u), lerp(.5, 1.1, u)), (lerp(.05, .0, u), .4, lerp(1.45, 1.38, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_nopull(S, T):
    """A magnet does not pull this stone; she is dolomite. Cut open she shows creamy sugar crystals. Ziad moves a hand magnet over her: no. To the whistle: yes, tschack."""
    R.lake("dusk", seed=44)
    ST = R.stone(.36, 3, None, None, "cut")
    ST.location = (.42, -.30, 0)
    o = ST.children[0]
    K.keep(o, lambda c: c.x < .28)                                                       # one side sawn off
    q = random.Random(4)
    cr = K.pbr("dcr", (1, .74, .42), .15, coat=1., sss=.3)
    c2 = K.pbr("dcr2", (.86, .52, .24), .2, coat=.6, sss=.2)
    BS = K.empty("cs", (.28 * .36 + .42, -.30, .47 * .36))
    for i in range(150):
        a, r = q.uniform(0, 2 * PI), .30 * q.random() ** .5
        y, z_ = r * math.cos(a), .82 * r * math.sin(a)
        if z_ < -.15:
            continue
        K.prim("cube", "cs", (cr, c2)[i % 3 == 0], BS, loc=(q.uniform(-.02, .02), y, z_), rot=(q.uniform(0, 1.5), q.uniform(-.5, .5), q.uniform(-.5, .5)), scale=(q.uniform(.012, .035),) * 3, size=2, bevel=.003)
    HM = magnet(None, .34)
    z = R.ziad((-.42, .28, 0), .30)
    b = R.burghi()

    def anim(t, lt, u):
        ST.rotation_euler.z = 0
        w = math.sin(lt * 2.6)
        hx, hz = .40 + .14 * w, .74 + .04 * math.cos(lt * 5)
        HM.location, HM.rotation_euler = (hx, -.32, hz), (0, .12 * w, .2)
        place(b, 1.45, .55, 0, -.45)
        C.act(t, 0, look=(-.7, -.2), wide=.3, brow=.3, yaw=-.2, arms=(.5, .5), blink=lt - 1.6)
        hands(z, HANG, ((hx + .42 - .05, -.50, hz + .27, .1, .9), (-.30, -.36, 1.05, .1, .8)), ease(seg(lt, .0, .4)))
        K.face(z, brows=.4, lids=.12, jaw=T.amp(t, "Z"), yaw=.35, pitch=.20, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.9, .7, ease(u)), lerp(-2.1, -2.9, u), lerp(.75, 1.05, u)), (lerp(.40, .22, u), -.05, lerp(.45, .74, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_help(S, T):
    """But it pulls ME! Ziad, help! He hangs from the magnet by the head, horizontally, legs of a robot kicking the air; the coach holds him by the wheel."""
    M, CB = bigmag(45)
    b = R.burghi(cap=False)
    PV = K.empty("pv", (0, 0, 0))
    b.parent = PV
    z = R.ziad((-1.12, .70, 0), .75)
    A_ = arcs(3)

    def anim(t, lt, u):
        s = .12 * math.sin(lt * 2.7)
        M.location, M.rotation_euler = (.75 + s, 1.0, 2.05), (0, -.10 + s, 0)
        k = ease(seg(lt, .0, .55))
        q = math.sin(lt * 11)
        PV.location = (lerp(-.7, .20 + s, k), .55, lerp(0, .82, k))
        PV.rotation_euler = (0, lerp(0, .72, k) + .06 * math.sin(lt * 5), 0)
        place(b, 0, 0, 0, .15)
        C.act(t, T.amp(t, "B"), look=(-.6, -.2), wide=1, brow=-1, yaw=-.2 + .1 * q, arms=(1.6 + .6 * q, 1.6 - .6 * q), blink=9, shake=.8)
        for i, o in enumerate(A_):
            v = (lt * 1.3 + i / 3) % 1
            o.location = (.75 + s, .95, 2.02 + .10 * v)
            o.scale = (.55 + .45 * (1 - v),) * 2 + (1,)
            o.rotation_euler = (.25, -.1, 0)
            o.hide_render = True
        hands(z, HANG, ((.30, -.62, 1.02 + .03 * q, .0, 1.4), (-.06, -.62, .94 + .03 * q, .0, 1.4)), ease(seg(lt, .35, .7)))
        K.face(z, brows=.9, lids=.2, jaw=.3, yaw=.35, pitch=-.05, blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.5, -4.0, u), lerp(.6, 1.1, u)), (lerp(-.15, .0, u), .5, lerp(1.10, 1.22, u)), 25, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_noproof(S, T):
    """And all of these are tales without a proof. The scales of evidence: on the left the three suspects in small, on the right, on the pan 'proof', lies nothing. A fly considers it."""
    R.lake("dusk", seed=46)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    B = K.empty("sc", (.45, .45, 0))
    V.lathe("sc", [(0, 0), (.32, 0), (.34, .03), (.14, .09), (.05, .16), (.035, .5), (.03, 1.72), (0, 1.75)], go, B, n=60)
    BM = K.empty("bm", (0, 0, 1.62), B)
    K.tube("sc", [(-.88, 0, -.02), (-.4, 0, .05), (0, 0, .02), (.4, 0, .05), (.88, 0, -.02)], .026, go, BM)
    K.prim("uv_sphere", "sc", go, BM, loc=(0, 0, .05), radius=.06, segments=24, ring_count=16)
    PN = []
    for s in (-1, 1):
        P = K.empty("pn", (s * .88, 0, -.02), BM)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("sc", [(0, 0, 0), (.36 * math.cos(a), .36 * math.sin(a), -.62)], .006, go, P)
        V.lathe("sc", [(0, -.70), (.22, -.69), (.37, -.62), (.38, -.615), (.22, -.675), (0, -.68)], go, P, n=60)
        PN.append((P, s))
    A_, AH, AA = alien(PN[0][0], .55)
    A_.location = (-.14, -.05, -.68)
    m = magnet(PN[0][0], .30)
    m.location, m.rotation_euler = (.10, -.10, -.67), (0, 0, .3)
    G = trolley(PN[0][0])
    G.scale, G.location, G.rotation_euler.z = (.36,) * 3, (.06, .14, -.68), .3
    PL = K.empty("tg", (0, -.40, -.80), PN[1][0])                                        # a price tag with a zero
    K.prim("cube", "tg", K.pbr("bbc", (1, .80, .46), .6), PL, scale=(.11, .008, .085), size=2, bevel=.006)
    V.digits(R.ar(0), K.pbr("bbn", (.70, .03, .01), .4), .42, .004, .010, PL, (0, -.012, -.12))
    z = R.ziad((-1.35, .10, 0), .45)
    b = R.burghi()

    def anim(t, lt, u):
        a = -.05 + .26 * math.exp(-.9 * lt) * math.cos(lt * 4.2)
        a = a if lt > 0 else 0
        BM.rotation_euler.y = a
        for P, s in PN:
            P.rotation_euler.y = -a + .04 * math.sin(lt * 3 + s)
        AH.rotation_euler.z = .4 * math.sin(lt * 2)
        place(b, 2.10, .40, 0, -.55)
        C.act(t, 0, look=(-.7, .1), wide=.3, brow=-.6, yaw=-.2, nod=.06, arms=(.4, .4), blink=lt - 1.4)
        hands(z, HANG, ((.44, -.40, 1.22, .1, .9), (-.40, -.36, 1.12, .1, .9)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.3, lids=.28, jaw=T.amp(t, "Z"), yaw=lerp(.55, .15, u), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(2.0, .2, ease(u)), lerp(-3.3, -4.3, u), lerp(1.7, 1.25, u)), (lerp(.6, .30, u), .3, lerp(1.10, 1.02, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_redcard(S, T):
    """Everybody out! With the red card! He holds it higher than himself. The alien, the ghost and the magnet leave the field with hanging heads, one behind the other."""
    stage(47)
    b = R.burghi()
    A_, AH, AA = alien(None, 1.3)
    M = magnet(None, .60)
    G = trolley()
    G.scale = (.9,) * 3
    CD = K.empty("cd", (0, 0, 0))
    K.prim("cube", "cd", K.pbr("rcd", (.86, .03, .01), .35, coat=.6, emit=(1, .03, .01), es=.3), CD, scale=(.13, .008, .19), size=2, bevel=.008)

    def anim(t, lt, u):
        for i, (E, z0) in enumerate(((A_, .02), (M, .06), (G, .02))):
            x = -.35 + .85 * i * .95 + .62 * lt
            E.location = (x + .35, .15 + .06 * i, z0 + .07 * abs(math.sin(lt * 6 + i)))
            E.rotation_euler = (.0, .10 * math.sin(lt * 6 + i), PI / 2 - .25)
        AH.rotation_euler = (.45, 0, 0)
        j = abs(math.sin(lt * 7))
        place(b, -.85, -.30, .05 * j, .35)
        C.act(t, T.amp(t, "B"), look=(.7, .1), wide=.5, brow=-.9, yaw=.25, arms=(.6, 2.75 + .1 * math.sin(lt * 9)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_hand.1"].matrix_world.translation
        CD.location, CD.rotation_euler = c + Vector((.01, -.06, .24)), (0, .15 * math.sin(lt * 8), .2)
        cam((lerp(-1.7, .3, ease(u)), lerp(-3.0, -3.9, u), lerp(.5, 1.05, u)), (lerp(-.35, .12, u), .1, lerp(1.0, .98, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def twister(h=3.4, n=9000, r0=.10, r1=.85, col=((.78, .34, .05), (.50, .18, .02), (.88, .46, .10)), seed=1):
    """A dust devil: thousands of grains on a spiral and some soft skirts. Returns move(t, at, lean, k)."""
    import nerves as W
    q = random.Random(seed)
    G = []
    for c in col:
        m = n // len(col)
        D = W.Dots(m, c, .03, "tw", None)
        a = np.array([(q.random(), q.uniform(0, 2 * PI), q.gauss(1, .16), q.uniform(.6, 1.4), q.choice((.003, .005, .007, .010))) for _ in range(m)])
        G.append((D, a))
    prof = lambda s: r0 + (r1 - r0) * s ** 1.5 + .16 * np.exp(-(s / .06) ** 2)
    sk = [K.pbr("twk%d" % i, c, 1., alpha=a) for i, (c, a) in enumerate((((.80, .36, .07), .62), ((.56, .22, .03), .55), ((.88, .46, .12), .45)))]
    SK = []
    for i in range(3):
        nn, mm = 40, 26
        o = K.mesh("tk", np.zeros((nn * mm, 3)), [(j * nn + p, j * nn + (p + 1) % nn, (j + 1) * nn + (p + 1) % nn, (j + 1) * nn + p) for j in range(mm - 1) for p in range(nn)], sk[i], None)
        o.visible_shadow = False
        SK.append((o, i, nn, mm))

    def axis(s, t, lean):
        return np.stack([lean * s ** 1.6 + .20 * s * np.sin(s * 5 - t * 2.4), .14 * s * np.cos(s * 6 - t * 2.0)], -1)

    def move(t, at=(0, 0, 0), lean=.3, k=1.):
        for D, a in G:
            s = (a[:, 0] + t * .22 * a[:, 3]) % 1
            w = a[:, 1] + t * (9.5 - 5.5 * s) * a[:, 3]
            r = prof(s) * a[:, 2] * k
            c = axis(s, t, lean)
            D.set(np.stack([at[0] + c[:, 0] + r * np.cos(w), at[1] + c[:, 1] + r * np.sin(w), at[2] + h * s * k], 1), a[:, 4] * (1 + .8 * s))
        for o, i, nn, mm in SK:
            s = np.repeat(np.linspace(0, 1, mm), nn)
            w = np.tile(np.linspace(0, 2 * PI, nn, endpoint=False), mm)
            r = prof(s) * (.62 + .22 * i) * (1 + .13 * np.sin(3 * w + s * 9 - t * (8 - i)) + .07 * np.sin(5 * w - s * 14 - t * 6)) * k
            c = axis(s, t, lean)
            o.data.vertices.foreach_set("co", np.stack([at[0] + c[:, 0] + r * np.cos(w), at[1] + c[:, 1] + r * np.sin(w), at[2] + h * s * k], 1).astype(np.float32).ravel())
            o.data.update()
    return move


def s_dancer(S, T):
    """We need a real suspect. And there she comes, dancing: a column of golden dust, three storeys high, turns over the lake and takes a bow."""
    R.lake("noon", seed=48, sunx=-6)
    tw = twister()
    z = R.ziad((-.95, -.10, 0), .55)
    b = R.burghi()
    d = T.d if hasattr(T, "d") else 4

    def anim(t, lt, u):
        x = lerp(3.6, 1.05, ease(seg(lt, .3, 2.8)))
        tw(t, (x + .3 * math.sin(lt * 1.7), 2.6 - .6 * u, 0), .55 * math.sin(lt * 1.9), lerp(.75, 1.0, ease(seg(lt, .2, 2.2))))
        k = ease(seg(lt, 1.4, 1.9))
        place(b, -.10, -.20, 0, lerp(-.35, .45, k))
        C.act(t, 0, look=(lerp(-.6, .8, k), .3), wide=lerp(.1, .9, k), brow=lerp(.3, -.4, k), yaw=lerp(-.2, .4, k), arms=(.6, lerp(.6, 1.5, k)), blink=lt - 1.0)
        hands(z, HANG, ((.48, -.38, lerp(1.06, 1.28, k), .1, .9), HANG[1]), ease(seg(lt, .2, .6)))
        K.face(z, brows=lerp(.2, .8, k), lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(.15, .60, k), blink=lt - 2.3)
        S3.wear(z)
        cam((lerp(.9, -.6, ease(u)), lerp(-3.4, -4.4, u), lerp(1.1, .75, u)), (lerp(-.3, .40, ease(u)), .5, lerp(1.0, 1.42, u)), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim
