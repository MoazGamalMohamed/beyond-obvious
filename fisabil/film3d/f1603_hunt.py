"""FILM 16, scene 3: the hunt for the submarine.

Lines: 0 Z this sound worried the navy of Sweden for years | 1 B and what did they think it was? | 2 Z they thought it was a submarine that spied on them! | 3 B a secret submarine! did they catch it? | 4 Z they searched and searched... and found nothing | 5 B that is a very clever submarine! |
6 Z then they asked the fish scientists | 7 B fish? why? | (a small silver fish turns round; one bubble; tick) 8 Z because it is the sound of herring... letting off gas | 9 B do you mean that they chased... | 10 Z yes; they chased the wind of fish! | 11 B this is the most beautiful night of my life!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 8, "IFLScience")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_fleet)), dict(t0=w(1) - .3, f=live(s_captain)), dict(t0=w(2) - .3, f=live(s_spy)), dict(t0=w(3) - .3, f=live(s_net)), dict(t0=w(4) - .3, f=live(s_search)), dict(t0=w(5) - .3, f=live(s_chess)), dict(t0=w(6) - .3, f=live(s_doctor)),
            dict(t0=w(7) - .3, f=live(s_bowl)), dict(t0=T.we(7) + .1, f=live(s_one)), dict(t0=w(8) - .3, f=live(s_school)), dict(t0=w(9) - .3, f=live(s_dawn)), dict(t0=w(10) - .3, f=live(s_chase)), dict(t0=w(11) - .3, f=live(s_laugh))]


def goldsea(k=1., amp=.35):
    """A sea in golden fog, seen like a stage: soft banks of fog, a low lamp behind them. Returns the Sea."""
    K.world((.10, .062, .016), 1)
    H_.gradient((0, 40, -20), (150, 60), [(0, (.05, .040, .010)), (.33, (.22, .13, .022)), (.42, (.72, .40, .050)), (.50, (.46, .30, .045)), (.60, (.13, .24, .10)), (.75, (.030, .15, .095)), (1, (.010, .080, .070))], 1. * k)
    K.light("SUN", (-6, 14, 7), 2.0 * k, (1, .66, .24), .10, (0, 0, 0))
    K.light("AREA", (3.2, -4.5, 3.6), 210 * k, (.55, 1, .70), 2.2, (0, .5, .6)).visible_glossy = False
    K.light("AREA", (-3.4, -4.0, 2.6), 190 * k, (1, .76, .42), 1.6, (0, .5, .6)).visible_glossy = False
    return D.Sea(amp, (.010, .115, .075), x=40, y1=38)


def float_(SE, o, x, y, t, rot, dz=0.):
    h = SE.h(x, y, t)
    c, s = math.cos(rot), math.sin(rot)
    p = SE.h(x + .4 * c, y + .4 * s, t) - SE.h(x - .4 * c, y - .4 * s, t)
    r = SE.h(x - .3 * s, y + .3 * c, t) - SE.h(x + .3 * s, y - .3 * c, t)
    o.location = (x, y, h + dz)
    o.rotation_euler = Matrix.Rotation(rot, 3, "Z").to_euler()
    o.rotation_euler = (Matrix.Rotation(rot, 3, "Z") @ Matrix.Rotation(-math.atan(p / .8), 3, "Y") @ Matrix.Rotation(math.atan(r / .6), 3, "X")).to_euler()


def sub(par=None, s=1., spy=True):
    """A small tin submarine, 1.3 long, nose at -x; spy: a hat, dark glasses and a false moustache. Returns (E, periscope)."""
    E = K.empty("sbm", (0, 0, 0), par)
    E.scale = (s,) * 3
    a, r = R.mat("sb_a", (.055, .16, .10), .3, .4, coat=.8), D.BRASS()
    V.lathe("sb", [(0, -.65), (.07, -.62), (.15, -.50), (.19, -.25), (.19, .20), (.13, .48), (.05, .62), (0, .64)], a, E, n=50).rotation_euler = (0, PI / 2, 0)
    K.prim("cube", "sb", a, E, loc=(-.04, 0, .24), scale=(.15, .075, .10), size=2, bevel=.05)
    P = K.empty("sbp", (-.08, 0, .32), E)
    K.tube("sb", [(0, 0, 0), (0, 0, .26), (-.03, 0, .31), (-.09, 0, .31)], .018, r, P)
    K.prim("uv_sphere", "sb", R.mat("sb_g", (.02, .10, .06), .05, coat=1.), P, loc=(-.105, 0, .31), scale=(.012, .024, .024), segments=20, ring_count=12)
    for i in range(3):
        for sd in (-1, 1):
            K.prim("torus", "sb", r, E, loc=(-.05 + .16 * i, sd * .180, .03), rot=(PI / 2, 0, 0), major_radius=.036, minor_radius=.009, major_segments=30)
            K.prim("cylinder", "sb", D.AMBER(1.4), E, loc=(-.05 + .16 * i, sd * .176, .03), rot=(PI / 2, 0, 0), radius=.031, depth=.012, vertices=30)
    for i in range(3):
        K.prim("uv_sphere", "sbs", r, E, loc=(.66, .055 * math.cos(i * 2.1), .055 * math.sin(i * 2.1)), rot=(i * 2.1, 0, 0), scale=(.012, .055, .026), segments=20, ring_count=10)
    if spy:
        for sd in (-1, 1):
            K.prim("uv_sphere", "sb", D.BLACK(), E, loc=(-.585, sd * .068, .065), rot=(0, .5, 0), scale=(.020, .058, .050), segments=30, ring_count=16)
            K.tube("sb", [(-.645, 0, -.015), (-.63, sd * .05, .0), (-.60, sd * .10, -.02), (-.57, sd * .145, .03)], .020, D.LEATH(), E, [1.2, 1.2, .9, .2])
        V.lathe("sb", [(.24, 0), (.245, .012), (.15, .018), (.14, .13), (.10, .16), (0, .14)], D.LEATH(), E, n=50, sx=.62, sy=.62).location = (-.42, 0, .165)
        V.lathe("sb", [(.147, .022), (.146, .050)], D.BLACK(), E, n=50, sx=.625, sy=.625).location = (-.42, 0, .165)
    return E, P


def hatp(par, s=1.):
    """A paper hat."""
    m = R.mat("pph", (.78, .68, .42), .8, bump=.1)
    E = K.empty("pph", (0, .02, .40), par)
    E.scale = (s,) * 3
    K.mesh("pp", [(-.36, 0, .02), (0, -.17, 0), (.36, 0, .02), (0, .17, 0), (0, -.01, .34), (-.36, -.02, .12), (.36, -.02, .12), (0, -.20, .13)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 1, 7, 5), (1, 2, 6, 7)], m, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    return E


def s_fleet(S, T):
    """This sound worried the navy of Sweden for years. Out of golden fog, one behind the other, come wind-up warships of tin, their keys turn; and from under them, tick tick tick, a row of amber sparks crosses the picture."""
    SE = goldsea()
    TN = [D.Tin((0, 0, 0), 1.25, 0, i) for i in range(6)]
    n = 40
    SP = W.Dots(n, (1, .56, .10), 2.4, "spk")

    def anim(t, lt, u):
        SE.tick(t)
        for i, a in enumerate(TN):
            y = .8 + 2.1 * i
            x = lerp(3.6, -1.6, u) + .85 * i - .9
            float_(SE, a.E, x, y, t + i, .22 + .06 * math.sin(lt + i))
            a.set(t + i, 3.4)
        ps, rs = [], []
        for i in range(n):
            f = ((lt * 7 - i) / 24)
            on = 0 <= f <= 1 and u < 1
            x = lerp(-3.0, 3.0, f)
            ps.append((x, -.55 + .06 * math.sin(i * 2), SE.h(x, -.55, t) + .08 + .14 * abs(math.sin(f * 24 * PI * .5))))
            rs.append(.024 if on else 0)
        SP.set(ps, rs)
        cam((lerp(1.6, -1.2, ease(u)), lerp(-4.4, -3.7, u), lerp(.65, 1.3, u)), (0, 1.6, .45), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_captain(S, T):
    """And what did they think it was? Captain Burghi in a paper hat stands in one of the tin ships, much too big for it, a telescope of cardboard at his eye."""
    SE = goldsea()
    TN = D.Tin((0, 0, 0), 2.3, 0, 1)
    T2 = [D.Tin((0, 0, 0), 1.1, 0, i) for i in (0, 2)]
    b = D.burghi()
    for o in bpy.data.objects["rhp"].children_recursive:
        o.hide_render = o.name.startswith("hpb")
    hatp(bpy.data.objects["b_head"], 1.1)
    TB = K.empty("tub", (0, 0, 0))
    V.lathe("tu", [(.050, 0), (.055, .24), (.045, .24), (.045, .46), (.036, .46), (.036, .64), (.030, .64), (.030, 0)], D.LEATH(), TB, n=36)
    for q, r in ((.02, .054), (.24, .058), (.46, .048), (.63, .039)):
        K.prim("torus", "tu", D.BRASS(), TB, loc=(0, 0, q), major_radius=r, minor_radius=.007, major_segments=36)

    def anim(t, lt, u):
        SE.tick(t)
        float_(SE, TN.E, .1, .6, t, .12, .0)
        TN.set(t, 4)
        for i, a in enumerate(T2):
            float_(SE, a.E, (-2.6, 2.3)[i] + lt * -.2, (3.4, 4.6)[i], t, .2)
            a.set(t, 3)
        h = SE.h(.35, .6, t)
        r = .6 * math.sin(lt * 1.6)
        bu(T, t, lt, b, .42, .52, r, z=h + .30, look=(.1, .1), wide=.7, brow=.4, tilt=.04 * math.sin(lt * 3), arms=(1.0, 2.05), blink=9)
        bpy.context.view_layer.update()
        M = bpy.data.objects["b_head"].matrix_world
        a, c = M @ Vector((.13, -.34, .24)), M @ Vector((.20, -.99, .26))
        TB.location, TB.rotation_euler = c, (a - c).to_track_quat("Z", "Y").to_euler()
        cam((lerp(-1.3, .6, ease(u)), lerp(-3.5, -3.0, u), h + lerp(.9, 1.2, u)), (.25, .4, h + 1.12), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_spy(S, T):
    """They thought it was a submarine that spied on them! Half under, half over the water: above, the tin ships look left and right; below, a small submarine with hat, black glasses and a false moustache tiptoes along on its bubbles."""
    tk = D.deep(1., "gold", 260, ((-8, 8), (-2, 16), (-5, 4)))
    E, P = sub(None, 1.9)
    TN = [D.Tin((0, 0, 0), 1.25, 0, i) for i in range(3)]
    n = 80
    X, Y = np.meshgrid(np.linspace(-16, 16, n), np.linspace(-2, 30, n))
    CE = K.mesh("cei", np.column_stack([X.ravel(), Y.ravel(), 0 * X.ravel()]).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("ceil", (.16, .13, .04), .08, emit=(1, .60, .14), es=.10, coat=1., bump=.5, bscale=1.6), None)
    BB = W.Dots(40, (1, .86, .55), .8, "bub")
    D.key(1.1, (0, .5, .3))

    def anim(t, lt, u):
        tk(t)
        z = 2.0 + .10 * np.sin(1.2 * X + 1.1 * t) + .06 * np.sin(1.7 * Y - .8 * X + 1.6 * t)
        CE.data.vertices.foreach_set("co", np.column_stack([X.ravel(), Y.ravel(), z.ravel()]).astype(np.float32).ravel())
        CE.data.update()
        g = lt * 1.8
        st = math.floor(g) + ease(min(1, (g % 1) * 1.8))
        x = 1.7 - .46 * st
        E.location, E.rotation_euler = (x, .6, .20 + .12 * abs(math.sin(g * PI))), (0, .05 * math.sin(g * PI), 1.0 + .10 * math.sin(lt))
        P.rotation_euler.z = 1.2 * math.sin(lt * 2.6)
        for i, a in enumerate(TN):
            a.E.location = (-3.6 + 3.0 * i + .4 * u, 4.2 + .6 * i, 2.02 + .06 * math.sin(t * 1.4 + i))
            a.set(t + i * 2, 3)
        ps, rs = [], []
        for i in range(40):
            f = (lt * .7 + i * .137) % 1
            ps.append((x + 1.25 + .2 * math.sin(i * 3.3) + .25 * f, .6 + .6 + .1 * math.cos(i), .15 + 1.8 * f))
            rs.append(.012 + .024 * ((i * 7) % 5) / 5)
        BB.set(ps, rs)
        cam((lerp(-1.8, .3, ease(u)), lerp(-4.3, -3.6, u), lerp(.2, .6, u)), (lerp(.3, 0, u), 1, lerp(.95, .85, u)), 27, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_net(S, T):
    """A secret submarine! Did they catch it? Burghi hangs over the rail with a butterfly net, dips it into the golden water, pulls it out: only a boot that spits water."""
    SE = goldsea()
    TN = D.Tin((0, 0, 0), 2.3, 0, 0)
    b = D.burghi()
    for o in bpy.data.objects["rhp"].children_recursive:
        o.hide_render = o.name.startswith("hpb")
    hatp(bpy.data.objects["b_head"], 1.1)
    N = K.empty("net", (0, 0, 0))
    K.tube("nt", [(0, 0, 0), (0, 0, 1.25)], .016, D.WOOD(), N)
    K.prim("torus", "nt", D.BRASS(), N, loc=(0, 0, 1.45), rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.012, major_segments=50)
    nm = K.pbr("ntm", (.80, .70, .42), .8, alpha=.40)
    V.lathe("nt", [(.20, 0), (.18, .12), (.12, .30), (.03, .42), (0, .43)], nm, N, n=30).location = (0, 0, 1.45)
    N.children[-1].rotation_euler = (-PI / 2, 0, 0)
    BO = K.empty("boo", (0, .24, 1.38), N)
    K.tube("bo", [(0, 0, .16), (0, 0, .02), (0, -.02, -.06), (0, -.12, -.09)], .058, D.LEATH(), BO, [1, 1, 1.1, 1.])
    n = 60
    SP = W.Dots(n, (1, .84, .50), .7, "spl")
    q = np.random.default_rng(2)
    v = q.normal(0, 1, (n, 3)) * (.9, .5, .4) + (0, 0, 2.2)

    def anim(t, lt, u):
        SE.tick(t)
        float_(SE, TN.E, .25, .75, t, .05)
        TN.set(t, 4)
        h = SE.h(0, .7, t)
        k = ease(seg(u, .05, .30)) - ease(seg(u, .52, .72))
        bu(T, t, lt, b, .05, .62, -.55, z=h + .30, look=(-.6, -.6 * k), wide=.9, brow=.6 - .9 * seg(u, .7, .8), nod=.22 * k, arms=(1.35, 1.1), blink=lt - 1.)
        b.rotation_euler.y = -.14 * k
        N.location, N.rotation_euler = (-.42, .20, h + lerp(1.15, 1.02, k)), (0, lerp(-.75, -2.25, k), -.15)
        BO.scale = (max(1e-3, seg(u, .50, .52)),) * 3
        a = max(0, u - .55) * 3.2
        c = np.array([-1.45, .1, h + .1])
        SP.set(c + v * a + np.array([0, 0, -4.9]) * a * a, .020 * (0 < a < .95) * np.ones(n))
        cam((lerp(-2.0, -.6, ease(u)), lerp(-3.4, -3.2, u), h + lerp(.9, 1.4, u)), (-.35, .3, h + .98), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_search(S, T):
    """They searched and searched... and found nothing. From above, like a game: the tin ships draw circles and eights into the golden water, bump into each other, turn; search lights sweep; in the middle of it all a gull sleeps on one leg."""
    SE = goldsea(1., .15)
    TN = [D.Tin((0, 0, 0), .85, 0, i) for i in range(8)]
    BM = []
    for a in TN[:4]:
        m = K.beam_mat("sbm", (1, .80, .36), .30, 1.6)
        e = K.empty("be", (-.12, 0, .50), a.E)
        o = K.prim("cone", "be", m, e, loc=(-1.7, 0, -.28), rot=(0, PI / 2 - .16, 0), radius1=.42, radius2=.03, depth=3.4, vertices=40)
        o.visible_shadow = False
        BM.append(e)
    GU = H_.gull((0, 0, 0), 1.2, .5)

    def anim(t, lt, u):
        SE.tick(t)
        for i, a in enumerate(TN):
            s = lt * (.75 + .06 * i) + i * PI / 4
            r = 2.1 + .35 * math.sin(i * 2.2)
            def pos(s):
                return (r * 1.35 * math.sin(s), 2.2 + r * math.sin(2 * s + .4 * i) * .8)
            x, y = pos(s)
            x2, y2 = pos(s + .02)
            float_(SE, a.E, x, y, t, math.atan2(y2 - y, x2 - x) + PI)
            a.set(t + i, 6)
        for i, e in enumerate(BM):
            e.rotation_euler = (0, 0, 1.3 * math.sin(lt * 1.9 + i * 1.6))
        GU[0].location = (0, 2.2, SE.h(0, 2.2, t) + .02)
        cam((lerp(-1.4, 1.4, ease(u)), lerp(-3.6, -2.2, u), lerp(4.2, 5.4, u)), (0, 2.1, 0), 25, roll=lerp(-.15, .15, u))
        return {}
    return anim


def s_chess(S, T):
    """That is a very clever submarine! On a board in the fog Burghi plays chess against the submarine; it pushes its knight with the periscope; Burghi's king falls over."""
    K.world((.10, .062, .016), 1)
    H_.gradient((0, 20, -8), (70, 26), [(0, (.05, .040, .010)), (.30, (.26, .15, .025)), (.42, (.66, .36, .045)), (.62, (.30, .19, .04)), (1, (.030, .085, .050))], .9)
    K.light("AREA", (-2.4, -3.2, 3.2), 190, (1, .78, .44), 1.4, (0, 0, .9)).visible_glossy = False
    K.light("AREA", (2.8, -1.0, 2.2), 90, (.45, 1, .68), 1.2, (0, 0, .9)).visible_glossy = False
    K.light("AREA", (0, 3.0, 2.8), 130, (1, .62, .20), 1.6, (0, 0, .9)).visible_glossy = False
    b = D.burghi()
    K.prim("cylinder", "tbl", D.WOOD(), None, loc=(.25, -.05, .40), radius=.09, depth=.8, vertices=30)
    K.prim("cylinder", "tbl", D.WOOD(), None, loc=(.25, -.05, .80), radius=.72, depth=.05, vertices=80, bevel=.02)
    lt_, dk = D.CREAM(), R.mat("ch_d", (.045, .15, .075), .4, coat=.5)
    for i in range(8):
        for j in range(8):
            K.prim("cube", "chb", lt_ if (i + j) % 2 else dk, None, loc=(.25 + (i - 3.5) * .11, -.05 + (j - 3.5) * .11, .835), scale=(.055, .055, .010), size=2)

    def man(x, y, m, king=False):
        E = K.empty("chm", (.25 + (x - 3.5) * .11, -.05 + (y - 3.5) * .11, .845))
        V.lathe("cm", [(0, 0), (.040, 0), (.040, .012), (.016, .030), (.013, .09 if king else .06), (.026, .10 if king else .07), (0, .105 if king else .072)], m, E, n=26)
        K.prim("uv_sphere", "cm", m, E, loc=(0, 0, .125 if king else .092), radius=.024, segments=20, ring_count=12)
        if king:
            K.prim("cube", "cm", D.BRASS(), E, loc=(0, 0, .165), scale=(.006, .006, .020), size=2)
            K.prim("cube", "cm", D.BRASS(), E, loc=(0, 0, .170), scale=(.016, .006, .005), size=2)
        return E
    KG = man(1, 3, D.MUST(), True)
    for x, y in ((0, 5), (1, 1), (2, 4)):
        man(x, y, D.MUST())
    MV = man(6, 3, D.LEATH())
    for x, y in ((7, 5), (6, 1), (5, 6), (7, 2)):
        man(x, y, D.LEATH())
    E, P = sub(None, 1.15)
    E.location, E.rotation_euler = (1.32, .10, 1.02), (0, 0, .12)

    def anim(t, lt, u):
        k = ease(seg(u, .10, .48))
        f = seg(u, .55, .72)
        E.location = (1.36 - .05 * math.sin(k * PI), .10, 1.03 + .03 * math.sin(lt * 1.8))
        P.rotation_euler = (0, -.5 * math.sin(k * PI), 0)
        MV.location.x = .25 + (lerp(6, 2, k) - 3.5) * .11
        KG.rotation_euler.y = -PI / 2 * min(1, f ** 2 * 1.0) + .12 * math.sin(f * 14) * (f < 1) * f
        KG.location.z = .845 + .024 * min(1, f)
        bu(T, t, lt, b, -.78, .05, .72, z=.0, look=(.5, -.6), wide=.6 + .6 * f, brow=lerp(.4, -1., f), nod=.18, arms=(1.0, 1.75 + .3 * f), blink=lt - .9)
        cam((lerp(-.7, .8, ease(u)), lerp(-3.2, -2.8, u), lerp(1.75, 1.5, u)), (.25, 0, 1.03), 28, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_doctor(S, T):
    """Then they asked the fish scientists. Ziad with a stethoscope at a round glass: inside a herring, very straight, breathes in, and holds its breath."""
    tk = D.studio(seed=4, sign=False, bench=False)
    K.prim("cylinder", "tb2", D.WOOD(), None, loc=(-.05, .1, .84), radius=.46, depth=.05, vertices=70, bevel=.02)
    K.prim("cylinder", "tb2", D.WOOD(), None, loc=(-.05, .1, .42), radius=.06, depth=.84, vertices=30)
    V.lathe("gls", [(.16, .87), (.31, .95), (.37, 1.12), (.33, 1.32), (.23, 1.42), (.25, 1.45)], K.pbr("ggl", (.75, 1, .85), .02, coat=1., alpha=.06), None, n=70).location = (-.05, .1, 0)
    V.lathe("wtr", [(0, .885), (.15, .885), (.295, .955), (.35, 1.12), (.325, 1.28), (0, 1.28)], K.pbr("gwt", (.30, .85, .55), .02, coat=1., alpha=.06), None, n=70).location = (-.05, .1, 0)
    H = D.Herring(.88, (-.03, .1, 1.10), -.3)
    z = D.ziad((.66, .30, 0), -.75, True)
    ST = K.prim("cylinder", "stt", D.BRASS(), None, radius=.036, depth=.022, vertices=30, bevel=.006)
    cu = K.tube("stc", [(0, 0, 0)] * 5, .009, D.BLACK())
    BB = W.Dots(16, (.8, 1, .85), .5, "bub")

    def anim(t, lt, u):
        tk(t)
        p = Vector((.31, .02, 1.12 + .03 * math.sin(lt * 1.4)))
        ST.location, ST.rotation_euler = p, (0, PI / 2, -.2)
        bpy.context.view_layer.update()
        q = z.matrix_world.inverted() @ (p + Vector((.05, -.02, -.02)))
        zi(T, t, z, None, (q.x, q.y, q.z, -1.4, .3), 1., brows=.6, lean=.05, pitch=.10, yaw=-.1, blink=lt - 1.6)
        bpy.context.view_layer.update()
        e = z.matrix_world @ Vector((0, -.10, 1.42))
        for i, bp in enumerate(cu.data.splines[0].bezier_points):
            a = i / 4
            bp.co = e.lerp(p + Vector((.02, 0, 0)), a) + Vector((0, -.08 * math.sin(PI * a), -.22 * math.sin(PI * a)))
        s = 1 + .16 * ease(seg(u, .3, .9))
        H.E.scale = (.88, .88 * s * 1.1, .88 * s)
        H.E.location.z = 1.10 + .012 * math.sin(lt * 2)
        H.bend(lt * 6, .018)
        BB.set([(-.02 + .10 * math.sin(i * 2.4), .1 + .06 * math.cos(i * 1.7), .92 + .34 * ((lt * .5 + i / 16) % 1)) for i in range(16)], .006)
        cam((lerp(-1.1, .1, ease(u)), lerp(-1.95, -1.65, u), lerp(1.2, 1.36, u)), (.18, .15, 1.24), 30, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_bowl(S, T):
    """Fish? Why? Through the water glass Burghi's face, blown up as wide as the whole picture; the herring swims across in front of his pupils; they squint after it."""
    tk = D.studio(seed=4, sign=False, bench=False)
    b = D.burghi()
    GL = K.prim("uv_sphere", "bwl", K.pbr("bwg", (.6, 1, .75), .02, coat=1., alpha=.05), None, loc=(0, -.62, 1.10), radius=.46, segments=80, ring_count=50)
    GL.visible_shadow = False
    H = D.Herring(.70, (0, -.62, 1.1), 0)
    BB = W.Dots(14, (.8, 1, .85), .5, "bub")

    def anim(t, lt, u):
        tk(t)
        x = lerp(.36, -.36, u)
        H.E.location = (x, -.70, 1.13 + .02 * math.sin(lt * 3))
        H.bend(lt * 12, .03)
        b.scale = (1.35, 1.2, 1.25)
        bu(T, t, lt, b, .0, .30, 0, z=-.42, look=(lerp(1, -1, u), -.1), wide=1.2, brow=.4, tilt=.05 * math.sin(lt * 3), arms=(.5, .5), blink=9)
        BB.set([(x + .25 + .05 * math.sin(i * 2.4), -.66, 1.0 + .4 * ((lt * .6 + i / 14) % 1)) for i in range(14)], .007)
        cam((lerp(.35, -.2, u), lerp(-2.05, -1.85, u), lerp(1.05, 1.18, u)), (0, 0, 1.13), 33, roll=lerp(-.05, .05, u))
        return {}
    return anim


def water(k=1., n=200):
    tk = D.deep(k, "gold", n, ((-5, 5), (-2, 12), (-3, 4)))
    D.key(1.2, (0, 0, .2))
    return tk


def s_one(S, T):
    """The herring alone in golden dark water. It looks left. It looks right. It turns its back to us; from behind one single round bubble comes out: tick."""
    tk = water(.8)
    H = D.Herring(2.6, (0, 0, .15), 0)
    B = K.prim("uv_sphere", "bb", K.pbr("bbl", (1, .92, .70), .02, coat=1., alpha=.20, emit=(1, .72, .28), es=.12), None, radius=1, segments=50, ring_count=30)
    RG = K.prim("torus", "bb", K.pbr("bbr", (1, .7, .2), .3, emit=(1, .56, .10), es=1.6), None, major_radius=1, minor_radius=.014, major_segments=70)

    def anim(t, lt, u):
        tk(t)
        a = .5 * ease(seg(u, .06, .16)) - 1.0 * ease(seg(u, .24, .36)) + .5 * ease(seg(u, .42, .5))
        r = ease(seg(u, .44, .66)) * (PI - .75)
        H.E.rotation_euler = (0, 0, PI / 2 - .45 + a + r)
        H.E.location.z = .15 + .05 * math.sin(lt * 1.6)
        H.bend(lt * 5, .02)
        for p in H.ey:
            p.location.x = -.219
        bpy.context.view_layer.update()
        q = seg(u, .74, .98)
        s = H.E.matrix_world @ Vector((.12, 0, -.07))
        sz = (.02 + .09 * ease(min(1, q * 3))) * (q > 0) + 1e-4
        B.location = s + Vector((0, -.12, -.02 + .75 * q ** 1.4))
        B.scale = (sz * (1 + .1 * math.sin(lt * 21)), sz, sz * (1 - .1 * math.sin(lt * 21)))
        RG.location, RG.rotation_euler = s + Vector((0, -.1, 0)), (PI / 2, 0, 0)
        e = seg(u, .74, .86)
        RG.scale = (.05 + .9 * e,) * 3 if 0 < e < 1 else (1e-4,) * 3
        cam((lerp(-.5, .35, ease(u)), lerp(-3.4, -2.6, ease(u)), lerp(.3, .15, u)), (0, 0, .2), 32, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_school(S, T):
    """It is the sound of herring... letting off gas. The whole school at night: hundreds of silver bodies turn together like one, and from every one goes up a thin string of gold pearls; the dark water becomes a chandelier."""
    tk = water(.75, 160)
    P0 = D.Herring(1., (0, 0, -40), 0, False)
    me = P0.o.data
    n = 260
    q = np.random.default_rng(4)
    B0 = np.column_stack([q.normal(0, 2.3, n), 3.6 + q.normal(0, 1.5, n), .2 + q.normal(0, .85, n)])
    HS = []
    for i in range(n):
        o = bpy.data.objects.new("hsc", me)
        bpy.context.scene.collection.objects.link(o)
        o.scale = (q.uniform(.95, 1.3),) * 3
        HS.append(o)
    m = 1500
    BB = W.Dots(m, (1, .66, .20), 1.8, "prl")
    ow, ph, sp = q.integers(0, n, m), q.random(m), q.uniform(.6, 1.)

    def anim(t, lt, u):
        tk(t)
        P0.bend(lt * 9, .035)
        a = .25 * math.sin(lt * .9) + .2
        C_ = np.array([math.cos(a), math.sin(a)])
        W_ = B0 + np.column_stack([-.5 * lt + 1.2 + .15 * np.sin(lt * 1.3 + B0[:, 2] * 2), .2 * np.sin(lt + B0[:, 0]), .18 * np.sin(lt * 1.1 + B0[:, 0] * .8)])
        for o, p, b in zip(HS, W_, B0):
            o.location = p
            o.rotation_euler = (0, .10 * math.sin(lt + b[0]), a + .15 * math.sin(lt * 1.4 + b[1]))
        f = (lt * .55 + ph) % 1
        k = seg(u, .28, .5)
        X = W_[ow] + np.column_stack([.12 + .45 * f + .02 * np.sin(f * 30 + ow), .02 * np.cos(f * 26 + ow), -.05 + 1.5 * f * sp])
        BB.set(X, (.007 + .010 * ((ow * 7 % 5) / 5)) * np.minimum(1, f * 12) * k * (1 - f ** 6))
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-3.4, -2.6, u), lerp(-.5, .5, u)), (0, 3.2, lerp(.3, .6, u)), 25, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_dawn(S, T):
    """Do you mean that they chased... Burghi's face near: the thought arrives slowly, the eyes grow, the beak begins to tremble, the cheeks swell."""
    tk = D.studio(seed=2, sign=False)
    b = D.burghi()

    def anim(t, lt, u):
        tk(t, .15, .2)
        k = ease(seg(u, .3, .9))
        s = 1 + .03 * k * math.sin(lt * 34)
        bu(T, t, lt, b, 0, .40, .05, z=.02, look=(lerp(.7, 0, seg(u, .2, .4)), lerp(.4, 0, u)), wide=lerp(.1, 1.3, k), brow=lerp(-.2, 1., k), tilt=.04 * math.sin(lt * 30) * k, arms=(1.0 + .8 * k, 1.0 + .8 * k), blink=lt - .8)
        bpy.data.objects["b_head"].scale = (s, s, 2 - s)
        cam((lerp(-.5, .1, ease(u)), lerp(-1.75, -1.15, ease(u)), lerp(1.4, 1.32, u)), (0, .3, 1.25), 31, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_chase(S, T):
    """Yes; they chased the wind of fish! One single golden bubble wobbles over the sea; behind it, at full speed, in one long line, the whole tin fleet, keys spinning, bow waves high."""
    SE = goldsea(1.05, .28)
    TN = [D.Tin((0, 0, 0), 1.05, 0, i) for i in range(7)]
    B = K.prim("uv_sphere", "bb", K.pbr("bbl", (1, .90, .62), .02, coat=1., alpha=.24, emit=(1, .66, .20), es=.20), None, radius=.16, segments=50, ring_count=30)
    n = 160
    SP = W.Dots(n, (1, .86, .55), .6, "wav")
    q = np.random.default_rng(6)
    R0 = q.random((n, 4))

    def path(s):
        return (2.6 - s + .0, 1.3 + .8 * math.sin(s * .75))

    def anim(t, lt, u):
        SE.tick(t)
        s = .4 + lt * 1.35
        x, y = path(s + 1.1)
        B.location = (x, y, SE.h(x, y, t) + .42 + .10 * math.sin(lt * 6))
        B.scale = (1 + .12 * math.sin(lt * 15), 1, 1 - .12 * math.sin(lt * 15))
        H = []
        for i, a in enumerate(TN):
            x, y = path(s - i * 1.75)
            x2, y2 = path(s - i * 1.75 + .05)
            float_(SE, a.E, x, y, t, math.atan2(y2 - y, x2 - x) + PI, .05)
            a.E.rotation_euler.y += .10
            a.set(t, 16)
            H.append((x, y))
        ps, rs = [], []
        for i, (a, b, c, d) in enumerate(R0):
            x, y = H[i % 7]
            f = (lt * 2.2 + a) % 1
            sd = 1 if i % 2 else -1
            ps.append((x - .75 + 1.0 * f, y + sd * (.05 + .55 * f * (.6 + b)), SE.h(x, y, t) + .05 + (.55 * c + .15) * 4 * f * (1 - f)))
            rs.append((.012 + .018 * d) * (1 - f))
        SP.set(ps, rs)
        cx = 2.6 - s
        cam((cx + lerp(-2.6, -.6, ease(u)), lerp(-3.4, -3.8, u), lerp(.8, 1.7, u)), (cx + lerp(-.2, 1.0, u), 1.3, .35), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_laugh(S, T):
    """The most beautiful night of my life! Burghi lies on his back on the round rug, wheel in the air, turning; he beats the floor with both claws; the tins of beans jump on the shelves; the telephone laughs too."""
    tk = D.studio(seed=2, bench=False)
    b = D.burghi()
    P = D.Phone((.95, .55, .02), 1.2, -.5)
    BN = [D.beans((-1.0 + .16 * i, .95 + .10 * (i % 2), .02), 1.2, None, i) for i in range(4)]

    def anim(t, lt, u):
        tk(t, .3, .5)
        s = math.sin(lt * 17)
        P.ring(t, 1.2)
        for i, o in enumerate(BN):
            o.location.z = .02 + .06 * abs(math.sin(lt * 8.5 + i))
        C.act(t, T.amp(t, "B"), look=(0, .4), wide=.1, brow=1., nod=-.12 + .10 * s, tilt=.10 * math.sin(lt * 9), arms=(2.0 + .8 * s, 2.0 - .8 * s), blink=lt - .9)
        b.rotation_euler = (-1.25 + .05 * s, 0, .35 + .25 * math.sin(lt * 1.6))
        b.location = (.10, .05, .36 + .02 * abs(s))
        w = bpy.data.objects.get("b_wheel")
        if w:
            w.rotation_euler.x = lt * 9
        cam((lerp(-1.0, .8, ease(u)), lerp(-2.3, -2.0, u), lerp(1.9, 2.3, u)), (.0, .75, .30), 30, roll=lerp(-.10, .10, u))
        return {}
    return anim
