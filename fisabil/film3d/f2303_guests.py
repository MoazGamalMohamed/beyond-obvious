"""FILM 23, scene 3: the hotel under the water (the other frogs go down into the pond, the groom stays).

Lines: (plop) 0 B these are the guests of the wedding! Why do they jump into the water? | 1 Z many frogs sleep at the bottom of the pond, under the ice. There the water does not freeze | 2 B an excellent hotel! I shall book a room for the groom |
3 Z he will not go down with them | 4 B and where will he sleep? (dry leaves) | 5 Z here. Under dry leaves | 6 B that is no house! That is a blanket with holes! | 7 Z and the cold will come in to him | 8 B I will give him my sock! | 9 Z Burghi, let him. He knows what he does
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import store as I
    import taiga as A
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
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "National Park Service"), (5, 5, "University of Alaska")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .52
    return [dict(t0=0, f=live(s_plop)), dict(t0=w(0) - .2, f=live(s_guests)), dict(t0=w(1) - .3, f=live(s_down)), dict(t0=m1, f=live(s_beds)), dict(t0=w(2) - .3, f=live(s_hotel)), dict(t0=w(3) - .3, f=live(s_alone)), dict(t0=w(4) - .3, f=live(s_where)),
            dict(t0=e(4) + .1, f=live(s_pull)), dict(t0=w(6) - .3, f=live(s_blanket)), dict(t0=w(7) - .3, f=live(s_cold)), dict(t0=w(8) - .3, f=live(s_sock)), dict(t0=w(9) - .3, f=live(s_let))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def gold(seed, k=1., pond=True, trees=13, clear=2.4, near=5.6):
    h = X.wood("gold", None, k, seed, trees=trees, clear=clear, near=near, leaves=120)
    if pond:
        X.pond((0, 2.9), 2.5, 1.6, .114, seed=seed)
        for i in range(12):
            q = random.Random(seed * 9 + i)
            X.leaf(None, (q.uniform(-1.8, 1.8), q.uniform(1.9, 4.0), .125), .09, (0, 1, 4)[i % 3], rot=(0, 0, q.uniform(0, 6)), curl=.10)
    return h


class Rings:
    """Rings of water that grow from where something fell in: set(i, x, y, k)."""

    def __init__(self, n, z):
        m = K.pbr("rg", (.60, .72, .50), .1, coat=1., emit=(.6, .8, .5), es=.12)
        self.O, self.z = [[K.prim("torus", "rg", m, None, major_radius=1., minor_radius=.010, major_segments=70, minor_segments=8) for _ in range(3)] for _ in range(n)], z

    def __call__(self, i, x, y, k):
        for j, o in enumerate(self.O[i]):
            f = max(0, k - .16 * j)
            o.location, o.scale = (x, y, self.z), (.05 + .8 * f, .04 + .6 * f, max(.02, 1.4 * (1 - 1.3 * f)))
            o.hide_render = k <= .16 * j or f > .75


def s_plop(S, T):
    """Plop, plop, plop. Low over the gold water: frogs of three sizes fly out of the leaves, one after the other, stretched like springs, and the mirror breaks in rings."""
    h = gold(31)
    n = 7
    F = [X.Frog((0, 0, 0), 0, (.62, .50, .74)[i % 3], bow=False, simple=True, dark=i) for i in range(n)]
    RG = Rings(n, .118)
    q = np.random.default_rng(4).random((n, 4))
    A.key(.6, (0, 2, .4))

    def anim(t, lt, u):
        for i, f_ in enumerate(F):
            a = (lt - .02 - .17 * i) / .75
            s = 1 if i % 2 else -1
            p0, p1 = Vector((s * (1.9 + .5 * q[i, 0]), .3 + .6 * q[i, 1], .15)), Vector((s * (.2 + .8 * q[i, 2]), 2.2 + 1.2 * q[i, 3], .06))
            c = max(0, min(1, a))
            f_.E.location = p0.lerp(p1, c) + Vector((0, 0, 3.0 * c * (1 - c)))
            d = p1 - p0
            f_.E.rotation_euler = (1.1 * (c - .45), 0, math.atan2(d.y, d.x) + PI / 2)
            f_.set(leap=min(1, 4 * c * (1.15 - c)) if 0 < c < 1 else 0)
            for o in f_.E.children_recursive:
                if c >= 1:
                    o.hide_render = True
            if c >= 1:
                f_.E.location.z = -9
            RG(i, p1.x, p1.y, seg(a, 1, 3.6))
        cam((lerp(-1.0, .7, ease(u)), lerp(-.3, .35, u), lerp(.45, .62, u)), (lerp(.1, -.1, u), 2.6, lerp(.45, .35, u)), 20, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_guests(S, T):
    """These are the guests of the wedding! Burghi at the bank with the list; a frog uses his hat as a spring board and dives over his shoulder; drops."""
    h = gold(32)
    b = X.burghi()
    E, TK = X.scroll(None, 1.15, 7, 3, .42)
    F = [X.Frog((0, 0, 0), 0, .60, bow=False, simple=True, dark=i) for i in range(3)]
    A.key(.8, (0, .6, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        for i, f_ in enumerate(F):
            c = seg(u, .12 + .25 * i, .40 + .25 * i)
            p0, p1 = Vector(((-1.6, 1.5, -1.3)[i], -.7, .1)), Vector(((.7, -.9, 1.1)[i], 3.0, .0))
            f_.E.location = p0.lerp(p1, c) + Vector((0, 0, (7.2 if i == 0 else 5.6) * c * (1 - c)))
            d = p1 - p0
            f_.E.rotation_euler = (1.3 * (c - .5), 0, math.atan2(d.y, d.x) + PI / 2)
            f_.set(leap=min(1, 4 * c * (1.1 - c)) if 0 < c < 1 else 0, breathe=lt * 6)
            if c >= 1:
                f_.E.location.z = -9
        k = seg(u, .20, .34)
        bu(T, t, lt, b, .18, .55, lerp(-.2, .25, u), z=h(.18, .55) - .10 * math.sin(PI * k), look=(lerp(-.7, .8, ease((u * 2.2) % 1)), .35), wide=.9, brow=.9, tilt=.07 * s, arms=(1.75, 1.95 + .1 * s), blink=lt - 1.6)
        bpy.context.view_layer.update()
        E.location = claw(-1) + Vector((-.02, -.07, .06))
        E.rotation_euler = (-.1, 0, .15 + .04 * s)
        cam((lerp(-.85, .55, ease(u)), lerp(-1.9, -1.6, u), lerp(.75, 1.05, u)), (lerp(-.02, .15, u), .7, lerp(1.12, 1.18, u)), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def water_room(seed=1, ice=True, k=1.):
    """At the bottom of the pond under a ceiling of ice: brown mud, sunken leaves, moss that waves, light falling through the ice in soft patches."""
    K.world((.045, .16, .115), 1.3 * k)
    H_.gradient((0, 16, -2), (46, 9), [(0, (.010, .060, .045)), (.30, (.030, .17, .12)), (.50, (.10, .33, .20)), (1, (.30, .52, .28))], 1. * k)
    h = A.ground((26, 22), 8, .22, seed, mat("mu", (.16, .105, .045), .9, bump=1.2, bscale=6, col2=(.09, .075, .035), cscale=1.2), 150)
    X.litter(70, box=((-3.4, 3.4), (-1., 5)), cols=(1, 3, 0), seed=seed, h=h, z=.02, l=(.07, .13))
    q = random.Random(seed)
    if ice:
        ic = K.pbr("ic_c", (.42, .70, .52), .15, coat=1., bump=.8, bscale=2.2, emit=(.30, .62, .40), es=.32, col2=(.22, .50, .38), cscale=.7)
        K.terrain("ic", ic, (26, 22), 120, lambda x, y: .16 * K.fbm(x * .9, y * .9, seed + 5, 4), None)
        ice_ = next(o for o in bpy.data.objects if o.name.startswith("ic") and len(o.data.vertices) > 9000)
        ice_.location = (0, 8, 2.35)
        ice_.visible_shadow = False
        bb = K.pbr("ic_b", (.8, .9, .7), .05, coat=1., emit=(.6, .9, .6), es=.25)
        for i in range(60):
            K.prim("uv_sphere", "ic", bb, None, loc=(q.uniform(-3, 3), q.uniform(-.5, 5), 2.22), scale=(q.uniform(.02, .08), q.uniform(.02, .08), .012), segments=16, ring_count=10)
    WD = []
    g = [mat("wd%d" % i, c, .5, coat=.3, sss=.15) for i, c in enumerate(((.10, .30, .06), (.26, .32, .05)))]
    for i in range(46):
        x, y = q.uniform(-4, 4), q.uniform(1.4, 6)
        if abs(x) < 1.1 and y < 3.2:
            x += 1.8 * (1 if x > 0 else -1)
        l = q.uniform(.5, 1.5)
        WD.append((K.tube("wd", [(0, 0, 0)] * 6, .024, g[i % 2], None, [.5, 1.3, 1.4, 1.1, .7, .1]), x, y, h(x, y) - .03, l, q.uniform(0, 6)))

    def weeds(t):
        for o, x, y, z, l, p in WD:
            A.pts(o, [(x + .16 * l * f * math.sin(t * .8 + p + 2.4 * f), y + .06 * f * math.cos(t * .7 + p), z + l * f) for f in np.linspace(0, 1, 6)])
    for i in range(3):
        K.light("SPOT", (-2.2 + 2.2 * i, 2.4, 6.5), 2600 * k, (.80, 1, .60), .5, (-1.2 + 1.2 * i, 1.4, 0)).data.spot_size = .42
    K.light("AREA", (-2.5, -2.4, 3), 300 * k, (1, .80, .46), 1.6, (0, 1, .4)).visible_glossy = False
    n = 150
    D_ = W.Dots(n, (.62, .74, .44), .4, "pl")
    r_ = np.random.default_rng(seed).random((n, 4))

    def dust(t):
        D_.set(np.column_stack([-3 + 6 * ((r_[:, 0] + .012 * t) % 1), -1.4 + 6 * r_[:, 1], .1 + 2 * ((r_[:, 2] + .008 * t) % 1)]), .003 + .005 * r_[:, 3])
    return h, lambda t: (weeds(t), dust(t))


def s_down(S, T):
    """Many frogs sleep at the bottom, under the ice. The camera sinks through the hole of a leaf-shaped gap in the ice: white above, green below, it follows one frog that rows down with slow legs."""
    h, wt = water_room(3)
    F = X.Frog((0, 0, 0), 0, .72, bow=False, dark=2)
    G = [X.Frog((x, y, h(x, y) + .01), a, s, bow=False, simple=True, dark=i) for i, (x, y, a, s) in enumerate(((-.9, 1.5, .8, .6), (.8, 1.9, -.6, .7), (.15, 2.6, .2, .55), (-1.5, 2.6, 1.2, .7)))]
    BB = W.Dots(40, (.75, .95, .70), .4, "bb")
    r_ = np.random.default_rng(6).random((40, 4))

    def anim(t, lt, u):
        wt(t)
        for i, g in enumerate(G):
            g.set(lid=1, breathe=t * .7 + i)
        k = ease(u)
        a = (lt * 1.1) % 1
        F.E.location = (lerp(.9, .05, k), lerp(.4, 1.0, k), lerp(1.95, .42, k))
        F.E.rotation_euler = (.55 * (1 - .5 * u), 0, lerp(-1.1, -.5, k))
        F.set(leap=ease(seg(a, 0, .3)) * (1 - ease(seg(a, .5, 1))), lid=.0)
        f = (r_[:, 0] + lt * .5) % 1
        BB.set(np.column_stack([F.E.location.x + .1 + .2 * (r_[:, 1] - .5), F.E.location.y + .15 * (r_[:, 2] - .5), F.E.location.z + .1 + (2.2 - F.E.location.z) * f]), .004 + .008 * r_[:, 3])
        cam((lerp(-.8, .2, k), lerp(-1.9, -1.35, u), lerp(1.95, .62, k)), (lerp(.5, .05, k), 1.1, lerp(1.7, .42, k)), 21, roll=lerp(.12, -.04, u))
        return {}
    return anim


def s_beds(S, T):
    """There the water does not freeze. Along the mud: five frogs side by side, each with a sunken leaf as a blanket, legs crossed, breathing very slowly; above them the ice glows like a glass roof with bubbles."""
    h, wt = water_room(4)
    G = []
    for i in range(5):
        x, y = -1.3 + .65 * i, .75 + .10 * (i % 2)
        g = X.Frog((x, y, h(x, y) + .01), .15 - .1 * i, .62, bow=False, simple=True, dark=i)
        l = X.leaf(None, (x, y + .06, h(x, y) + .20), .17, (1, 3, 0)[i % 3], rot=(.15, 0, PI / 2 + .1 * i), seed=i)
        G.append((g, l, l.location.z))

    def anim(t, lt, u):
        wt(t)
        for i, (g, l, z) in enumerate(G):
            b_ = math.sin(t * 1.2 + i * .8)
            g.set(lid=1, breathe=t * 1.2 + i * .8)
            l.location.z = z + .012 * b_
            l.rotation_euler.x = .15 + .03 * b_
        cam((lerp(-1.75, .75, ease(u)), lerp(-.80, -1.15, u), lerp(.30, .62, u)), (lerp(-.75, .15, ease(u)), .9, lerp(.24, .50, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_hotel(S, T):
    """An excellent hotel! Burghi with a jar over his head as a diving helmet stands among the beds behind a stone as reception desk, rings a snail-shell bell; a fish comes with a key."""
    h, wt = water_room(5)
    b = X.burghi(hat=False)
    HD = bpy.data.objects["b_head"] if "b_head" in bpy.data.objects else None
    JR = K.empty("jr", (0, 0, 0))
    gl = K.pbr("jr_g", (.8, .95, .8), .02, coat=1., alpha=.13, emit=(.4, .8, .5), es=.06)
    V.lathe("jr", [(.20, -.36), (.375, -.30), (.41, -.12), (.41, .12), (.36, .30), (.20, .40), (0, .42)], gl, JR, n=80)
    K.prim("torus", "jr", X.BRASS(), JR, loc=(0, 0, -.33), major_radius=.29, minor_radius=.030, major_segments=70)
    Y.stone((-.05, .18, h(0, .2) + .10), .48, 3, mat("rc", (.20, .24, .15), .7, bump=.8, bscale=5, col2=(.12, .16, .09), cscale=2), .75)
    SH = K.empty("sh", (-.40, .06, .56))
    sm = mat("sh_m", (.52, .24, .05), .3, coat=.8)
    for i in range(4):
        K.prim("torus", "sh", sm, SH, loc=(.0, 0, .02 + .03 * i), major_radius=.062 - .016 * i, minor_radius=.030 - .006 * i, major_segments=40)
    KY = K.empty("ky", (0, 0, 0))
    K.prim("torus", "ky", X.BRASS(), KY, rot=(PI / 2, 0, 0), major_radius=.036, minor_radius=.009, major_segments=40)
    K.tube("ky", [(0, 0, -.036), (0, 0, -.14)], .009, X.BRASS(), KY)
    for z_ in (-.115, -.138):
        K.prim("cube", "ky", X.BRASS(), KY, loc=(.018, 0, z_), scale=(.018, .006, .007), size=2)
    fm = K.pbr("fi_m", (.50, .52, .10), .25, coat=1., col2=(.22, .36, .10), cscale=6)
    FI = K.empty("fi", (0, 0, 0))
    K.prim("uv_sphere", "fi", fm, FI, scale=(.16, .045, .070), segments=40, ring_count=26)
    TL = K.empty("tl", (-.15, 0, 0), FI)
    K.mesh("fi", [(0, 0, .015), (0, 0, -.015), (-.11, 0, -.075), (-.075, 0, 0), (-.11, 0, .075)], [(0, 1, 2, 3), (0, 3, 4)], fm, TL)
    K.mesh("fi", [(-.06, 0, .06), (.05, 0, .062), (-.05, 0, .115)], [(0, 1, 2)], fm, FI)
    for q in (-1, 1):
        K.prim("uv_sphere", "fi", X.CREAM(), FI, loc=(.105, q * .032, .018), radius=.019, segments=18, ring_count=12)
        K.prim("uv_sphere", "fi", X.INK(), FI, loc=(.112, q * .046, .018), radius=.010, segments=14, ring_count=8)
    BB = W.Dots(50, (.75, .95, .70), .4, "bb")
    r_ = np.random.default_rng(7).random((50, 4))

    def anim(t, lt, u):
        wt(t)
        s = math.sin(lt * 5)
        dn = max(0, math.sin(lt * 7)) * (u < .45)
        bu(T, t, lt, b, .15, .75, -.05, z=h(.15, .75) - .02 + .02 * math.sin(lt * 1.4), look=(lerp(-.4, .7, seg(u, .5, .6)), -.05), wide=.4, brow=.9, tilt=.05 * s, arms=(1.55 - .18 * dn, 1.55), blink=lt - 1.3)
        bpy.context.view_layer.update()
        e = [bpy.data.objects[n_].matrix_world.translation for n_ in ("b_hand.-1", "b_hand.1")]
        hd = next((o for o in b.children_recursive if o.name.startswith("b_head")), None) if hasattr(b, "children_recursive") else None
        JR.location = hd.matrix_world.translation if hd else (.15, .75, h(.15, .75) + 1.42)
        JR.rotation_euler = (0, .05 * s, 0)
        SH.scale = (1 + .1 * dn, 1 + .1 * dn, 1 - .15 * dn)
        k = ease(seg(u, .30, .75))
        FI.location = (lerp(1.9, .72, k), lerp(.9, .25, k), lerp(1.3, 1.02, k) + .02 * math.sin(lt * 3))
        FI.rotation_euler = (0, 0, PI + .12 * math.sin(lt * 9))
        TL.rotation_euler.z = .6 * math.sin(lt * 11)
        KY.location = FI.location + Vector((-.165, 0, -.03))
        KY.rotation_euler = (0, .25 * math.sin(lt * 5), .3)
        f = (r_[:, 0] + lt * .4) % 1
        BB.set(np.column_stack([JR.location.x + .3 * (r_[:, 1] - .5), JR.location.y - .1 + .2 * r_[:, 2], JR.location.z + .3 + .7 * f]), .005 + .010 * r_[:, 3])
        cam((lerp(-.9, .35, ease(u)), lerp(-1.75, -1.45, u), lerp(.80, 1.05, u)), (lerp(.05, .20, u), .6, lerp(.95, 1.02, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_alone(S, T):
    """He will not go down with them. The bank: the last ring on the water dies away; the groom sits alone with his suitcase at the edge, looks in, dips one toe... and turns round."""
    h = gold(33, near=6.2)
    F = X.Frog((0, 0, 0), PI, .75)
    SC = K.empty("su", (-.24, .30, h(-.24, .3)))
    K.prim("cube", "su", X.RUST(), SC, loc=(0, 0, .062), scale=(.085, .035, .058), size=2, bevel=.012)
    K.tube("su", [(-.03, 0, .118), (-.025, 0, .145), (.025, 0, .145), (.03, 0, .118)], .006, X.BRASS(), SC)
    RG = Rings(1, .118)
    A.key(.7, (0, .4, .4))

    def anim(t, lt, u):
        RG(0, .3, 2.6, seg(u, .0, .9))
        k = ease(seg(u, .46, .72))
        F.E.location = (.05, .62, max(h(.05, .62), .12))
        F.E.rotation_euler.z = lerp(PI - .15, .25, k)
        F.set(breathe=lt * 5, look=(lerp(.0, .25, k), lerp(-.25, .12, k)), lid=1 if .52 < u < .57 else 0)
        cam((lerp(1.0, -.35, ease(u)), lerp(-1.1, -.55, u), lerp(.80, .40, u)), (lerp(.05, .0, u), .8, lerp(.22, .26, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """And where will he sleep? Burghi, still dripping, a water weed over his hat, asks the frog on his flat claw, eye to eye."""
    h = gold(34, near=6.)
    b = X.burghi()
    F = X.Frog((0, 0, 0), .4, .50)
    g = mat("wdh", (.10, .30, .06), .4, coat=.6)
    n = 24
    D_ = W.Dots(n, (.70, .88, .62), .3, "dp")
    r_ = np.random.default_rng(9).random((n, 4))
    WE = K.tube("wh", [(0, 0, 0)] * 6, .020, g, None, [.4, 1.3, 1.4, 1.2, .8, .1])
    A.key(.85, (0, .3, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, .15, .55, -.30, z=h(.15, .55), look=(-.55, -.12), wide=.6, brow=.8, tilt=-.10 + .03 * s, arms=(1.95, 1.05), blink=lt - 1.)
        bpy.context.view_layer.update()
        p = claw(-1)
        F.E.location, F.E.rotation_euler.z = p + Vector((-.03, -.04, .045)), PI / 2 + .55
        F.set(breathe=lt * 5, look=(.15 * s, .12))
        top = next((o for o in bpy.data.objects if o.name.startswith("b_head")), None)
        q_ = top.matrix_world.translation if top else Vector((.15, .55, 1.45))
        A.pts(WE, [(q_.x + .10 + .26 * f + .02 * math.sin(lt * 3 + 3 * f), q_.y - .22 - .06 * f, q_.z + .36 + .16 * f - .85 * f * f) for f in np.linspace(0, 1, 6)])
        f = (r_[:, 0] + lt * 1.3) % 1
        D_.set(np.column_stack([.15 + .7 * (r_[:, 1] - .5), .35 + .3 * r_[:, 2], 1.25 - 1.2 * f * f]), .006 + .006 * r_[:, 3])
        cam((lerp(.55, -.55, ease(u)), lerp(-1.35, -1.10, u), lerp(1.35, 1.22, u)), (lerp(.02, -.06, u), .4, lerp(1.30, 1.27, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_pull(S, T):
    """Dry leaves rustle. Very near the ground: the groom scrapes a hollow with his legs, pulls a copper leaf over his back like a quilt; his nose looks out; he sighs."""
    h = X.wood("gold", None, .9, 35, trees=11, clear=2.0, near=4.4, leaves=150)
    F = X.Frog((0, .15, h(0, .15)), .35, .72)
    L_ = X.leaf(None, (0, 0, 0), .28, 1, curl=.10)
    HP = [X.leaf(None, (.42 * math.cos(a), .15 + .30 * math.sin(a), h(0, .2) + .03 + .02 * (i % 2)), .13, (0, 3, 1, 4)[i % 4], rot=(.3 * math.sin(a), -.35 * math.cos(a), a), seed=i) for i, a in enumerate(np.linspace(-.2, PI + .2, 11))]
    A.key(.65, (0, .1, .2))

    def anim(t, lt, u):
        k = ease(seg(u, .28, .58))
        w_ = math.sin(lt * 16) * (1 - seg(u, .15, .28))
        F.E.rotation_euler.z = .35 + .07 * w_
        F.E.location.z = h(0, .15) - .02 * seg(u, 0, .25)
        F.set(breathe=lt * 4, lid=lerp(0, .9, ease(seg(u, .82, .97))), look=(lerp(.4, -.1, k), lerp(.25, -.05, k)), squash=1 - .10 * k)
        L_.location = (lerp(.62, .02, k), lerp(.42, .27, k), h(0, .2) + lerp(.05, .155, k) + .22 * math.sin(PI * k) + .008 * math.sin(lt * 4))
        L_.rotation_euler = (lerp(PI - .3, PI, k), lerp(-.5, .36, k), lerp(-.8, PI / 2 + .3, k))
        for i, o in enumerate(HP):
            o.rotation_euler.z += 0
            o.location.z = h(0, .2) + .03 + .012 * abs(math.sin(lt * 9 + i)) * (u < .3)
        cam((lerp(-.75, .28, ease(u)), lerp(-1.05, -.82, u), lerp(.52, .26, u)), (lerp(.08, .0, u), .15, lerp(.16, .15, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_blanket(S, T):
    """That is no house! That is a blanket with holes! Burghi lifts the leaf against the low sun: light falls through three holes onto his face; through the largest looks one eye."""
    h = X.wood("gold", None, 1., 36, trees=12, clear=2.0, near=3.6, leaves=130)
    b = X.burghi()
    n = 26
    LF = K.empty("lf0", (0, 0, 0))
    a, c = X.LEAFC[1]
    m = K.pbr("bl_l", a, .55, coat=.25, bump=.35, bscale=18, col2=c, cscale=5, sss=.3, emit=(.6, .14, .01), es=.22)
    H = [(.03, .02, .070), (-.12, -.06, .036), (.16, .07, .030), (-.05, .10, .026)]
    N = 64
    v, f = [], []
    for j in range(N):
        f_ = j / (N - 1)
        w_ = .30 * .52 * math.sin(PI * min(1, f_ ** .8)) ** .85 + .001
        for i in range(41):
            s_ = -1 + i / 20
            v.append(((f_ - .5) * .62, .02 * math.sin(5 * f_) + .03 * abs(s_), w_ * s_))
    for j in range(N - 1):
        for i in range(40):
            q = [j * 41 + i, j * 41 + i + 1, (j + 1) * 41 + i + 1, (j + 1) * 41 + i]
            cx, cz = sum(v[x][0] for x in q) / 4, sum(v[x][2] for x in q) / 4
            if all(math.hypot(cx - hx, cz - hz) > r * (1 + .12 * math.sin(5 * math.atan2(cz - hz, cx - hx) + hx * 40)) for hx, hz, r in H):
                f.append(q)
    K.mesh("lf0", v, f, m, LF)
    K.tube("lf0", [(-.42, 0, .02), (-.31, .0, 0), (0, .01, 0), (.30, 0, 0)], .006, mat("x_ls", (.30, .16, .04), .7), LF, [1.4, 1.1, .8, .3])
    K.light("SPOT", (.2, 5.5, 2.6), 900, (1, .72, .34), .1, (0, .3, 1.3)).data.spot_size = .4
    A.key(.75, (0, .2, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 6) * .5
        k = ease(seg(u, .0, .25))
        q = ease(seg(u, .52, .68))
        bu(T, t, lt, b, .0, .45, .0, z=h(0, .45), look=(.0, lerp(.15, .0, q)), wide=.8, brow=lerp(-.7, .8, q), tilt=.05 * s, arms=(lerp(1.4, 2.1, k), lerp(1.4, 2.1, k)), blink=lt - 2.6)
        LF.location = (lerp(.02, .12, q), lerp(.12, -.10, q), lerp(1.30, 1.44, q))
        LF.rotation_euler = (.06 * s, .10 + .04 * s, .03 * s)
        LF.scale = (1.15,) * 3
        cam((lerp(.6, -.12, ease(u)), lerp(-1.6, -1.15, ease(u)), lerp(1.12, 1.40, u)), (lerp(.0, .03, u), .2, lerp(1.28, 1.40, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_cold(S, T):
    """And the cold will come in to him. Evening; from the edge of the wood a pale breath runs over the ground: moss and gold leaves turn grey-green and white behind it, until it stops before the copper leaf with the nose."""
    h = X.wood("gold", "dusk2", .8, 37, trees=12, clear=2.2, near=4., leaves=60)
    F = X.Frog((.05, .15, h(0, .15) - .01), .35, .72)
    X.leaf(None, (.06, .27, h(0, .2) + .155), .28, 1, rot=(PI, .36, PI / 2 + .3), curl=.10)
    q = random.Random(4)
    fz = K.pbr("fz", (.72, .84, .66), .4, coat=.8, emit=(.5, .8, .6), es=.10)
    N = []
    for i in range(260):
        x, y = q.uniform(-2.6, 2.4), q.uniform(-.8, 3.6)
        if math.hypot(x - .05, y - .15) < .40:
            continue
        E = K.empty("fz", (x, y, h(x, y) - .005))
        E.rotation_euler = (q.uniform(-.4, .4), q.uniform(-.4, .4), q.uniform(0, 6))
        for j in range(3):
            K.prim("cone", "fz", fz, E, loc=(.02 * math.cos(2.1 * j), .02 * math.sin(2.1 * j), .035), rot=(.5 * math.sin(2.1 * j), .5 * math.cos(2.1 * j), 0), radius1=.007, radius2=.0008, depth=q.uniform(.05, .12), vertices=5)
        N.append((E, math.hypot(x - .05, y - .15), q.uniform(.7, 1.5)))
    n = 260
    D_ = W.Dots(n, (.72, .88, .70), .35, "cw")
    r_ = np.random.default_rng(3).random((n, 5))
    CL, LL, fl = X.candlelamp((-.52, .10, h(-.5, .1)), watt=26)

    def anim(t, lt, u):
        R0 = lerp(4.2, .45, ease(seg(u, .0, .85)))
        for E, d, k in N:
            E.scale = (max(.001, k * ease(seg(d, R0, R0 + .5))),) * 3
        a = 6.28 * r_[:, 0]
        R1 = R0 + .7 * r_[:, 1]
        D_.set(np.column_stack([.05 + R1 * np.cos(a + .3 * lt), .15 + R1 * np.sin(a + .3 * lt), .04 + .35 * r_[:, 2] + .06 * np.sin(5 * lt + 9 * r_[:, 3])]), .003 + .007 * r_[:, 4])
        F.set(breathe=lt * 6, lid=.35, look=(-.15, .05))
        LL.data.energy = lerp(26, 11, u) * (1 + .15 * math.sin(lt * 19))
        cam((lerp(1.1, -.15, ease(u)), lerp(-1.6, -1.0, u), lerp(1.0, .40, ease(u))), (lerp(.0, .02, u), lerp(.9, .25, u), lerp(.22, .19, u)), 23, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_sock(S, T):
    """I will give him my sock! Burghi pulls at the foot of his wheel: a striped wool sock grows longer and longer, taller than himself; he stuffs the frog into it: from the end look two eyes."""
    h = X.wood("gold", "dusk2", 1., 38, trees=12, clear=2., near=3.6, leaves=110)
    b = X.burghi()
    F = X.Frog((0, 0, 0), 0, .50)
    w1, w2 = mat("sk1", (.62, .28, .04), .95, bump=1.6, bscale=90), mat("sk2", (.06, .24, .13), .95, bump=1.6, bscale=90)
    n = 16
    P = [K.prim("torus", "sk", w1 if i % 2 else w2, None, major_radius=.085, minor_radius=.046, major_segments=40) for i in range(n)]
    A.key(.95, (0, .2, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        s = math.sin(lt * 9) * (1 - seg(u, .5, .6))
        bu(T, t, lt, b, .30, .55, -.15, z=h(.3, .55), look=(-.45, lerp(-.55, .05, k)), wide=.6, brow=.9, tilt=.05 * s, arms=(lerp(.7, 2.0, k), 1.35 + .1 * s), blink=lt - 1.9)
        bpy.context.view_layer.update()
        top = claw(-1) + Vector((-.05, -.08, -.05))
        L_ = lerp(.16, 1.0, k)
        for i, o in enumerate(P):
            f = i / (n - 1)
            z_ = top.z - L_ * f
            foot = seg(f, .74, 1)
            o.location = (top.x + .02 * math.sin(lt * 3 + 3 * f) - .24 * foot ** 1.4, top.y, z_ + .16 * foot ** 1.4 * k)
            o.rotation_euler = (0, 1.1 * foot, 0)
            o.scale = (1.25 if i == 0 else 1, 1.25 if i == 0 else 1, 1)
        F.E.location = top + Vector((0, 0, lerp(-.30, -.06, ease(seg(u, .55, .70)))))
        F.E.rotation_euler = (-.75, 0, .1)
        F.set(breathe=lt * 6, look=(.2 * math.sin(lt * 2.5), .5), lid=1 if .80 < u < .84 else 0)
        for o in F.E.children_recursive:
            if u < .55 and o.type in ("MESH", "CURVE"):
                pass
        cam((lerp(-.85, .10, ease(u)), lerp(-1.85, -1.45, u), lerp(.75, 1.25, u)), (lerp(.02, .02, u), .3, lerp(.88, 1.22, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_let(S, T):
    """Let him. He knows what he does. The groom wriggles out of the sock, hops back under his leaf; Ziad leads Burghi away by the shoulder, the lantern makes the two small between the birches; first flakes."""
    h = X.wood("gold", "dusk2", .8, 39, trees=14, clear=1.6, near=3., leaves=110)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    F = X.Frog((0, 0, 0), .2, .62)
    X.leaf(None, (.10, -.36, h(.1, -.4) + .135), .25, 1, rot=(PI, .36, PI / 2 + .2), curl=.10)
    w1, w2 = mat("sk1", (.62, .28, .04), .95, bump=1.6, bscale=90), mat("sk2", (.06, .24, .13), .95, bump=1.6, bscale=90)
    for i in range(10):
        K.prim("torus", "sk", w1 if i % 2 else w2, None, loc=(-.95 + .075 * i, -.35 + .05 * math.sin(i * .6), h(-.6, -.3) + .055), rot=(0, PI / 2, .3 * math.cos(i * .6)), major_radius=.075, minor_radius=.044, major_segments=36)
    CL, LL, fl = X.candlelamp(watt=60)
    SN = X.Fall(140, ((-3, 3), (-1.2, 5), 3.4), seed=4)
    A.key(.45, (0, .8, .9))

    def anim(t, lt, u):
        SN(t, seg(u, .2, .7), .3)
        a = seg(u, .04, .42) * 2
        j = a % 1 if a < 2 else 1
        F.E.location = (lerp(-.42, .08, (int(min(a, 1.99)) + ease(j)) / 2 if a < 2 else 1), lerp(-.36, -.50, a / 2), h(0, -.4) + .16 * math.sin(PI * j) * (0 < a < 2))
        F.E.rotation_euler.z = lerp(1.2, .2, seg(u, .30, .48))
        F.set(leap=.5 * math.sin(PI * j) * (0 < a < 2), breathe=lt * 4, lid=ease(seg(u, .7, .9)))
        y = lerp(1.0, 2.5, u)
        g = math.sin(lt * 5)
        bu(T, t, lt, b, .55, y + .1, PI - .25 + .9 * math.sin(PI * seg(u, .45, .85)), z=h(.55, y), look=(-.4, -.3), wide=.3, brow=.9, tilt=.05 * g, arms=(.9, 1.0), blink=lt - 1.)
        z.location, z.rotation_euler = (-.10, y, h(-.1, y) + .012 * abs(g)), (0, 0, PI - .1 + .02 * g)
        zi(T, t, z, (-.34, -.20, 1.16, 0, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.10, pitch=.05, brows=.4, blink=9)
        bpy.context.view_layer.update()
        CL.location = z.matrix_world @ Vector((-.36, -.16, .56))
        cam((lerp(-.65, .25, ease(u)), lerp(-1.9, -1.65, u), lerp(.42, .34, u)), (lerp(-.10, .12, u), .4, lerp(.55, .52, u)), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim
