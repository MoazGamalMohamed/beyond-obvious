"""FILM 23, scene 4: the touch of ice (the first night of frost, seen from a hand's breadth).

Lines: 0 Z look. A needle of ice... touches his skin | 1 B away from him, needle! | 2 Z do not stop it! This is the signal | 3 B which signal? (alarm) | 4 Z this is the brain shouting: winter is here! Liver, start work! |
5 B and did the liver hear? | 6 Z at once. But the ice is faster. It starts with the limbs... then the eyes | 7 B his eyes are white! Ziad, he does not see me! | 8 Z and his skin has become hard as wood | 9 Z come. We need to see what happens inside him | 10 B inside the groom?! That is not on my list!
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
SOURCES = [(0, 0, "Forest Society"), (2, 2, "Forest Society"), (4, 4, "National Park Service"), (6, 6, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .42
    m4 = w(4) + (e(4) - w(4)) * .52
    m6 = w(6) + (e(6) - w(6)) * .32
    n6 = w(6) + (e(6) - w(6)) * .70
    return [dict(t0=0, f=live(s_creep)), dict(t0=m0, f=live(s_needle)), dict(t0=w(1) - .3, f=live(s_away)), dict(t0=w(2) - .3, f=live(s_sign)), dict(t0=w(3) - .3, f=live(s_which)), dict(t0=e(3) + .1, f=live(s_alarm)), dict(t0=w(4) - .2, f=live(s_brain)), dict(t0=m4, f=live(s_wire)),
            dict(t0=w(5) - .3, f=live(s_ear)), dict(t0=w(6) - .3, f=live(s_run)), dict(t0=m6, f=live(s_toes)), dict(t0=n6, f=live(s_eyes)), dict(t0=w(7) - .3, f=live(s_white)), dict(t0=w(8) - .3, f=live(s_wood)), dict(t0=w(9) - .3, f=live(s_small)), dict(t0=w(10) - .3, f=live(s_inside))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def frost(seed, k=.8, trees=11, leaves=80, near=4.2):
    return X.wood("gold", "wnight", k, seed, trees=trees, clear=2.2, near=near, leaves=leaves)


def crystal(par, l, m, seed=0, d=0):
    """A fern of ice in the plane x-z, stem along +x."""
    K.tube("cy", [(0, 0, 0), (l, 0, 0)], l * .022, m, par, [1.2, .15])
    for i in range(1, 8):
        f = i / 8.5
        b = l * .42 * (1 - f) ** .8 * (.8 + .3 * math.sin(i * 2 + seed))
        for q in (-1, 1):
            K.tube("cy", [(l * f, 0, 0), (l * f + b * .55, 0, q * b * .83)], l * .013, m, par, [1.1, .15])
            for g in (.4, .7):
                c = b * .32 * (1.2 - g)
                p = (l * f + b * .55 * g, 0, q * b * .83 * g)
                K.tube("cy", [p, (p[0] + c, 0, p[2])], l * .008, m, par, [1, .2])


ICM = lambda: K.pbr("icm", (.62, .84, .66), .06, coat=1., emit=(.40, .80, .55), es=.30)


def s_creep(S, T):
    """Silence. A gold leaf at night, huge: from its edge ferns of ice grow over the veins, branch, branch again, meet; the lantern far behind makes them glitter; the camera runs with the front."""
    K.world((.02, .05, .045), .8)
    A.air("wnight", .7)
    m = K.pbr("bl", (.52, .22, .025), .6, coat=.3, bump=.6, bscale=5, col2=(.30, .10, .012), cscale=2)
    h = lambda x, y: .05 * math.sin(x * 1.1) + .04 * K.fbm(x, y, 2, 4) + .035 * abs(math.sin(4.2 * (y - .55 * abs(x)))) ** .5
    K.terrain("lf", m, (7, 5), 240, h, None)
    K.tube("vn", [(x, 0, h(x, 0) + .02) for x in np.linspace(-3.5, 3.5, 40)], .024, mat("vn", (.62, .34, .07), .6), None)
    for i in range(-7, 8):
        for q in (-1, 1):
            K.tube("vn", [(i * .45 + .5 * f, q * 1.9 * f, h(i * .45 + .5 * f, q * 1.9 * f) + .012) for f in np.linspace(0, 1, 14)], .010, mat("vn", (.62, .34, .07), .6), None, [1.2, .5])
    ic = ICM()
    q = random.Random(5)
    C_ = []
    for i in range(120):
        x, y = -2.9 + 5.6 * ((i * .618) % 1), q.uniform(-1.3, 1.6)
        E = K.empty("cr", (x, y, h(x, y) + .02))
        E.rotation_euler = (PI / 2 + q.uniform(-.25, .25), 0, q.uniform(-.9, .9))
        crystal(E, q.uniform(.45, .85), ic, i)
        for f in range(3):
            K.prim("cone", "cy", ic, E, loc=(.05 * f, .05, 0), rot=(-PI / 2, .3 * f, 0), radius1=.018, radius2=.001, depth=q.uniform(.1, .26), vertices=6)
        C_.append((E, x, q.uniform(.8, 1.2)))
    K.light("SPOT", (3.5, 4.5, 2.2), 700, (1, .66, .28), .15, (0, 0, 0)).data.spot_size = .9
    K.light("SPOT", (-3., -2.5, 3.2), 240, (.55, 1, .78), .4, (0, 0, 0))

    def anim(t, lt, u):
        x0 = lerp(-2.6, 2.2, u)
        for E, x, k in C_:
            f = ease(seg(x0 - x, -.1, 1.0)) * k
            E.scale = (max(.002, f), max(.002, f ** .6), max(.002, f ** 1.5))
        cam((lerp(-2.3, 1.0, u), lerp(-1.5, -1.15, u), lerp(.62, .40, u)), (lerp(-1.5, 1.7, u), .15, .06), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_needle(S, T):
    """A needle of ice touches his skin. The flank of the frog, a slow breathing hill; a bright needle grows out of the dark toward it, trembles, a hair's breadth away... touches: a white star opens on the skin."""
    h = frost(41, .55, leaves=60)
    F = X.Frog((0, .10, h(0, .1)), 1.0, 1.1)
    ic = ICM()
    E = K.empty("nd", (0, 0, 0))
    K.prim("cone", "nd", ic, E, loc=(-.20, 0, 0), rot=(0, PI / 2, 0), radius1=.013, radius2=.0006, depth=.40, vertices=6)
    for i in range(7):
        for q in (-1, 1):
            K.tube("nd", [(-.36 + .045 * i, 0, 0), (-.33 + .045 * i, q * .01, q * .045 * (1 - i / 8))], .0025, ic, E, [1, .1])
    ST = K.empty("st", (0, 0, 0))
    for i in range(9):
        e = K.empty("st", (0, 0, 0), ST)
        e.rotation_euler = (0, 0, i * 2 * PI / 9)
        g = K.empty("st", (0, 0, 0), e)
        g.rotation_euler = (PI / 2, 0, 0)
        crystal(g, .070, ic, i)
    L_ = K.light("POINT", (0, 0, 0), 0, (.5, 1, .72), .02)
    A.key(.65, (0, 0, .2), warm=(1, .72, .40), cool=(.35, 1, .75))

    def anim(t, lt, u):
        F.set(breathe=lt * 3.2, lid=.3, look=(.1, -.05))
        bpy.context.view_layer.update()
        p = F.I.matrix_world @ Vector((-.06, .142, .150))
        k = ease(seg(u, .0, .52))
        E.location = p + Vector((lerp(-.42, -.004, k), lerp(-.16, 0, k), lerp(.02, .0, k) + .002 * math.sin(lt * 31) * (u < .5)))
        E.rotation_euler = (.6, 0, .36)
        f = ease(seg(u, .55, .95))
        ST.location = p + Vector((0, -.004, 0))
        ST.rotation_euler = (PI / 2 + .15, 0, -.35)
        ST.scale = (max(.001, f),) * 3
        L_.location, L_.data.energy = p + Vector((-.05, -.12, .03)), 1.4 * math.exp(-5 * max(0, u - .55)) * (u > .55) + .15
        cam((lerp(-.75, -.32, ease(u)), lerp(-1.0, -.72, ease(u)), lerp(.42, .30, u)), (lerp(-.06, .0, u), .05, lerp(.18, .19, u)), 33, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_away(S, T):
    """Away from him, needle! Burghi flat on his belly, huge face over the leaf, blows at the needle with bellows made of his hat; the ferns only grow round his nose."""
    h = frost(42, .8)
    F = X.Frog((-.38, -.12, h(-.4, -.1)), .7, .55)
    b = X.burghi(hat=False)
    HT = K.empty("ht", (0, 0, 0))
    fe = mat("x_hat2", (.055, .034, .022), .7, bump=.25, bscale=70)
    V.lathe("ht", [(0, .24), (.17, .24), (.185, .20), (.165, .02), (.27, .0), (.28, .012), (.17, .03)], fe, HT, n=60)
    ic = ICM()
    C_ = []
    for i in range(12):
        a = -2.7 + i * .42
        E = K.empty("cr", (-.36 + .42 * math.cos(a), -.12 + .30 * math.sin(a), h(-.4, 0) + .02))
        E.rotation_euler = (.25, -.5, a)
        crystal(E, .22, ic, i)
        C_.append(E)
    CL, LL, fl = X.candlelamp((-.95, .15, h(-.9, .1)), watt=32)
    A.key(.7, (0, .1, .6), cool=(.4, 1, .8))

    def anim(t, lt, u):
        s = math.sin(lt * 8)
        F.set(breathe=lt * 4, lid=.4, ice=.12)
        for i, E in enumerate(C_):
            E.scale = (lerp(.45, 1.1, ease(seg(u, .05 * i, .4 + .05 * i))),) * 3
        bu(T, t, lt, b, .42, .30, -.55, z=h(.4, .3) - .60, look=(-.6, -.42), wide=.9, brow=-.7, tilt=-.16 + .04 * s, arms=(1.6 + .15 * s, 1.75), blink=lt - 1.3)
        bpy.context.view_layer.update()
        HT.location = claw(-1) + Vector((-.06, -.04, .02))
        HT.rotation_euler = (.2, -1.9 + .30 * s, 0)
        HT.scale = (1, 1, 1 - .25 * max(0, s))
        cam((lerp(-1.1, -.25, ease(u)), lerp(-1.75, -1.45, u), lerp(.50, .62, u)), (lerp(-.05, .05, u), .1, lerp(.42, .50, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_sign(S, T):
    """Do not stop it! This is the signal. Ziad lies on the ground too, catches the claw, holds the lantern so that the light runs through the ice ferns: every one points to the frog."""
    h = frost(43, .75)
    F = X.Frog((.0, -.30, h(0, -.3)), .2, .60)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    ic = ICM()
    for i in range(16):
        a = PI * .02 + i * 2 * PI / 16
        r = .62 + .10 * math.sin(i * 2.3)
        E = K.empty("cr", (r * math.cos(a), -.30 + .7 * r * math.sin(a), h(0, -.3) + .02))
        E.rotation_euler = (PI / 2 - .4, 0, a + PI)
        crystal(E, .30, ic, i)
    CL, LL, fl = X.candlelamp(watt=30)
    A.key(.75, (0, .1, .8), cool=(.4, 1, .8))

    def anim(t, lt, u):
        g = math.sin(lt * 1.8)
        F.set(breathe=lt * 3, lid=.5, ice=.2)
        q = ease(seg(u, .05, .3))
        z.location, z.rotation_euler = (-.55, .55, h(-.5, .5) - .68), (.22, 0, .45)
        zi(T, t, z, (lerp(.30, .44, q), -.42, lerp(1.1, 1.24, q), .2, .3), (-.30, -.46, 1.14 + .01 * g, .0, .1), 1, yaw=-.15, pitch=.18, brows=.8, blink=lt - 1.4)
        bpy.context.view_layer.update()
        CL.location = z.matrix_world @ Vector((-.31, -.50, .74))
        CL.rotation_euler = (0, .08 * g, 0)
        bu(T, t, lt, b, .55, .50, -.45, z=h(.5, .5) - .62, look=(-.45, lerp(-.5, -.15, q)), wide=.7, brow=.9, tilt=.10, arms=(1.65, 1.1), blink=lt - 1.)
        cam((lerp(.85, -.20, ease(u)), lerp(-2.0, -1.65, u), lerp(.90, .72, u)), (lerp(.0, .0, u), .2, lerp(.45, .47, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_which(S, T):
    """Which signal? From under the leaf: Burghi's face comes upside down over the copper edge, the hat falls off; the frog in front opens one eye."""
    h = frost(44, .75)
    F = X.Frog((-.17, -.10, h(-.2, -.1)), .5, .62)
    b = X.burghi(hat=False)
    L_ = X.leaf(None, (0, .0, .74), .62, 1, rot=(.12, .05, .2), curl=.12)
    HT = K.empty("ht", (0, 0, 0))
    fe = mat("x_hat2", (.055, .034, .022), .7, bump=.25, bscale=70)
    V.lathe("ht", [(0, .24), (.17, .24), (.185, .20), (.165, .02), (.27, .0), (.28, .012), (.17, .03)], fe, HT, n=60).scale = (.8,) * 3
    CL, LL, fl = X.candlelamp((-.70, .25, h(-.7, .25)), watt=26)
    A.key(.8, (0, 0, .4), cool=(.4, 1, .8))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .28))
        F.set(breathe=lt * 3, ice=.25, lid=lerp(.95, .35, ease(seg(u, .5, .6))), look=(-.3 * seg(u, .5, .6), .15))
        bu(T, t, lt, b, .22, .18, 0, z=lerp(2.55, 2.02, k), look=(-.25, .25), wide=.9, brow=.9, arms=(1.2, 1.2), blink=lt - 1.2)
        b.rotation_euler.y = PI + .10 * math.sin(lt * 2.4) * math.exp(-lt)
        f = seg(u, .30, .55)
        HT.location = (.40, .02, max(h(.4, 0) + .02, .75 - .72 * f * f + .0))
        HT.rotation_euler = (0, .25 * (1 - f), lt)
        HT.hide_render = u < .30
        for o in HT.children:
            o.hide_render = u < .30
        cam((lerp(-.65, .20, ease(u)), lerp(-1.35, -1.10, u), lerp(.26, .36, u)), (lerp(.0, .05, u), .0, lerp(.36, .38, u)), 25, roll=lerp(-.10, .10, u))
        return {}
    return anim


class Glass:
    """The frog in the dark, its skin like dark glass; inside: a brain (amber bell tower), a nerve cable, a liver (brown-red), a heart."""

    def __init__(self, s=1.6, a=.36):
        K.world((.006, .016, .014), .8)
        H_.gradient((0, 18, 1), (60, 34), [(0, (.004, .012, .010)), (.5, (.010, .050, .040)), (1, (.004, .018, .016))], .7)
        F = self.F = X.Frog((0, .2, 0), .72, s, bow=True)
        for m in {s.material for o in F.E.children_recursive for s in o.material_slots if s.material and not any(k in s.material.name for k in ("x_ey", "x_gl"))}:
            p = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs
            p["Alpha"].default_value = a
            p["Emission Strength"].default_value = 0
            p["Subsurface Weight"].default_value = 0
        I_ = F.I
        am = lambda n, c, e, k: K.pbr(n, c, .35, coat=.6, emit=e, es=k)
        self.mb = am("g_br", (.50, .22, .04), (1, .50, .06), .1)
        self.ml = am("g_lv", (.26, .06, .015), (1, .30, .03), .03)
        self.mh = am("g_ht", (.34, .035, .012), (1, .12, .01), .12)
        self.mn = am("g_nv", (.40, .34, .10), (.9, .70, .12), .15)
        for q in (-1, 1):
            K.prim("uv_sphere", "gb", self.mb, I_, loc=(.195, q * .022, .222), scale=(.038, .021, .024), segments=30, ring_count=20)
            K.prim("uv_sphere", "gb", self.mb, I_, loc=(.150, q * .020, .222), scale=(.022, .020, .020), segments=26, ring_count=18)
        self.P = [Vector((.13, 0, .215)), Vector((.05, 0, .185)), Vector((-.03, .01, .165)), Vector((-.02, .03, .125)), Vector((.02, .035, .100))]
        K.tube("gb", self.P, .006, self.mn, I_)
        K.tube("gb", [(.05, 0, .185), (-.10, 0, .150), (-.21, 0, .095)], .005, self.mn, I_)
        for q in (-1, 1):
            K.tube("gb", [(-.15, 0, .128), (-.12, q * .12, .10), (-.19, q * .15, .04)], .003, self.mn, I_)
            K.tube("gb", [(.06, 0, .185), (.10, q * .09, .10), (.15, q * .13, .02)], .003, self.mn, I_)
        for q, r in ((-1, .052), (1, .046)):
            K.prim("uv_sphere", "gb", self.ml, I_, loc=(.015, q * .036, .085), rot=(0, .2, q * .3), scale=(r * 1.25, r * .85, r * .60), segments=34, ring_count=22)
        self.HT = K.prim("uv_sphere", "gb", self.mh, I_, loc=(.105, 0, .100), scale=(.026, .024, .030), segments=30, ring_count=20)
        self.S = [K.prim("uv_sphere", "gb", am("g_sp", (.9, .5, .1), (1, .55, .08), 1.), I_, radius=.011, segments=16, ring_count=10) for _ in range(6)]
        self.L = K.light("POINT", (.03, 0, .15), 0, (1, .50, .12), .05, None, I_)
        K.light("AREA", (-2.6, -1.6, 2.2), 130, (.40, 1, .72), 1.4, (0, .2, .3)).visible_glossy = False
        K.light("AREA", (2.4, 2.0, 2.6), 210, (1, .72, .38), 1.2, (0, .2, .3)).visible_glossy = False
        K.prim("cylinder", "fl", K.pbr("gfl", (.012, .035, .030), .12, coat=1.), None, loc=(0, 0, -.03), radius=9, depth=.05, vertices=80)

    def at(self, f):
        x = max(0, min(.9999, f)) * (len(self.P) - 1)
        return self.P[int(x)].lerp(self.P[int(x) + 1], x % 1)

    @staticmethod
    def es(m, k):
        next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = k


def s_alarm(S, T):
    """An alarm bell. The night goes dark, only the frog glows: its skin turns to dark glass; from the white star on its flank a red-orange light runs up to the head, flashes, and out through the whole body."""
    G = Glass()
    ic = ICM()
    ST = K.empty("st", (-.06, .150, .15), G.F.I)
    ST.rotation_euler = (-.2, 0, 0)
    for i in range(9):
        e = K.empty("st", (0, 0, 0), ST)
        e.rotation_euler = (0, i * 2 * PI / 9, 0)
        crystal(e, .060, ic, i)

    def anim(t, lt, u):
        p = .5 + .5 * math.sin(lt * 11)
        a = ease(seg(u, .05, .35))
        G.F.set(breathe=lt * 3)
        G.es(G.mb, .1 + 1.0 * p * seg(u, .33, .40))
        G.es(G.mn, .15 + .7 * seg(u, .1, .5))
        G.es(G.ml, .03)
        for i, o in enumerate(G.S):
            f = a - .06 * i
            o.location = Vector((-.06, .13, .15)).lerp(Vector((.15, 0, .222)), max(0, f)) if u < .42 else G.at(((lt * 1.4 + i / 6) % 1) * .4)
            o.scale = (1 - .12 * i,) * 3
        G.L.data.energy = 5 * p * seg(u, .33, .4) + 1.2 * a
        cam((lerp(-1.5, -.35, ease(u)), lerp(-1.7, -1.35, u), lerp(.95, .72, u)), (lerp(-.05, .0, u), .15, lerp(.24, .28, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_brain(S, T):
    """This is the brain shouting: winter is here! In the head: a round room under a dome of amber folds; a small brass bell master with a cap, all mouth, pulls the rope of a huge bell and shouts into a horn."""
    K.world((.05, .035, .012), .8)
    m = K.pbr("dm", (.40, .19, .045), .5, coat=.4, bump=.4, bscale=2, sss=.1, col2=(.28, .11, .025), cscale=1.5)
    n, k_ = 120, 40
    v = []
    for i in range(n):
        for j in range(k_):
            a, th = 2 * PI * i / n, 1.60 * j / (k_ - 1)
            r = 3.0 + .20 * math.sin(9 * a + 5 * math.sin(3 * th + a)) * math.cos(th) + .12 * math.sin(14 * th + 3 * math.sin(4 * a))
            v.append((r * math.cos(th) * math.cos(a), 1.2 + r * math.cos(th) * math.sin(a), -.1 + r * math.sin(th)))
    f = [(i * k_ + j, ((i + 1) % n) * k_ + j, ((i + 1) % n) * k_ + j + 1, i * k_ + j + 1) for i in range(n) for j in range(k_ - 1) if not (math.sin(2 * PI * (i + .5) / n) < -.50)]
    K.mesh("dm", v, f, m, None)
    K.prim("cylinder", "dm", K.pbr("dfl", (.10, .15, .09), .25, coat=.8, bump=.2, bscale=5), None, loc=(0, 1.2, -.06), radius=3.3, depth=.1, vertices=80)
    BE = K.empty("be", (.45, .9, 2.35))
    V.lathe("be", [(0, .0), (.10, -.01), (.20, -.10), (.25, -.32), (.30, -.52), (.42, -.64), (.41, -.66), (.27, -.52), (.20, -.3)], X.BRASS(), BE, n=80)
    CP = K.empty("cp", (0, 0, -.1), BE)
    K.tube("be", [(0, 0, 0), (0, 0, -.52)], .014, X.RUST(), CP)
    K.prim("uv_sphere", "be", X.RUST(), CP, loc=(0, 0, -.56), radius=.065, segments=26, ring_count=18)
    K.tube("be", [(.45, .9, 2.35), (.45, .9, 3.4)], .03, X.WALN(), None)
    # the bell master: an amber drop on two boots
    E = K.empty("bm", (0, .55, 0))
    am = K.pbr("bm_m", (.78, .44, .07), .25, coat=1., sss=.15, emit=(1, .5, .06), es=.10)
    V.lathe("bm", [(0, .16), (.16, .18), (.255, .32), (.27, .50), (.22, .68), (.11, .80), (0, .84)], am, E, n=70)
    for q in (-1, 1):
        K.prim("uv_sphere", "bm", X.INK(), E, loc=(q * .09, .02, .055), scale=(.075, .11, .06), segments=30, ring_count=18)
        K.tube("bm", [(q * .09, 0, .08), (q * .09, 0, .24)], .025, X.INK(), E)
        K.prim("uv_sphere", "bm", X.CREAM(), E, loc=(q * .085, -.205, .58), scale=(.062, .035, .072), segments=30, ring_count=20)
        K.prim("uv_sphere", "bm", X.INK(), E, loc=(q * .078, -.240, .575), scale=(.024, .012, .030), segments=20, ring_count=14)
    MO = K.prim("uv_sphere", "bm", mat("bm_o", (.16, .03, .012), .5), E, loc=(0, -.235, .40), scale=(.10, .045, .07), segments=36, ring_count=22)
    K.prim("cylinder", "bm", X.RUST(), E, loc=(0, 0, .82), radius=.13, depth=.07, vertices=50, bevel=.015)
    K.prim("uv_sphere", "bm", X.BRASS(), E, loc=(0, -.13, .83), radius=.028, segments=18, ring_count=12)
    AR = [K.tube("bm", [(0, 0, 0)] * 4, .030, am, None) for _ in range(2)]
    RP = K.tube("rp", [(0, 0, 0), (0, 0, 1)], .014, mat("rp", (.44, .32, .13), .9), None)
    HN = K.empty("hn", (-.62, .25, .50))
    K.tube("hn", [(.20, .06, -.04), (.05, .02, 0), (-.15, -.02, .02)], .035, X.BRASS(), HN, [.6, .8, 1.2])
    V.lathe("hn", [(.035, 0), (.05, .10), (.09, .20), (.20, .30), (.19, .305), (.07, .2)], X.BRASS(), HN, n=60).rotation_euler = (.1, -PI / 2, 0)
    K.tube("hn", [(-.62, .25, 0), (-.62, .25, .48)], .02, X.WALN(), None)
    n_ = 90
    D_ = W.Dots(n_, (1, .52, .08), .9, "sp")
    r_ = np.random.default_rng(1).random((n_, 4))
    LR = K.light("POINT", (.45, .2, 1.9), 0, (1, .36, .06), .15)
    A.key(.72, (0, .4, .8), cool=(.45, 1, .65))

    def anim(t, lt, u):
        s = math.sin(lt * 7.5)
        BE.rotation_euler.y = .38 * s
        CP.rotation_euler.y = -.75 * s
        sh = abs(math.sin(lt * 9))
        MO.scale = (.10 + .02 * sh, .045, .035 + .065 * sh)
        E.location = (.02, .55, .05 * max(0, s))
        E.rotation_euler = (0, .10 * s, .25)
        E.scale = (1 + .03 * s, 1 + .03 * s, 1 - .04 * s)
        hz = 1.05 + .16 * s
        A.pts(RP, [(.45 + .15 * s, .85, 1.75), (.34, .40, hz)])
        A.pts(AR[0], [(.24, .50, .55), (.33, .42, .70), (.35, .38, .88), (.34, .39, hz)])
        A.pts(AR[1], [(-.22, .48, .52), (-.32, .36, .44), (-.36, .30, .46), (-.42, .27, .47)])
        f = (r_[:, 0] + lt * .9) % 1
        D_.set(np.column_stack([-.95 - 2.2 * f, .25 + 1.1 * f * (r_[:, 1] - .5), .52 + 1.1 * f * (r_[:, 2] - .5)]), (.006 + .012 * r_[:, 3]) * (1 - f))
        LR.data.energy = 34 * max(0, s) ** 2
        cam((lerp(.75, -.35, ease(u)), lerp(-1.9, -1.55, u), lerp(.60, .90, u)), (lerp(.10, .06, u), .6, lerp(1.12, 1.06, u)), 20, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_wire(S, T):
    """O liver, start work! The shout as a glowing pearl races down the nerve cable through the glass body; at its end the brown liver: lamp after lamp goes on in it, like a factory at night."""
    G = Glass(1.6, .30)
    W_ = []
    q = random.Random(2)
    for i in range(34):
        a, b_ = q.uniform(0, 6.28), q.uniform(-.8, 1.1)
        s = -1 if i % 2 else 1
        r = .052 if s < 0 else .046
        m = K.pbr("lw%d" % i, (.3, .1, .01), .4, emit=(1, .56, .10), es=0)
        o = K.prim("uv_sphere", "gb", m, G.F.I, loc=(.015 + r * 1.27 * math.cos(a) * math.cos(b_), s * .036 + r * .87 * math.sin(a) * math.cos(b_), .085 + r * .62 * math.sin(b_)), radius=.0042, segments=12, ring_count=8)
        W_.append((m, q.random()))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        G.F.set(breathe=lt * 3)
        G.es(G.mb, .7)
        G.es(G.mn, .4)
        G.es(G.ml, .03 + .30 * seg(u, .6, .95))
        for i, o in enumerate(G.S):
            o.location = G.at(k - .05 * i)
            o.scale = ((1.3 - .16 * i) * (1 if u < .6 else .01),) * 3
        for m, r in W_:
            G.es(m, 1.3 * (seg(u, .55, .95) > r))
        G.L.location = G.at(k)
        G.L.data.energy = lerp(1.2, 2.6, seg(u, .55, .9))
        bpy.context.view_layer.update()
        p = G.F.I.matrix_world @ G.at(k)
        c = G.F.I.matrix_world @ Vector((.015, 0, .10))
        q_ = p.lerp(c, ease(seg(u, .5, .9)))
        cam((q_.x + lerp(-.55, .10, ease(u)), q_.y - lerp(1.05, .85, u), q_.z + lerp(.38, .16, u)), (q_.x, q_.y, q_.z), 33, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_ear(S, T):
    """And did the liver hear? Burghi with one ear on the leaf roof, a snail shell as an ear trumpet, one finger... one claw up: psst. Round the leaf the grass is already white."""
    h = frost(46, .8)
    F = X.Frog((-.30, -.20, h(-.3, -.2)), .4, .62)
    X.leaf(None, (-.27, -.08, h(-.3, -.1) + .14), .25, 1, rot=(PI, .36, PI / 2 + .3), curl=.10)
    b = X.burghi()
    ic = ICM()
    for i in range(20):
        q = random.Random(i)
        a = i * .314
        E = K.empty("cr", (-.3 + .75 * math.cos(a) * q.uniform(.7, 1.3), -.1 + .55 * math.sin(a) * q.uniform(.7, 1.3), h(-.3, 0) + .01))
        E.rotation_euler = (q.uniform(-.3, .3), -PI / 2 + q.uniform(-.5, .5), a)
        crystal(E, q.uniform(.12, .24), ic, i)
    HN = K.empty("eh", (0, 0, 0))
    V.lathe("eh", [(.018, 0), (.025, .10), (.05, .20), (.12, .30), (.115, .305), (.04, .2)], X.BRASS(), HN, n=50)
    CL, LL, fl = X.candlelamp((.62, -.25, h(.6, -.2)), watt=26)
    A.key(.7, (0, .1, .5), cool=(.4, 1, .8))

    def anim(t, lt, u):
        g = math.sin(lt * 2)
        F.set(breathe=lt * 3, ice=.35, lid=.8)
        bu(T, t, lt, b, .30, .40, -.25, z=h(.3, .4) - .55, look=(-.4, .20), wide=lerp(.2, .8, seg(u, .4, .5)), brow=.8, tilt=-.42 + .02 * g, arms=(1.15, 2.15 + .05 * g), blink=lt - .9)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_head"].matrix_world.translation
        p0, p1 = Vector((-.26, -.05, h(-.3, 0) + .30)), Vector((hd.x - .33, hd.y - .02, hd.z - .10))
        HN.location = p1
        HN.rotation_euler = (p0 - p1).to_track_quat("Z", "Y").to_euler()
        HN.scale = (1, 1, max(.3, (p0 - p1).length / .31))
        cam((lerp(.75, -.35, ease(u)), lerp(-1.75, -1.45, u), lerp(.46, .60, u)), (lerp(.05, .0, u), .1, lerp(.42, .46, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_run(S, T):
    """At once. But the ice is faster. A race seen from above in the glass body: amber light spreads from the liver, white ice from the skin; the ice is ahead."""
    G = Glass(1.6, .28)
    n = 900
    r_ = np.random.default_rng(8)
    P = np.column_stack([r_.uniform(-.25, .20, n), r_.uniform(-.13, .13, n), r_.uniform(.05, .22, n)])
    ok = ((P[:, 0] + .02) / .235) ** 2 + (P[:, 1] / .13) ** 2 + ((P[:, 2] - .135) / .11) ** 2 < 1
    P = P[ok]
    ed = np.sqrt(((P[:, 0] + .02) / .235) ** 2 + (P[:, 1] / .13) ** 2 + ((P[:, 2] - .135) / .11) ** 2)
    dl = np.linalg.norm(P - np.array([.015, 0, .09]), axis=1)
    A1, A2 = W.Dots(len(P), (1, .50, .06), .9, "am"), W.Dots(len(P), (.70, .95, .76), .7, "ic")
    k_ = r_.random(len(P))

    def anim(t, lt, u):
        G.F.set(breathe=lt * 2, ice=0)
        G.es(G.mb, .5)
        G.es(G.ml, .5)
        for o in G.S:
            o.scale = (.01,) * 3
        G.L.data.energy = 2
        bpy.context.view_layer.update()
        M_ = np.array(G.F.I.matrix_world)
        Q_ = P @ M_[:3, :3].T + M_[:3, 3]
        ice = ed > 1.02 - .52 * ease(u)
        am = (dl < .03 + .085 * ease(u)) & ~ice
        tw = 1 + .3 * np.sin(lt * 6 + 9 * k_)
        A1.set(Q_, np.where(am, .0060 * tw, 1e-6))
        A2.set(Q_, np.where(ice, .0050 + .004 * k_, 1e-6))
        cam((lerp(-.9, .35, ease(u)), lerp(-1.35, -1.15, u), lerp(1.55, 1.15, u)), (lerp(-.02, .02, u), .15, .24), 29, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_toes(S, T):
    """It starts with the limbs. Very near: four small fingers on a gold leaf; from the tips white runs up, needles stand up on them, the leaf grows fast to the hand."""
    h = frost(47, .7, leaves=60)
    F = X.Frog((.02, .22, h(0, .2) + .01), .12, 1.3)
    ic = ICM()
    N = []
    q = random.Random(9)
    for s in (-1, 1):
        for a in (-.5, 0, .5):
            for f in np.linspace(.0, 1.05, 9):
                for _ in range(4):
                    N.append((Vector((.165 + .066 * f * math.cos(a), s * .135 + .066 * f * math.sin(a), .010 + .004)), f, q.uniform(0, 6), q.uniform(-.9, .9), q.uniform(.008, .022)))
        for f in np.linspace(0, 1, 26):
            N.append((Vector((lerp(.200, .115, f), s * lerp(.150, .10, f), lerp(.018, .10, f))), 0 - f, q.uniform(0, 6), q.uniform(-.9, .9), q.uniform(.008, .018)))
    O = []
    for p, f, a, b_, l in N:
        o = K.prim("cone", "tn", ic, F.I, loc=p, rot=(b_, b_ * .6, a), radius1=.0030, radius2=.0003, depth=l, vertices=5)
        O.append((o, 1.05 - f))
    A.key(.7, (0, -.1, .1), cool=(.4, 1, .8))

    def anim(t, lt, u):
        F.set(breathe=lt * 2.5, ice=.25 + .3 * u, lid=.6)
        for o, d in O:
            o.scale = (max(.001, ease(seg(u * 2.5 - d, 0, .35))),) * 3
        cam((lerp(.42, -.10, ease(u)), lerp(-.72, -.62, u), lerp(.30, .20, u)), (lerp(.12, .02, u), -.02, lerp(.05, .09, u)), 30, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_eyes(S, T):
    """Then the eyes. One gold eye, big as a moon; in it the lantern; from the rim ferns of ice grow over the pupil, the gold goes out: a white pearl."""
    h = frost(48, .55, leaves=40, trees=8)
    F = X.Frog((0, .1, h(0, .1)), .95, 1.0)
    CL, LL, fl = X.candlelamp((-.75, -.35, h(-.7, -.3) + .15), watt=22)
    ic = ICM()
    bpy.context.view_layer.update()
    E0 = next(o for o in F.H.children if o.name.startswith("fre") and o.location.y < 0)
    R0 = K.empty("ey", (0, 0, 0), E0)
    C_ = []
    for i in range(18):
        a = i * 2 * PI / 18
        c = []
        for f in np.linspace(0, 1, 8):
            th = lerp(1.35, .05, f)
            r = .0362
            aa = a + .25 * math.sin(4 * f + i)
            c.append((r * math.cos(th), r * math.sin(th) * math.cos(aa), r * math.sin(th) * math.sin(aa)))
        o = K.tube("ey", c, .0013, ic, R0, [1.6, 1.3, 1, .8, .6, .5, .4, .3])
        C_.append((o, .25 * ((i * 7) % 5) / 5))
        for j in (2, 3, 4, 5):
            p, p2 = Vector(c[j]), Vector(c[j + 1])
            d = (p2 - p)
            s_ = p.normalized().cross(d)
            for q in (-1, 1):
                e_ = (p + d * .8 + s_.normalized() * q * .006 * (1 - j / 8)).normalized() * .0364
                C_.append((K.tube("ey", [p, e_], .0008, ic, R0, [1, .3]), .25 * ((i * 7) % 5) / 5 + .09 * j))
    A.key(.75, (0, 0, .25), cool=(.4, 1, .8))

    def anim(t, lt, u):
        F.set(breathe=lt * 2, ice=lerp(.40, .85, u) if u > .72 else min(.49, .3 + .3 * u), lid=0)
        for o, d in C_:
            o.data.bevel_factor_end = max(.001, ease(seg(u, .08 + d * .6, .42 + d)))
        bpy.context.view_layer.update()
        p = E0.matrix_world.translation
        d = (E0.matrix_world.to_3x3() @ Vector((1, -.22, .10))).normalized()
        k = lerp(.62, .40, ease(u))
        cam((p.x + d.x * k + lerp(-.12, .05, u), p.y + d.y * k, p.z + d.z * k + lerp(.10, .02, u)), (p.x, p.y, p.z), 46, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_white(S, T):
    """His eyes are white! He does not see me! Burghi waves both claws before the frog, makes a face, holds up the list, the bow tie of his own neck flaps: nothing."""
    h = frost(49, .8)
    F = X.Frog((.32, -.42, h(.3, -.4)), 2.5, .72)
    b = X.burghi()
    CL, LL, fl = X.candlelamp((-.72, .0, h(-.7, 0)), watt=30)
    A.key(.85, (0, .1, .8), cool=(.4, 1, .8))

    def anim(t, lt, u):
        s = math.sin(lt * 10)
        F.set(ice=.9)
        k = seg(u, .5, .6)
        bu(T, t, lt, b, -.02, .35, .12, z=h(0, .3) - .42, look=(.35, lerp(-.35, -.45, k)), wide=1, brow=lerp(.4, 1, k), tilt=.10 * s * (1 - k) + .10 * k, arms=(1.9 + .30 * s, 1.9 - .30 * s), blink=lt - 3.)
        cam((lerp(-.65, .55, ease(u)), lerp(-1.75, -1.60, u), lerp(.50, .74, u)), (lerp(.05, .12, u), .1, lerp(.43, .44, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_wood(S, T):
    """And his skin has become hard as wood. Ziad's finger knocks on the back, frost dust jumps; a leaf falls on it and slides off as from a roof."""
    h = frost(50, .8)
    F = X.Frog((.05, -.30, h(0, -.3)), .5, .80)
    z = X.ziad((0, 0, 0), 0)
    LF = X.leaf(None, (0, 0, 0), .10, 0)
    n = 90
    D_ = W.Dots(n, (.85, .92, .78), .35, "du")
    r_ = np.random.default_rng(6).random((n, 4))
    CL, LL, fl = X.candlelamp((-.60, -.10, h(-.6, -.1)), watt=30)
    A.key(.7, (0, .1, .5), cool=(.4, 1, .8))

    def anim(t, lt, u):
        F.set(ice=1)
        ph = (lt * 2.2) % 1 if u < .55 else 1
        kn = max(0, 1 - abs(ph - .5) * 5) if u < .55 else 0
        z.location, z.rotation_euler = (.35, .45, h(.3, .4) - .72), (.24, 0, -.35)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.58, 1.13 - .055 * kn, .1, .3), 1, yaw=-.1, pitch=.26, brows=.6, blink=lt - 1.)
        f = (ph - .5) * 2 if ph > .5 and u < .55 else 0
        D_.set(np.column_stack([.05 + (r_[:, 0] - .5) * (.15 + .5 * f), -.30 + (r_[:, 1] - .5) * (.15 + .5 * f), h(0, -.3) + .24 + .22 * f * r_[:, 2] - .35 * f * f]), (.002 + .005 * r_[:, 3]) * (f > 0) * (1 - f) + 1e-6)
        k = seg(u, .55, .95)
        LF.location = (lerp(-.35, .34, k), lerp(-.42, -.44, k), h(0, -.3) + (lerp(.95, .235, ease(seg(k, 0, .5))) if k < .5 else lerp(.235, .02, seg(k, .5, 1) ** 2)))
        LF.rotation_euler = (.5 * math.sin(8 * k), .3 + 1.0 * seg(k, .5, 1), 3 * k)
        cam((lerp(-.70, .30, ease(u)), lerp(-1.55, -1.25, u), lerp(.62, .55, u)), (lerp(.05, .08, u), .0, lerp(.42, .38, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_small(S, T):
    """Come. We need to see what happens inside him. Ziad blows on the lantern: sparks fly round both; the wood grows to giants: a mushroom beside them stands like a tree, a leaf like a boat, and before them the frog rises like a white hill."""
    h = frost(51, .75, leaves=0, trees=8, near=7.)
    F = X.Frog((1.55, 3.3, h(1.5, 3.3)), -.35, 7.0)
    b = X.burghi()
    z = X.ziad((0, 0, 0), 0)
    z0 = z.scale.x
    st = mat("mst", (.62, .52, .32), .7, bump=.5, bscale=9)
    cp = mat("mcp", (.46, .17, .035), .4, coat=.6, bump=.3, bscale=6)
    for x, y, s in ((-1.9, 1.9, 1.5), (-2.5, 2.9, 2.1), (2.6, .9, 1.0)):
        E = K.empty("mu", (x, y, h(x, y) - .05))
        E.scale = (s,) * 3
        V.lathe("mu", [(.12, 0), (.09, .3), (.08, .8), (.11, .95)], st, E, n=40)
        V.lathe("mu", [(.11, .90), (.42, .84), (.47, .90), (.40, 1.08), (.22, 1.20), (0, 1.24)], cp, E, n=60)
    X.leaf(None, (-.9, -.2, h(-.9, -.2) + .10), .62, 0, rot=(0, .06, .4), curl=.14)
    X.leaf(None, (1.7, .2, h(1.7, .2) + .12), .75, 1, rot=(0, -.05, 2.2), curl=.14)
    CL, LL, fl = X.candlelamp(watt=40)
    n = 160
    D_ = W.Dots(n, (1, .55, .10), .9, "sp")
    r_ = np.random.default_rng(3).random((n, 4))
    K.light("SPOT", (-2.5, -1., 4.), 420, (.55, 1, .76), .5, (.5, 2.7, 1.)).data.spot_size = .9
    A.key(.7, (0, .3, 1.), cool=(.4, 1, .8))

    def anim(t, lt, u):
        F.set(ice=1)
        k = ease(seg(u, .10, .55))
        s = lerp(2.3, 1, k)
        g = math.sin(lt * 1.8)
        z.scale = (s * z0,) * 3
        z.location, z.rotation_euler = (-.95 * lerp(1.3, 1, k), .2, h(-.9, .2)), (0, 0, lerp(.35, .1, k) + PI * .0)
        zi(T, t, z, (lerp(.26, .42, k), lerp(-.30, -.22, k), lerp(1.05, 1.42, k), .1, .3), (-.24, -.40, 1.22, .0, .2), 1, yaw=lerp(-.1, .4, k), pitch=lerp(.1, -.10, k), brows=.7, blink=lt - 1.2)
        bpy.context.view_layer.update()
        CL.location = z.matrix_world @ Vector((-.25, -.44, .84))
        CL.scale = (s,) * 3
        bu(T, t, lt, b, lerp(.30, -.22, k), .25, lerp(-.3, .35, k), z=h(.3, .25), look=(lerp(-.3, .4, k), lerp(.0, .45, k)), wide=.8, brow=1, tilt=.06 * g, arms=(1.3, lerp(1.1, 1.9, k)), blink=lt - 1.5)
        b.scale = (s,) * 3
        a = 6.28 * r_[:, 0] + 5 * lt
        q = seg(u, .05, .25) * (1 - seg(u, .5, .7))
        D_.set(np.column_stack([-.15 + (1.1 * s * (.6 + .5 * r_[:, 1])) * np.cos(a), .2 + (.8 * s * (.6 + .5 * r_[:, 1])) * np.sin(a), .1 + 1.9 * s * r_[:, 2]]), (.004 + .012 * r_[:, 3]) * q + 1e-6)
        cam((lerp(-.9, .15, ease(u)), lerp(-4.4, -3.1, ease(u)), lerp(1.5, .75, ease(u))), (lerp(-.1, .15, u), .8, lerp(1.45, 1.35, u)), 20, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_inside(S, T):
    """Inside the groom?! That is not on my list! A pore opens in the white hill like a round door with amber light; the draught pulls Burghi in, legs first; he holds on to the rim, the long paper list streams past him."""
    K.world((.02, .05, .04), .8)
    A.air("wnight", .5)
    sk = K.pbr("hsk", (.30, .30, .17), .35, coat=.8, bump=.9, bscale=3, col2=(.40, .46, .34), cscale=1.2)
    n, m_ = 120, 60
    v, f = [], []
    for j in range(m_):
        r = .72 + 4.2 * (j / (m_ - 1)) ** 1.5
        for i in range(n):
            a = 2 * PI * i / n
            rr = r * (1 + .04 * math.sin(5 * a) * (j < 8))
            x, z_ = rr * math.cos(a), rr * math.sin(a)
            v.append((x, 1.0 - .30 * math.exp(-((r - .95) / .28) ** 2) + .55 * math.exp(-((r - .55) / .20) ** 2) + .06 * K.fbm(x * 1.2, z_ * 1.2, 3, 4), 1.25 + z_))
    for j in range(m_ - 1):
        for i in range(n):
            f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    K.mesh("hs", v, f, sk, None)
    tn = K.pbr("tun", (.40, .17, .03), .4, coat=.7, bump=.6, bscale=3, emit=(1, .42, .04), es=.03)
    v, f = [], []
    for j in range(24):
        for i in range(60):
            a = 2 * PI * i / 60
            r = .74 - .010 * j + .05 * math.sin(j * 1.3)
            v.append((r * math.cos(a) + .02 * j, 1.35 + .22 * j, 1.25 + r * math.sin(a) + .015 * j))
    for j in range(23):
        for i in range(60):
            f.append((j * 60 + i, j * 60 + (i + 1) % 60, (j + 1) * 60 + (i + 1) % 60, (j + 1) * 60 + i))
    K.mesh("tn", v, f, tn, None)
    LI = K.light("POINT", (.3, 4.2, 1.5), 55, (1, .50, .10), .3)
    ic = ICM()
    q = random.Random(3)
    for i in range(70):
        a, r = q.uniform(0, 6.28), q.uniform(1.05, 2.6)
        K.prim("cone", "hs", ic, None, loc=(r * math.cos(a), .82, 1.25 + r * math.sin(a)), rot=(PI / 2 + q.uniform(-.5, .5), q.uniform(-.5, .5), 0), radius1=.03, radius2=.002, depth=q.uniform(.15, .5), vertices=6)
    b = X.burghi(hat=False)
    E, TK = X.scroll(None, 1.0, 7, 3, .6)
    HT = K.empty("ht", (0, 0, 0))
    fe = mat("x_hat2", (.055, .034, .022), .7, bump=.25, bscale=70)
    V.lathe("ht", [(0, .24), (.17, .24), (.185, .20), (.165, .02), (.27, .0), (.28, .012), (.17, .03)], fe, HT, n=60)
    n2 = 110
    D_ = W.Dots(n2, (.90, .92, .72), .4, "wd")
    r_ = np.random.default_rng(5).random((n2, 4))
    A.key(.95, (0, .4, 1.3), cool=(.4, 1, .8))

    def anim(t, lt, u):
        s = math.sin(lt * 17) * .03
        k = ease(seg(u, .70, .98))
        bu(T, t, lt, b, 0, 0, 0, z=0, look=(.1 * math.sin(lt * 5), .1), wide=1, brow=1, tilt=s, arms=(2.35, 2.35), blink=9)
        b.location = (s, lerp(1.05, 3.6, k), lerp(.52, .75, k))
        b.rotation_euler = (.55 + s, .4 * k, 0)
        f = seg(u, .1, .8)
        E.location = (lerp(-.95, .0, f), lerp(-.25, 2.8, f * f), 1.9 - .5 * f)
        E.rotation_euler = (-1.1, .6 * math.sin(lt * 5), .7)
        f2 = seg(u, .0, .5)
        HT.location = (lerp(.7, .1, f2), lerp(-.5, 3.4, f2 ** 2), lerp(2.0, 1.4, f2))
        HT.rotation_euler = (5 * f2, 3 * f2, 0)
        c = (r_[:, 0] + lt * .8) % 1
        a = 6.28 * r_[:, 1] + 2 * c
        rr = (1.9 * (1 - c) + .25) * (.5 + .5 * r_[:, 2])
        D_.set(np.column_stack([rr * np.cos(a), -1.2 + 4 * c, 1.25 + rr * np.sin(a)]), .003 + .008 * r_[:, 3])
        cam((lerp(.75, -.10, ease(u)), lerp(-1.9, -1.35, u), lerp(1.05, 1.35, u)), (lerp(.05, .0, u), .7, lerp(1.28, 1.27, u)), 21, roll=lerp(.12, -.10, u))
        return {}
    return anim
