"""FILM 7, scene 7: the wood is heard. The Alps remember the violin, the violin remembers the Alps, and Burghi remembers one note.

Lines: 0 Z they lifted the strings, and measured every line | 1 B and what did they compare it with? | 2 Z with the trees of the Alps! | 3 B and what is the last year in its wood? | 4 Z about the year sixteen hundred and eighty-six | 5 B and was the maker alive? | 6 Z yes. at the height of his life! | 7 B so... innocent! |
8 Z this wood does not know the maker's name. it knows only the year | 9 B a witness... who knows its limits! | 10 Z and that is the best of witnesses | (2.6 s: one note, and all the glass) | 11 Z put it back. now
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
    from f702_drill import alp, clouds
    from f705_chain import Eyes, plank, workshop, years
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_note",)
SOURCES = [(0, 0, "University of Arkansas"), (2, 2, "University of Arkansas"), (4, 4, "University of Arkansas"), (6, 6, "University of Arkansas"), (8, 8, "University of Arkansas")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_strings)), dict(t0=w(1) - .3, f=live(s_lens)), dict(t0=w(2) - .3, f=live(s_alps)), dict(t0=w(3) - .3, f=live(s_edge)), dict(t0=w(4) - .3, f=live(s_year)), dict(t0=w(5) - .3, f=live(s_curtain)),
            dict(t0=w(6) - .3, f=live(s_maker)), dict(t0=w(7) - .3, f=live(s_free)), dict(t0=w(8) - .3, f=live(s_name)), dict(t0=w(9) - .3, f=live(s_medal)), dict(t0=w(10) - .3, f=live(s_best)), dict(t0=T.we(10) + .15, f=live(s_note)), dict(t0=w(11) - .3, f=live(s_back))]


def lab(k=1.):
    """A night laboratory: ink-blue tiles, brass, one warm lamp."""
    K.world((.03, .07, .10), 1.1 * k)
    tl = [K.pbr("til%d" % i, c, .22, coat=.6) for i, c in enumerate(((.03, .17, .22), (.04, .21, .26)))]
    for i in range(20):
        for j in range(8):
            K.prim("cube", "t", tl[(i * 3 + j * 5) % 2], None, loc=(-4.75 + .5 * i, 2.4, .25 + .5 * j), scale=(.243, .03, .243), bevel=.012, size=2)
    K.prim("cube", "fl", K.pbr("lfl", (.10, .06, .05), .25, coat=.5), None, loc=(0, 0, -.05), scale=(8, 4, .05), size=2)
    K.light("AREA", (-3.4, -3.2, 3.2), 180 * k, (1, .74, .46), 1.1, (0, 0, 1))
    K.light("AREA", (3.6, -2.2, 2.6), 100 * k, (.30, .72, 1), 1.4, (0, 0, 1))
    K.light("AREA", (.4, 2.0, 3.8), 130 * k, (1, .55, .28), 1.2, (0, 0, 1))


def microscope(loc=(0, 0, 0), s=1.):
    """Brass, and big enough to have opinions."""
    E = K.empty("mic", loc)
    E.scale = (s,) * 3
    go, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("mbk", (.03, .035, .045), .25, coat=.8)
    K.prim("cube", "m", bk, E, loc=(0, .28, .05), scale=(.42, .42, .05), bevel=.03, size=2)
    K.tube("m", [(0, .55, .08), (0, .72, .60), (0, .60, 1.15), (0, .30, 1.38)], .09, bk, E, [1.3, 1, 1, .9])
    T_ = K.empty("mt", (0, .02, 1.05), E)
    V.lathe("m", [(.05, -.46), (.085, -.44), (.10, -.26), (.15, -.24), (.15, .42), (.17, .44), (.17, .52), (.12, .55), (.12, .74), (.16, .78), (.155, .84), (.10, .85)], go, T_, n=60)
    for z in (-.18, .05, .30):
        K.prim("torus", "m", bk, T_, loc=(0, 0, z), major_radius=.153, minor_radius=.012, major_segments=50)
    for q in (-1, 1):
        K.prim("cylinder", "m", go, E, loc=(.14 * q, .62, .80), rot=(0, PI / 2, 0), radius=.10, depth=.07, vertices=40, bevel=.015)
    return E, T_


def s_strings(S, T):
    """The strings come off by themselves, one, two, three, four, and a light walks from line to line."""
    lab()
    K.prim("cube", "tb", K.pbr("trs", (.30, .14, .06), .35, coat=.6), None, loc=(0, .05, .62), scale=(1.55, .62, .05), bevel=.02, size=2)
    for x in (-1.3, 1.3):
        K.prim("cube", "tb", K.pbr("trs", (.30, .14, .06), .35), None, loc=(x, .05, .29), scale=(.08, .45, .29), bevel=.02, size=2)
    E, SR, BR = D.violin(None)
    E.scale, E.location, E.rotation_euler = (.27,) * 3, (.10, -.08, .82), (0, 0, PI / 2 + .12)
    M, MT = microscope((-.20, .02, .67), .80)
    gm = K.pbr("gln", (1, .75, .3), .5, emit=(1, .62, .18), es=2.2)
    X = D.rings109()
    GL = [D.grain(X[i * 9:i * 9 + 2], gm, E, .006, .012, -1.1, 1.2, 60, "gl") for i in range(12)]
    z, b = O.ziad((.98, .82, 0), -.35), O.burghi()
    L = K.light("SPOT", (0, 0, 1.6), 30, (.6, 1, .9), .03, (0, 0, .8))

    def anim(t, lt, u):
        for i, o in enumerate(SR):
            k = ease(seg(lt, .15 + .22 * i, .9 + .22 * i))
            o.location = (.20 * (i - 1.5) * k, .2 * k, (2.0 + .4 * i) * k)
            o.rotation_euler = (.25 * k, .30 * (i - 1.5) * k, .10 * math.sin(lt * 3 + i) * k)
        BR.location.z = .185 + 1.4 * ease(seg(lt, .8, 1.5))
        p = seg(lt, 1.2, S["d"] if isinstance(S, dict) and "d" in S else 3.4)
        for i, o in enumerate(GL):
            o.hide_render = abs(i - p * 12) > 1.2
        MT.location.z = 1.05 + .03 * math.sin(lt * 2)
        hands(z, HANG, ((.30, -.58, 1.02 + .02 * math.sin(lt * 5), .1, .3), (-.42, -.62, 1.10 + .03 * math.sin(lt * 4), .1, .5)), ease(seg(lt, .05, .3)))
        K.face(z, brows=.2, lids=.14, jaw=T.amp(t, "Z"), yaw=-.2, pitch=.14, blink=lt - 1.6)
        S3.wear(z)
        place(b, -1.30, .85, .15, .7)
        C.act(t, 0, look=(.5, lerp(.6, -.4, seg(u, .4, .6))), wide=.9, brow=.4, tilt=.10, nod=-.05, arms=(1.1, 1.1), blink=lt - 1.9)
        cam((lerp(1.7, -.5, ease(u)), lerp(-3.0, -3.2, u), lerp(1.6, 2.1, u)), (.02, .1, lerp(1.15, 1.12, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_lens(S, T):
    """What the violin sees: a round window, and a robot who has never blinked so slowly."""
    K.world((.12, .32, .38), 1.)
    b = O.burghi()
    bk, go = K.pbr("mbk", (.03, .035, .045), .25, coat=.8), K.pbr("gol", (1, .66, .22), .22, 1.)
    TB = K.empty("tb", (0, -1.3, 1.12))
    TB.rotation_euler.x = PI / 2
    V.lathe("t", [(.60, 0), (.60, 1.5), (3, 1.5), (3, 1.52), (.62, 1.52)], bk, TB, n=90)
    for z in (.03, .35, .75, 1.2):
        K.prim("torus", "t", go, TB, loc=(0, 0, z), major_radius=.595, minor_radius=.018, major_segments=80)
    K.light("AREA", (-1.6, -.9, 2.4), 46, (1, .80, .54), .8, (0, 0, 1.1))
    K.light("AREA", (1.8, -.6, 1.2), 30, (.35, .85, 1), .8, (0, 0, 1.1))
    K.light("AREA", (0, 2.0, 2.4), 90, (1, .5, .25), .8, (0, 0, 1.1))
    q, wh = random.Random(4), K.pbr("mcb", (.35, 1, .75), .2, sss=.4, coat=1., alpha=.45)
    BU = [(K.prim("ico_sphere", "bu", wh, None, subdivisions=4, radius=q.uniform(.012, .04)), [q.random() for _ in range(4)]) for _ in range(16)]

    def anim(t, lt, u):
        for o, r in BU:
            a = r[0] * 6.3 + lt * (.3 + .4 * r[1])
            o.location = (.50 * math.sqrt(r[2]) * math.cos(a), -1.5 - r[3], 1.12 + .50 * math.sqrt(r[2]) * math.sin(a))
        k = ease(seg(lt, .0, .35))
        place(b, .0, lerp(.9, -.12, k), .03, .10 * math.sin(lt * 2.3))
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 2.6), -.1), wide=1, brow=.3, tilt=.22 * math.sin(lt * 1.6), nod=.06, arms=(1.6, 1.6), blink=lt - 1.2)
        cam((lerp(-.10, .10, u), -3.7, lerp(1.06, 1.16, u)), (0, 0, 1.12), lerp(29, 33, ease(u)), roll=lerp(-.25, .18, u))
        return {}
    return anim


def s_alps(S, T):
    """The mountain holds up its line; the violin holds up its own. Notch for notch."""
    h = alp(3.)
    cl = clouds(6, 5)
    W = years(26, 17)
    A, la, XA = plank(W, .17, .05, None, 1.05, "pa")
    G, lb, _ = plank(W, .17, .05, None, 1., "pb")
    for o in G.children:
        m = o.material_slots[0].material
        o.material_slots[0].material = K.pbr("vb%d" % (m.name.startswith("ydk")), (.86, .28, .035) if not m.name.startswith("ydk") else (.30, .055, .008), .2, coat=1.)
    V_, SR, _ = D.violin(None)
    V_.scale = (.235,) * 3
    z = O.ziad((-1.32, .35, h(-1.32, .35)), .45)
    TR = O.bristle((2.3, 2.2, h(2.3, 2.2) - .05), 1.3, 3, .5)
    b = O.burghi()
    gm = K.pbr("gln", (1, .75, .3), .5, emit=(1, .62, .18), es=2.)
    x0 = -la / 2 + .15
    GL = [K.prim("cube", "g", gm, None, loc=(x0 + XA[i] + W[i] + .010, -.62, 1.02), scale=(.010, .012, .36), size=2) for i in range(1, len(W), 3)]
    a = .95

    def anim(t, lt, u):
        cl.location.x = .35 * lt
        k = ease(seg(lt, .1, a))
        A.location = (x0, -.55, lerp(3.4, 1.20, k))
        G.location = (lerp(3.2, x0, k), -.55, .84)
        V_.location, V_.rotation_euler = (lerp(3.8, 1.35, k), -.25, 1.50 + .04 * math.sin(lt * 2)), (PI / 2, .35, .15 * math.sin(lt))
        for i, o in enumerate(GL):
            q = ease(seg(lt, a + .04 * i, a + .04 * i + .18))
            o.hide_render, o.scale.z = q <= 0, .36 * q
        hands(z, HANG, ((lerp(.36, .54, k), -.40, lerp(1.05, 1.24, k), .1, .8), (-.36, -.32, 1.1, .1, .6)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(.35, -.1, ease(u)), blink=lt - 1.3)
        S3.wear(z)
        place(b, .30, .25, h(.3, .25) + .22, -.1)
        C.act(t, 0, look=(.0, -.7), wide=1, brow=.5, tilt=.10 * math.sin(lt * 3), nod=.10, arms=(1.8, 1.8), blink=lt - 1.7)
        cam((lerp(-1.6, .5, ease(u)), lerp(-4.0, -4.6, u), lerp(.8, 1.7, u)), (.05, 0, lerp(1.30, 1.22, u)), 26, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_edge(S, T):
    """The last year lives on the rim. He runs there like a needle on a record."""
    K.world((.10, .16, .17), 1.)
    O.lights(1.3, (0, 0, .4))
    K.prim("cube", "fl", K.pbr("flt2", (.05, .15, .15), .25, coat=.5), None, loc=(0, 0, -.50), scale=(14, 10, .05), size=2)
    E, m = O.slab(None, 3.0, .40, 24, 21., (0, 2.05, -.22), (0, 0, 0), wob=.03, glow=(2.72, .045, (1, .62, .16)), es=0)
    b = O.burghi()
    FG = K.empty("fg", (.55, -.68, -.02))
    K.tube("f", [(0, 0, 0), (0, 0, .5), (0, 0, .95)], .018, K.pbr("gol", (1, .66, .22), .22, 1.), FG)
    fl = K.pbr("flg", (.92, .08, .05), .7, sss=.2)
    n = 14
    FM = K.mesh("f", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], fl, FG)

    def anim(t, lt, u):
        O.ring_glow(m, 2.0 * ease(seg(lt, .5, 1.0)))
        E.rotation_euler.z = .5 * lt
        for i in range(n):
            x = .42 * i / (n - 1)
            yy = .05 * math.sin(lt * 9 - i * .8) * i / n
            FM.data.vertices[2 * i].co, FM.data.vertices[2 * i + 1].co = (x, yy, .95 - .16 * i / n), (x, yy, .62 + .16 * i / n)
        FM.data.update()
        k = ease(seg(lt, .0, .85))
        place(b, lerp(-1.9, .12, k), lerp(.55, -.55, k), .0, lerp(1.2, .25, ease(seg(lt, .7, 1.0))))
        C.act(t, T.amp(t, "B"), look=(.5, -.6 * (lt < .9)), wide=.7, brow=.2, tilt=lerp(.2, -.1, k), arms=(lerp(1.9, 1.3, k), lerp(1.2, 1.9, k)), blink=lt - 1.4)
        cam((lerp(-1.8, .7, ease(u)), lerp(-3.6, -3.0, u), lerp(2.6, 1.4, u)), (lerp(-.5, .22, ease(u)), .1, lerp(.7, .95, u)), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_year(S, T):
    """1686, carved, varnished, and strung like an instrument."""
    K.world((.10, .05, .06), 1.1)
    O.lights(1.2, (0, 0, 1.1))
    K.prim("cube", "fl", K.pbr("flw", (.30, .02, .05), .5, coat=.4), None, loc=(0, 0, -.05), scale=(14, 10, .05), size=2)
    wl = K.pbr("hwl", (.34, .035, .055), .85, sss=.05, bump=.25, bscale=50)
    n = 160
    K.mesh("cu", [(lerp(-8, 8, i / n), 2.8 + .22 * math.sin(i * .75) + .06 * math.sin(i * 1.9), z) for i in range(n + 1) for z in (0, 6)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], wl)
    m = O.rings("vy", 7., light=(.90, .32, .045), dark=(.42, .08, .010), wob=.10, rough=.18, coat=1., axis="Y")
    DG = [V.digits(c, m, 2.0, .20, .018, None, (-1.72 + 1.14 * i, .75, -.05)) for i, c in enumerate("1686")]
    st = K.pbr("rls", (.75, .76, .80), .18, 1.)
    SR = [K.tube("s", [(-2.7, .44, .42 + .22 * i), (0, .44, .42 + .22 * i), (2.7, .44, .42 + .22 * i)], .008, st) for i in range(4)]
    z = O.ziad((-2.45, -.35, 0), .35)
    w = T.lines[4]["words"]
    tt = [T.w(4, min(len(w) - 1, max(0, len(w) - 4 + i))) - T.w(4) + .15 for i in range(4)]

    def anim(t, lt, u):
        for i, o in enumerate(DG):
            k = ease(seg(lt, tt[i] - .1, tt[i] + .25))
            o.location.z = lerp(-2.2, -.05, k) + .25 * math.sin(PI * k)
            o.rotation_euler.z = .5 * (1 - k)
        for i, o in enumerate(SR):
            for p in o.data.splines[0].bezier_points[1:2]:
                p.co.z = .42 + .22 * i + .02 * math.sin(lt * (50 + i * 7)) * max(math.exp(-max(0, lt - s) * 4) * (lt > s) for s in tt)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .60, k), -.30, lerp(1.05, 1.42, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.6, lids=.04, jaw=T.amp(t, "Z"), yaw=.25 + .12 * math.sin(lt * 1.5), blink=lt - 1.8)
        S3.wear(z)
        cam((lerp(2.2, -.9, ease(u)), lerp(-4.2, -5.0, u), lerp(.6, 1.8, u)), (-.35, .3, lerp(1.10, .98, u)), 26, roll=lerp(.10, -.05, u))
        return {}
    return anim


def cremona(k=1.):
    """A workshop in 1686: apricot plaster, an open window, violins drying on a line."""
    K.world((.44, .34, .24), .75 * k)
    ws, fl = K.pbr("plst", (.88, .50, .24), .92, bump=.35, bscale=6, col2=(.78, .40, .18), cscale=1.5), K.pbr("wsf", (.36, .19, .08), .55, bump=.4, bscale=6, coat=.15)
    sk, wd = K.pbr("sky7", (.35, .72, .95), .9, emit=(.40, .75, 1), es=.7), K.pbr("wfr", (.42, .20, .07), .6, bump=.4, bscale=7)
    K.prim("cube", "w", ws, None, loc=(0, 2.2, 2), scale=(7, .05, 3), size=2)
    for i in range(16):
        K.prim("cube", "f", fl, None, loc=(-5.6 + .75 * i, 0, -.05), scale=(.367, 5, .05), bevel=.012, size=2)
    K.prim("cube", "w", sk, None, loc=(1.45, 2.14, 1.75), scale=(.55, .01, .75), size=2)
    for x, z, a, b in ((-.58, 0, .05, .82), (.58, 0, .05, .82), (0, .78, .62, .05), (0, -.80, .68, .06)):
        K.prim("cube", "w", wd, None, loc=(1.45 + x, 2.08, 1.75 + z), scale=(a, .07, b), bevel=.015, size=2)
    tr, ho = K.pbr("trf", (.62, .20, .09), .9), K.pbr("hou", (.80, .62, .36), .9)
    st, dk = K.pbr("twr", (.58, .50, .38), .9), K.pbr("twd", (.10, .08, .07), .9)
    flat = K.empty("flat", (0, 2.12, 0))                                                 # roofs without depth: they stay inside the frame
    flat.scale = (1, .1, 1)
    for i, (x, w, h) in enumerate(((1.02, .13, .20), (1.24, .12, .13), (1.80, .13, .17), (1.94, .09, .25))):   # houses of the town
        K.prim("cube", "w", ho, None, loc=(x, 2.126, 1.0 + h / 2), scale=(w * .86, .004, h / 2), size=2)
        K.prim("cone", "w", tr, flat, loc=(x, 0, 1.0 + h + .045), radius1=w * 1.45, radius2=.02, depth=.09, vertices=4, rot=(0, 0, PI / 4))
        for q in (-.4, .4):
            K.prim("cube", "w", dk, None, loc=(x + q * w, 2.119, 1.0 + h * .6), scale=(.016, .003, .024), size=2)
    for z, w, h in ((1.24, .155, .24), (1.60, .125, .12)):                               # a stout bell tower in two storeys, a clock, two arches
        K.prim("cube", "w", st, None, loc=(1.52, 2.124, z), scale=(w, .006, h), size=2)
        K.prim("cube", "w", ho, None, loc=(1.52, 2.116, z + h), scale=(w + .02, .008, .014), size=2)
    for q in (-.05, .05):
        K.prim("cube", "w", dk, None, loc=(1.52 + q, 2.114, 1.60), scale=(.026, .003, .06), size=2)
    K.prim("cylinder", "w", K.pbr("cre", (.96, .88, .76), .9), None, loc=(1.52, 2.114, 1.36), rot=(PI / 2, 0, 0), radius=.07, depth=.008, vertices=40)
    for p, l in ((0, .05), (1.9, .035)):
        K.prim("cube", "w", dk, None, loc=(1.52 + math.sin(p) * l / 2, 2.107, 1.36 + math.cos(p) * l / 2), rot=(0, p, 0), scale=(.005, .002, l / 2), size=2)
    K.prim("cone", "w", tr, flat, loc=(1.52, 0, 1.80), radius1=.20, radius2=.02, depth=.14, vertices=4, rot=(0, 0, PI / 4))
    K.tube("l", [(-3.6, 1.2, 2.52), (0, 1.2, 2.40), (3.6, 1.2, 2.52)], .010, K.pbr("rop", (.75, .60, .40), .9))
    H = []
    for i in range(5):
        E, _, _ = D.violin(None, False, False, (1, .8, 1.15, .7, .95)[i])
        E.scale, E.location, E.rotation_euler = (.155,) * 3, (-2.5 + .92 * i, 1.2, 1.80), (PI / 2, 0, 0)
        H.append(E)
    K.light("AREA", (3.2, -2.6, 3.4), 210 * k, (1, .84, .58), 1.2, (0, 0, 1))
    K.light("AREA", (-3.4, -2.6, 2.6), 90 * k, (.45, .72, 1), 1.4, (0, 0, 1))
    K.light("AREA", (1.4, 1.9, 2.6), 90 * k, (.75, .90, 1), .8, (0, -.6, .9))
    return H


def maker(loc=(0, 0, 0), rot=0., s=1.):
    """A tall thin man with a white cap and a leather apron. We never say his name; the wood does not know it."""
    import wire as W
    W.KIND.update(maker=dict(skin=(.86, .56, .42), cloth=(.92, .88, .80), pants=(.20, .12, .07), hair=(.12, .05, .025), w=.92, h=1.12))
    F = W.Folk("maker", loc, rot, s)
    ha = K.pbr("phamk", (.12, .05, .025), .6, bump=.6, bscale=36, coat=.15)
    for q in (-1, 1):
        K.tube("mh", [(q * .15, .02, .42), (q * .24, .02, .28), (q * .25, .04, .08), (q * .21, .05, -.06)], .062, ha, F.H, taper=(.8, 1.1, 1.1, .7))
    c = K.pbr("cre", (.96, .88, .76), .9)
    V.lathe("mc", [(.250, 0), (.262, .03), (.25, .10), (.17, .19), (.06, .235), (0, .24)], c, F.H, n=50, wave=.02).location = (0, .01, .345)
    lt = K.pbr("apr", (.46, .20, .07), .6, bump=.3, bscale=20)
    V.lathe("ap", [(.26, .30), (.285, .45), (.27, .62), (.235, .76)], lt, F.B, n=50).location = (0, -.012, 0)
    K.tube("ms", [(-.10, -.235, .115), (0, -.262, .135), (.10, -.235, .115)], .026, ha, F.H, taper=(.3, 1, .3))
    return F


def s_curtain(S, T):
    """A curtain between now and then. He puts his head through."""
    H = cremona(1.)
    ve = K.pbr("vlv7", (.04, .20, .26), .85, sss=.1, bump=.2, bscale=60)
    n = 60
    CU = []
    for s in (-1, 1):
        o = K.mesh("cu", [(0, 0, 0)] * (2 * (n + 1)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], ve)
        o.modifiers.new("t", "SOLIDIFY").thickness = .02
        CU.append((o, s))
    b = O.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .45))
        for o, s in CU:
            for i in range(n + 1):
                q = i / n
                x0 = lerp(.02, .62, k)
                x = s * lerp(x0, 3.6, q)
                y = -.62 + .10 * math.sin(i * 1.05 + s) * lerp(1, 1.5, k)
                o.data.vertices[2 * i].co = (x - s * .12 * k * (1 - q), y, -.0)
                o.data.vertices[2 * i + 1].co = (s * lerp(.02, 3.6, q), y, 3.4)
            o.data.update()
        place(b, .04 * math.sin(lt * 2), lerp(.9, -.35, k) if False else -.42, -.02, .30 * math.sin(lt * 1.8))
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 2.4), .1), wide=.9, brow=.5, tilt=.16 * math.sin(lt * 1.8), nod=-.02, arms=(1.5, 1.5), blink=lt - 1.3)
        cam((lerp(.9, -.4, ease(u)), lerp(-3.1, -2.7, u), lerp(1.6, 1.2, u)), (0, 0, lerp(1.12, 1.18, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_maker(S, T):
    """At the height of his life: sleeves up, shavings in his hair, a violin under his plane."""
    H = cremona(1.1)
    F = maker((.35, .35, 0), .12, 1.08)
    K.prim("cube", "tb", K.pbr("axw", (.62, .34, .12), .6, bump=.4, bscale=7), None, loc=(.35, -.35, .68), scale=(1.15, .34, .05), bevel=.02, size=2)
    for x in (-.65, 1.35):
        K.prim("cube", "tb", K.pbr("axw", (.62, .34, .12), .6), None, loc=(x, -.35, .32), scale=(.06, .28, .32), bevel=.02, size=2)
    E, _, _ = D.violin(None, False, True)
    E.scale, E.location, E.rotation_euler = (.21,) * 3, (.38, -.38, .835), (0, 0, PI / 2 + .15)
    PL = K.empty("pl", (0, 0, 0))
    K.prim("cube", "p", K.pbr("trs", (.30, .14, .06), .4), PL, loc=(0, 0, .05), scale=(.12, .05, .045), bevel=.015, size=2)
    K.prim("uv_sphere", "p", K.pbr("trs", (.30, .14, .06), .4), PL, loc=(-.06, 0, .12), scale=(.035, .035, .045))
    sh = K.pbr("shv", (.95, .66, .34), .7, sss=.3)
    q = random.Random(3)
    SH = [(K.tube("sh", [(.035 * math.cos(j * 1.1), .012 * j, .035 * math.sin(j * 1.1)) for j in range(8)], .007, sh), [q.random() for _ in range(4)]) for _ in range(16)]
    z = O.ziad((-1.25, -.05, 0), .7)

    def anim(t, lt, u):
        for i, e in enumerate(H):
            e.rotation_euler.y = .05 * math.sin(lt * 1.6 + i)
        s = math.sin(lt * 5.5)
        x = .35 + .28 * s
        PL.location = (x, -.40, .895)
        for o, r in SH:
            k = (lt * 1.1 + r[0]) % 1
            o.location = (x + (r[1] - .4) * .9 * k, -.42 - .4 * r[2] * k, .98 + .9 * k - 1.5 * k * k)
            o.rotation_euler = (7 * k, 5 * k + r[3] * 6, 0)
        F.pose(t, look=(.4 * s, -.5), wide=.2, brow=.5, nod=.10, lean=.10, tilt=.05 * s, a=((x - .35) / 1.08 + .10, -.68, .86), b=((x - .35) / 1.08 - .12, -.68, .87), blink=lt - 1.2)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .52, k), -.44, lerp(1.05, 1.28, k), .1, .8), (-.34, -.32, 1.05, .1, .6)), k)
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.1, -.3, ease(u)), blink=lt - 1.0)
        S3.wear(z)
        cam((lerp(1.9, -.3, ease(u)), lerp(-3.4, -4.0, u), lerp(1.9, 1.35, u)), (-.12, .1, lerp(1.15, 1.22, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_free(S, T):
    """Two small gold handcuffs. Click. Leaves instead of confetti."""
    D.hall(1.1, 4.2, 11)
    P, _ = D.plinth((0, .15, 0), .55, False)
    E, _, _ = D.violin(None)
    E.scale = (.27,) * 3
    st = K.pbr("rls", (.75, .76, .80), .18, 1.)
    CF = []
    for s in (-1, 1):
        o = K.empty("cf", (0, 0, 0))
        K.prim("torus", "c", st, o, rot=(PI / 2, 0, 0), scale=(1, 1, 2.2), major_radius=.19, minor_radius=.020, major_segments=50)
        for i in range(4):
            K.prim("torus", "c", st, o, loc=(-s * (.22 + .055 * i), 0, 0), rot=(PI / 2 * (i % 2), 0, 0), scale=(1.4, 1, 1), major_radius=.030, minor_radius=.009, major_segments=20)
        CF.append((o, s))
    b = O.burghi()
    LV = O.Leaves(90, ((-2.6, 2.6), (-1.2, 1.4), (0, 3.6)), 21, .06, .9)
    a = T.w(7, len(T.lines[7]["words"]) - 1) - T.w(7) + .2

    def anim(t, lt, u):
        g = seg(lt, a, a + .6)
        LV.move(lt, .2)
        for o, q in LV.O:
            o.hide_render = lt < a
        h = .16 * math.sin(PI * seg(lt, a, a + .45))
        E.location, E.rotation_euler = (0, .10, .60 + D.HL * .27 + h), (PI / 2, .08 * math.sin(lt * 9) * (lt > a), 0)
        for o, s in CF:
            o.location = (s * (.33 + 1.1 * g), -.05 - .3 * g, 1.10 + .9 * g - 2.4 * g * g)
            o.rotation_euler = (3 * g, s * 5 * g, 0)
            o.hide_render = g >= 1
        place(b, -.98, -.35, .16 * abs(math.sin(lt * 7)) * (lt > a), .6)
        C.act(t, T.amp(t, "B"), look=(.5, .1), wide=lerp(.2, 1, seg(lt, a - .1, a)), brow=lerp(-.7, .8, seg(lt, a - .1, a)), tilt=.12 * math.sin(lt * 7) * (lt > a), arms=(lerp(1.6, 2.4, ease(seg(lt, a - .2, a))), lerp(1.0, 2.2, ease(seg(lt, a - .2, a)))), blink=lt - .8)
        cam((lerp(1.4, -.5, ease(u)), lerp(-3.4, -3.8, u), lerp(.8, 1.4, u)), (-.25, 0, lerp(1.15, 1.22, u)), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def block(loc=(0, 0, 0), s=1.):
    """The witness: a block of spruce with two honest eyes. Returns (E, eyes, mouth)."""
    E = K.empty("bl", loc)
    E.scale = (s,) * 3
    P, L, _ = plank(years(40, 52)[:9], .52, .26, E, 1.05, "blk")
    P.scale, P.location = (.86 / L, 1, 1), (-.43, 0, .52)
    y = Eyes(E, (0, -.27, .74), .115, 1.15, (.80, .50, .22))
    M = K.tube("bm", [(-.10, -.285, .46), (0, -.290, .445), (.10, -.285, .46)], .018, K.pbr("5k", (.01, .01, .02), .04, coat=1.), E)
    ar = K.pbr("axw", (.62, .34, .12), .6)
    A = []
    for q in (-1, 1):
        e = K.empty("ba", (.44 * q, -.02, .50), E)
        K.tube("b", [(0, 0, 0), (.16 * q, -.04, -.10), (.26 * q, -.10, .06)], .035, ar, e, [1.2, .9, .7])
        for k in range(3):
            K.tube("b", [(.26 * q, -.10, .06), (.26 * q + .05 * (k - 1), -.12, .15)], .014, ar, e)
        A.append((e, q))
    return E, y, M, A


def s_name(S, T):
    """The question about the name: a shrug. The question about the year: a very small wooden bow."""
    D.hall(1.05, 3.8, 12)
    E, y, M, A = block((.62, .05, .42), 1.10)
    K.prim("cylinder", "st", K.pbr("mrb", (.86, .84, .80), .18, coat=.7, col2=(.62, .62, .64), cscale=2.5), None, loc=(.62, .05, .21), radius=.58, depth=.42, vertices=80, bevel=.03)
    z = O.ziad((-.85, -.15, 0), .5)
    TG = K.empty("tg", (0, 0, 0))                                                        # a luggage label with nothing on it but a question
    K.prim("cube", "t", K.pbr("cre", (.96, .88, .76), .9), TG, scale=(.24, .010, .15), bevel=.02, size=2)
    K.tube("t", [(-.21, 0, .02), (-.34, 0, .16), (-.38, 0, .40)], .007, K.pbr("rop", (.75, .60, .40), .9), TG)
    D.tick("ask", K.pbr("nwi", (.08, .07, .07), .8), TG, .75, .024).location = (.03, -.018, .015)
    n = len(T.lines[8]["words"])
    a = T.w(8, max(1, n - 3)) - T.w(8) + .1

    def anim(t, lt, u):
        k, g = ease(seg(lt, .4, .8)), ease(seg(lt, a, a + .4))
        sh = k * (1 - g)
        for e, q in A:
            e.rotation_euler = (0, -q * (.9 * sh + .1 * math.sin(lt * 5) * sh), 0)
            e.location.z = .50 + .07 * sh
        y.look(lerp(-.7, 0, g), lerp(.1, -.2, g), .10 + .9 * (abs(lt - a - .5) < .07))
        for i, p in enumerate(M.data.splines[0].bezier_points):
            p.co.z = .46 + (-.015 if i != 1 else .02) * sh + (.03 if i != 1 else -.02) * g
        E.rotation_euler = (.22 * math.sin(PI * seg(lt, a + .3, a + 1.1)), .05 * math.sin(lt * 4) * sh, -.12)
        TG.location, TG.rotation_euler = (-.10, -.55, 1.36 + 2.2 * g), (0, .10 * math.sin(lt * 4), .2)
        hands(z, HANG, ((lerp(.42, .50, g), -.46, lerp(1.52, 1.12, g), .1, .4), (-.36, -.32, 1.08, .1, .6)), ease(seg(lt, .05, .35)))
        K.face(z, brows=.3, lids=.10, jaw=T.amp(t, "Z"), yaw=lerp(-.35, .05, .5 + .5 * math.sin(lt * 1.4)), blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.5, -3.7, u), lerp(1.0, 1.55, u)), (-.05, 0, lerp(1.15, 1.18, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_medal(S, T):
    """A medal for saying: I do not know."""
    D.hall(1.05, 3.8, 13)
    E, y, M, A = block((.52, .0, 0), 1.15)
    b = O.burghi()
    MD = K.empty("md", (0, 0, 0))
    rb = K.pbr("rbn", (.10, .30, .85), .7)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for q in (-1, 1):
        K.mesh("m", [(q * .10, 0, .26), (q * .03, 0, .26), (-q * .02, 0, .05), (q * .04, 0, .03)], [(0, 1, 2, 3)], rb, MD, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    K.prim("cylinder", "m", go, MD, loc=(0, -.01, -.06), rot=(PI / 2, 0, 0), radius=.115, depth=.03, vertices=50, bevel=.01)
    for i in range(3):
        K.prim("torus", "m", K.pbr("trs", (.30, .14, .06), .4), MD, loc=(0, -.03, -.06), rot=(PI / 2, 0, 0), major_radius=.03 * (i + 1), minor_radius=.005, major_segments=40)

    def anim(t, lt, u):
        k = ease(seg(lt, .25, .7))
        place(b, -.78, -.12, 0, 1.0)
        C.act(t, T.amp(t, "B"), look=(.6, .1), wide=.4, brow=.7, tilt=.10, nod=.05 - .1 * k, arms=(lerp(1.0, 1.55, k), .9), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects["b_hand.%d" % s].matrix_world.translation.copy() for s in (1, -1)), key=lambda p: p.x)
        MD.location = h.lerp(Vector((.52, -.36, .52)), ease(seg(lt, .7, 1.05))) + Vector((0, -.05, .0))
        g = ease(seg(lt, 1.05, 1.3))
        for e, q in A:
            e.rotation_euler = (0, -q * 1.3 * g, 0) if q > 0 else (0, 0, 0)
        E.scale = (1.15 * (1 - .02 * g), 1.15, 1.15 * (1 + .06 * g))
        y.look(-.6 * (1 - g), .1, .05 + .5 * g)
        for i, p in enumerate(M.data.splines[0].bezier_points):
            p.co.z = .46 + (.025 if i != 1 else -.02) * g
        cam((lerp(1.2, -.4, ease(u)), lerp(-2.9, -3.3, u), lerp(.9, 1.3, u)), (-.10, 0, lerp(.92, .98, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


GLASSES = None


def crystal(n=9, seed=2, box=((-1.9, 1.9), (.5, 1.1)), z=.78):
    """Glasses, vases and a chandelier's worth of courage on a long table."""
    q = random.Random(seed)
    cs = [K.pbr("cry%d" % i, c, .02, coat=1., alpha=.38, emit=c, es=.10) for i, c in enumerate(((.55, .92, 1), (1, .55, .75), (.65, 1, .70), (1, .82, .35)))]
    G = []
    for i in range(n):
        x = lerp(*box[0], i / (n - 1))
        e = K.empty("cg", (x, q.uniform(*box[1]), z))
        k, s = i % 3, q.uniform(.85, 1.25)
        prof = ([(.10, 0), (.10, .012), (.014, .03), (.012, .20), (.09, .27), (.115, .36), (.10, .46), (.094, .46), (.108, .36), (.08, .28), (0, .23)],
                [(.09, 0), (.13, .10), (.12, .22), (.05, .34), (.055, .42), (.10, .48), (.094, .48), (.046, .42), (.11, .21), (.08, .02), (0, .02)],
                [(.075, 0), (.10, .34), (.094, .34), (.070, .02), (0, .02)])[k]
        o = V.lathe("c", prof, cs[(i * 3 + 1) % 4], e, n=40)
        e.scale = (s,) * 3
        SHD = []
        for j in range(13):
            p = K.mesh("sd", [(q.uniform(-.05, .05), q.uniform(-.02, .02), q.uniform(-.05, .05)) for _ in range(4)], [(0, 1, 2), (0, 2, 3), (0, 1, 3), (1, 2, 3)], cs[(i * 3 + 1) % 4], None, smooth=False)
            SHD.append((p, [q.uniform(-1, 1) for _ in range(3)], q.uniform(.05, .45)))
        G.append((e, o, SHD))
    return G


def smash(G, lt, t0, step=.07, seed=1):
    """Break them one after the other from the middle out."""
    m = (len(G) - 1) / 2
    for i, (e, o, SHD) in enumerate(G):
        s = t0 + step * abs(i - m)
        a = lt - s
        o.hide_render = a > 0
        e.rotation_euler = (0, .05 * math.sin(lt * 60 + i) * seg(lt, t0 - .7, t0) * (a < 0), 0)
        for p, v, h in SHD:
            p.hide_render = a <= 0
            if a > 0:
                x = e.location
                zz = x.z + h + (1.7 + 1.2 * v[2]) * a - 4.6 * a * a
                fl = zz < .02
                p.location = (x.x + 1.5 * v[0] * min(a, .75), x.y - (.4 + 1.1 * abs(v[1])) * min(a, .75), max(.02, zz))
                p.rotation_euler = (9 * v[0] * min(a, .8), 9 * v[1] * min(a, .8), 7 * v[2] * min(a, .8))


def feast():
    D.hall(1.05, 3.8, 14)
    K.prim("cube", "tb", K.pbr("clt", (.93, .90, .84), .85), None, loc=(0, .80, .39), scale=(2.15, .42, .38), bevel=.03, size=2)
    return crystal()


def s_note(S, T):
    """One bow, one string, one note. The glass takes it personally."""
    G = feast()
    b = O.burghi()
    E, SR, _ = D.violin(None)
    E.scale = (.165,) * 3
    BW = D.bow()
    BW.scale = (.17, .22, .22)
    rg = K.pbr("rng", (1, .85, .4), .3, emit=(1, .7, .2), es=1.0)
    RG = [K.prim("torus", "rg", rg, None, rot=(PI / 2, 0, 0), major_radius=.3, minor_radius=.0028, major_segments=70) for _ in range(5)]

    def anim(t, lt, u):
        t0 = 1.05
        p = seg(lt, .35, 1.75)
        s = math.sin(lt * 80) * (.35 < lt < 1.75)
        smash(G, lt, t0)
        place(b, 0, -.55, 0, .12)
        C.act(t, 0, look=(-.3, .3), wide=0 if lt < 1.15 else 1, brow=.9 if lt < 1.15 else -.6, tilt=lerp(.05, .24, ease(seg(lt, 0, .3))) if lt < 1.9 else -.05, nod=-.04, arms=(1.65, 1.35 + .25 * p), blink=9, shake=.1)
        bpy.context.view_layer.update()
        h = {q: bpy.data.objects["b_hand.%d" % q].matrix_world.translation.copy() for q in (1, -1)}
        E.location, E.rotation_euler = h[1] + Vector((-.28, -.08, .02)), (.55, 0, -1.22)
        x = lerp(.26, -.24, p)
        BW.location, BW.rotation_euler = E.location + Vector((x - .02, -.09, .10 + .004 * s)), (.5, .30, .10)
        for i, o in enumerate(SR):
            o.location.x = .015 * s
        for i, o in enumerate(RG):
            k = (lt * 2.1 + i / 5) % 1
            o.hide_render = not (.4 < lt < 1.8)
            o.location, o.scale = E.location + Vector((0, .1, 0)), (.3 + 5.5 * k,) * 2 + (1 - k,)
        sh = .012 * s * seg(lt, .4, 1.0)
        cam((lerp(-.9, .7, ease(u)) + sh, lerp(-2.6, -4.2, ease(seg(u, .25, .7))), lerp(1.2, 1.7, u)), (.02, 0, lerp(1.12, 1.05, u) + sh), 27, roll=lerp(-.06, .05, u) + .5 * sh)
        return {}
    return anim


def s_back(S, T):
    """Glass in the hat, glass in the eyebrows, one hand open."""
    G = feast()
    smash(G, 5., 0.)
    q = random.Random(5)
    c = K.pbr("cry0", (.55, .92, 1), .02, coat=1., alpha=.38, emit=(.55, .92, 1), es=.10)
    for i in range(70):
        K.mesh("sd", [(q.uniform(-.04, .04), q.uniform(-.04, .04), q.uniform(0, .03)) for _ in range(4)], [(0, 1, 2), (0, 2, 3), (0, 1, 3)], c, None, smooth=False, loc=(q.uniform(-2, 2), q.uniform(-1.3, .3), .01))
    z, b = O.ziad((-.48, -.30, 0), .55), O.burghi()
    E, _, _ = D.violin(None)
    E.scale = (.165,) * 3
    HT = [K.mesh("sd", [(q.uniform(-.04, .04), q.uniform(-.04, .04), q.uniform(-.02, .06)) for _ in range(4)], [(0, 1, 2), (0, 2, 3), (0, 1, 3), (1, 2, 3)], c, None, smooth=False) for _ in range(9)]
    P = [(q.uniform(-.20, .20), q.uniform(-.24, -.10)) for _ in HT]

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.34, .50, k), -.50, lerp(1.05, 1.12, k), .1, .9), (-.32, -.28, 1.0, .1, .4)), k)
        K.face(z, brows=-.5, lids=.38, jaw=T.amp(t, "Z"), yaw=-.25, blink=9)
        S3.wear(z)
        bpy.context.view_layer.update()
        c0 = S3.HATS[z.name][0].matrix_world.translation
        for o, (x, y) in zip(HT, P):
            o.location = c0 + Vector((x, y, .025))
        g = ease(seg(lt, .7, 1.2))
        place(b, .78, -.30, 0, -.35)
        C.act(t, 0, look=(lerp(.6, -.6, g), lerp(.8, .2, g)), wide=.9, brow=.9, tilt=.16, nod=-.04, arms=(lerp(.6, 1.3, g), .5), blink=lt - .55)
        E.location, E.rotation_euler = (lerp(1.16, .52, g), lerp(.05, -.78, g), lerp(.80, 1.02, g)), (PI / 2 - .3, lerp(.3, -.9, g), 0)
        cam((lerp(.9, -.3, ease(u)), lerp(-3.2, -2.9, u), lerp(1.7, 1.35, u)), (.12, 0, lerp(1.15, 1.22, u)), 27, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_best(S, T):
    """The violin back on its velvet, the block of spruce beside it, and a hat held over the heart."""
    D.hall(.7, 4.2, 15)
    P, _ = D.plinth((.30, .25, 0), .60, False)
    E, _, _ = D.violin(None)
    s = .235
    E.scale = (s,) * 3
    ve = K.pbr("vlv", (.60, .02, .04), .8, sss=.1, bump=.2, bscale=60)
    K.prim("uv_sphere", "cs", ve, None, loc=(.30, .25, .66), scale=(.40, .34, .09))
    B, y, M, A = block((1.35, .10, 0), .95)
    z = O.ziad((-.70, -.05, 0), .45)
    K.light("SPOT", (.2, -1.4, 4.4), 380, (1, .84, .56), .1, (.35, .1, 1.0)).data.spot_size = .75
    du = K.pbr("dst", (1, .92, .75), .6, emit=(1, .85, .6), es=.8)
    q = random.Random(8)
    DU = [(K.prim("ico_sphere", "du", du, None, subdivisions=1, radius=q.uniform(.004, .010)), [q.uniform(-1, 1) for _ in range(4)]) for _ in range(60)]

    def anim(t, lt, u):
        for o, r in DU:
            o.location = (.3 + 1.6 * r[0], .6 * r[1], 1.4 + 1.1 * r[2] + .10 * math.sin(lt * .8 + r[0] * 9))
        E.location, E.rotation_euler = (.30, .22, .72 + D.HL * s), (PI / 2, 0, -.25 + .5 * u)
        y.look(-.6, .1, .15 + .85 * (abs(lt - .9) < .07))
        for e, p in A:
            e.rotation_euler = (0, 0, 0)
        for i, p in enumerate(M.data.splines[0].bezier_points):
            p.co.z = .46 + (.02 if i != 1 else -.015)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.34, .52, k), -.40, lerp(1.05, 1.16, k), .1, .8), (lerp(-.34, -.10, k), -.36, lerp(1.05, 1.24, k), .0, .3)), k)
        K.face(z, brows=.4, lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(-.05, .3, ease(u)), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(-1.5, .5, ease(u)), lerp(-3.4, -3.9, u), lerp(.8, 1.4, u)), (.25, .1, lerp(1.18, 1.15, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim
