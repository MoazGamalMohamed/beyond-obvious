"""FILM 9, scene 10: the kitchen. As small as spoons between jars like towers: a stone, a box, a freezer, and one soft breath.

Lines: 0 Z this is Ralph Lorenz, he studies far planets | 1 B and what does he do in the kitchen? | 2 Z a stone in a food box, with a little water | 3 B and where are the salt and the onions? | 4 Z then the freezer; and now we turn it over into a tray with sand | 5 B a stone with a life-raft of ice! | 6 Z come on, one gentle breath | (he blows) | 7 B I'm strong! I'm a hurricane! | 8 Z no, the ice swims, so the stone gets light | 9 B case solved! where is the cup? | 10 Z this was in the kitchen, nobody has seen it on the lake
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
FULL = ("s_blow",)
SOURCES = [(0, 0, "Smithsonian Magazine"), (2, 2, "Smithsonian Magazine"), (4, 4, "Smithsonian Magazine"), (8, 8, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    f = (T.w(4) + T.w(5)) / 2 - .35
    return [dict(t0=0, f=live(s_ralph)), dict(t0=w(1) - .3, f=live(s_mug)), dict(t0=w(2) - .3, f=live(s_box)), dict(t0=w(3) - .3, f=live(s_salt)), dict(t0=w(4) - .3, f=live(s_fridge)), dict(t0=f, f=live(s_flip)), dict(t0=w(5) - .3, f=live(s_raft)),
            dict(t0=w(6) - .3, f=live(s_come)), dict(t0=T.we(6) + .1, f=live(s_blow)), dict(t0=w(7) - .3, f=live(s_strong)), dict(t0=w(8) - .3, f=live(s_light)), dict(t0=w(9) - .3, f=live(s_cup)), dict(t0=w(10) - .3, f=live(s_window))]


def kitchen(seed=1, k=1., wall=6.5, night=False, sill=None):
    """A kitchen seen by someone as small as a spoon: the work top is the ground; tiles as big as doors, jars like towers."""
    K.world((.40, .30, .18) if not night else (.03, .07, .09), .55)
    q = random.Random(seed)
    tp = K.pbr("ktop", (.52, .24, .08), .30, coat=.7, bump=.06, bscale=2.5, col2=(.40, .16, .05), cscale=.8)
    K.prim("cube", "tp", tp, None, loc=(0, wall / 2 - 5, -.25), scale=(22, wall / 2 + 5, .25), size=2)
    gr = K.pbr("grt", (.70, .52, .30), .9)
    K.prim("cube", "wl", gr, None, loc=(0, wall + .3, 5), scale=(24, .2, 6), size=2)
    cols = ((.03, .30, .26), (.05, .36, .30), (.02, .25, .23), (.85, .48, .08))
    for i in range(-7, 8):
        for j in range(5):
            if sill and abs(i * 1.62) < sill and j > 0:
                continue
            c = cols[3 if (i * 5 + j * 3) % 11 == 0 else q.randrange(3)]
            K.prim("cube", "ti", K.pbr("tl%.2f" % c[0], c, .12, coat=1.), None, loc=(i * 1.62, wall + .08, .82 + j * 1.62), scale=(.785, .06, .785), size=2, bevel=.05)
    K.light("AREA", (-4.0, -4.5, 6.0), 620 * k * (.12 if night else 1), (1, .82, .56), 3.0, (0, .5, .5))
    K.light("AREA", (5.0, -1.0, 4.0), 260 * k * (.2 if night else 1), (.50, .95, .86), 2.6, (0, 1, .5))
    K.light("AREA", (0, 3.6, 6.6), 420 * k * (.1 if night else 1), (1, .70, .34), 3., (0, 3.5, 0))


def jar(loc, r=.9, h=2.4, fill=(.90, .40, .05), seed=1, lid=None):
    E = K.empty("jr", loc)
    K.prim("cylinder", "jr", K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.10), E, loc=(0, 0, h / 2), radius=r, depth=h, vertices=70, bevel=.10)
    K.prim("cylinder", "jr", K.pbr("jf%.2f%.2f" % fill[:2], fill, .8, bump=1., bscale=6, col2=tuple(.55 * c for c in fill), cscale=5.), E, loc=(0, 0, h * .36), radius=r * .93, depth=h * .66, vertices=60, bevel=.08)
    K.prim("cylinder", "jr", K.pbr("jl%.2f" % (lid or R.RED)[0], lid or R.RED, .35, coat=.8), E, loc=(0, 0, h + .14), radius=r * .86, depth=.30, vertices=60, bevel=.05)
    return E


def spoon(par=None, loc=(0, 0, 0), L=3., fork=False):
    E = K.empty("sp", loc, par)
    st = K.pbr("5s", (.75, .78, .80), .15, 1.)
    K.tube("sp", [(0, 0, 0), (0, .03 * L, L * .4), (0, 0, L * .74)], .055 * L / 3, st, E, [1.7, .9, .8])
    if fork:
        for x in (-.18, -.06, .06, .18):
            K.tube("sp", [(0, 0, L * .72), (x * .9, .02, L * .80), (x, 0, L)], .035, st, E, [1.2, 1, .5])
    else:
        K.prim("uv_sphere", "sp", st, E, loc=(0, 0, L * .87), scale=(.27 * L / 3, .07, .42 * L / 3), segments=40, ring_count=24)
    return E


def chef(b=True):
    """A tall white hat on Burghi's head."""
    H = K.empty("ch", (0, .02, .44), bpy.data.objects["b_head"])
    m = K.pbr("chf", (1, .86, .64), .8, bump=.1, bscale=20)
    K.prim("cylinder", "ch", m, H, loc=(0, 0, .06), radius=.19, depth=.20, vertices=50, bevel=.02)
    for i in range(8):
        a = 2 * PI * i / 8
        K.prim("uv_sphere", "ch", m, H, loc=(.13 * math.cos(a), .13 * math.sin(a), .22), scale=(.105, .105, .12), segments=24, ring_count=16)
    K.prim("uv_sphere", "ch", m, H, loc=(0, 0, .27), scale=(.16, .16, .12), segments=30, ring_count=20)
    return H


def ralph(s=4.6):
    """The planet man: glasses, wild hair, a lab coat, an apron. A giant, for people as small as spoons."""
    G, H, A = hatted(None, (1, .82, .56), (.74, .50, .22), (.70, .42, .24))
    for o in list(H.children):
        if o.type != "EMPTY" and o.data.materials and o.data.materials[0] and (o.data.materials[0].name.startswith("gh0.74") or o.name.startswith("ge") and o.location.z > .22 and o.scale.z > 1.5):
            bpy.data.objects.remove(o)
    hr = K.pbr("hrr", (.34, .13, .04), .7, bump=.7, bscale=30)
    q = random.Random(6)
    for i in range(26):
        a, r = q.uniform(-.4, PI + .4), q.uniform(.02, .13)
        K.prim("uv_sphere", "hr", hr, H, loc=(r * math.cos(a), .02 + r * .9 * math.sin(a), .225 + .03 * (1 - r * 7) + q.uniform(-.02, .02)), rot=(q.uniform(-1, 1), q.uniform(-1, 1), 0), scale=(.050, .045, .035), segments=16, ring_count=10)
    for g in (-1, 1):
        K.prim("torus", "gl", K.pbr("5k", (.012, .012, .02), .3, coat=.6), H, loc=(g * .054, -.150, .135), rot=(PI / 2, 0, 0), major_radius=.044, minor_radius=.006, major_segments=40)
    K.tube("gl", [(-.012, -.155, .14), (0, -.158, .145), (.012, -.155, .14)], .005, K.pbr("5k", (.012, .012, .02), .3, coat=.6), H)
    G.scale = (s,) * 3
    return G, H, A


def slab(par, x=1.3, y=.9, h=.16, a=.82):
    """The plate of ice out of the box."""
    return K.prim("cube", "sb", K.pbr("ice%.2f" % a, (.42, .86, .80), .06, coat=1., alpha=a, bump=.12, bscale=5), par, scale=(x, y, h), size=2, bevel=.12)


def tray(loc=(0, 0, 0), x=2.6, y=1.35, h=.55, water=.42):
    """A glass tray with sand on the floor and water over it. Returns (root, sand z)."""
    E = K.empty("tr", loc)
    g = K.pbr("gls", (.75, .95, .85), .02, coat=1., alpha=.10)
    for a, b_, sx, sy in ((x, 0, .035, y), (-x, 0, .035, y), (0, y, x, .035), (0, -y, x, .035)):
        K.prim("cube", "tr", g, E, loc=(a, b_, h / 2), scale=(sx, sy, h / 2), size=2, bevel=.02)
    for a, b_, sx, sy in ((x, 0, .06, y + .06), (-x, 0, .06, y + .06), (0, y, x, .06), (0, -y, x, .06)):
        K.prim("cube", "tr", K.pbr("trm", (.03, .42, .34), .2, coat=1.), E, loc=(a, b_, h), scale=(sx, sy, .035), size=2, bevel=.02)
    K.prim("cube", "sa", K.pbr("snd", (.86, .52, .20), .95, bump=.6, bscale=40, col2=(.62, .33, .12), cscale=20), E, loc=(0, 0, .05), scale=(x - .03, y - .03, .05), size=2)
    K.prim("cube", "wa", K.pbr("wtr", (.10, .62, .56), .03, coat=1., alpha=.26), E, loc=(0, 0, .10 + water / 2), scale=(x - .04, y - .04, water / 2), size=2)
    return E, .10


def raft(par=None, s=.34):
    """The stone in its plate of ice, the way it swims: ice on top, stone below. Origin at the foot of the stone."""
    E = K.empty("rf", (0, 0, 0), par)
    ST = R.stone(s, seed=16, name="kst")
    ST.parent = E
    sb = slab(E, .72, .50, .075)
    sb.location = (0, 0, .40)
    return E, ST, sb


def line(w=.05):
    """A groove in the sand that grows from (x0, y) to (x1, y)."""
    return K.prim("cube", "ln", K.pbr("lnn", (.30, .13, .04), .95), None, scale=(1, w, .004), size=2)


def s_ralph(S, T):
    """This is Ralph Lorenz. He studies far planets. A giant behind the work top; from the lamp hang oranges, a cabbage and a plate with a ring, and he follows them with a telescope made of a pepper mill."""
    kitchen(1, 1.)
    G, H, A = ralph()
    G.location = (.9, 4.3, -3.6)
    PL = []
    for i, (c, r, x, z_, y) in enumerate((((1, .42, .02), .42, -2.4, 3.3, 2.6), ((.10, .42, .08), .55, 3.4, 3.5, 2.4), ((.92, .62, .10), .36, -.9, 4.2, 2.8))):
        E = K.empty("pl", (x, y, z_))
        K.prim("uv_sphere", "pl", K.pbr("pl%d" % i, c, .45, coat=.5, bump=.4, bscale=(14, 4, 9)[i]), E, segments=50, ring_count=34, radius=r)
        K.tube("pl", [(0, 0, r), (0, 0, 2), (0, 0, 4)], .015, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), E)
        if i == 2:
            K.prim("torus", "pl", K.pbr("gol", (1, .66, .22), .22, 1.), E, rot=(.35, .2, 0), scale=(1, 1, .12), major_radius=.66, minor_radius=.10, major_segments=70)
        PL.append(E)
    jar((-4.6, 4.8, 0), .9, 2.4, (.75, .16, .03))
    jar((5.0, 4.9, 0), 1., 2.0, (.92, .60, .10), lid=R.GRN)
    z = R.ziad((-1.15, -.35, 0), .55)
    b = R.burghi()

    def anim(t, lt, u):
        for i, E in enumerate(PL):
            E.rotation_euler = (.06 * math.sin(lt * 1.4 + i), .06 * math.sin(lt * 1.1 + 2 * i), lt * .8)
        H.rotation_euler = (lerp(.25, -.05, ease(u)), 0, .25 * math.sin(lt * 1.5))
        A[0].rotation_euler.x = -1.9 + .15 * math.sin(lt * 2)
        A[1].rotation_euler.x = -1.0 + .1 * math.sin(lt * 2.7)
        hands(z, HANG, ((.38, -.40, 1.42, -.3, 1.), (-.32, -.36, 1.08, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.5, lids=.12, jaw=T.amp(t, "Z"), yaw=.30, pitch=-.12, blink=lt - 1.4)
        S3.wear(z)
        place(b, .55, -.20, 0, .1)
        C.act(t, 0, look=(.1, .9), wide=.9, brow=.9, yaw=.1, nod=-.20, arms=(.6, .7), blink=lt - 1.8)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.8, -5.2, u), lerp(.35, .9, u)), (lerp(.1, .35, u), 1.6, lerp(1.35, 1.95, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_mug(S, T):
    """And what does he do in the kitchen? Out of a cup as big as a bath comes an antenna, then a green cap, then two eyes, with a sugar cube on his head."""
    kitchen(2)
    CP = K.empty("cp", (.15, .35, 0))
    V.lathe("cp", [(0, 0), (.55, 0), (.60, .06), (.78, .55), (.80, 1.02), (.76, 1.03), (.73, .56), (.55, .10), (0, .10)], K.pbr("cpr", (.90, .34, .03), .15, coat=1.), CP, n=80)
    for z_ in (.40, .72):
        K.prim("torus", "cp", K.pbr("cpc", (1, .82, .52), .2, coat=1.), CP, loc=(0, 0, z_), major_radius=lerp(.70, .79, (z_ - .3) * 1.5), minor_radius=.035, major_segments=80)
    K.prim("torus", "cp", K.pbr("cpr", (.90, .34, .03), .15, coat=1.), CP, loc=(.92, 0, .55), rot=(PI / 2, 0, 0), major_radius=.26, minor_radius=.07, major_segments=50)
    K.prim("cylinder", "cp", K.pbr("tea", (.55, .14, .01), .05, coat=1.), CP, loc=(0, 0, .80), radius=.76, depth=.02, vertices=70)
    spoon(CP, (-.35, .30, .4), 2.3).rotation_euler = (-.15, -.32, 0)
    q = random.Random(4)
    su = K.pbr("sug", (1, .90, .72), .9, bump=.6, bscale=60)
    for i in range(5):
        K.prim("cube", "su", su, None, loc=(-1.4 + .42 * i * (i < 3) + .2 * (i > 2) + .4 * (i - 3) * (i > 2), -.35 + q.uniform(-.1, .1), .16 + .32 * (i > 2)), rot=(0, 0, q.uniform(-.4, .4)), scale=(.17, .17, .16), size=2, bevel=.03)
    SQ = K.prim("cube", "su", su, bpy.data.objects.get("b_head"), scale=(.12, .12, .11), size=2, bevel=.02)
    b = R.burghi()
    SQ.parent, SQ.location = bpy.data.objects["b_head"], (.03, 0, .62)
    jar((3.4, 4.9, 0), 1., 2.6, (.10, .36, .06))
    spoon(None, (-3.4, 5.6, .1), 4.2, True)

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .55))
        place(b, .15, .33, lerp(-.45, .42, k) + .025 * math.sin(lt * 5), .1 + .15 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 3.4), .1), wide=.9, brow=.8, yaw=.3 * math.sin(lt * 2.5), arms=(1.9, 1.9), blink=lt - 1.1)
        CP.rotation_euler.y = .02 * math.sin(lt * 5)
        cam((lerp(1.4, -.3, ease(u)), lerp(-3.1, -3.7, u), lerp(.6, 1.3, u)), (lerp(.1, .0, u), .2, lerp(.90, 1.0, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def box(par=None, x=1.35, y=.95, h=.95):
    """A plastic food box, turquoise edge."""
    E = K.empty("bx", (0, 0, 0), par)
    g = K.pbr("plb", (.60, .95, .82), .25, coat=.6, alpha=.24)
    for a, b_, sx, sy in ((x, 0, .04, y), (-x, 0, .04, y), (0, y, x, .04), (0, -y, x, .04)):
        K.prim("cube", "bx", g, E, loc=(a, b_, h / 2), scale=(sx, sy, h / 2), size=2, bevel=.03)
        K.prim("cube", "bx", K.pbr("trm", (.03, .42, .34), .2, coat=1.), E, loc=(a, b_, h), scale=(sx + .05, sy + .05, .05), size=2, bevel=.03)
    K.prim("cube", "bx", g, E, loc=(0, 0, .03), scale=(x, y, .03), size=2)
    return E


def s_box(S, T):
    """He laid a stone in a food box, with a little water. The box is as big as a swimming pool; the water falls from a jug like a waterfall; Ziad holds his cap."""
    kitchen(3)
    BX = box()
    BX.location = (.75, .75, 0)
    ST = R.stone(.46, seed=16, name="kst")
    WA = K.prim("cube", "wa", K.pbr("wtr", (.10, .62, .56), .03, coat=1., alpha=.34), None, scale=(1.3, .9, 1), size=2)
    JG = K.empty("jg", (2.75, .9, 2.55))
    V.lathe("jg", [(0, -.62), (.48, -.62), (.56, -.5), (.52, .1), (.40, .5), (.50, .78), (.46, .78), (.36, .5), (.46, .1), (.48, -.5), (0, -.55)], K.pbr("jug", (.92, .56, .08), .2, coat=1.), JG, n=70)
    K.prim("torus", "jg", K.pbr("jug", (.92, .56, .08), .2, coat=1.), JG, loc=(.62, 0, .08), rot=(PI / 2, 0, 0), scale=(1, 1.4, 1), major_radius=.26, minor_radius=.06, major_segments=40)
    FA = K.tube("fa", [(2.05, .85, 2.75), (1.55, .80, 2.55), (1.42, .78, 1.4), (1.40, .78, .2)], .10, K.pbr("wtr", (.10, .62, .56), .03, coat=1., alpha=.34), None, [.6, 1.1, 1, 1.4])
    SP = W.Dots(180, (.62, .95, .86), .4, "sp")
    q = random.Random(2)
    A0 = np.array([(q.uniform(0, 6.3), q.uniform(.2, .8), q.random(), q.choice((.014, .022, .032))) for _ in range(180)])
    z = R.ziad((-1.45, .05, 0), .55)
    jar((-4.0, 5.0, 0), .9, 2.6, (.75, .16, .03))

    def anim(t, lt, u):
        f = seg(lt, .95, 1.15) * (1 - seg(lt, 2.7, 2.9))
        ST.location = (.55, .75, .06 + 2.4 * max(0, 1 - seg(lt, .1, .5)) ** 1)
        ST.rotation_euler = (0, .5 * (1 - seg(lt, .1, .5)), .4)
        WA.scale.z = .02 + .20 * seg(lt, 1.1, 2.9)
        WA.location = (.75, .75, .06 + WA.scale.z)
        JG.rotation_euler.y = -lerp(.2, 1.35, ease(seg(lt, .5, 1.0))) + .5 * seg(lt, 2.7, 3.0)
        FA.hide_render = f < .5
        a = A0
        s = (a[:, 2] + lt * 1.7) % 1
        r = a[:, 1] * s
        SP.set(np.stack([1.40 + r * np.cos(a[:, 0]), .78 + .8 * r * np.sin(a[:, 0]), .1 + 2 * WA.scale.z + .9 * s * (1 - s) * 1.6], 1), a[:, 3] * f + .0001)
        hands(z, HANG, ((.42, -.40, 1.20, .0, 1.), (-.14, -.20, 1.74, .4, .5)), ease(seg(lt, .7, 1.1)))
        K.face(z, brows=.8, lids=.08, jaw=T.amp(t, "Z"), yaw=.38, pitch=-.06, blink=lt - 1.9)
        S3.wear(z)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.7, -4.4, u), lerp(1.0, 1.8, u)), (lerp(.1, .3, u), .5, lerp(1.0, 1.1, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_salt(S, T):
    """And where are the salt and the onions? Chef's hat; he rides on the salt cellar and it snows salt; an onion as big as himself rolls through and makes him cry."""
    kitchen(4)
    SC = K.empty("sc", (-.55, .45, 0))
    K.prim("cylinder", "sc", K.pbr("gls2", (.85, .92, .80), .1, coat=1., alpha=.55), SC, loc=(0, 0, .55), radius=.36, depth=1.1, vertices=8, bevel=.04)
    K.prim("cylinder", "sc", K.pbr("slt", (1, .92, .76), .9), SC, loc=(0, 0, .40), radius=.31, depth=.70, vertices=8)
    K.prim("uv_sphere", "sc", K.pbr("5s", (.75, .78, .80), .15, 1.), SC, loc=(0, 0, 1.10), scale=(.37, .37, .24), segments=50, ring_count=24)
    for i in range(7):
        a = 2 * PI * i / 6
        K.prim("cylinder", "sc", K.pbr("5k", (.012, .012, .02), .3, coat=.6), SC, loc=(.12 * math.cos(a) * (i < 6), .12 * math.sin(a) * (i < 6), 1.33 - .03 * (i < 6)), radius=.028, depth=.04, vertices=16)
    ON = K.empty("on", (0, 0, .46))
    o = K.prim("uv_sphere", "on", K.pbr("oni", (.80, .36, .06), .3, coat=.8, bump=.15, bscale=3), ON, segments=80, ring_count=50, radius=.46)
    for v in o.data.vertices:
        c = v.co / .46
        r = 1 + .025 * math.sin(14 * math.atan2(c.y, c.x))
        v.co = Vector((c.x * r, c.y * r, c.z * .88 + .30 * max(0, c.z - .75) * 4)) * .46
    K.tube("on", [(0, 0, .52), (.03, 0, .72), (.12, 0, .86)], .035, K.pbr("ons", (.62, .40, .14), .8), ON, [1.6, .8, .3])
    b = R.burghi(cap=False)
    chef()
    SN = W.Dots(300, (1, .92, .78), .6, "sn")
    q = random.Random(6)
    A0 = np.array([(q.uniform(-1, 1), q.uniform(-.6, .6), q.random(), q.choice((.010, .016, .022)), q.uniform(.4, 1.3)) for _ in range(300)])
    TE = [K.prim("uv_sphere", "te", K.pbr("drp", (.75, .95, .88), .03, coat=1., alpha=.6), None, segments=14, ring_count=10, radius=.03) for _ in range(6)]
    jar((3.8, 4.9, 0), 1., 2.6, (.92, .60, .10), lid=R.GRN)

    def anim(t, lt, u):
        w = math.sin(lt * 12)
        SC.location = (-.55, .45, .16 * abs(math.sin(lt * 6)))
        SC.rotation_euler = (.10 * w, .20 * w, 0)
        a = A0
        s = (a[:, 2] + lt * .9) % 1
        SN.set(np.stack([-.55 + a[:, 0] * a[:, 4] * s * 1.6, .1 + a[:, 1] * s * 1.6, 1.5 + .9 * s - 2.5 * s * s], 1), a[:, 3] * seg(lt, .2, .4) + .0001)
        k = seg(lt, .3, 2.2)
        ON.location.x, ON.location.y = lerp(3.0, .85, ease(k)), -.05
        ON.rotation_euler = (0, -(3.0 - ON.location.x) / -.46 * -1, 0)
        place(b, -.55, .45, 1.22 + SC.location.z, .35)
        b.rotation_euler.y = .10 * w
        C.act(t, T.amp(t, "B"), look=(.7, -.4), wide=.8, brow=lerp(.7, -.8, seg(lt, 1.3, 1.7)), yaw=.25, arms=(2.4 + .3 * w, 2.4 - .3 * w), blink=lt - .8)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_head"].matrix_world
        for i, o in enumerate(TE):
            s_ = (lt * 1.5 + i / 6) % 1
            g = -1 if i % 2 else 1
            o.location = e @ Vector((g * (.12 + .22 * s_), -.34 - .1 * s_, .27 + .30 * s_ - .75 * s_ * s_))
            o.hide_render = lt < 1.4
        cam((lerp(1.5, -.1, ease(u)), lerp(-3.6, -4.2, u), lerp(.8, 1.5, u)), (lerp(.05, .10, u), .2, lerp(1.15, 1.22, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_fridge(S, T):
    """Then into the freezer. Its door is as high as a city gate; cold rolls out over the work top like fog; two peas and a frozen fish look at us from inside."""
    kitchen(5, .9)
    ic, wh = K.pbr("frz", (.55, .92, .84), .4, coat=.4, emit=(.30, .95, .80), es=.55), K.pbr("frd", (.92, .60, .16), .25, coat=1.)
    F = K.empty("fr", (.6, 3.0, 0))
    for x in (-1.55, 1.55):
        K.prim("cube", "fr", wh, F, loc=(x, .2, 1.9), scale=(.16, .9, 1.9), size=2, bevel=.05)
    K.prim("cube", "fr", wh, F, loc=(0, .2, 3.85), scale=(1.70, .9, .14), size=2, bevel=.05)
    K.prim("cube", "fr", ic, F, loc=(0, 1.0, 1.9), scale=(1.45, .04, 1.9), size=2)
    K.prim("cube", "fr", ic, F, loc=(0, .2, .03), scale=(1.45, .85, .03), size=2)
    for z_ in (1.75, 2.75):
        for i in range(9):
            K.tube("fr", [(-1.4 + .35 * i, -.5, z_), (-1.4 + .35 * i, .2, z_), (-1.4 + .35 * i, .9, z_)], .018, K.pbr("5s", (.75, .78, .80), .15, 1.), F)
    q = random.Random(3)
    for i in range(24):
        K.prim("cone", "ic", K.pbr("ice0.55", (.42, .86, .80), .06, coat=1., alpha=.55, bump=.12, bscale=5), F, loc=(q.uniform(-1.35, 1.35), q.uniform(-.55, .6), 3.68), rot=(PI, 0, 0), radius1=.05, radius2=0, depth=q.uniform(.2, .6), vertices=12)
    for i in range(12):
        K.prim("uv_sphere", "pe", K.pbr("pea", (.16, .46, .05), .3, coat=.8), F, loc=(-1.1 + .22 * (i % 6) + .1 * (i > 5), .1, 1.90 + .19 * (i > 5)), radius=.12, segments=24, ring_count=16)
    fs = K.pbr("fsh", (.95, .42, .05), .3, coat=.9)
    K.prim("uv_sphere", "fi", fs, F, loc=(.65, .1, 2.98), scale=(.50, .14, .20), segments=40, ring_count=24)
    K.mesh("fi", [(1.08, .1, 2.98), (1.42, .1, 3.22), (1.34, .1, 2.98), (1.42, .1, 2.74)], [(0, 1, 2), (0, 2, 3)], fs, F, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    K.prim("uv_sphere", "fi", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), F, loc=(.30, -.02, 3.04), scale=(.06, .03, .06), segments=20, ring_count=14)
    K.prim("uv_sphere", "fi", K.pbr("5k", (.012, .012, .02), .3, coat=.6), F, loc=(.29, -.05, 3.04), radius=.026, segments=14, ring_count=10)
    HG = K.empty("hg", (-1.72, -.72, 0), F)
    K.prim("cube", "dr", wh, HG, loc=(1.70, -.08, 1.98), scale=(1.70, .11, 1.98), size=2, bevel=.07)
    K.tube("dr", [(3.1, -.22, 1.2), (3.1, -.36, 1.4), (3.1, -.36, 2.4), (3.1, -.22, 2.6)], .05, K.pbr("5s", (.75, .78, .80), .15, 1.), HG)
    BX = box()
    ST = R.stone(.46, seed=16, name="kst")
    ST.parent, ST.location = BX, (-.2, 0, .06)
    K.prim("cube", "wa", K.pbr("wtr", (.10, .62, .56), .03, coat=1., alpha=.34), BX, loc=(0, 0, .26), scale=(1.3, .9, .20), size=2)
    BX.scale = (.80,) * 3
    PF = [K.prim("uv_sphere", "pf", K.pbr("fog", (.80, 1, .92), 1., alpha=.10), None, segments=20, ring_count=12) for _ in range(26)]
    A0 = [(q.uniform(-1.4, 1.4), q.random(), q.uniform(.25, .55)) for _ in PF]
    L = K.light("AREA", (.6, 3.1, 2.4), 10, (.45, 1, .84), 1.6, (.3, -1, .4))
    z = R.ziad((-1.75, .15, 0), .70)
    b = R.burghi(cap=False)
    chef()

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .6)) * (1 - ease(seg(lt, 1.5, 1.95)))
        HG.rotation_euler.z = -1.9 * k
        L.data.energy = 5 + 420 * k
        g = ease(seg(lt, .35, 1.4))
        BX.location = (.6, lerp(.2, 3.0, g), .06 * g)
        place(b, .6, lerp(-1.05, 1.45, g) - 1.1 * ease(seg(lt, 1.35, 1.7)), 0, PI - .5 * seg(lt, 1.4, 1.7))
        C.act(t, 0, look=(0, 0), wide=.5, brow=-.4, yaw=0, nod=.1, arms=(1.5, 1.5), blink=9)
        for o, (x, p, r) in zip(PF, A0):
            s = (p + lt * .5) % 1
            o.location = (.6 + x * (1 + .9 * s), 2.6 - 3.6 * s, .16 + .12 * math.sin(p * 20))
            o.scale = (r * (1 + s) * k + .0001, r * (1 + s) * k + .0001, .4 * r * k + .0001)
        hands(z, HANG, ((.44, -.40, 1.18, .0, 1.), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.5, lids=.15, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - 1.)
        S3.wear(z)
        cam((lerp(-1.4, .3, ease(u)), lerp(-4.6, -4.2, u), lerp(1.0, 1.6, u)), (lerp(.1, .3, u), 1.4, lerp(1.35, 1.45, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_flip(S, T):
    """And now we turn it over, into a tray with sand. The plate of ice with the stone in it makes a somersault above the tray, like a pancake; the water jumps; it swims."""
    kitchen(6)
    TR, sz = tray((.45, .75, 0))
    E, ST, sb = raft()
    SP = W.Dots(200, (.62, .95, .86), .4, "sp")
    q = random.Random(2)
    A0 = np.array([(q.uniform(0, 6.3), q.uniform(.5, 1.9), q.uniform(1.6, 3.4), q.choice((.016, .025, .036))) for _ in range(200)])
    b = R.burghi(cap=False)
    chef()
    PN = K.empty("pn", (0, 0, 0))                                                         # a spatula in his claw
    K.tube("pn", [(0, 0, 0), (0, -.02, .30), (0, 0, .62)], .022, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), PN)
    K.prim("cube", "pn", K.pbr("5s", (.75, .78, .80), .15, 1.), PN, loc=(0, 0, .82), scale=(.15, .012, .20), size=2, bevel=.02)
    z = R.ziad((-2.55, .55, 0), .8)
    hit = 1.15
    top = 1.9

    def anim(t, lt, u):
        s = seg(lt, .15, hit)
        v = max(0, lt - hit)
        E.location = (lerp(-.6, .25, s), .70, (sz + 4 * top * s * (1 - s)) if v == 0 else sz + .03 * math.sin(v * 9) * math.exp(-2 * v))
        E.rotation_euler = (0, -PI * 3 * (1 - s) if v == 0 else .05 * math.sin(v * 8) * math.exp(-1.5 * v), .1)
        a = A0
        SP.set(np.stack([.25 + a[:, 1] * np.cos(a[:, 0]) * min(1.3, v * 1.6), .70 + a[:, 1] * .7 * np.sin(a[:, 0]) * min(1.3, v * 1.6), np.maximum(.05, .5 + a[:, 2] * v - 4.2 * v * v)], 1), a[:, 3] * (0 < v < .95) + .0001)
        place(b, -1.55, -.05, .02, .55)
        k = ease(seg(lt, .02, .22))
        C.act(t, 0, look=(.6, lerp(-.1, .9, math.sin(PI * s))), wide=1., brow=.9, yaw=.2, nod=-.25 * math.sin(PI * s), arms=(1.2, lerp(1.0, 2.7, k)), blink=9)
        bpy.context.view_layer.update()
        PN.location = bpy.data.objects["b_hand.1"].matrix_world.translation
        PN.rotation_euler = (lerp(-1.3, .1, k), .35, 0)
        hands(z, HANG, ((.36, -.42, 1.24, -.4, .9), (-.32, -.36, 1.20, -.4, .8)), 1)
        K.face(z, brows=.9, lids=.05, jaw=T.amp(t, "Z"), yaw=.35, pitch=-.15 * math.sin(PI * s), blink=9)
        S3.wear(z)
        cam((lerp(1.4, -.2, ease(u)), lerp(-4.0, -4.4, u), lerp(1.0, 1.7, u)), (lerp(-.35, -.10, u), .4, lerp(1.25, .95, u)), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_raft(S, T):
    """A stone with a life-raft... of ice! Half under water, close to the glass: below the grey foot on the sand, above the turquoise plate on the surface; Burghi swims up in a ring and lifts his hat to her."""
    kitchen(7)
    TR, sz = tray((.35, .55, 0))
    E, ST, sb = raft(s=.40)
    sb.location.z = .46
    b = R.burghi(cap=False)
    chef()
    RG = K.empty("rg", (0, 0, 0))                                                         # his swimming ring: a slice of orange
    K.prim("torus", "rg", K.pbr("org", (1, .40, .02), .35, coat=.7, bump=.3, bscale=30), RG, major_radius=.30, minor_radius=.10, major_segments=70)
    for i in range(10):
        a = 2 * PI * i / 10
        K.tube("rg", [(.21 * math.cos(a), .21 * math.sin(a), .06), (.30 * math.cos(a), .30 * math.sin(a), .105), (.39 * math.cos(a), .39 * math.sin(a), .06)], .012, K.pbr("orp", (1, .80, .42), .5), RG)

    def anim(t, lt, u):
        w = math.sin(lt * 2.6)
        E.location, E.rotation_euler = (.95 + .03 * w, .45, sz + .015 * w), (.02 * w, .03 * math.sin(lt * 2), .15)
        k = ease(seg(lt, .0, .7))
        x = lerp(-1.6, -.55, k)
        place(b, x, .20, -.02 + .035 * math.sin(lt * 3.1), .55)
        b.rotation_euler.y = .06 * math.sin(lt * 2.4)
        RG.location, RG.rotation_euler = (x, .20, .50 + .035 * math.sin(lt * 3.1)), (.05 * w, .08 * math.sin(lt * 2.4), 0)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=1., brow=.9, yaw=.25, arms=(1.7 + .2 * math.sin(lt * 7), 1.7), blink=lt - 1.3)
        cam((lerp(1.6, .2, ease(u)), lerp(-3.0, -3.3, u), lerp(.42, .85, u)), (lerp(.30, .20, u), .3, lerp(.62, .72, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_come(S, T):
    """Come on. One breath, a gentle one. Ziad shows it on a feather that lies on his palm: it goes up, and takes a long time."""
    kitchen(8)
    z = R.ziad((-.25, .10, 0), .15)
    FE = K.empty("fe", (0, 0, 0))
    m = K.pbr("fea", (1, .62, .12), .7)
    n = 24
    v = []
    for i in range(n):
        s = i / (n - 1)
        w = .085 * math.sin(PI * min(1, s * .96 + .04)) ** .7
        c = Vector((s * .42 - .21, .06 * s * s, 0))
        v += [c + Vector((0, -w, .02)), c, c + Vector((0, w, .02))]
    K.mesh("fe", v, [f for i in range(n - 1) for f in ((3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3), (3 * i + 1, 3 * i + 2, 3 * i + 5, 3 * i + 4))], m, FE).modifiers.new("t", "SOLIDIFY").thickness = .004
    K.tube("fe", [(-.30, 0, 0), (0, .015, 0), (.21, .06, 0)], .006, K.pbr("plc", (1, .74, .36), .4, coat=.4), FE, [1, .8, .3])
    b = R.burghi(cap=False)
    chef()
    LE = K.empty("le", (1.6, 1.2, .55))                                                   # a lemon as big as a sofa, at the back
    K.prim("uv_sphere", "le", K.pbr("lem", (1, .66, .03), .35, coat=.6, bump=.35, bscale=26), LE, scale=(.85, .55, .55), segments=60, ring_count=36)
    jar((-3.6, 4.9, 0), .95, 2.6, (.10, .36, .06), lid=R.YEL)

    def anim(t, lt, u):
        hands(z, HANG, ((.20, -.56, 1.22, .0, .15), (-.30, -.36, 1.02, .1, .8)), ease(seg(lt, .0, .3)))
        bpy.context.view_layer.update()
        h = z.matrix_world @ Vector((.18, -.60, 1.30))
        k = ease(seg(lt, .9, 2.2))
        FE.location = h + Vector((.15 * k + .16 * math.sin(lt * 2.6) * k, -.10 * k, .02 + .42 * k))
        FE.rotation_euler = (.5 * math.sin(lt * 2.2) * k, .35 * math.sin(lt * 2.6 + 1) * k, .2 + .8 * k)
        K.face(z, brows=.5, lids=.22, jaw=max(T.amp(t, "Z"), .25 * (.85 < lt < 1.3)), yaw=.05, pitch=.10 - .2 * k, blink=lt - 2.0)
        S3.wear(z)
        place(b, .95, .25, 0, -.55)
        C.act(t, 0, look=(-.6, lerp(-.1, .8, k)), wide=.8, brow=.6, yaw=-.2, nod=-.14 * k, arms=(.5, .5), blink=lt - 1.2)
        cam((lerp(-1.2, .35, ease(u)), lerp(-2.5, -2.8, u), lerp(1.1, 1.4, u)), (lerp(.0, .22, u), .0, lerp(1.28, 1.34, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_blow(S, T):
    """Burghi blows, as softly as one blows on a baby's nose. The raft goes off without a sound, and draws a line into the sand behind it."""
    kitchen(9)
    TR, sz = tray((.6, .55, 0))
    E, ST, sb = raft(s=.36)
    LN = line(.10)
    b = R.burghi(cap=False)
    chef()
    PF = [K.tube("pf", [(0, 0, 0), (.22, 0, .02), (.44, 0, 0)], .010, K.pbr("gst0", (1, .86, .62), .6, alpha=.45, emit=(1, .75, .42), es=.5), None, [.1, 1, .1]) for _ in range(7)]
    d = T.w(7) - .3 - T.we(6) - .1

    def anim(t, lt, u):
        k = seg(lt, .75, d - .2)
        k = k * k * (3 - 2 * k)
        x = lerp(-.85, 2.05, k)
        E.location, E.rotation_euler = (x, .55, sz + .012 * math.sin(lt * 3)), (0, .02 * math.sin(lt * 2.4), .1 + .35 * k)
        L_ = max(.001, (x + .85) / 2)
        LN.location, LN.scale = (-.85 + L_, .55, sz + .003), (L_, .10, .004)
        w = seg(lt, .45, .65) * (1 - seg(lt, 1.5, 1.8))
        place(b, -2.55, .30, 0, 1.15)
        b.rotation_euler.x = .16 * seg(lt, .3, .6)
        C.act(t, .55 * w, look=(.6, -.1), wide=.3, brow=-.2, yaw=.35, nod=.12, arms=(.5, .5), blink=lt - 2.2)
        for i, o in enumerate(PF):
            s = (lt * 1.5 + i / 7) % 1
            o.location = (-2.05 + 1.1 * s, .25 + (i % 3 - 1) * .10, .95 - .28 * s + .06 * (i % 2))
            o.hide_render = w < .5
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.6, -4.0, u), lerp(1.2, 1.9, u)), (lerp(-1.2, .5, ease(u)), .45, lerp(.62, .45, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_strong(S, T):
    """I'm strong! I'm a hurricane! Muscles, on top of a tower of biscuits; behind him napkins, a lid and a slice of bread turn in a whirl."""
    kitchen(10)
    q = random.Random(4)
    bs = K.pbr("bsk", (.72, .36, .10), .8, bump=.5, bscale=40)
    for i in range(6):
        o = K.prim("cylinder", "bk", bs, None, loc=(q.uniform(-.05, .05), .25 + q.uniform(-.05, .05), .06 + .125 * i), radius=.56, depth=.12, vertices=60, bevel=.035)
        for j in range(7):
            a = 2 * PI * j / 7 + i
            K.prim("uv_sphere", "bk", K.pbr("chc", (.12, .035, .01), .4, coat=.6), None, loc=(o.location.x + .54 * math.cos(a), o.location.y + .54 * math.sin(a), .06 + .125 * i), radius=.035, segments=12, ring_count=8)
    F = []
    for i in range(9):
        E = K.empty("nk", (0, 0, 0))
        if i % 3 == 0:
            K.prim("cube", "nk", K.pbr("brd", (.80, .46, .16), .8, bump=.5, bscale=20), E, scale=(.22, .05, .24), size=2, bevel=.04)
        elif i % 3 == 1:
            K.mesh("nk", [(x * .26, .04 * math.sin(x * 4 + z_ * 3), z_ * .26) for z_ in np.linspace(-1, 1, 8) for x in np.linspace(-1, 1, 8)], [(j * 8 + k, j * 8 + k + 1, (j + 1) * 8 + k + 1, (j + 1) * 8 + k) for j in range(7) for k in range(7)], K.pbr("npk%d" % (i % 2), (R.YEL, R.RED)[i % 2], .8), E).modifiers.new("t", "SOLIDIFY").thickness = .008
        else:
            K.prim("cylinder", "nk", K.pbr("trm", (.03, .42, .34), .2, coat=1.), E, rot=(PI / 2, 0, 0), radius=.22, depth=.05, vertices=44, bevel=.02)
        F.append((E, q.uniform(0, 6.3), q.uniform(1.5, 2.3), q.uniform(.5, 2.7), q.uniform(-4, 4)))
    b = R.burghi(cap=False)
    chef()
    MS = [K.prim("uv_sphere", "ms", K.pbr("b_teal2", (.02, .42, .40), .3, coat=.8), None, segments=24, ring_count=16) for _ in range(2)]

    def anim(t, lt, u):
        k = .5 + .5 * math.sin(lt * 7)
        place(b, 0, .25, .76 + .03 * abs(math.sin(lt * 7)), .2 * math.sin(lt * 2))
        C.act(t, T.amp(t, "B"), look=(.2, .2), wide=.8, brow=-.8, yaw=.2 * math.sin(lt * 3), arms=(2.6, 2.6), blink=lt - 1.2)
        bpy.context.view_layer.update()
        for s, o in zip((-1, 1), MS):
            h, a = bpy.data.objects["b_hand.%d" % s].matrix_world.translation, bpy.data.objects["b_arm.%d" % s].matrix_world.translation
            o.location = a.lerp(h, .45) + Vector((s * .02, 0, .05))
            o.scale = (.06 + .035 * k,) * 3
        for E, a, r, z_, w in F:
            an = a + lt * 3.2
            E.location = (r * math.cos(an), .9 + r * .7 * math.sin(an), z_ + .2 * math.sin(lt * 3 + a))
            E.rotation_euler = (w * lt, .7 * w * lt, an)
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.4, -4.0, u), lerp(.8, 1.3, u)), (0, .2, lerp(1.30, 1.38, u)), 24, roll=lerp(-.09, .08, u))
        return {}
    return anim


def s_light(S, T):
    """No. The ice swims, and so the stone gets light. A see-saw scale under water: on the left a stone alone, down on the sand; on the right the same stone under its plate of ice, on tiptoe, held up like by a balloon."""
    kitchen(11)
    TR, sz = tray((.35, .75, 0), 2.3, 1.1, 1.75, 1.45)
    ST1 = R.stone(.36, seed=16, name="kst")
    E, ST, sb = raft(s=.36)
    sb.location.z = .46
    sb.scale = (.78, .55, .15)
    sb.location.z = .52
    AR = []
    m = K.pbr("arw", (1, .42, .01), .35, coat=.6, emit=(1, .30, .0), es=.4)
    for x in (-.42, 0, .42):
        A_ = K.empty("ar", (0, 0, 0))
        K.prim("cylinder", "ar", m, A_, loc=(0, 0, .12), radius=.028, depth=.24, vertices=20)
        K.prim("cone", "ar", m, A_, loc=(0, 0, .30), radius1=.075, radius2=0, depth=.14, vertices=30)
        AR.append((A_, x))
    BB = W.Dots(90, (.75, 1, .92), .4, "bb")
    q = random.Random(2)
    A0 = np.array([(q.uniform(-1.8, 2.5), q.uniform(-.2, 1.6), q.random(), q.choice((.012, .02, .03))) for _ in range(90)])
    z = R.ziad((-2.75, .25, 0), .85)
    b = R.burghi(cap=False)
    chef()

    def anim(t, lt, u):
        ST1.location, ST1.rotation_euler.z = (-.75, .55, sz), .3
        k = ease(seg(lt, .8, 1.9))
        h = .62 * k
        E.location = (1.25 + .10 * math.sin(lt * 1.6) * k, .55, sz + h + .02 * math.sin(lt * 3) * k)
        E.rotation_euler = (.02 * math.sin(lt * 2), .05 * math.sin(lt * 1.9) * k, .2 + .3 * k)
        for o, x in AR:
            s = (lt * .9 + x) % 1
            o.location = Vector((E.location.x + x, -.50, E.location.z + .10 + .20 * s))              # in front of the glass
            o.scale = (max(.001, math.sin(PI * s)) * seg(lt, .7, .9) + .0001,) * 3
        a = A0
        BB.set(np.stack([a[:, 0], a[:, 1], sz + 1.4 * ((a[:, 2] + lt * .5) % 1)], 1), a[:, 3])
        hands(z, HANG, ((.40, -.42, 1.25, .0, 1.), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.4, lids=.15, jaw=T.amp(t, "Z"), yaw=.40, blink=lt - 1.7)
        S3.wear(z)
        place(b, 3.25, .30, 0, -.85)
        C.act(t, 0, look=(-.7, -.1), wide=.8, brow=lerp(-.6, .8, k), yaw=-.2, arms=(.5, .5), blink=lt - 1.1)
        cam((lerp(-1.3, .5, ease(u)), lerp(-4.0, -4.7, u), lerp(.7, 1.2, u)), (lerp(.0, .25, u), .5, lerp(.95, 1.0, u)), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_cup(S, T):
    """We solved the case! Where is the cup? He takes the egg cup, with the egg still in it; confetti of lentils and noodles."""
    kitchen(12)
    b = R.burghi(cap=False)
    chef()
    CP = K.empty("cu", (0, 0, 0))
    V.lathe("cu", [(0, 0), (.15, .005), (.16, .03), (.05, .08), (.045, .16), (.14, .24), (.17, .36), (.155, .36), (.12, .25), (0, .20)], K.pbr("gol", (1, .66, .22), .22, 1.), CP, n=60)
    K.prim("uv_sphere", "cu", K.pbr("egg", (1, .72, .44), .45, sss=.2), CP, loc=(0, 0, .40), scale=(.14, .14, .19), segments=40, ring_count=28)
    q = random.Random(6)
    cs = ((1, .56, .05), (.75, .16, .03), (.16, .46, .05), (.03, .42, .34))
    F = []
    for i in range(70):
        m = K.pbr("cf%d" % (i % 4), cs[i % 4], .4, coat=.5)
        o = K.prim("cylinder", "cf", m, None, radius=.035, depth=.016, vertices=18) if i % 3 else K.prim("torus", "cf", m, None, major_radius=.035, minor_radius=.013, major_segments=20)
        F.append((o, q.uniform(-2.2, 2.2), q.uniform(-.9, 2.2), q.random(), q.uniform(-7, 7), q.uniform(.7, 1.2)))
    CK = [K.empty("tn", (x, 1.5, 0)) for x in (-1.5, 1.5)]                                 # two tins as columns
    for E, c in zip(CK, (R.RED, R.GRN)):
        K.prim("cylinder", "tn", K.pbr("tn%.1f" % c[0], c, .3, coat=.8), E, loc=(0, 0, .75), radius=.50, depth=1.3, vertices=60)
        for z_ in (.08, 1.42):
            K.prim("cylinder", "tn", K.pbr("5s", (.75, .78, .80), .15, 1.), E, loc=(0, 0, z_), radius=.53, depth=.08, vertices=60, bevel=.02)

    def anim(t, lt, u):
        j = abs(math.sin(lt * 6))
        place(b, 0, .1, .22 * j, .15 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 4), .5), wide=.9, brow=1., yaw=.2 * math.sin(lt * 4), nod=-.1, arms=(2.75, 2.0 + .4 * math.sin(lt * 9)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        CP.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, 0, .02))
        CP.rotation_euler = (0, .12 * math.sin(lt * 6), lt)
        for o, x, y, p, w, v in F:
            s = (p + lt * .42 * v) % 1
            o.location = (x + .2 * math.sin(lt * 2 + p * 9), y, 3.2 - 3.2 * s)
            o.rotation_euler = (w * lt, .7 * w * lt, 0)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.2, -3.8, u), lerp(.45, .95, u)), (0, .1, lerp(1.12, 1.18, u)), 24, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_window(S, T):
    """This was in the kitchen. Nobody has seen it on the lake. The light is out; the two stand on the window sill, and out there, blue and silent, lies the Racetrack under the stars."""
    R.lake("night", seed=140, key=.9)
    wd = K.pbr("wfr", (.40, .16, .05), .5, coat=.4)
    K.prim("cube", "wf", wd, None, loc=(0, -.15, -.10), scale=(4.2, .75, .10), size=2, bevel=.04)
    for x in (-2.55, 0, 2.55):
        K.prim("cube", "wf", wd, None, loc=(x, .25, 1.7), scale=(.075, .075, 1.8), size=2, bevel=.02)
    for z_ in (1.72, 3.35):
        K.prim("cube", "wf", wd, None, loc=(0, .25, z_), scale=(2.6, .065, .065), size=2, bevel=.02)
    cu = K.pbr("cur2", (.62, .10, .02), .8, bump=.3, bscale=50)
    CU = []
    nx, nz = 30, 16
    for s in (-1, 1):
        o = K.mesh("cu", [(0, 0, 0)] * (nx * nz), [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], cu, None)
        CU.append((o, s))
    GN = K.empty("gn", (1.75, .02, 0))                                                   # a pot of herbs
    V.lathe("gn", [(0, 0), (.20, 0), (.28, .36), (.31, .36), (.31, .44), (.26, .44), (.24, .34), (0, .32)], K.pbr("pot", (.72, .24, .06), .8), GN, n=50)
    q = random.Random(3)
    for i in range(22):
        a, h = q.uniform(0, 6.3), q.uniform(.25, .55)
        K.tube("gn", [(0, 0, .35), (.10 * math.cos(a), .10 * math.sin(a), .35 + h * .7), (.24 * math.cos(a), .24 * math.sin(a), .35 + h)], .010, K.pbr("lrl", (.06, .34, .05), .4, coat=.4), GN)
        K.prim("uv_sphere", "gn", K.pbr("lrl", (.06, .34, .05), .4, coat=.4), GN, loc=(.24 * math.cos(a), .24 * math.sin(a), .35 + h), rot=(q.uniform(-1, 1), q.uniform(-1, 1), a), scale=(.07, .035, .012), segments=14, ring_count=8)
    z = R.ziad((-.75, -.10, 0), .50)
    b = R.burghi()

    def anim(t, lt, u):
        for o, s in CU:
            co = []
            for j in range(nz):
                for i in range(nx):
                    f, g = i / (nx - 1), j / (nz - 1)
                    w = .55 + .25 * (1 - g)
                    co.append((s * (2.55 - w * f - .10 * math.sin(lt * 1.6 + g * 3) * (1 - g)), .05 + .06 * math.sin(f * 24) + .06 * (1 - g) * math.sin(lt * 1.6 + f * 3), .02 + 3.3 * g))
            o.data.vertices.foreach_set("co", np.array(co, np.float32).ravel())
            o.data.update()
        hands(z, HANG, ((.38, -.38, 1.12, .1, .9), (-.32, -.34, 1.02, .1, .8)), .8 * ease(seg(lt, .5, 1.)))
        K.face(z, brows=lerp(.2, .5, u), lids=.25, jaw=T.amp(t, "Z"), yaw=lerp(.40, .10, u), blink=lt - 1.6)
        S3.wear(z)
        place(b, .55, -.05, 0, lerp(-.5, 2.75, ease(seg(lt, 1.5, 2.2))))
        C.act(t, 0, look=(-.5, .2), wide=.5, brow=.5, yaw=-.15, arms=(.4, .4), blink=lt - .8)
        cam((lerp(-1.2, .3, ease(u)), lerp(-3.4, -4.1, u), lerp(1.0, 1.5, u)), (lerp(-.1, .0, u), .2, lerp(1.10, 1.30, u)), 24, roll=lerp(-.04, .03, u))
        return {}
    return anim
