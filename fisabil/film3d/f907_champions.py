"""FILM 9, scene 7: the champions. A hall of fame for stones: Nancy, as big as an egg, 260 metres; Karen, 320 kilograms, not a finger.

Lines: 0 Z two scientists, a lovely idea: every stone gets a name | 1 B thirty runners, with names! | 2 Z they watched them seven years | 3 B this is Nancy! as big as an egg! | 4 Z she covered 260 metres! | 5 B the champion! and who is this mighty one? | 6 Z Karen, 320 kg | 7 B and how far did she get? | 8 Z nothing, not a finger | 9 B a professional rester, like my manager! | 10 Z and they never saw a stone walk, not once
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
    from f905_devil import hatted
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 0, "Smithsonian Magazine"), (2, 2, "Wikipedia: Sailing stones"), (4, 4, "Wikipedia: Sailing stones"), (6, 6, "Wikipedia: Sailing stones"), (8, 8, "Wikipedia: Sailing stones"), (10, 10, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_names)), dict(t0=w(1) - .3, f=live(s_wall)), dict(t0=w(2) - .3, f=live(s_seven)), dict(t0=w(3) - .3, f=live(s_nancy)), dict(t0=w(4) - .3, f=live(s_far)), dict(t0=w(5) - .3, f=live(s_curtain)),
            dict(t0=w(6) - .3, f=live(s_karen)), dict(t0=w(7) - .3, f=live(s_howfar)), dict(t0=w(8) - .3, f=live(s_snail)), dict(t0=w(9) - .3, f=live(s_rest)), dict(t0=w(10) - .3, f=live(s_never))]


def gold():
    return K.pbr("gol", (1, .66, .22), .22, 1.)


def hall(x=0., y=2.6, w=14., lamps=(-2.4, 0, 2.4), key=1.):
    """The hall of fame: a deep green wall with panels, a parquet floor, lamps like in a boxing gym."""
    K.world((.42, .27, .15), .62)
    wl = K.pbr("hwl", (.02, .17, .11), .75, bump=.12, bscale=30)
    K.prim("cube", "hl", wl, None, loc=(x, y + .1, 2.5), scale=(w, .1, 2.5), size=2)
    wd = K.pbr("hwd", (.30, .10, .03), .35, coat=.5, bump=.12, bscale=12)
    K.prim("cube", "hl", wd, None, loc=(x, y - .02, .42), scale=(w, .05, .42), size=2, bevel=.01)
    K.prim("cube", "hl", gold(), None, loc=(x, y - .05, .86), scale=(w, .05, .022), size=2, bevel=.01)
    q = random.Random(4)
    for i in range(-16, 17):
        K.prim("cube", "hl", wd, None, loc=(x + i * .84, y - .08, .42), scale=(.33, .03, .28), size=2, bevel=.02)
    for i in range(24):                                                                  # the floor boards
        for j in range(5):
            c = q.uniform(.8, 1.2)
            K.prim("cube", "fl", K.pbr("flb%d" % int(c * 6), (.40 * c, .17 * c, .055 * c), .25, coat=.6), None, loc=(x + (j - 2) * 3.0 + (i % 2) * 1.5, y - .15 - i * .30, -.02), scale=(1.494, .147, .02), size=2, bevel=.004)
    for a in lamps:
        E = K.empty("lm", (x + a, y - 1.2, 2.75))
        V.lathe("lm", [(.03, .28), (.05, .20), (.26, .02), (.27, .0), (.25, .0), (.04, .17)], K.pbr("lms", (.80, .20, .03), .3, coat=.8), E, n=50)
        K.prim("uv_sphere", "lm", K.pbr("lmb", (1, .80, .45), .3, emit=(1, .62, .22), es=7.), E, loc=(0, 0, .04), radius=.07, segments=24, ring_count=16)
        K.tube("lm", [(0, 0, .27), (0, 0, 1), (0, 0, 2)], .012, K.pbr("5k", (.012, .012, .02), .3, coat=.6), E)
        K.light("SPOT", (x + a, y - 1.2, 2.70), 330 * key, (1, .74, .40), .12, (x + a, y - .3, .6), angle=95, blend=.7)
    K.light("AREA", (x - 3, y - 6.5, 3.4), 520 * key, (1, .82, .60), 3., (x, y - .5, 1.)).visible_glossy = False


def frame(par, s, seed, loc, w=.30, h=.36):
    """A gold frame with a portrait of a stone (half in relief) and a little plate."""
    E = K.empty("fr", loc, par)
    K.prim("cube", "fr", K.pbr("frb%d" % (seed % 4), ((.50, .20, .05), (.55, .34, .10), (.06, .24, .22), (.42, .07, .03))[seed % 4], .8), E, loc=(0, .01, 0), scale=(w, .012, h), size=2)
    for x, z_, a, b in ((-w, 0, .035, h + .035), (w, 0, .035, h + .035), (0, h, w + .035, .035), (0, -h, w + .035, .035)):
        K.prim("cube", "fr", gold(), E, loc=(x, -.02, z_), scale=(a, .035, b), size=2, bevel=.014)
    o = K.prim("ico_sphere", "fr", K.pbr("dlm" + str(seed % 5), (.20 + .05 * (seed % 3), .15 + .03 * (seed % 2), .12), .8, bump=.9, bscale=7, col2=(.40, .30, .24), cscale=3.), E, loc=(0, -.05, -.02), subdivisions=4, radius=1)
    q = random.Random(seed)
    for v in o.data.vertices:
        c = v.co
        f = 1 + .34 * K.fbm(c.x * 1.2 + seed * 3, c.y * 1.2, c.z * 1.2, 4)
        v.co = Vector((max(-.92, min(.95, c.x * f)) * 1.12, max(-.74, c.y * f) * .45, max(-.50, min(.78, c.z * f))))
    k = s * q.uniform(.62, 1.)
    o.scale = (k * q.uniform(.8, 1.15), k, k * q.uniform(.75, 1.2))
    K.prim("cube", "fr", gold(), E, loc=(0, -.035, -h - .10), scale=(.13, .010, .030), size=2, bevel=.008)
    return E




def s_names(S, T):
    """Then two scientists came with a lovely idea. Every stone gets a name. A stone on a stool before a painted cloth, a camera on three legs, and a flash like at the first day of school."""
    R.lake("dusk", seed=80)
    st, bk, wd = K.pbr("5s", (.75, .78, .80), .15, 1.), K.pbr("5k", (.012, .012, .02), .3, coat=.6), K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    for x in (-.85, .85):
        K.tube("bd", [(.55 + x, .75, 0), (.55 + x, .75, 1), (.55 + x, .75, 2.05)], .03, wd)
    K.terrain("bd", K.pbr("bdc", (.05, .34, .28), .8, bump=.3, bscale=40, col2=(.10, .46, .30), cscale=1.4), (1.62, 1.85), 60, lambda x, y: .035 * math.sin(x * 15 + y * 2))
    for q in bpy.data.objects:
        if q.name.startswith("bd") and q.type == "MESH" and len(q.data.vertices) > 2000:
            q.rotation_euler.x, q.location = PI / 2, (.55, .74, 1.08)
    ST = R.stone(.27, seed=9, name="mdl")
    ST.location = (.55, .25, .56)
    SL = K.empty("sl", (.55, .25, 0))
    K.prim("cylinder", "sl", K.pbr("slc", R.RED, .6), SL, loc=(0, 0, .53), radius=.27, depth=.07, vertices=50, bevel=.03)
    for a in (.8, 2.4, 3.9, 5.5):
        K.tube("sl", [(.14 * math.cos(a), .14 * math.sin(a), .5), (.24 * math.cos(a), .24 * math.sin(a), 0)], .020, wd, SL)
    for q in (-1, 1):                                                                    # a bow tie for the photograph
        K.prim("cone", "bt", K.pbr("wsc", R.RED, .6), ST, loc=(q * .055, -.225, .08), rot=(0, q * -PI / 2, 0), scale=(1, .5, 1), radius1=.055, radius2=.012, depth=.10, vertices=24)
    CM = K.empty("cm", (-.60, -1.25, 0))
    CM.rotation_euler.z = -.62
    for a in (.3, 2.4, 4.5):
        K.tube("cm", [(0, 0, 1.02), (.30 * math.cos(a), .30 * math.sin(a), 0)], .018, wd, CM)
    K.prim("cube", "cm", wd, CM, loc=(0, 0, 1.18), scale=(.15, .13, .15), size=2, bevel=.02)
    K.prim("cylinder", "cm", gold(), CM, loc=(0, .17, 1.18), rot=(PI / 2, 0, 0), radius=.075, depth=.10, vertices=40)
    PL = K.empty("fp", (.30, .05, 1.52), CM)
    K.tube("fp", [(-.15, 0, -.25), (-.02, 0, -.06), (0, 0, 0)], .012, st, CM).location = (.30, .05, 1.52)
    K.prim("cube", "fp", st, PL, scale=(.12, .05, .010), size=2, bevel=.01)
    FL = K.prim("uv_sphere", "fl", K.pbr("fls", (1, .85, .5), .5, emit=(1, .78, .36), es=14.), PL, loc=(0, 0, .09), segments=24, ring_count=16)
    L = K.light("POINT", (-.1, -1.0, 1.7), 1, (1, .84, .55), .1)
    G1, H1, A1 = hatted(None, (.62, .30, .06), (.74, .50, .22), (.62, .34, .18))
    G2, H2, A2 = hatted(None, (.08, .30, .24), (.34, .16, .06), (.40, .20, .10))
    G1.location, G1.rotation_euler.z = (-1.15, -.85, 0), .95
    G2.location, G2.rotation_euler.z = (1.45, .10, 0), -.75
    CD = K.empty("cd", (0, 0, 0))
    K.prim("cube", "cd", K.pbr("ppr", (1, .88, .64), .7), CD, scale=(.17, .008, .11), size=2, bevel=.004)
    V.digits("؟", K.pbr("bbn", (.70, .03, .01), .4), .24, .004, .002, CD, (0, -.012, -.075))
    fx = 1.5

    def anim(t, lt, u):
        f = math.exp(-7 * (lt - fx)) if lt > fx else 0
        FL.scale = (.02 + .24 * f, .02 + .14 * f, .02 + .18 * f)
        L.data.energy = 1 + 900 * f
        A1[1].rotation_euler.x = -1.9 + .2 * math.sin(lt * 3)
        A1[0].rotation_euler.x = -.5
        A2[0].rotation_euler.x = -1.35 + .1 * math.sin(lt * 4)
        A2[1].rotation_euler.x = -.4
        H1.rotation_euler.x, H2.rotation_euler.z = .12, .3 * math.sin(lt * 2)
        ST.rotation_euler = (0, .05 * math.sin(lt * 5) * seg(lt, .3, fx), .15 * math.sin(lt * 1.5))
        bpy.context.view_layer.update()
        CD.location = A2[0].matrix_world @ Vector((-.07, -.17, -.44))
        CD.rotation_euler = (0, .06 * math.sin(lt * 3), .1)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.9, -4.3, u), lerp(1.4, 1.1, u)), (lerp(.0, .15, u), 0, lerp(.88, .92, u)), 26, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_wall(S, T):
    """Thirty runners, with names! A wall of golden frames; Burghi rolls along it on a library ladder and does not know where to look first."""
    hall(0, 2.6, 14, (-3.6, -1.2, 1.2, 3.6))
    q = random.Random(12)
    for i in range(10):
        for j in range(3):
            frame(None, .25, i * 3 + j, (-4.05 + i * .9 + q.uniform(-.03, .03), 2.52, 1.40 + j * .98), .28, .33)
    LD = K.empty("ld", (0, 1.95, 0))
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    for x in (-.27, .27):
        K.tube("ld", [(x, -.5, .06), (x, 0, 1.6), (x, .42, 3.1)], .030, wd, LD)
        K.prim("uv_sphere", "ld", gold(), LD, loc=(x, -.5, .06), radius=.06, segments=20, ring_count=12)
    for i in range(9):
        s = (i + .5) / 9
        K.tube("ld", [(-.27, -.5 + .92 * s, .06 + 3.0 * s), (.27, -.5 + .92 * s, .06 + 3.0 * s)], .022, wd, LD)
    b = R.burghi()

    def anim(t, lt, u):
        x = lerp(-2.7, 1.9, ease(u))
        LD.location.x = x
        place(b, x, 1.42, .92 + .02 * abs(math.sin(lt * 11)), .15 + .6 * math.sin(lt * 3.2))
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 5), .7), wide=.9, brow=.9, yaw=.5 * math.sin(lt * 4 + 1), nod=.12, arms=(2.3 + .3 * math.sin(lt * 9), 2.1 - .3 * math.sin(lt * 9)), blink=lt - 1.1)
        cam((lerp(-3.6, 1.3, ease(u)), lerp(-1.2, -1.9, u), lerp(1.0, 1.6, u)), (lerp(-1.9, 1.5, ease(u)), 2.2, lerp(1.75, 1.95, u)), 23, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_seven(S, T):
    """And they watched them for seven years. He sits on a folding chair with field glasses; the sun runs over him like a ball, and his beard reaches the ground."""
    R.lake("noon", seed=82, sunx=-90)
    su = K.prim("uv_sphere", "su", K.pbr("sn2", (1, .84, .5), .6, emit=(1, .72, .30), es=5.), None, radius=.62, segments=40, ring_count=24)
    G, H, A = hatted(None, (.62, .30, .06), (.74, .50, .22), (.62, .34, .18))
    G.location, G.rotation_euler.z = (-.45, .1, -.12), .62
    wd, cv, bk = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("cvs", (.02, .30, .22), .8, bump=.4, bscale=60), K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    CH = K.empty("ch", (-.45, .1, 0))
    CH.rotation_euler.z = .62
    K.prim("cube", "ch", cv, CH, loc=(0, .02, .44), scale=(.30, .24, .02), size=2, bevel=.01)
    K.prim("cube", "ch", cv, CH, loc=(0, .27, .82), rot=(-.15, 0, 0), scale=(.30, .015, .20), size=2, bevel=.01)
    for x in (-.29, .29):
        K.tube("ch", [(x, -.22, 0), (x, .24, .46), (x, .30, 1.02)], .020, wd, CH)
        K.tube("ch", [(x, .26, 0), (x, -.22, .46)], .020, wd, CH)
    BN = K.empty("bn", (0, -.20, .135), H)
    for s in (-1, 1):
        K.prim("cylinder", "bn", bk, BN, loc=(s * .052, -.03, 0), rot=(PI / 2, 0, 0), radius=.040, depth=.15, vertices=30, bevel=.006)
        K.prim("cylinder", "bn", K.pbr("lnz", (.10, .50, .55), .03, coat=1.), BN, loc=(s * .052, -.107, 0), rot=(PI / 2, 0, 0), radius=.034, depth=.006, vertices=30)
    BD = K.empty("bd", (0, -.085, .02), H)
    m = K.pbr("brd", (.30, .13, .05), .9, bump=.9, bscale=30, col2=(.55, .40, .24), cscale=6)
    v, nz, na = [], 26, 24
    for i in range(nz):
        s = i / (nz - 1)
        r = .115 * (1 - s ** 2.2) * (1 + .12 * math.sin(s * 30)) + .004
        for j in range(na):
            a = 2 * PI * j / na
            v.append((r * math.cos(a) * (1 + .1 * math.sin(6 * a)), .5 * r * math.sin(a) - .10 * math.sin(s * 2.4), -s))
    K.mesh("bd", v, [(i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j) for i in range(nz - 1) for j in range(na)], m, BD)
    ST = R.stone(.30, seed=12, name="mdl")
    ST.location, ST.rotation_euler.z = (.95, -.50, 0), .3
    CL = K.empty("cl", (.95, 1.35, 0))                                                    # year counter on a post
    K.tube("cl", [(0, 0, 0), (0, 0, 1.2)], .035, wd, CL)
    K.prim("cube", "cl", K.pbr("ppr", (1, .88, .64), .7), CL, loc=(0, -.03, 1.35), scale=(.32, .03, .34), size=2, bevel=.02)
    K.prim("cube", "cl", K.pbr("bbd", R.RED, .5), CL, loc=(0, -.04, 1.63), scale=(.33, .04, .08), size=2, bevel=.02)
    N = [V.digits(R.ar(k), K.pbr("bbn", (.70, .03, .01), .4), .85, .010, .006, CL, (0, -.075, 1.13)) for k in range(1, 8)]
    d = T.w(3) - T.w(2)

    def anim(t, lt, u):
        k = seg(lt, .15, d * .80)
        a = 7 * k
        h = PI * ((a * 1.0) % 1)
        su.location = (-6.5 * math.cos(h), 9., .6 + 4.6 * math.sin(h))
        su.scale = (1 if k < 1 else .001,) * 3
        for i, o in enumerate(N):
            o.hide_render = i != min(6, int(a * .999))
        BD.scale = (1, 1, lerp(.10, 1.22, k))
        A[0].rotation_euler, A[1].rotation_euler = (-2.25, 0, .3), (-2.25, 0, -.3)
        H.rotation_euler = (.03 * math.sin(lt * 5), 0, .12 * math.sin(lt * 1.7))
        cam((lerp(1.6, -.3, ease(u)), lerp(-3.0, -3.7, u), lerp(.55, 1.25, u)), (lerp(.2, .22, u), .1, lerp(.85, .95, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_nancy(S, T):
    """This is Nancy! As big as an egg! Under a glass dome on a velvet cushion, and an egg in its cup beside her, for comparison. Burghi's eye behind the glass becomes as big as a plate."""
    hall(0, 2.0, 12, (-1.5, 1.5))
    PD = K.empty("pd", (.15, -.1, 0))
    V.lathe("pd", [(0, .92), (.36, .92), (.37, .88), (.28, .84), (.25, .5), (.27, .16), (.36, .10), (.37, 0), (0, 0)], K.pbr("mbl", (.72, .52, .30), .2, coat=.8, bump=.05, bscale=6, col2=(.45, .28, .14), cscale=2.), PD, n=70)
    K.prim("uv_sphere", "cs", K.pbr("vlv", (.55, .02, .01), .9, bump=.2, bscale=80), PD, loc=(-.09, 0, .965), scale=(.17, .17, .055), segments=50, ring_count=24)
    N = R.stone(.060, seed=7, name="nan")
    N.parent, N.location = PD, (-.09, 0, 1.012)
    V.lathe("ec", [(0, .92), (.045, .922), (.05, .93), (.015, .95), (.015, .965), (.042, .985), (.047, 1.01), (.042, 1.01), (.036, .987), (0, .975)], gold(), PD, n=40).location = (.17, -.05, 0)
    K.prim("uv_sphere", "eg", K.pbr("egg", (1, .72, .44), .45, sss=.2), PD, loc=(.17, -.05, 1.022), scale=(.040, .040, .052), segments=36, ring_count=24)
    K.prim("uv_sphere", "gd", K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.10), PD, loc=(.03, -.02, .93), scale=(.32, .32, .40), segments=60, ring_count=36)
    RB = K.empty("rb", (-.09, -.17, .925), PD)
    K.prim("cube", "rb", gold(), RB, loc=(0, -.13, -.01), rot=(.5, 0, 0), scale=(.10, .006, .030), size=2, bevel=.005)
    V.digits("نانسي", K.pbr("ink", (.05, .02, .01), .5), .075, .002, .0008, RB, (0, -.139, -.022))
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .2, 1.0))
        place(b, lerp(-1.1, -.62, k), lerp(.5, .30, k), .02, lerp(.4, .62, k))
        C.act(t, T.amp(t, "B"), look=(.7, -.6), wide=1., brow=.9, yaw=.25, nod=lerp(0, .20, k), arms=(.5, 1.3 + .1 * math.sin(lt * 8)), blink=lt - 1.7)
        N.rotation_euler.z = lt * .8
        cam((lerp(1.0, .05, ease(u)), lerp(-1.9, -1.45, u), lerp(1.5, 1.20, u)), (lerp(-.05, -.02, u), .05, lerp(1.04, 1.06, u)), 30, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_far(S, T):
    """She covered two hundred and sixty metres! A line as thin as a thread runs through the whole lake, past flags of distance; at its end she, the size of an egg, with a laurel wreath."""
    R.lake("dusk", seed=84, k=.9)
    def way(q):
        return .30 + .45 * math.sin(q * 7.6) * min(1, q * 4), -1.55 + 12.6 * q
    R.Track(way, .055, 160)
    N = R.stone(.085, seed=7, name="nan")
    W_ = K.empty("wr", (0, 0, .085), N)
    for i in range(16):
        a = 2 * PI * i / 16
        K.prim("uv_sphere", "wr", K.pbr("lrl", (.06, .34, .05), .4, coat=.4), W_, loc=(.088 * math.cos(a), .072 * math.sin(a), .0), rot=(0, .5, a + 1.9), scale=(.030, .010, .006), segments=14, ring_count=8)
    F = [R.Flag((x * 1.0 + s_, y, 0), h, .55, c, i) for i, (x, y, s_, h, c) in enumerate(((.45, .2, .7, 1.0, R.YEL), (-.1, 2.2, -.85, 1.1, R.RED), (.6, 4.6, .8, 1.2, R.GRN), (-.1, 7.4, -.8, 1.3, R.YEL)))]
    z = R.ziad((-1.0, -.05, 0), .75)
    CR = R.Crowd(8, 2, (0, 12.5, 0))

    def anim(t, lt, u):
        k = ease(seg(lt, .1, 2.0))
        N.location = (*way(lerp(1, .006, k)), 0)
        N.rotation_euler.z = .4 * math.sin(lt * 3)
        for q in F:
            q.move(t, 1.)
        CR.move(t, .9, 0)
        hands(z, HANG, ((.40, -.46, .92, .0, 1.1), (-.40, -.36, 1.15, .1, .9)), ease(seg(lt, .4, .9)))
        K.face(z, brows=.7, lids=.12, jaw=T.amp(t, "Z"), yaw=lerp(.0, .40, k), pitch=.16 * k, blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(1.3, .15, ease(u)), lerp(-3.5, -3.3, u), lerp(2.3, .62, ease(u))), (lerp(.1, -.05, u), .2, lerp(.55, .72, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_curtain(S, T):
    """The champion! And who is this mighty one? A red curtain as high as the hall, and something behind it that fills it from edge to edge. Two golden ropes. Dust falls from the lamp."""
    hall(0, 2.6, 14, (-2.6, 2.6), .8)
    m = K.pbr("cur", (.62, .02, .008), .7, bump=.15, bscale=60)
    nx, nz = 150, 24
    X = np.linspace(-1.75, 1.75, nx)
    Zv = np.linspace(.03, 2.95, nz)
    gx, gz = np.meshgrid(X, Zv)
    o = K.mesh("cu", [(x, 1.2, z_) for z_ in Zv for x in X], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], m, None)
    o.location.x = .55
    K.tube("cu", [(-1.35, 1.2, 3.0), (.5, 1.2, 3.0), (2.45, 1.2, 3.0)], .04, gold())
    for x in (-1.3, 2.4):
        K.prim("uv_sphere", "cu", gold(), None, loc=(x, 1.2, 3.0), radius=.09, segments=24, ring_count=16)
    b = R.burghi()

    def anim(t, lt, u):
        br = .5 + .5 * math.sin(lt * 2.4)
        bulge = np.exp(-((gx / 1.05) ** 4) - (np.maximum(0, gz - .9) / .85) ** 4)
        y = 1.2 + .055 * np.sin(gx * 21 + .5 * np.sin(gz * 2 + t * 2)) * (1 - .55 * bulge) - bulge * (.42 + .06 * br)
        o.data.vertices.foreach_set("co", np.stack([gx, y, gz], -1).astype(np.float32).ravel())
        o.data.update()
        place(b, lerp(-.7, -.95, ease(u)), -.35, .015 * abs(math.sin(lt * 23)) * seg(lt, .8, 1.), lerp(-.1, 1.05, seg(lt, .5, .95)))
        k = seg(lt, .5, 1.0)
        C.act(t, T.amp(t, "B"), look=(lerp(0, .7, k), lerp(.1, .9, k)), wide=lerp(.4, 1, k), brow=lerp(.9, .2, k), yaw=lerp(.1, .35, k), nod=-.20 * k, arms=(lerp(2.6, .9, k), lerp(2.6, .8, k)), blink=lt - .55)
        cam((lerp(-2.0, -.2, ease(u)), lerp(-3.6, -4.0, u), lerp(.35, .75, u)), (lerp(-.2, .15, u), .7, lerp(1.0, 1.35, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def karen(s=.95):
    return R.stone(s, seed=5, name="kar", col=(.25, .17, .13))


def s_karen(S, T):
    """Karen. Three hundred and twenty kilograms. A see-saw: on one side she sits down; on the other side four stout athletes go up to the lamps."""
    hall(0, 2.6, 14, (-2.6, 0, 2.6))
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    PV = K.empty("pv", (0, .9, .52))
    K.prim("cone", "sw", K.pbr("swb", (.02, .32, .26), .4, coat=.7), None, loc=(0, .9, .25), scale=(1, 1.6, 1), radius1=.36, radius2=.05, depth=.54, vertices=4)
    K.prim("cube", "sw", wd, PV, scale=(2.35, .36, .045), size=2, bevel=.02)
    KR = karen(.92)
    MN = [hatted(None, c, h, s_) for c, h, s_ in (((.62, .30, .06), (.74, .50, .22), (.62, .34, .18)), ((.08, .30, .24), (.34, .16, .06), (.40, .20, .10)), ((.60, .05, .02), (.55, .40, .20), (.70, .42, .24)), ((.75, .50, .06), (.10, .16, .10), (.32, .16, .08)))]
    N = K.empty("np", (0, 0, 0))
    K.prim("cube", "np", K.pbr("ppr", (1, .88, .64), .7), N, scale=(.30, .02, .12), size=2, bevel=.012)
    V.digits(R.ar(320), K.pbr("ink", (.05, .02, .01), .5), .42, .004, .003, N, (0, -.026, -.085))
    z = R.ziad((-2.05, -.45, 0), .7)
    hit = 1.05

    def anim(t, lt, u):
        fall = seg(lt, hit - .45, hit)
        h = 3.4 * (1 - fall ** 2)
        v = max(0, lt - hit)
        a = .20 if lt < hit else lerp(.20, -.215, ease(min(1, v / .14)))
        PV.rotation_euler.y = -a if False else a * -1
        # the right end goes down when she lands
        ang = lerp(-.20, .20, ease(min(1, v / .14))) if lt > hit else -.20
        PV.rotation_euler.y = ang
        rx = 1.50
        KR.location = (rx, .9, h + .56 - rx * math.sin(ang) + .02 if lt < hit else .56 - rx * math.sin(ang))
        KR.rotation_euler = (0, ang if lt > hit else 0, 0)
        for i, (G, H, A) in enumerate(MN):
            x = -2.05 + .40 * i
            up = 2.4 * v - 4.9 * v * v * .55
            fl = max(0, up) if v < .81 else 0
            G.location = (x, .9 + .05 * (i % 2), .56 - x * math.sin(ang) + fl * (1.15 - .1 * i))
            G.rotation_euler = (0, .25 * math.sin(lt * 9 + i) * (fl > 0), .12 * (i - 1.5))
            for k, q in enumerate(A):
                q.rotation_euler = (lerp(-.2, -2.8, seg(v, 0, .12)) * (1 if v < 1.1 else .4), 0, 0)
        N.location = KR.location + Vector((-.06, -.86, .36))
        N.rotation_euler = (-.08, ang if lt > hit else 0, 0)
        hands(z, HANG, ((.42, -.42, 1.24, .0, 1.), (-.32, -.38, 1.18, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=lerp(.4, 1, seg(lt, hit, hit + .15)), lids=.1, jaw=T.amp(t, "Z"), yaw=.45, blink=lt - .8)
        S3.wear(z)
        s = .05 * math.exp(-6 * v) * math.sin(lt * 60) * (v > 0)
        cam((lerp(-1.2, .7, ease(u)), lerp(-4.3, -5.0, u), lerp(.8, 1.4, u) + s), (lerp(-.35, -.15, u), .5, lerp(1.10, 1.20, u) + s), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_howfar(S, T):
    """And how far did she get? He has laid out a tape measure round her, across the hall, and round himself."""
    hall(0, 2.6, 14, (-1.8, 1.8))
    KR = karen(.78)
    KR.location = (.85, .55, 0)
    yl, ink = K.pbr("tpm", R.YEL, .5, coat=.3), K.pbr("ink", (.05, .02, .01), .5)
    P = [Vector((x, y, z_)) for x, y, z_ in ((1.75, -.35, .02), (.9, -.75, .02), (.1, -.65, .03), (-.35, -.50, .28), (-.62, -.42, .52), (-.95, -.25, .55), (-1.02, .05, .60), (-.65, .15, .66), (-.38, -.20, .72), (-.62, -.45, .78), (-.95, -.30, .85), (-1.12, -.30, 1.0))]
    n = 150
    C_ = []
    for i in range(n):                                                                   # Catmull-Rom
        s = i / (n - 1) * (len(P) - 1)
        j = min(len(P) - 2, int(s))
        f = s - j
        a, b_, c, d = P[max(0, j - 1)], P[j], P[j + 1], P[min(len(P) - 1, j + 2)]
        C_.append(.5 * ((2 * b_) + (c - a) * f + (2 * a - 5 * b_ + 4 * c - d) * f * f + (3 * b_ - a - 3 * c + d) * f ** 3))
    v, fc, mt = [], [], []
    for i, p in enumerate(C_):
        flat = min(1, max(0, (p.z - .03) / .2))
        tg = (C_[min(n - 1, i + 1)] - C_[max(0, i - 1)]).normalized()
        w = Vector((-tg.y, tg.x, 0)).normalized().lerp(Vector((0, 0, 1)), flat) * .035
        v += [p - w + Vector((0, 0, .006)), p + w + Vector((0, 0, .006))]
        if i < n - 1:
            fc.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    o = K.mesh("tp", v, fc, yl, None)
    o.data.materials.append(ink)
    for i, p in enumerate(o.data.polygons):
        p.material_index = int(i % 6 == 0)
    o.modifiers.new("t", "SOLIDIFY").thickness = .005
    b = R.burghi()

    def anim(t, lt, u):
        place(b, -.68, -.12, 0, .55 + .06 * math.sin(lt * 9))
        C.act(t, T.amp(t, "B"), look=(.7, .2), wide=.7, brow=.6, yaw=.25, arms=(1.75 + .1 * math.sin(lt * 6), 1.35), blink=lt - .9)
        cam((lerp(-1.6, .3, ease(u)), lerp(-3.0, -3.5, u), lerp(1.4, .9, u)), (lerp(-.05, .12, u), .1, lerp(.72, .80, u)), 26, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_snail(S, T):
    """Nothing. Not a finger. A spider has moored her to the floor with a web; and a snail, wearing number two, overtakes."""
    hall(0, 2.6, 14, (-1.8, 1.8))
    KR = karen(.80)
    KR.location = (-.35, .35, 0)
    wb = K.pbr("web", (1, .92, .78), .5, alpha=.75)
    c = Vector((.62, -.02, .30))
    A = [Vector((.35, -.05, .72)), Vector((.58, -.02, .80)) * 1, Vector((1.05, -.10, .02)), Vector((.80, -.25, .01)), Vector((.45, -.35, .01)), Vector((.32, -.22, .35)), Vector((.95, .05, .02))]
    A[1] = Vector((.42, .02, .62))
    A.sort(key=lambda p: math.atan2(p.z - c.z, p.x - c.x))
    for p in A:
        K.tube("wb", [c, p], .0028, wb)
    for r in (.2, .38, .56, .74, .90):
        L = [c.lerp(p, r) for p in A]
        for i in range(len(L)):
            a, b_ = L[i], L[(i + 1) % len(L)]
            K.tube("wb", [a, (a + b_) / 2 + (c - (a + b_) / 2) * .10, b_], .0022, wb)
    SP = K.empty("sp", c)                                                                 # the spider, asleep in a hammock
    K.prim("uv_sphere", "sp", K.pbr("5k", (.012, .012, .02), .3, coat=.6), SP, loc=(0, -.02, 0), scale=(.045, .035, .05), segments=24, ring_count=16)
    for i in range(8):
        a = -.9 + 1.8 * (i % 4) / 3
        s = 1 if i < 4 else -1
        K.tube("sp", [(0, -.02, 0), (s * .06, -.03, .05 * a + .03), (s * .095, -.02, .10 * a - .01)], .005, K.pbr("5k", (.012, .012, .02), .3, coat=.6), SP)
    SN = K.empty("sn", (0, 0, 0))
    bd = K.pbr("snb", (.80, .52, .20), .35, coat=.8, sss=.3)
    K.tube("sn", [(-.30, 0, .02), (-.10, 0, .05), (.12, 0, .05), (.24, 0, .10), (.28, 0, .20)], .055, bd, SN, [.2, 1.1, 1.2, .9, .8])
    for s in (-1, 1):
        K.tube("sn", [(.29, s * .02, .22), (.33, s * .05, .33)], .010, bd, SN)
        K.prim("uv_sphere", "sn", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), SN, loc=(.335, s * .052, .345), radius=.028, segments=18, ring_count=12)
        K.prim("uv_sphere", "sn", K.pbr("5k", (.012, .012, .02), .3, coat=.6), SN, loc=(.352, s * .052 - .012, .350), radius=.013, segments=12, ring_count=8)
    sh = [Vector((-.04 + (.17 * (1 - q) + .004) * math.cos(q * 4.6 * PI + 1.2), -.05 * q, .20 + (.17 * (1 - q) + .004) * math.sin(q * 4.6 * PI + 1.2))) for q in np.linspace(0, 1, 40)]
    K.tube("sn", sh, .062, K.pbr("shl", (.72, .16, .03), .25, coat=1.), SN, list(np.linspace(1, .25, 40)))
    K.prim("cylinder", "sn", K.pbr("ppr", (1, .88, .64), .7), SN, loc=(-.04, -.085, .20), rot=(PI / 2, 0, 0), radius=.085, depth=.012, vertices=40)
    V.digits(R.ar(2), K.pbr("bbn", (.70, .03, .01), .4), .30, .004, .003, SN, (-.04, -.096, .135))
    z = R.ziad((-2.0, .5, 0), .75)

    def anim(t, lt, u):
        SN.location = (lerp(-1.05, 1.15, u), -.75, 0)
        SN.scale = (1.15 + .10 * math.sin(lt * 5), 1.15, 1.15 - .05 * math.sin(lt * 5))
        SP.rotation_euler.y = .25 * math.sin(lt * 2)
        hands(z, HANG, ((.34, -.42, 1.25, .5, .5), (-.32, -.34, 1.08, .1, .8)), ease(seg(lt, .3, .7)))
        K.face(z, brows=.2, lids=.35, jaw=T.amp(t, "Z"), yaw=.42, pitch=.12, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(-1.2, .75, ease(u)), lerp(-2.5, -2.75, u), lerp(.45, .75, u)), (lerp(-.55, -.05, u), .1, lerp(.62, .56, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_rest(S, T):
    """A professional rester. Like my manager! Karen under a lamp like a sun, dark glasses, a hat of straw, a juice with a straw, feet of nobody in a bowl of water."""
    hall(0, 2.6, 14, (-2.6, .75), .8)
    KR = karen(.80)
    KR.location, KR.rotation_euler = (.70, .35, .32), (-.16, 0, -.1)
    wd, cl = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.pbr("lgc", (.90, .44, .04), .8, bump=.3, bscale=60)
    K.prim("cube", "lg", cl, None, loc=(.70, .30, .30), scale=(1.10, .62, .05), size=2, bevel=.04)
    for x in (-.25, 1.65):
        for y in (-.20, .80):
            K.tube("lg", [(x, y, 0), (x, y, .3)], .045, wd)
    bk = K.pbr("5k", (.012, .012, .02), .3, coat=.6)
    for s in (-1, 1):
        K.prim("cylinder", "gs", bk, KR, loc=(s * .20, -.66, .44), rot=(PI / 2 - .12, 0, 0), scale=(1.15, .85, 1), radius=.15, depth=.05, vertices=44, bevel=.02)
    K.tube("gs", [(-.08, -.68, .47), (.08, -.68, .47)], .022, bk, KR)
    ST = K.empty("sh", (.0, -.06, .80), KR)
    V.lathe("sh", [(0, .30), (.24, .27), (.32, .10), (.34, .02), (.80, -.04), (.80, -.02), (.33, .05)], K.pbr("str", (.92, .60, .18), .8, bump=.8, bscale=30), ST, n=70)
    ST.rotation_euler = (-.05, .10, 0)
    K.prim("torus", "sh", K.pbr("wsc", R.RED, .6), ST, loc=(0, 0, .07), scale=(1, 1, 2), major_radius=.335, minor_radius=.022, major_segments=60)
    G = K.empty("jc", (-.55, -.55, 0))
    K.prim("cylinder", "jc", wd, G, loc=(0, 0, .22), radius=.17, depth=.44, vertices=40, bevel=.02)
    K.prim("cylinder", "jc", K.pbr("jcl", (1, .42, .02), .1, coat=1.), G, loc=(0, 0, .55), radius=.065, depth=.20, vertices=36)
    K.prim("cylinder", "jc", K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.18), G, loc=(0, 0, .57), radius=.075, depth=.25, vertices=36)
    K.tube("jc", [(0, 0, .48), (.05, 0, .74), (.13, 0, .80)], .010, K.pbr("wsc", R.RED, .6), G)
    K.prim("cylinder", "jc", K.pbr("lmn", (1, .72, .04), .4, coat=.4), G, loc=(-.075, -.01, .70), rot=(PI / 2, .3, .3), radius=.05, depth=.010, vertices=30)
    b = R.burghi()
    BR = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    FT = K.empty("ft", (0, 0, 0))                                                         # a palm-leaf fan in his claw
    K.tube("ft", [(0, 0, -.1), (0, 0, .12)], .012, BR, FT)
    for i in range(9):
        a = -.9 + 1.8 * i / 8
        K.prim("uv_sphere", "ft", K.pbr("lrl", (.06, .34, .05), .4, coat=.4), FT, loc=(.20 * math.sin(a), 0, .12 + .20 * math.cos(a)), rot=(0, a, 0), scale=(.035, .008, .20), segments=16, ring_count=10)

    def anim(t, lt, u):
        w = math.sin(lt * 7)
        place(b, -1.15, .30, 0, .72)
        C.act(t, T.amp(t, "B"), look=(.6 if lt < 1.4 else -.4, .1), wide=.3, brow=lerp(.3, -.4, seg(lt, 1.3, 1.6)), yaw=lerp(.2, -.45, ease(seg(lt, 1.2, 1.6))), arms=(.5, 1.7 + .30 * w), blink=lt - .8)
        bpy.context.view_layer.update()
        FT.location = bpy.data.objects["b_hand.1"].matrix_world.translation
        FT.rotation_euler = (.25 * w, .75 + .25 * w, .2)
        KR.scale = (1, 1, 1 + .012 * math.sin(lt * 2))
        cam((lerp(1.5, -.2, ease(u)), lerp(-3.3, -3.9, u), lerp(.6, 1.05, u)), (lerp(.10, .0, u), .1, lerp(.80, .84, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_never(S, T):
    """And in all that time neither of them ever saw a stone walk. They look; four stones stand like in school. They turn round; the stones run on tiptoe. They look: school."""
    R.lake("dusk", seed=90)
    a, b_ = hatted(None, (.62, .30, .06), (.74, .50, .22), (.62, .34, .18)), hatted(None, (.08, .30, .24), (.34, .16, .06), (.40, .20, .10))
    a[0].location, b_[0].location = (-1.35, -.35, 0), (-.72, -.60, 0)
    q = random.Random(3)
    SS = [R.stone(.20 + .05 * i % .13 + .05, seed=20 + i, name="mdl%d" % i) for i in range(4)]
    FT = []
    for i, s in enumerate(SS):                                                            # small feet that nobody may see
        E = [K.prim("uv_sphere", "ft", K.pbr("wbo", (.14, .06, .02), .5), s, loc=(x, -.02, .02), scale=(.075, .055, .035), segments=20, ring_count=12) for x in (-.09, .09)]
        FT.append(E)
    d = T.lines[10]["dur"] if "dur" in T.lines[10] else T.we(10) - T.w(10)
    t1, t2 = .25 * d + .3, .78 * d + .3
    z = None

    def anim(t, lt, u):
        away = ease(seg(lt, t1, t1 + .25)) * (1 - ease(seg(lt, t2, t2 + .18)))
        for k, (G, H, A) in enumerate((a, b_)):
            G.rotation_euler.z = lerp(1.15, -.75, away) + .05 * math.sin(lt * 2 + k)
            H.rotation_euler = (.03 * math.sin(lt * 4 + k), 0, .15 * math.sin(lt * 3 + k))
            A[0].rotation_euler.x, A[1].rotation_euler.x = (-1.9, -.3) if k == 0 else (-.5, -1.5 * (1 - away) - .3)
        r = seg(lt, t1 + .25, t2)
        go = 0 < r < 1
        for i, s in enumerate(SS):
            x0 = 1.95 - .62 * i
            s.location = (x0 - .85 * r - 0.0, .55 + .28 * (i % 2), (.10 + .05 * abs(math.sin(lt * 14 + i))) if go else 0)
            s.rotation_euler = (0, -.12 * math.sin(lt * 14 + i) * go, .12 * i)
            for k, o in enumerate(FT[i]):
                o.hide_render = not go
                o.location = ((-.09, .09)[k] + .10 * math.sin(lt * 14 + i + PI * k), -.02, -.07 + .05 * max(0, math.cos(lt * 14 + i + PI * k)))
        cam((lerp(1.5, -.1, ease(u)), lerp(-3.8, -4.3, u), lerp(.7, 1.15, u)), (lerp(.10, .0, u), .1, lerp(.68, .72, u)), 26, roll=lerp(.05, -.04, u))
        return {}
    return anim
