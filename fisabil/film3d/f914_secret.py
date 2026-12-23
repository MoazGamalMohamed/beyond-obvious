"""FILM 9, scene 14: the secret of the push. Under the ice; a sail, butter, three weak ones who are strong together, and why nobody noticed.

Lines: 0 B how does something thin push something heavy? | 1 Z come under the ice; the plate is thin but wide, like a sail | 2 B so the wind pushes the sail | 3 Z and the sail leans on the stone | 4 B and the mud below her is slippery like butter! | 5 Z light wind, thin ice, wet mud, each alone is weak | 6 B and together they carry the championship! | 7 Z ice plates draw tracks even without a stone | 8 B so nobody stole them, perhaps the ghost was ice! | 9 Z perhaps visitors stood here, saw them, and did not notice | 10 B how could they not notice?! | 11 Z because all the stones walk together, nothing seems to move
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
    from f911_boring import cousin
    from f912_glass import water, pane
    from f913_race import Plates, sunny, bigpane
    from mathutils import Matrix, Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "PLOS ONE 2014"), (7, 7, "Scripps, UC San Diego"), (9, 9, "Scripps, UC San Diego"), (11, 11, "Scripps, UC San Diego")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_how)), dict(t0=w(1) - .3, f=live(s_under)), dict(t0=w(2) - .3, f=live(s_ship)), dict(t0=w(3) - .3, f=live(s_lean)), dict(t0=w(4) - .3, f=live(s_butter)), dict(t0=w(5) - .3, f=live(s_three)),
            dict(t0=w(6) - .3, f=live(s_lift)), dict(t0=w(7) - .3, f=live(s_draw)), dict(t0=w(8) - .3, f=live(s_ghost)), dict(t0=w(9) - .3, f=live(s_visitors)), dict(t0=w(10) - .3, f=live(s_notice)), dict(t0=w(11) - .3, f=live(s_together))]


def eyes(par, at, s=1., mouth=True):
    """Two eyes and a mouth on anything; they look along -y. Returns (pupils, lids, mouth)."""
    P, M = [], None
    for q in (-1, 1):
        K.prim("uv_sphere", "ey", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), par, loc=(at[0] + q * .085 * s, at[1], at[2]), scale=(.070 * s, .040 * s, .082 * s), segments=28, ring_count=18)
        P.append(K.prim("uv_sphere", "ey", K.pbr("5k", (.012, .012, .02), .3, coat=.6), par, loc=(at[0] + q * .085 * s, at[1] - .036 * s, at[2]), scale=(.032 * s, .014 * s, .040 * s), segments=18, ring_count=12))
    if mouth:
        M = K.prim("uv_sphere", "ey", K.pbr("mth", (.16, .02, .01), .5), par, loc=(at[0], at[1] - .012 * s, at[2] - .16 * s), scale=(.050 * s, .020 * s, .022 * s), segments=20, ring_count=12)
    return P, M


def arrow(L_=.7, w=.05, col=(1, .42, .02)):
    """A solid arrow along +x."""
    E = K.empty("ar", (0, 0, 0))
    m = K.pbr("arr%.2f" % col[1], col, .35, coat=.8, emit=col, es=.35)
    K.prim("cylinder", "ar", m, E, loc=(L_ * .36, 0, 0), rot=(0, PI / 2, 0), radius=w, depth=L_ * .72, vertices=30, bevel=.006)
    K.prim("cone", "ar", m, E, loc=(L_ * .84, 0, 0), rot=(0, PI / 2, 0), radius1=w * 2.3, radius2=0, depth=L_ * .32, vertices=36)
    return E


def deep(seed=1, H=2.7, sun=(-1.5, 9)):
    """A world under the ice, for somebody two centimetres tall: a floor of soft clay, turquoise water, a ceiling of glowing plates."""
    K.world((.01, .10, .10), 1)
    R.gradient((0, 26, -3.0), (90, 30), [(0, (.004, .035, .04)), (4, (.01, .12, .12)), (9, (.05, .34, .30)), (16, (.30, .62, .42))], 1.)
    m = K.pbr("clay", (.42, .22, .10), .55, coat=.4, bump=.5, bscale=3, col2=(.30, .15, .07), cscale=2.)
    K.terrain("cly", m, (40, 34), 120, lambda x, y: .10 * K.fbm(x * .35, y * .35, seed, 4) * min(1, .3 + (x * x + y * y) / 30))
    PL = Plates(9, 7, (26, 20), (0, 7), z=H, seed=seed + 3, h=.10, a=.55)
    for E, *_ in PL.L:
        for o in E.children:
            o.visible_shadow = False
    K.light("AREA", (sun[0], sun[1], H + 6), 5200, (1, .80, .46), 5., (0, 2, 0))
    K.light("AREA", (-2.6, -3.6, 2.2), 170, (1, .82, .58), 1.8, (0, 0, .9))
    K.light("AREA", (3.0, 3.8, 2.3), 260, (.40, 1, .88), 1.8, (0, 0, .9))
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.visible_glossy = False
    q = random.Random(seed)
    B = W.Dots(130, (.70, 1, .92), .5, "bu")
    A0 = np.array([(q.uniform(-4, 4), q.uniform(-1.4, 8), q.random(), q.choice((.010, .016, .026, .04)), q.uniform(.6, 1.3)) for _ in range(130)])
    SH = []
    for i in range(6):                                                                   # shafts of light through the gaps
        x, y = q.uniform(-5, 5), q.uniform(4, 11)
        o = K.prim("cone", "sf", K.pbr("shf", (1, .86, .55), .9, alpha=.055, emit=(1, .84, .5), es=.5), None, loc=(x, y, H / 2), rot=(0, .25, 0), radius1=.75, radius2=.35, depth=H * 1.15, vertices=40)
        o.visible_shadow = False
        SH.append((o, x, q.uniform(0, 6)))

    def move(t, drift=0.):
        PL.put(1., (drift, 0), t)
        s = (A0[:, 2] + t * .16 * A0[:, 4]) % 1
        B.set(np.stack([A0[:, 0] + .10 * np.sin(t * 2 + A0[:, 2] * 40), A0[:, 1], .05 + s * (H - .1)], 1), np.where(A0[:, 1] < -.9, np.minimum(A0[:, 3], .014), A0[:, 3]))
        for o, x, a in SH:
            o.location.x = x + .3 * math.sin(t * .5 + a)
    return move


def s_how(S, T):
    """But how does something thin push something heavy? A pair of scales: in one pan a stone with number one, in the other a pane of ice; the scale does not even think about it. Burghi climbs on top of the ice to help."""
    R.lake("winter", seed=210, wet=.5)
    A = K.empty("bal", (.30, .55, 0))
    gd = K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("bal", [(0, 0), (.36, 0), (.34, .05), (.12, .10), (.045, .20), (.04, 1.50), (.07, 1.56), (0, 1.60)], gd, A, n=60)
    BM = K.empty("bm", (0, 0, 1.52), A)
    K.tube("bm", [(-1.05, 0, -.02), (-.5, 0, .06), (0, 0, .03), (.5, 0, .06), (1.05, 0, -.02)], .035, gd, BM, [.7, 1, 1.2, 1, .7])
    PN = []
    for s in (-1, 1):
        E = K.empty("pn", (0, 0, 0))
        V.lathe("pn", [(0, 0), (.30, .02), (.46, .10), (.47, .10), (.31, .0), (0, -.02)], gd, E, n=60)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("pn", [(.45 * math.cos(a), .45 * math.sin(a), .10), (0, 0, .78)], .008, gd, E)
        PN.append(E)
    ST = R.bolt(.34)
    ST.parent, ST.location = PN[0], (0, 0, .03)
    IC = pane(.40, .02, 4, "pan", .6)
    IC.parent, IC.location = PN[1], (0, 0, .13)
    b = R.burghi()

    def anim(t, lt, u):
        d = -.30 + .05 * math.sin(lt * 2.2) * math.exp(-.3 * lt)
        hop = seg(lt, .8, 1.25)
        bump = .16 * math.exp(-4 * max(0, lt - 1.25)) * math.sin(max(0, lt - 1.25) * 14) * (lt > 1.25)
        BM.rotation_euler.y = d + bump
        bpy.context.view_layer.update()
        for s, E in zip((-1, 1), PN):
            p = BM.matrix_world @ Vector((s * 1.05, 0, -.02))
            E.location = p + Vector((0, 0, -.78))
            E.rotation_euler.y = .05 * math.sin(lt * 3 + s)
        tp = PN[1].location + Vector((0, 0, .16))
        st = Vector((1.75, -.35, 0))
        h = ease(hop)
        q = st.lerp(tp, h)
        place(b, q.x, q.y, q.z + .45 * math.sin(PI * hop) + .06 * abs(math.sin(lt * 9)) * (lt > 1.3), lerp(-.5, -.25, h))
        b.scale = (.62,) * 3
        C.act(t, T.amp(t, "B"), look=(-.7, -.2), wide=.7, brow=-.5, yaw=-.3, nod=.05, arms=(2.0 + .3 * math.sin(lt * 9), 1.5), blink=lt - 1.9)
        cam((lerp(-1.2, .8, ease(u)), lerp(-3.6, -4.2, u), lerp(.6, 1.4, u)), (.30, .3, lerp(.98, 1.04, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_under(S, T):
    """Come under the ice. The camera falls through a gap: a cathedral of turquoise. The ceiling is a sheet of light, thin at its edge and without an end; far behind stands the stone like a mountain; the two are as small as seeds."""
    mv = deep(2)
    ST = R.stone(1.75, seed=3, band=R.RED, name="st")
    ST.location = (2.9, 5.2, -.25)
    z = R.ziad((-.62, .1, 0), .15)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, .35 * lt)
        w = math.sin(lt * 2.6)
        z.location.z = .30 + .08 * w
        z.rotation_euler.x = -.10 + .05 * w
        hands(z, HANG, ((.62, -.16, 1.30 + .16 * w, .3, .8), (-.62, -.16, 1.30 + .16 * w, .3, .8)), 1)
        K.face(z, brows=.8, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.4, .1, u), pitch=-.22, blink=lt - 2.)
        S3.wear(z)
        place(b, .55, .15, .22 + .10 * math.sin(lt * 2.2 + 1), -.2)
        b.rotation_euler.y = .10 * math.sin(lt * 2)
        C.act(t, 0, look=(.3 * math.sin(lt * 2), .9), wide=1., brow=1., yaw=.3 * math.sin(lt * 1.5), nod=-.30, arms=(1.6 + .5 * w, 1.6 + .5 * w), blink=lt - 1.3)
        cam((lerp(-1.7, .3, ease(u)), lerp(-3.4, -4.0, u), lerp(2.35, .75, ease(seg(u, 0, .8)))), (lerp(-.1, .15, u), .6, lerp(1.0, 1.34, u)), 29, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_ship(S, T):
    """So the wind pushes the sail... A ship on the shallow lake whose sail is one single plate of ice, amber where the sun stands behind it. Captain Burghi at the wheel, a flag, and threads of wind."""
    o, mv = sunny(212, sunx=2)
    SH = K.empty("shp", (0, .25, 0))
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    n = 26
    prof = []
    for j, (w, z_) in enumerate(((.0, .0), (.30, .04), (.46, .22), (.54, .46))):
        prof.append([((1.35 + .22 * j / 3) * (2 * i / (n - 1) - 1), w * math.sqrt(max(0, 1 - abs(2 * i / (n - 1) - 1) ** 2.8)), z_ + .22 * abs(2 * i / (n - 1) - 1) ** 2.4 * (j / 3)) for i in range(n)])
    v = [p for r in prof for p in r] + [(x, -y, z_) for r in prof for x, y, z_ in r]
    f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(3) for i in range(n - 1)]
    f += [tuple(4 * n + q for q in reversed(c)) for c in f]
    K.mesh("shp", v, f, K.pbr("hul", (.62, .10, .03), .35, coat=.8), SH).modifiers.new("t", "SOLIDIFY").thickness = .04
    K.prim("cube", "shp", wd, SH, loc=(0, 0, .28), scale=(1.15, .40, .02), size=2)
    K.tube("shp", [(-.10, .10, .2), (-.10, .10, 1.3), (-.10, .10, 2.35)], .035, wd, SH, [1.2, 1, .8])
    q = random.Random(3)
    nx, nz = 22, 18
    m = K.pbr("sai", (.42, .95, .84), .05, coat=1., alpha=.66, emit=(.5, .85, .55), es=.16)
    g = [(i / nx - .5, j / nz) for j in range(nz + 1) for i in range(nx + 1)]
    SL = K.mesh("sai", [(x, 0, z_) for x, z_ in g], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)], m, SH)
    SL.modifiers.new("t", "SOLIDIFY").thickness = .02
    for z_ in (.78, 2.18):
        K.tube("shp", [(-1.0, .06, z_), (-.1, .06, z_ + .02), (.8, .06, z_)], .024, wd, SH)
    FL = R.Flag((0, 0, 0), .5, .7, (1, .52, .04))
    b = R.burghi()
    b.scale = (.72,) * 3
    WH = K.empty("whl", (0, 0, 0), SH)
    WH.location = (.98, -.12, .74)
    K.prim("torus", "whl", wd, WH, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.024, major_segments=50)
    for i in range(8):
        a = PI * i / 4
        K.tube("whl", [(0, 0, 0), (.27 * math.cos(a), 0, .27 * math.sin(a))], .013, wd, WH)
    K.tube("shp", [(.98, -.06, .3), (.98, -.08, .74)], .03, wd, SH)
    TH = [(K.tube("gs", [(.30 * j, 0, .05 * math.sin(j * 1.3 + i)) for j in range(9)], .010, K.pbr("gst0", (1, .86, .62), .6, alpha=.45, emit=(1, .75, .42), es=.3), None, [.1, 1, 1, .1]), q.uniform(-.4, 1.4), q.uniform(.7, 2.3), q.random(), q.uniform(.8, 1.3)) for i in range(12)]

    def anim(t, lt, u):
        mv(t, 1.6)
        x0 = lerp(-.55, .25, ease(u))
        SH.location = (x0, .25, .02 + .025 * math.sin(lt * 2.4))
        SH.rotation_euler = (.03 * math.sin(lt * 1.9), .035 * math.sin(lt * 2.4), .12)
        k = ease(seg(lt, .1, 1.0))
        co = np.array([(x * 1.75 - .10 + .30 * k * (1 - (2 * x) ** 2) * math.sin(PI * z_) * .4, -.03 - .34 * k * (1 - (2 * x) ** 2) * math.sin(PI * min(1, z_ * 1.05)) - .02 * math.sin(z_ * 9 + lt * 7) * k, .80 + 1.36 * z_) for x, z_ in g], np.float32)
        SL.data.vertices.foreach_set("co", co.ravel())
        SL.data.update()
        bpy.context.view_layer.update()
        FL.E.location = SH.matrix_world @ Vector((-.10, .10, 2.25))
        FL.move(t, 1.3)
        WH.rotation_euler.y = .7 * math.sin(lt * 1.8)
        p = SH.matrix_world @ Vector((1.05, .16, .30))
        place(b, p.x, p.y, p.z, .10)
        C.act(t, T.amp(t, "B"), look=(-.4, .5), wide=.6, brow=.6, yaw=-.2 + .2 * math.sin(lt * 1.8), nod=-.08, arms=(1.2 + .3 * math.sin(lt * 1.8), 1.2 - .3 * math.sin(lt * 1.8)), blink=lt - 1.2)
        for o_, y, z_, p_, v_ in TH:
            s = (p_ + lt * .55 * v_) % 1
            o_.location = (lerp(-5, 4, s), y, z_ + .05 * math.sin(lt * 4 + p_ * 6))
        cam((lerp(-1.4, .5, ease(u)), lerp(-4.4, -5.0, u), lerp(.45, 1.2, u)), (lerp(-.2, .15, u), .2, lerp(1.18, 1.24, u)), 26, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_lean(S, T):
    """And the sail leans on the stone. The lake is cut open like a cake: clay below, a hand of water, on it the pane, metres wide, its lip against the shoulder of the stone. Arrows of wind run over the pane and grow into one big arrow."""
    K.world((.10, .34, .32), 1)
    R.gradient((0, 16, -4.0), (70, 30), [(0, (.50, .24, .07)), (4, (.95, .52, .16)), (8, (.98, .76, .36)), (15, (.12, .48, .46))], 1.)
    K.light("AREA", (-2.8, -4.0, 3.4), 330, (1, .84, .62), 1.8, (0, 0, .6)).visible_glossy = False
    K.light("AREA", (3.2, 2.6, 3.2), 300, (1, .68, .30), 1.6, (0, 0, .6)).visible_glossy = False
    CK = K.empty("cke", (0, .9, 0))
    K.mesh("tb", [(-40, -9, -.97), (40, -9, -.97), (40, 15.5, -.97), (-40, 15.5, -.97)], [(0, 1, 2, 3)], K.pbr("tbg", (.03, .24, .18), .35, coat=.5), None, smooth=False)
    layers = (((.22, .10, .04), -.95, -.62), ((.36, .17, .07), -.62, -.34), ((.55, .30, .13), -.34, .0))
    for i, (c, a, b0) in enumerate(layers):
        n = 60
        v = []
        for y in (-.9, 1.6):
            for x in np.linspace(-2.3, 2.3, n):
                v += [(x, y, a + (.03 * math.sin(x * 3 + i * 2) if i else 0)), (x, y, b0 + (.03 * math.sin(x * 3 + i * 2 + 2) if i < 2 else 0))]
        F_ = [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n - 1)] + [(2 * n + 2 * j + 1, 2 * n + 2 * j + 3, 2 * n + 2 * j + 2, 2 * n + 2 * j) for j in range(n - 1)]
        F_ += [(2 * j + 1, 2 * j + 3, 2 * n + 2 * j + 3, 2 * n + 2 * j + 1) for j in range(n - 1)] + [(0, 1, 2 * n + 1, 2 * n), (2 * n - 2, 4 * n - 2, 4 * n - 1, 2 * n - 1)]
        K.mesh("cke", v, F_, K.pbr("lay%d" % i, c, .85, bump=.5, bscale=5, col2=tuple(.7 * q for q in c), cscale=4.), CK, smooth=False)
    q = random.Random(5)
    for i in range(26):
        K.prim("ico_sphere", "cke", K.pbr("dlmst", (.20, .15, .13), .8), CK, loc=(q.uniform(-2.2, 2.2), -.905, q.uniform(-.88, -.12)), scale=(q.uniform(.02, .06), .015, q.uniform(.02, .045)), subdivisions=2)
    WA = K.prim("cube", "wtr", K.pbr("wtx", (.04, .42, .38), .04, coat=1., alpha=.55), CK, loc=(0, .35, .115), scale=(2.3, 1.25, .115), size=2)
    ST = R.bolt(.46)
    PN = K.empty("pnn", (0, 0, 0))
    nn = 22
    P = [(-2.0, -1.0), (-1.0, -1.06), (-.2, -.98), (-.05, -.4), (-.02, .2), (-.2, .9), (-1.1, 1.1), (-2.0, 1.0)]
    m = K.pbr("bpn", (.34, .90, .80), .05, coat=1., alpha=.80, emit=(.30, .80, .70), es=.16)
    n = len(P)
    K.mesh("pnn", [(x, y, z_) for z_ in (0, .045) for x, y in P], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, PN, smooth=False)
    AR = [arrow(.42, .028, (1, .62, .10)) for _ in range(9)]
    BA = arrow(1.0, .085, (1, .42, .02))
    z = R.ziad((-1.62, 1.75, 0), .35)
    b = R.burghi()

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .8))
        push = .22 * ease(seg(lt, 1.0, 3.2)) + .006 * math.sin(lt * 21) * (lt > 1.)
        ST.location, ST.rotation_euler.z = (.62 + push, .45, 0), -.15
        PN.location = (lerp(-.9, .14, k) + push, .85, .20)
        WA.scale.z = .115
        for i, a in enumerate(AR):
            s = (lt * .75 + i / 9) % 1
            a.location = (-2.2 + 1.9 * s + push, .15 + .34 * (i % 3), .50 + .16 * ((i * 2) % 3))
            f = math.sin(PI * s)
            a.scale = (max(.001, f),) * 3
        g = ease(seg(lt, 1.0, 1.5))
        BA.location, BA.scale = (-.62 + push, .10, .235 + .16), (max(.001, g * (1 + .08 * math.sin(lt * 8))),) * 3
        hands(z, HANG, ((.44, -.44, 1.05, .1, 1.), (-.34, -.36, 1.05, .1, .8)), ease(seg(lt, .3, .8)))
        K.face(z, brows=.5, lids=.2, jaw=T.amp(t, "Z"), yaw=.3, pitch=.12, blink=lt - 1.3)
        S3.wear(z)
        place(b, 1.55 + .3 * push, 1.55, 0, -.45)
        C.act(t, 0, look=(-.6, -.5), wide=.8, brow=.5, yaw=-.2, nod=.12, arms=(1.4, 1.0), blink=lt - 1.9)
        cam((lerp(-1.6, .7, ease(u)), lerp(-4.6, -5.0, u), lerp(1.7, 1.25, u)), (lerp(-.1, .05, u), .6, lerp(.45, .58, u)), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_butter(S, T):
    """And the mud below her is slippery, like butter! A giant slice of toast; Burghi spreads with a knife as long as himself; the stone comes down the toast like a skater and slides past him."""
    K.world((.30, .20, .08), 1)
    R.gradient((0, 14, -4.0), (60, 26), [(0, (.26, .07, .02)), (5, (.80, .30, .05)), (12, (1, .62, .20))], .9)
    K.light("AREA", (-2.8, -4.0, 3.6), 300, (1, .88, .66), 1.8, (0, 0, .6)).visible_glossy = False
    K.light("AREA", (3.0, 3.0, 3.4), 380, (1, .72, .36), 1.6, (0, 0, .5)).visible_glossy = False
    K.light("AREA", (3.4, -2.6, 1.8), 90, (.40, .95, .80), 1.4, (0, 0, .6)).visible_glossy = False
    K.mesh("tb", [(-40, -9, -.42), (40, -9, -.42), (40, 14, -.42), (-40, 14, -.42)], [(0, 1, 2, 3)], K.pbr("tbg", (.03, .24, .18), .35, coat=.5), None, smooth=False)
    TO = K.empty("tst", (0, 0, 0))
    TO.rotation_euler = (.06, .08, 0)
    n = 90

    def outline(s):
        P = []
        for i in range(n):
            a = 2 * PI * i / n
            c, d = math.cos(a), math.sin(a)
            r = 1 / (abs(c) ** 5 + abs(d) ** 5) ** .2
            P.append((2.15 * r * c * s * (1 + .05 * max(0, d)), 1.5 * r * d * s + .25))
        return P
    for nm, s, z0, z1, mt in (("crs", 1., -.26, -.02, K.pbr("crs", (.42, .15, .03), .8, bump=.6, bscale=12)), ("crm", .93, -.10, .0, K.pbr("crm", (.92, .60, .24), .9, bump=.9, bscale=22, col2=(.78, .42, .12), cscale=9.)), ("btr", .84, -.02, .035, K.pbr("btr", (1, .74, .16), .16, coat=1., sss=.2, bump=.12, bscale=2.5))):
        P = outline(s)
        K.mesh(nm, [(x, y, z_) for z_ in (z0, z1) for x, y in P], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mt, TO, smooth=False).modifiers.new("b", "BEVEL").width = .02
    ST = R.bolt(.36)
    b = R.burghi()
    KN = K.empty("knf", (0, 0, 0))
    K.prim("cube", "knf", K.pbr("5s", (.75, .78, .80), .15, 1.), KN, loc=(.42, 0, 0), scale=(.40, .010, .075), size=2, bevel=.008)
    K.tube("knf", [(0, 0, 0), (-.16, 0, 0), (-.36, 0, 0)], .035, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), KN, [1, 1.1, .9])
    WL = K.prim("torus", "wl", K.pbr("btr", (1, .74, .16), .16, coat=1., sss=.2, bump=.12, bscale=2.5), None, major_radius=.40, minor_radius=.045, major_segments=60)

    def anim(t, lt, u):
        k = lt / .9 if lt < .9 else 1 + (lt - .9) * .35
        x = -2.0 + 1.55 * ease(min(1, k)) + .75 * max(0, k - 1)
        ST.location, ST.rotation_euler = (x, -.30, .02 - .08 * x + .03), (0, .08, .9 * u - .3)
        WL.location, WL.scale = (x + .05, -.30, .03 - .08 * x), (1, .9, .8)
        w = math.sin(lt * 5)
        place(b, .55 + .10 * w, .65, .0, -.55 + .1 * w)
        C.act(t, T.amp(t, "B"), look=(-.5, -.5), wide=.7, brow=.8, yaw=-.2, nod=.08, arms=(1.0 + .35 * w, .7), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        KN.location = h + Vector((-.02, -.05, .02))
        KN.rotation_euler = (1.2, .45, PI + .55 + .35 * w)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.8, -4.1, u), lerp(1.0, 1.75, u)), (lerp(.1, .0, u), .1, lerp(.52, .55, u)), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def trio(z0=0.):
    """The three weak ones: a small wind with full cheeks, a thin pane with knees, a wet lump of mud. Returns three (root, pupils, mouth)."""
    A = K.empty("wnd", (0, 0, 0))
    mc = K.pbr("cld", (1, .84, .58), .9, sss=.3)
    for x, y, z_, r in ((0, 0, .36, .27), (-.24, .03, .30, .19), (.24, .03, .30, .19), (-.10, .04, .54, .18), (.12, .04, .52, .19), (0, -.05, .24, .20)):
        K.prim("uv_sphere", "wnd", mc, A, loc=(x, y, z_), radius=r, segments=36, ring_count=24)
    ea = eyes(A, (0, -.245, .43), 1.)
    for s in (-1, 1):
        K.prim("uv_sphere", "wnd", K.pbr("chk", (1, .50, .16), .8), A, loc=(s * .19, -.20, .31), scale=(.06, .03, .045), segments=20, ring_count=12)
    B = K.empty("icm", (0, 0, 0))
    mi = K.pbr("bpn", (.34, .90, .80), .05, coat=1., alpha=.80, emit=(.30, .80, .70), es=.16)
    P = [(-.20, .28), (.17, .25), (.23, .62), (.16, 1.02), (-.10, 1.10), (-.24, .80)]
    n = len(P)
    K.mesh("icm", [(x, y, z_) for y in (-.012, .012) for x, z_ in P], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], mi, B, smooth=False)
    eb = eyes(B, (0, -.03, .78), .9)
    for s in (-1, 1):
        K.tube("icm", [(s * .10, 0, .28), (s * .13, -.03, .14), (s * .10, 0, .0)], .016, mi, B)
        K.tube("icm", [(s * .21, 0, .62), (s * .34, -.05, .66), (s * .36, -.05, .86)], .014, mi, B)
    D = K.empty("mdm", (0, 0, 0))
    mm = K.pbr("mdb", (.36, .17, .07), .18, coat=1., bump=.2, bscale=4)
    V.lathe("mdm", [(0, 0), (.44, 0), (.46, .05), (.36, .16), (.29, .32), (.24, .46), (.14, .56), (0, .60)], mm, D, n=60)
    ec = eyes(D, (0, -.29, .36), 1.)
    for s in (-1, 1):
        K.tube("mdm", [(s * .26, 0, .30), (s * .40, -.06, .34), (s * .44, -.06, .50)], .05, mm, D, [1.2, 1, .8])
    return (A, *ea), (B, *eb), (D, *ec)


def s_three(S, T):
    """A light wind, thin ice, wet mud: each alone is weak. Weight lifting: the wind blows at the bar until his cheeks are empty, the ice's knees bend, the mud simply spreads. The bar with the two stones does not move."""
    R.lake("dusk", seed=214, sunx=-6)
    A, B, D = trio()
    pos = (-1.15, -.02, 1.12)
    ST = []
    for i, x in enumerate(pos):                                                          # each in front of a stone of its own
        s = R.stone(.30, seed=60 + i, name="q%d" % i)
        s.location = (x, .78, 0)
        PD = K.prim("cylinder", "pd", K.pbr("pdm%d" % i, ((1, .52, .04), (.03, .42, .34), (.62, .10, .03))[i], .4, coat=.7), None, loc=(x, 0, .05), radius=.50, depth=.10, vertices=70, bevel=.02)
        ST.append(s)
    TH = [K.tube("gs", [(0, .06 * j, .02 * math.sin(j * 1.5)) for j in range(6)], .010, K.pbr("gst0", (1, .86, .62), .6, alpha=.6, emit=(1, .75, .42), es=.4), None, [.1, 1, 1, .1]) for _ in range(5)]
    z = R.ziad((-2.15, .55, 0), .65)
    c = [w["t0"] - T.w(5) + .3 for w in T.lines[5]["words"]]
    hit = [c[0], c[2], c[4]] if len(c) > 5 else [.3, 1.3, 2.3]

    def anim(t, lt, u):
        k = [seg(lt, h, h + .25) for h in hit]
        v = [max(0, lt - h) for h in hit]
        q = .5 + .5 * math.sin(v[0] * 9)
        A[0].location = (pos[0], .05, .22 + .06 * math.sin(lt * 3) + .10 * k[0] * abs(math.sin(v[0] * 7)))
        A[0].scale = (1 + .14 * k[0] * q, 1, 1 - .08 * k[0] * q)
        A[2].scale = (.050 * (1 + k[0] * q), .020, .022 * (1 + 2.2 * k[0] * q))
        for i, o in enumerate(TH):
            s = (lt * 1.5 + i / 5) % 1
            o.location = (pos[0] + .10 * (i - 2), .30 + .45 * s, .42 + .06 * ((i * 2) % 3)) if k[0] else (0, 0, -9)
        B[0].location = (pos[1], 0, .10)
        B[0].rotation_euler = (0, .10 * math.sin(lt * 11) * k[1], 0)
        B[0].scale = (1 + .10 * k[1], 1, 1 - .20 * k[1] * (.7 + .3 * math.sin(v[1] * 6)))
        D[0].location = (pos[2], 0, .10)
        e = ease(seg(v[2], .0, 1.1))
        D[0].scale = (1 + .35 * e, 1 + .30 * e, 1 - .55 * e)
        for X_, a in ((A, 0), (B, 1), (D, 2)):
            for i, p in enumerate(X_[1]):
                p.location.z = p.location.z
        for s, a in zip(ST, k):
            s.rotation_euler = (0, .03 * math.sin(lt * 23) * a, 0)
        hands(z, HANG, ((.44, -.42, 1.10, .0, 1.), (-.32, -.36, 1.05, .1, .8)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.3, lids=.25, jaw=T.amp(t, "Z"), yaw=.42, blink=lt - 2.)
        S3.wear(z)
        cam((lerp(-2.0, 1.0, ease(u)), lerp(-3.7, -4.1, u), lerp(.55, 1.05, u)), (lerp(-.45, -.10, u), .1, lerp(.72, .74, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_lift(S, T):
    """And together... they carry the championship! Mud below, ice on his head, the wind behind; up goes the stone, and on the stone a golden cup."""
    R.lake("dusk", seed=215, sunx=6)
    A, B, D = trio()
    ST = R.bolt(.36)
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cup", [(0, 0), (.13, 0), (.13, .05), (.04, .09), (.035, .17), (.13, .25), (.18, .40), (.19, .46), (.17, .46), (.12, .28), (0, .22)], K.pbr("gol", (1, .66, .22), .22, 1.), CP, n=60)
    for s in (-1, 1):
        K.tube("cup", [(s * .17, 0, .40), (s * .28, 0, .40), (s * .26, 0, .28), (s * .13, 0, .26)], .016, K.pbr("gol", (1, .66, .22), .22, 1.), CP)
    b = R.burghi()
    q = random.Random(9)
    CF = [W.Dots(60, c, .8, "cf%d" % i) for i, c in enumerate(((1, .52, .04), (1, .76, .18), (.04, .42, .30)))]
    A0 = [np.array([(q.uniform(-2.2, 2.2), q.uniform(-.6, 2.0), q.random(), q.uniform(.7, 1.3), q.uniform(0, 6)) for _ in range(60)]) for _ in CF]
    SP = K.light("SPOT", (-1.5, -2.5, 5.0), 900, (1, .84, .5), .1, (0, 0, 1), angle=26, blend=.3)

    def anim(t, lt, u):
        k = ease(seg(lt, .3, .9))
        w = math.sin(lt * 10)
        D[0].location, D[0].scale = (0, .1, 0), (1.15, 1.1, .85 + .04 * w * k)
        B[0].location = (0, .08, lerp(-1.3, .42, k))
        B[0].scale = (1.1, 1, 1 + .03 * w * k)
        zt = lerp(.10, 1.52, k) + .04 * abs(w) * k
        ST.location, ST.rotation_euler = (0, .08, zt), (0, .05 * w * k, .1 * math.sin(lt * 3))
        CP.location, CP.rotation_euler = (.02, .08, zt + .43), (0, .08 * w * k, lt * 1.5)
        A[0].location = (lerp(-2.6, -.95, ease(seg(lt, .1, .7))), .25, .95 + .10 * math.sin(lt * 3))
        A[0].rotation_euler = (0, .0, .75)
        A[2].scale = (.050 * 1.6, .020, .05 * (1 + .3 * w))
        for D_, a in zip(CF, A0):
            s = (a[:, 2] + lt * .34 * a[:, 3]) % 1
            D_.set(np.stack([a[:, 0] + .22 * np.sin(lt * 3 + a[:, 4]), a[:, 1], 3.0 * (1 - s)], 1), (.010 + .010 * np.abs(np.sin(lt * 6 + a[:, 4]))) * k + .0001)
        place(b, 1.18, .15, .14 * abs(math.sin(lt * 8)), -.35)
        C.act(t, T.amp(t, "B"), look=(-.6, .8), wide=1., brow=1., yaw=-.2, nod=-.18, arms=(2.6 + .2 * w, 2.6 - .2 * w), blink=lt - 1.2)
        cam((lerp(1.6, -.6, ease(u)), lerp(-3.7, -4.6, u), lerp(.45, 1.0, u)), (lerp(.2, .1, u), .1, lerp(.95, 1.22, ease(u))), 27, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_draw(S, T):
    """Plates of ice draw tracks even without a stone. A plate with one long tooth hangs in the water and writes on the clay below like a pen: a curve, a loop. From below and close, the tooth ploughs a wall of clay before it."""
    mv = deep(5)
    PA = lambda u: (-2.6 + 3.9 * u + .75 * math.sin(u * 2 * PI * 1.1), 1.0 + .85 * math.cos(u * 2 * PI * 1.1) - .3 * u)
    TR = R.Track(PA, .10, 160)
    TR.o.location.z = .035
    IP = K.empty("ipn", (0, 0, 0))
    m = K.pbr("bpn", (.34, .90, .80), .05, coat=1., alpha=.80, emit=(.30, .80, .70), es=.16)
    q = random.Random(8)
    n = 11
    P = [(.95 * q.uniform(.8, 1.1) * math.cos(2 * PI * i / n), .75 * q.uniform(.8, 1.1) * math.sin(2 * PI * i / n)) for i in range(n)]
    K.mesh("ipn", [(x, y, z_) for z_ in (1.62, 1.74) for x, y in P], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, IP, smooth=False)
    K.prim("cone", "ipn", m, IP, loc=(0, 0, .84), rot=(PI, 0, 0), radius1=.26, radius2=.035, depth=1.62, vertices=7)
    for i in range(7):
        a = 2 * PI * i / 7
        K.prim("cone", "ipn", m, IP, loc=(.45 * math.cos(a), .38 * math.sin(a), 1.46), rot=(PI, 0, 0), radius1=.09, radius2=.01, depth=q.uniform(.25, .5), vertices=6)
    CB = W.Dots(40, (.40, .20, .09), .02, "cb")
    A0 = np.random.default_rng(4).random((40, 4))
    z = R.ziad((1.30, .15, 0), -.40)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, .2 * lt)
        k = lerp(.18, .72, u)
        TR.cut(k)
        x, y = PA(k)
        IP.location, IP.rotation_euler = (x, y, .0), (.03 * math.sin(lt * 3), .05, .5 * u)
        x1, y1 = PA(k + .01)
        a = math.atan2(y1 - y, x1 - x)
        s = (A0[:, 0] + lt * 1.2) % 1
        g = a + (A0[:, 1] - .5) * 2.4
        CB.set(np.stack([x + (.08 + .22 * s) * np.cos(g), y + (.08 + .22 * s) * np.sin(g), .04 + .5 * s * (1 - s) * A0[:, 2]], 1), .014 + .02 * A0[:, 3])
        hands(z, HANG, ((.36, -.40, 1.08, .1, .8), (-.50, -.36, 1.02, .1, 1.)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.6, lids=.15, jaw=T.amp(t, "Z"), yaw=-.4, pitch=.10, blink=lt - 1.9)
        S3.wear(z)
        z.location.z = .06 + .03 * math.sin(lt * 2.4)
        place(b, -1.95, .25, .10 + .05 * math.sin(lt * 2), .5)
        C.act(t, 0, look=(.5 * math.sin(lt * 2), -.5), wide=.9, brow=.7, yaw=.3, nod=.12, arms=(1.2, 1.5), blink=lt - 1.)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.4, -4.1, u), lerp(.42, 1.55, ease(u))), (lerp(.05, .0, u), .5, lerp(.82, .72, u)), 28, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_ghost(S, T):
    """So nobody has stolen them! Perhaps the ghost was... ice. Burghi catches the green ghost by the sheet and pulls: below stands a pane of ice on thin legs, very embarrassed, and holds up its hands."""
    R.lake("night", seed=218, key=.9)
    _, B, _ = trio()
    for o in bpy.data.objects:
        if o.name.split(".")[0] in ("wnd", "mdm") and o.parent is None:
            o.location = (0, 0, -20)
    m = K.pbr("ghm", (.75, 1, .85), .5, alpha=.72, emit=(.25, .85, .55), es=.45)
    n, prof = 72, [(.0, 1.22), (.13, 1.20), (.22, 1.10), (.27, .92), (.31, .66), (.37, .36), (.44, .06)]
    base = [(r, z_, 2 * PI * i / n) for r, z_ in prof for i in range(n)]
    SH = K.mesh("gh", [(r * math.cos(a), r * math.sin(a), z_) for r, z_, a in base], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], m, None)
    a0 = np.array([(r * math.cos(a), r * math.sin(a), z_, a, r) for r, z_, a in base])
    HL = [K.prim("uv_sphere", "gh", K.pbr("5k", (.012, .012, .02), .3, coat=.6), None, scale=(.045, .02, .065), segments=24, ring_count=16) for _ in range(3)]
    b = R.burghi()
    L = K.light("POINT", (.55, -.1, .6), 60, (.35, 1, .60), .3, None)
    SP = K.light("SPOT", (2.0, -2.2, 4.6), 0, (1, .85, .55), .08, (.55, 0, .6), angle=20, blend=.25)
    d = T.we(8) - T.w(8) + .3
    pull = d - .75
    X = .55

    def anim(t, lt, u):
        k = ease(seg(lt, pull, pull + .45))
        v = a0[:, :3].copy()
        w = np.clip((1.1 - a0[:, 2]) / 1.1, 0, 1)
        v[:, 0] *= 1 + .14 * w * np.sin(a0[:, 3] * 7 + lt * 6)
        v[:, 1] *= 1 + .14 * w * np.sin(a0[:, 3] * 7 + lt * 6)
        v[:, 2] += .04 * w * np.sin(a0[:, 3] * 5 - lt * 5)
        c, s = math.cos(-1.35 * k), math.sin(-1.35 * k)                                 # up, over, and off to the left
        x, z_ = v[:, 0].copy(), v[:, 2] - 1.2
        v[:, 0] = X + x * c + z_ * s - 1.15 * k + .25 * k * w * np.sin(lt * 8 + a0[:, 2] * 4)
        v[:, 2] = np.maximum(.02, 1.2 + .5 * math.sin(PI * k) - .15 * k - x * s + z_ * c - .55 * k * w)
        v[:, 1] += .05 - .35 * k
        SH.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        SH.data.update()
        for o, (x_, zz) in zip(HL, ((-.09, .98), (.09, .98), (0, .80))):
            o.location = (X + x_, -.245, zz) if k < .02 else (0, 0, -9)
        L.data.energy, SP.data.energy = 60 * (1 - k), 900 * k
        sh = .02 * math.sin(lt * 26) * k
        B[0].location, B[0].scale = (X + sh, .05, 0), (1, 1, 1 - .10 * k * abs(math.sin(lt * 5)))
        B[2].scale = (.060, .020, .012)
        place(b, -.72, .05, .06 * abs(math.sin(lt * 7)), .55)
        C.act(t, T.amp(t, "B"), look=(.6, .1), wide=lerp(.4, 1., k), brow=lerp(-.5, .9, k), yaw=.25, arms=(.8, 1.5 + .7 * k), blink=lt - 1.3)
        cam((lerp(-1.5, .6, ease(u)), lerp(-3.0, -3.4, u), lerp(.55, 1.05, u)), (lerp(.05, .0, u), .1, lerp(.80, .82, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_visitors(S, T):
    """And perhaps visitors stood here, saw them, and noticed nothing. Two tourists with maps and a stick with a telephone take their own picture, very satisfied; behind their backs the whole race passes."""
    o, mv = sunny(219, sunx=5)
    PL = Plates(9, 7, (13, 11), (0, 5.2), seed=25, a=.66)
    a, b_ = cousin((.78, .16, .03), (.72, .52, .26), (.42, .22, .11)), cousin((.04, .40, .30), (.80, .56, .10), (.74, .48, .30))
    a[0].location, b_[0].location = (-.36, -.10, 0), (.30, .02, 0)
    SK = K.tube("stk", [(0, 0, 0), (.0, -.42, .25), (.0, -.84, .50)], .012, K.pbr("5s", (.75, .78, .80), .15, 1.), None)
    PH = K.empty("ph", (0, 0, 0))
    K.prim("cube", "ph", K.pbr("5k", (.012, .012, .02), .3, coat=.6), PH, scale=(.10, .010, .06), size=2, bevel=.012)
    MP = K.empty("mp", (0, 0, 0))
    for i in range(4):
        K.mesh("mp", [((i - 2) * .13, .03 * (i % 2), 0), ((i - 1) * .13, .03 * ((i + 1) % 2), 0), ((i - 1) * .13, .03 * ((i + 1) % 2), .32), ((i - 2) * .13, .03 * (i % 2), .32)], [(0, 1, 2, 3)], K.pbr("mpp%d" % (i % 2), ((.92, .70, .36), (.80, .56, .24))[i % 2], .8), MP, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004
    q = random.Random(3)
    L = []
    for i in range(9):
        s = R.bolt(.36) if i == 3 else R.stone(q.uniform(.26, .40), seed=110 + i % 4, name="v%d" % (i % 4))
        x, y, p = -3.6 + .92 * i, 1.35 + .62 * (i * 5 % 4), q.uniform(0, 6)
        L.append((s, R.Track(lambda u, x=x, y=y, p=p: (x - 2.4 + 4.2 * u, y + .10 * math.sin(u * 4 + p)), .17, 60), q.uniform(-.4, .4)))
    FS = K.light("POINT", (0, -1.4, 1.4), 0, (1, .92, .74), .1)

    def anim(t, lt, u):
        mv(t, .8)
        PL.put(1., (.35 * lt, 0), t)
        k = lerp(.35, .85, u)
        for s, tr, r in L:
            tr.cut(k)
            x, y = tr.path(k)
            s.location, s.rotation_euler.z = (x, y, 0), r
        for (G, H, A), s in ((a, 1), (b_, -1)):
            G.rotation_euler = (0, s * .06, s * .12)
            H.rotation_euler = (-.10, s * .14 + .04 * math.sin(lt * 4 + s), s * .10)
        a[2][0].rotation_euler, a[2][1].rotation_euler = (-1.75 + .04 * math.sin(lt * 3), 0, 0), (-.9, 0, 0)
        b_[2][0].rotation_euler, b_[2][1].rotation_euler = (-1.0, 0, 0), (-2.6 + .2 * math.sin(lt * 9), 0, 0)
        h = Vector((-.30, -.50, 1.18 + .02 * math.sin(lt * 3)))
        SK.location, SK.rotation_euler = h, (0, 0, .12)
        PH.location, PH.rotation_euler = h + Vector((-.10, -.84, .52)), (-.25, 0, .12)
        MP.location, MP.rotation_euler = (.42, -.44, .86), (-.35, 0, -.15 + .04 * math.sin(lt * 2))
        f = (lt - .5) % 1.5
        FS.data.energy = 260 * math.exp(-14 * f) if lt > .5 else 0
        cam((lerp(1.9, .5, ease(u)), lerp(-3.4, -3.9, u), lerp(.55, 1.45, ease(u))), (lerp(.0, .05, u), .3, lerp(.92, .88, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_notice(S, T):
    """How could they not notice?! Burghi drives round and round the two of them with a loudspeaker, a flag and a lamp; they look at the map."""
    o, mv = sunny(220, sunx=-5)
    PL = Plates(9, 7, (13, 11), (0, 5.2), seed=27, a=.66)
    a, b_ = cousin((.78, .16, .03), (.72, .52, .26), (.42, .22, .11)), cousin((.04, .40, .30), (.80, .56, .10), (.74, .48, .30))
    a[0].location, b_[0].location = (-.32, .75, 0), (.34, .80, 0)
    MP = K.empty("mp", (.02, .28, .90))
    for i in range(6):
        K.mesh("mp", [((i - 3) * .15, .03 * (i % 2), 0), ((i - 2) * .15, .03 * ((i + 1) % 2), 0), ((i - 2) * .15, .03 * ((i + 1) % 2), .36), ((i - 3) * .15, .03 * (i % 2), .36)], [(0, 1, 2, 3)], K.pbr("mpp%d" % (i % 2), ((.92, .70, .36), (.80, .56, .24))[i % 2], .8), MP, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .004
    ST = R.bolt(.36)
    BP = bigpane(13, 1.1)
    MG = K.empty("mg", (0, 0, 0))
    V.lathe("mg", [(.03, 0), (.035, .10), (.06, .20), (.15, .36), (.16, .365), (.14, .35), (.05, .20), (.02, .08)], K.pbr("cup", R.RED, .3, coat=.8), MG, n=50)
    FL = R.Flag((0, 0, 0), .9, .9)
    b = R.burghi()

    def anim(t, lt, u):
        mv(t, 1.)
        PL.put(1., (.3 * lt, 0), t)
        for (G, H, A), s in ((a, 1), (b_, -1)):
            G.rotation_euler.z = s * .10
            H.rotation_euler = (.30, 0, s * (.10 + .05 * math.sin(lt * 2)))
            for X_ in A:
                X_.rotation_euler.x = -1.15
        MP.rotation_euler = (-.30, .03 * math.sin(lt * 3), 0)
        x = lerp(-.9, -.55, u)
        ST.location, ST.rotation_euler.z = (x, -.55, 0), -.15
        BP.location = (x - .26, -.55, .045)
        an = -PI / 2 + .9 * math.sin(lt * 2.6)
        px, py = .05 + 1.15 * math.cos(an), .55 + .85 * math.sin(an)
        place(b, px, py, .10 * abs(math.sin(lt * 9)), .25 * math.cos(an))
        C.act(t, T.amp(t, "B"), look=(-.5 * math.cos(an), .1), wide=1., brow=-.9, yaw=.9 * math.sin(lt * 7) * .4, arms=(2.3 + .3 * math.sin(lt * 10), 1.9), blink=9, shake=.6)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        MG.location, MG.rotation_euler = h + Vector((0, -.02, .02)), (.4, .9, 0)
        g = bpy.data.objects["b_hand.-1"].matrix_world.translation
        FL.E.location, FL.E.rotation_euler = g + Vector((0, 0, -.3)), (0, .35 * math.sin(lt * 9), 0)
        FL.move(t, 1.5)
        cam((lerp(-1.4, .8, ease(u)), lerp(-3.5, -3.9, u), lerp(.5, 1.15, u)), (lerp(-.05, .05, u), .2, lerp(.85, .92, u)), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_together(S, T):
    """Because all the stones walk together, nothing seems to move. The camera walks along with the race: six stones and their plates stand still in the picture, as on a photograph. Then a signpost comes by. And a cactus. And Ziad, on a chair, reading."""
    o, mv = sunny(221, sunx=4)
    PL = Plates(12, 7, (18, 11), (0, 5.0), seed=29, a=.66)
    q = random.Random(6)
    L = []
    for i in range(7):
        s = R.bolt(.36) if i == 3 else R.stone(q.uniform(.26, .38), seed=120 + i % 4, name="w%d" % (i % 4))
        L.append((s, -2.1 + .72 * i + q.uniform(-.1, .1), .25 + .75 * (i * 3 % 4) * .7, q.uniform(-.4, .4)))
    TR = [(R.Track(lambda u, x=x, y=y: (x - 7 + 7 * u, y), .17, 30)) for s, x, y, r in L]
    SG = K.empty("sgn", (0, 0, 0))                                                        # what stands still: a signpost, a cactus, Ziad
    wd = K.pbr("dwd", (.42, .17, .05), .45, coat=.4)
    K.tube("sgn", [(0, 0, 0), (0, 0, 1.35)], .035, wd, SG)
    for z_, s in ((1.18, 1), (.92, -1)):
        K.mesh("sgn", [(-.30 * s, -.03, z_ - .09), (.22 * s, -.03, z_ - .09), (.36 * s, -.03, z_), (.22 * s, -.03, z_ + .09), (-.30 * s, -.03, z_ + .09)], [(0, 1, 2, 3, 4)], K.pbr("sg%d" % s, (R.YEL if s > 0 else (.92, .40, .04)), .5, coat=.4), SG, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .03
    z = R.ziad((0, 0, 0), .25)
    b = R.burghi()
    FL = R.Flag((0, 0, 0), 1.7, 1.2)

    def anim(t, lt, u):
        mv(t, .8)
        X = 1.05 * lt                                                                    # how far the race has come
        for (s, x, y, r), tr in zip(L, TR):
            s.location, s.rotation_euler.z = (x + X, y, .004 * abs(math.sin(lt * 17 + r * 9))), r
            tr.cut(1.)
            tr.o.location.x = X
        PL.put(1., (0, 0), t)
        for (E, c, r_, v, a_) in PL.L:
            E.location.x += X
        d = T.we(11) - T.w(11)
        x0 = 1.05 * d * .50
        SG.location = (x0 + 1.75, .05, 0)
        FL.E.location = (x0 + 2.85, 2.6, 0)
        FL.move(t, .7)
        z.location = (x0 + 3.05, .20, 0)
        hands(z, HANG, ((.34, -.40, 1.10, .1, .9), (-.40, -.36, 1.05, .1, .9)), ease(seg(lt, .8, 1.2)))
        K.face(z, brows=.6, lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(-.1, -.4, u), blink=lt - 2.6)
        S3.wear(z)
        place(b, x0 + 3.85, .35, 0, -.25)
        w = seg(lt, d * .75, d * .8)
        C.act(t, 0, look=(-.9, -.2), wide=lerp(.3, 1., w), brow=lerp(.1, 1., w), yaw=-.35, arms=(.8 + 1.5 * w, .8 + 1.5 * w), blink=lt - 2.)
        cam((X + .25 * math.sin(lt * .5), -4.5, lerp(1.0, 1.35, u)), (X + .05, .5, .72), 27, roll=.02 * math.sin(lt * .7))
        return {}
    return anim
