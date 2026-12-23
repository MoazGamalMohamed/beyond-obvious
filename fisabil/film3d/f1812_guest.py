"""FILM 18, scene 12: the guest who did not stop.

Lines: 0 B then I write: the culprit is an asteroid; and we are done! | 1 Z this is the strongest opinion among the scholars; but a new idea has appeared | 2 B no! every time I close the file, you open it! | 3 Z in 2020 researchers said: perhaps it was of iron, and did not burst completely | 4 B and where is it now? |
5 Z perhaps it touched our air... then went out into space! | (a stone skips over water, and away into the stars) | 6 B like a stone that skips on the water! | 7 Z exactly; a beautiful idea, but not proven yet | 8 B you mean... the accused still goes round the sun?! | 9 Z perhaps; so do not close the file completely
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "APS News 2018"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_close)), dict(t0=w(1) - .3, f=live(s_court)), dict(t0=w(1) + .6 * (e(1) - w(1)), f=live(s_door)), dict(t0=w(2) - .3, f=live(s_pull)), dict(t0=w(3) - .3, f=live(s_iron)), dict(t0=w(4) - .3, f=live(s_search)),
            dict(t0=w(5) - .3, f=live(s_graze)), dict(t0=e(5) + .05, f=live(s_skip)), dict(t0=w(6) - .3, f=live(s_shore)), dict(t0=w(7) - .3, f=live(s_maybe)), dict(t0=w(8) - .3, f=live(s_orbit)), dict(t0=w(9) - .3, f=live(s_gap))]


def folder(par=None, w=.46, h=.34):
    """A leather file with a mouth full of forms. Returns (E, lid): lid.rotation_euler.x 0 = shut, -1.6 = open; origin at the hinge line, lies flat, opens to +y."""
    E = K.empty("fo", (0, 0, 0), par)
    K.prim("cube", "fo", A.LEATH(), E, loc=(0, -h / 2, .012), scale=(w / 2, h / 2, .012), size=2, bevel=.006)
    for i in range(9):
        K.prim("cube", "fo", A.PAPER(), E, loc=(.006 * (-1) ** i, -h / 2 - .006 * (i % 3), .030 + .009 * i), rot=(0, 0, .02 * (-1) ** i), scale=(w / 2 - .02, h / 2 - .02, .0035), size=2)
    L_ = K.empty("fl", (0, 0, .112), E)
    K.prim("cube", "fo", A.LEATH(), L_, loc=(0, -h / 2, .010), scale=(w / 2, h / 2, .010), size=2, bevel=.006)
    K.prim("cube", "fo", A.PAPER(), L_, loc=(0, -h / 2, .0215), scale=(w * .28, h * .2, .001), size=2)
    for i in range(3):
        K.prim("cube", "fo", A.INK(), L_, loc=(0, -h * .42 - .035 * i, .0232), scale=(w * (.22 - .03 * i), .006, .0006), size=2)
    return E, L_


def study(k=1.):
    """Burghi's desk in the wood at evening: a real desk with a lamp, poles behind."""
    A.air("dusk", 1.05 * k)
    A.ground((160, 160), 45, .08, 83)
    A.Wood(120, 83, (-16, 16, 4.6, 34), "bare", (4.6, 7.2), slim=1.1)
    K.prim("cube", "ds", A.WOOD(), None, loc=(0, 1.0, .72), scale=(1.05, .42, .045), size=2, bevel=.015)
    for x in (-.85, .85):
        K.prim("cube", "ds", A.WOOD(), None, loc=(x, 1.0, .34), scale=(.12, .36, .34), size=2, bevel=.015)
    LM = K.empty("lm", (.84, 1.12, .765))
    K.tube("lm", [(0, 0, 0), (0, .05, .28), (-.12, .0, .46)], .016, A.BRASS(), LM)
    V.lathe("lm", [(.15, 0), (.10, .09), (.03, .13), (0, .13)], R.mat("lms", (.03, .20, .08), .4, coat=.6), LM, n=40).location = (-.14, -.02, .38)
    K.light("POINT", (.70, 1.05, 1.08), 9, (1, .66, .28), .05)
    A.key(1.1 * k, (0, 1.2, 1.2))


def s_close(S, T):
    """Then I write: the culprit is an asteroid. And we are done! He slams the file, sits on it, ties it with the red thread, puts the lamp on it, dusts his claws, and pulls out a sun chair."""
    study()
    b = A.burghi()
    F, L_ = folder()
    F.location = (-.02, 1.14, .765)
    TH = [K.tube("th", [(0, 0, 0)] * 5, .008, A.REDB(), None) for _ in (0, 1)]
    BW = [K.tube("bw", [(0, 0, 0)] * 5, .008, A.REDB(), None) for _ in (0, 1)]
    PN = K.tube("pn", [(0, 0, 0), (.03, .04, .12), (.10, .14, .34)], .013, A.REDB(), None, [.25, 1, .9])

    def anim(t, lt, u):
        sl = seg(u, .40, .46)
        L_.rotation_euler.x = -1.9 * (1 - sl * sl) - .12 * math.exp(-max(0, u - .46) * 30) * abs(math.sin(lt * 30)) * (u > .46)
        s = math.sin(lt * 9)
        wr = u < .36
        PN.location = (-.10 + .10 * seg(u, 0, .34) + .02 * s, .98 + .015 * math.cos(lt * 11), .855) if wr else (.45, 1.0, .775)
        PN.rotation_euler = (0, 0, 0) if wr else (0, 1.3, .4)
        k = ease(seg(u, .52, .68))
        for i, c in enumerate(TH):
            a, b_ = ((-.25, 0), (.25, 0)) if i == 0 else ((0, -.19), (0, .19))
            z_ = .765 + .140
            P = [Vector((-.02 + lerp(a[0], b_[0], j / 4 * k), .97 + lerp(a[1], b_[1], j / 4 * k), z_)) for j in range(5)]
            A.pts(c, P if k > 0 else [Vector((0, -50, 0))] * 5)
        g = ease(seg(u, .66, .76))
        for q, c in zip((-1, 1), BW):
            A.pts(c, [Vector((-.02 + q * g * x, .97 + .02 * j, .91 + g * z_)) if g > 0 else Vector((0, -50, 0)) for j, (x, z_) in enumerate(((0, 0), (.08, .06), (.13, .02), (.08, -.0), (0, 0)))])
        hp = ease(seg(u, .78, .9))
        bu(T, t, lt, b, .0, 1.62, .05 * s, z=.12 + .10 * math.sin(PI * seg(u, .36, .46)), look=(0, -.7 * (u < .76)), wide=.6, brow=.5 - .8 * hp, nod=.14 * (u < .5), tilt=.06 * s, arms=(1.5 + .3 * s * (.76 < u), 1.6 + (.25 * s if wr else 0) + .9 * math.sin(PI * seg(u, .34, .46))), blink=lt - 2.4)
        cam((lerp(-.95, .55, ease(u)), lerp(-.95, -1.15, u), lerp(1.65, 1.40, u)), (.03, 1.2, lerp(1.08, 1.14, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_court(S, T):
    """This is the strongest opinion among the scholars. A scale: on one pan ten scholars sit round the stone with the hat; on the other a single small wet comet: the pan with the stone goes down with a bump."""
    A.air("dusk", .9)
    A.ground((120, 120), 40, .06, 85)
    A.Wood(130, 85, (-18, 18, 7, 34), "bare", (4.6, 7.2), slim=1.1)
    V.lathe("sc", [(.50, 0), (.46, .08), (.10, .20), (.06, .5), (.05, 2.6), (.09, 2.7), (0, 2.82)], A.BRASS(), None, n=50).location = (0, 3.0, 0)
    BM = K.empty("bm", (0, 3.0, 2.62))
    K.tube("bm", [(-1.75, 0, -.02), (-.8, 0, .10), (0, 0, .03), (.8, 0, .10), (1.75, 0, -.02)], .045, A.BRASS(), BM, [.7, 1, 1.4, 1, .7])
    PA = []
    for s in (-1, 1):
        e = K.empty("pa", (0, 0, 0))
        V.lathe("pa", [(0, 0), (.62, .03), (.80, .12), (.82, .12), (.63, .0), (0, -.03)], A.BRASS(), e, n=80)
        for a in (.5, 2.6, 4.7):
            K.tube("pa", [(.80 * math.cos(a), .80 * math.sin(a), .12), (0, 0, 1.35)], .009, A.BRASS(), e)
        PA.append((e, s))
    RK = A.Rock((0, .05, .52), .36, 3, hat=True, par=PA[0][0])
    CO = A.Comet((0, .0, .40), .24, par=PA[1][0], n=260)
    MN = []
    for i in range(7):
        a = -PI + PI * (i + .5) / 7
        P = A.Man((.60 * math.cos(a), .60 * math.sin(a), .0), a + PI / 2, coat=((.44, .38, .20), (.08, .20, .12), (.44, .16, .03))[i % 3], hat=None, beard=((.40, .36, .26), None, (.12, .05, .02))[i % 3], glasses=i % 2 == 0, s=.36)
        P.sit(.4)
        P.E.parent = PA[0][0]
        P.E.location = (.66 * math.cos(a), .66 * math.sin(a), -.12)
        MN.append(P)
    A.key(1.2, (0, 2.6, 1.5))

    def anim(t, lt, u):
        f = seg(u, .30, .62)
        g = max(0, u - .62)
        a = lerp(-.05, .40, f * f) - .08 * abs(math.sin(g * 30)) * math.exp(-g * 12)
        BM.rotation_euler.y = -a
        for e, s in PA:
            e.location = (s * 1.75 * math.cos(a), 3.0, 2.60 - 1.35 + s * 1.75 * math.sin(a) + .02 * math.sin(lt * 2 + s))
            e.rotation_euler = (0, .05 * math.sin(lt * 2.4 + s), 0)
        RK.act(lt, (.6, .2), .1, .4)
        CO.act(lt, (-.6, -.3 - .4 * f))
        for i, P in enumerate(MN):
            P.look(0, .1, 1.1, .4 * abs(math.sin(lt * 5 + i)))
            up = .5 + .5 * math.sin(lt * 6 + i)
            P.arm(1, (.34, -.22, lerp(.95, 1.75, up)))
            P.H.rotation_euler = (0, .1 * math.sin(lt * 5 + i), 0)
        cam((lerp(1.2, -.9, ease(u)), lerp(-1.7, -1.3, u), lerp(1.2, 1.7, u)), (lerp(.05, -.15, u), 3.0, lerp(1.62, 1.48, u)), 21, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_door(S, T):
    """But a new idea has appeared. Ziad comes with one small sheet under his arm that glows round the edge; it slips out, flies by itself like a moth round Burghi's lamp and lands on the tied file."""
    study()
    F, L_ = folder()
    F.location = (-.02, 1.14, .765)
    for a, b_ in (((-.27, .97), (.23, .97)), ((-.02, .78), (-.02, 1.16))):
        K.tube("th", [(*a, .905), (*b_, .905)], .008, A.REDB(), None)
    z = A.ziad((-1.0, 1.35, 0), .55)
    b = A.burghi()
    MO = K.empty("mo", (0, 0, 0))
    WG = []
    gm = K.pbr("nwp", (.90, .74, .40), .7, emit=(1, .64, .20), es=.7)
    for s in (-1, 1):
        e = K.empty("mw", (0, 0, 0), MO)
        K.prim("cube", "mw", gm, e, loc=(s * .075, 0, 0), scale=(.075, .10, .002), size=2)
        for r in range(4):
            K.prim("cube", "mw", A.INK(), e, loc=(s * .075, .06 - .04 * r, .0032), scale=(.055, .005, .0008), size=2)
        WG.append((e, s))
    l = K.light("POINT", (0, 0, 0), 3.5, (1, .70, .30), .05)

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        f = ease(seg(u, .22, .80))
        a = 5.4 * f
        st = Vector((-.62, 1.0, 1.15))
        ci = Vector((.62 + .34 * math.cos(a + 2.6), .98 + .20 * math.sin(a + 2.6), 1.35 + .10 * math.sin(a * 2)))
        en = Vector((-.02, .97, .93))
        p = st.lerp(ci, ease(min(1, f * 2.6)))
        p = p.lerp(en, ease(seg(f, .68, 1)))
        MO.location = p
        MO.rotation_euler = (.5 * (1 - seg(f, .85, 1)), .2 * s, a if f < 1 else 0)
        fl = lerp(.9 * math.sin(lt * 16), .10, seg(f, .9, 1)) * (f > 0) + .1
        for e, q in WG:
            e.rotation_euler.y = -q * fl
        l.location = p + Vector((0, -.08, .10))
        zi(T, t, z, None, A.grip(z, st, -1.2, .7) if u < .26 else (.20, -.42, 1.32 + .04 * s, -1.6, .1), 1., brows=.6, yaw=-.25, pitch=.10, blink=lt - 1.2)
        d = p - Vector((.45, 1.7, 1.35))
        bu(T, t, lt, b, .42, 1.66, -.15, z=.10, look=(max(-1, min(1, d.x * 1.6)), max(-1, min(1, d.z * 1.6))), wide=.9, brow=-.5 + 1.2 * (u > .8), tilt=.08 * s, arms=(1.3, 1.3), blink=9)
        cam((lerp(.85, -.55, ease(u)), lerp(-1.1, -.95, u), lerp(1.45, 1.55, u)), (lerp(-.12, .04, u), 1.2, 1.20), 23, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_pull(S, T):
    """No! Every time I close the file you open it! A tug of war over the file: Burghi closes, Ziad opens, closes, opens: like an accordion; in the end all forms fly up to the ceiling of the wood."""
    study()
    F, L_ = folder(None, .62, .44)
    F.location = (0, 1.20, .765)
    z = A.ziad((-.82, 1.45, 0), .60)
    b = A.burghi()
    PG = [K.prim("cube", "pg", A.PAPER(), None, scale=(.13, .19, .002), size=2) for _ in range(34)]
    q = np.random.default_rng(3).random((34, 6))

    def anim(t, lt, u):
        n = u / .66 * 3
        o = .5 - .5 * math.cos(2 * PI * n) if u < .66 else 1
        L_.rotation_euler.x = -1.75 * o
        c = F.location + Vector((0, 0, .11)) + Vector((0, -.42 * math.cos(1.75 * o), .42 * math.sin(1.75 * o)))
        s = math.sin(lt * 7)
        zi(T, t, z, None, A.grip(z, c + Vector((-.22, .02, .02)), -1.3, .8), 1., brows=.5, yaw=-.30, pitch=.14, lean=.10, blink=lt - 2.0)
        bu(T, t, lt, b, .55 + .06 * (1 - o), 1.50, -.65, z=.12 + .05 * abs(s), look=(-.6, -.4 + 1.2 * (u > .7)), wide=.8 + .3 * (u > .7), brow=1.1 - 1.8 * (u > .7), tilt=.10 * s, arms=(2.0 + .7 * o, 1.4 + .3 * s), blink=9)
        g = max(0, u - .64) * 3.2
        for i, p in enumerate(PG):
            if g <= 0:
                p.location = (0, -50, 0)
                continue
            k = g * (.6 + .6 * q[i, 0])
            p.location = (1.9 * (q[i, 1] - .5) * k + .12 * math.sin(k * 9 + i), 1.0 + 1.2 * (q[i, 2] - .5) * k, .95 + 2.2 * k - 1.0 * k * k)
            p.rotation_euler = (k * 6 * (q[i, 3] - .5) + .3, k * 7 * (q[i, 4] - .5), k * 5 * (q[i, 5] - .5))
        cam((lerp(-.8, .65, ease(u)), lerp(-1.2, -1.45, u), lerp(1.30, 1.55, u)), (-.02, 1.25, lerp(1.10, 1.28, u)), 23, roll=lerp(-.08, .08, u))
        return {}
    return anim


def iron(r=.6, par=None, loc=(0, 0, 0)):
    """The new suspect: a black shining lump of iron with thumb prints; no hat, a brass monocle."""
    RK = A.Rock(loc, r, 9, m=R.mat("irn", (.10, .085, .06), .22, coat=.8, bump=.8, bscale=4), par=par)
    e = RK.L[1][0]
    K.prim("torus", "mnc", A.BRASS(), e, loc=(0, -.13, 0), rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.020, major_segments=50)
    return RK


def s_iron(S, T):
    """In 2020 researchers said: perhaps it was of iron, and did not burst completely. On a pedestal under a cloth something heavy; Ziad pulls: a black shining iron lump with a monocle; he hits it with the hammer: it only sounds; the hammer bends."""
    study(1.)
    V.lathe("pd", [(0, 0), (.50, 0), (.46, .08), (.32, .16), (.30, .42), (.42, .50), (.44, .56), (0, .56)], A.WOOD(), None, n=60).location = (.35, .55, .20)
    IR = iron(.40, None, (.35, .55, 1.14))
    z = A.ziad((-.55, .95, 0), .45)
    n, m = 40, 30
    CL = M.sheet("cl", n, m, lambda a, b_: (0, 0, 0), R.mat("clv", (.34, .06, .015), .9, bump=.4, bscale=40), None)
    A_, B_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    HM = K.empty("hm", (0, 0, 0))
    HT = K.tube("hm", [(0, 0, 0), (0, 0, .20), (0, 0, .42)], .016, A.WOOD(), HM)
    HH = K.empty("hh", (0, 0, .42), HM)
    K.prim("cylinder", "hm", A.STEEL(), HH, rot=(0, PI / 2, 0), radius=.045, depth=.18, vertices=30, bevel=.008)
    SP = W.Dots(120, (1, .66, .20), 3., "sp")
    d = np.random.default_rng(3).random((120, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .34))
        r = .46 * np.sin(np.minimum(PI / 2, B_ * 2.2)) + .10 * np.maximum(0, B_ - .7) + .025 * np.sin(A_ * 9) * B_
        z_ = 1.14 + .44 * np.cos(np.minimum(PI / 2, B_ * 2.2)) - .75 * np.maximum(0, B_ - .7)
        X, Y = .35 + r * np.cos(A_), .55 + r * np.sin(A_)
        sw = k * (1.0 + .6 * (1 - B_))
        A.put(CL, np.column_stack([(X - 1.5 * sw + .10 * np.sin(B_ * 9 + lt * 7) * k).ravel(), (Y + .5 * sw).ravel(), (z_ + 1.3 * np.sin(PI * min(1, k * .8)) * sw * .5 + .4 * k * (1 - B_)).ravel()]))
        CL.hide_render = k > .97
        IR.act(lt, (.4 * math.sin(lt * 1.7), .1), .1, .45 - .4 * (u > .62))
        ht = seg(u, .55, .62)
        wd = ease(seg(u, .44, .55))
        a = lerp(lerp(.2, -.9, wd), 1.05, ht * ht) - .25 * math.exp(-max(0, u - .62) * 20) * (u > .62)
        g = Vector((-.16, .42, 1.12))
        HM.location, HM.rotation_euler = (g, (0, a, 0)) if u > .38 else ((0, -50, 0), (0, 0, 0))
        bd = ease(seg(u, .62, .72))
        A.pts(HT, [(0, 0, 0), (0, 0, .20), (-.16 * bd, 0, .42 - .10 * bd)])
        HH.location, HH.rotation_euler = (-.18 * bd, 0, .42 - .12 * bd), (0, -1.1 * bd, 0)
        IR.E.rotation_euler = (0, .03 * math.sin(lt * 40) * math.exp(-max(0, u - .62) * 12) * (u > .62), .15)
        e = np.clip((u - .62) * 6 * (.5 + d[:, 0]), 0, 1)
        b_ = 6.283 * d[:, 1]
        SP.set(np.column_stack([.05 - .5 * e * d[:, 2], .40 + .5 * e * np.cos(b_), 1.30 + .5 * e * np.sin(b_) - .3 * e * e]), .008 * (e > 0) * (1 - e) + 1e-5)
        zi(T, t, z, None, A.grip(z, g if u > .38 else Vector((lerp(.10, -.60, k), .30, 1.45)), -1.3, .9), 1., brows=.3 + .5 * bd, yaw=-.3, pitch=.12, blink=lt - 1.5)
        cam((lerp(.95, -.30, ease(u)), lerp(-1.45, -1.25, u), lerp(1.05, 1.45, u)), (.05, .75, 1.20), 24, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_search(S, T):
    """And where is it now? Burghi looks for it: under the pedestal, in his tummy drawer, under Ziad's scarf... while behind him the iron one sneaks away on tiptoe out of the picture."""
    study(1.)
    b = A.burghi()
    IR = iron(.34, None, (.9, 1.9, .5))
    LG = [K.tube("lg", [(0, 0, 0)] * 3, .035, A.BLACK(), None) for _ in (0, 1)]
    FT = [K.prim("uv_sphere", "ft", A.LEATH(), None, scale=(.06, .11, .05), segments=24, ring_count=14) for _ in (0, 1)]

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        bu(T, t, lt, b, lerp(-.60, -.25, ease(seg(u, .4, .6))), .35, .3 - .5 * ease(seg(u, .4, .6)), z=.0 - .12 * abs(math.sin(lt * 2)), look=(.6 * math.sin(lt * 3), -.6 + .8 * (u > .5)), wide=.9, brow=.1, tilt=.18 * math.sin(lt * 2.4), nod=.10, arms=(1.5 + .3 * s, 1.5 - .3 * s), blink=lt - 1.9)
        st = u * 11
        x = lerp(-.65, 1.75, u)
        hp = .06 * abs(math.sin(st * PI))
        IR.E.location = (x, 2.15, 1.42 + hp)
        IR.E.rotation_euler = (0, .10 * math.sin(st * PI), .55)
        IR.act(lt, (-.9 if (st % 4) < 2 else .8, -.1), 0., .0)
        for i, (c, f) in enumerate(zip(LG, FT)):
            ph = st + i
            k = ph % 2
            fx = x + (.18 - .36 * min(1, k) if k < 1 else -.18 + .36 * ease(k - 1))
            fz = .06 + (.22 * math.sin(PI * (k - 1)) if k > 1 else 0)
            hip = Vector((x + (-.10, .10)[i], 2.12, 1.15 + hp))
            A.pts(c, [hip, hip.lerp(Vector((fx, 2.05, fz)), .5) + Vector((.08, -.10, 0)), Vector((fx, 2.08, fz + .03))])
            f.location, f.rotation_euler = (fx + .05, 2.02, fz), (-.4, 0, 1.1)
        cam((lerp(-.95, .75, ease(u)), lerp(-1.65, -1.8, u), lerp(1.15, 1.45, u)), (lerp(-.15, .20, u), 1.0, 1.12), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_graze(S, T):
    """Perhaps it touched our air, then went out into space! The curve of the earth, a thin skin of light; the black iron comes in flat, touches the skin: a long wake of gold; and up again, out, a last look back through the monocle."""
    K.world((.004, .010, .010), 1)
    d = np.random.default_rng(3).random((900, 4))
    SR = W.Dots(900, (1, .92, .72), 1.6, "sr")
    SR.set(np.column_stack([-90 + 180 * d[:, 0], np.full(900, 120.), -40 + 110 * d[:, 1]]), .04 + .16 * d[:, 2] ** 4)
    R0 = 60.
    c0 = Vector((0, 30, -R0 - 2.5))
    K.prim("uv_sphere", "ea", R.mat("eag", (.045, .15, .085), .6, bump=.8, bscale=.12, col2=(.13, .16, .05), cscale=.10), None, loc=c0, radius=R0, segments=256, ring_count=160)
    for i in range(5):
        K.prim("uv_sphere", "at", K.pbr("atm%d" % i, (.3, .9, .55), .9, emit=(.35, .85, .45), es=.16, alpha=.045), None, loc=c0, radius=R0 + .5 + .45 * i, segments=200, ring_count=120)
    q = random.Random(4)
    cm = R.mat("cldw", (.66, .62, .46), 1.)
    for i in range(80):
        a, b_ = q.uniform(-.32, .32), q.uniform(.55, 1.35)
        n = Vector((math.sin(a) * math.sin(b_), -math.cos(b_), math.cos(a) * math.sin(b_))).normalized()
        o = M.chunk(None, q.uniform(.5, 1.5), i, cm, .16, 3)
        o.location = c0 + n * (R0 + .15)
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = n.to_track_quat("Z", "Y")
    IR = iron(.60)
    K.light("SUN", (-20, -10, 16), 3.4, (1, .80, .48), .02, (0, 20, 0))
    K.light("AREA", (3, -6, 5), 260, (.5, 1, .72), 3, (0, 6, 1)).visible_glossy = False
    TL = W.Dots(3200, (1, .50, .10), 1.8, "tl")
    e = np.random.default_rng(5).random((3200, 4))
    l = K.light("POINT", (0, 0, 0), 0, (1, .60, .20), .3)

    def path(s):
        x = -13 + 27 * s
        return Vector((x, 9.0 - 3.2 * s, .55 + 5.8 * (s - .5) ** 2 * 2.3 - .3))

    def anim(t, lt, u):
        s = u * .92 + .02
        p = path(s)
        IR.E.location = p
        ins = math.exp(-((s - .5) / .17) ** 2)
        IR.E.rotation_euler = (0, .35 * math.sin(lt * 1.4), lerp(.8, -.75, ease(seg(u, .5, .8))))
        IR.act(lt, (lerp(.6, -.7, ease(seg(u, .5, .8))), -.4 + .6 * u), .7 * ins, .2 - .2 * ins)
        w = e[:, 0]
        ss = s - .46 * w
        P = np.column_stack([-13 + 27 * ss, 9.0 - 3.2 * ss, .55 + 5.8 * (ss - .5) ** 2 * 2.3 - .3])
        inn = np.exp(-((ss - .5) / .15) ** 2)
        sp = .16 + 1.0 * w
        P[:, 1] += (e[:, 1] - .5) * sp
        P[:, 2] += (e[:, 2] - .5) * sp
        TL.set(P, (.010 + .034 * e[:, 3]) * inn * (1 - w) ** .7 + 1e-5)
        l.location, l.data.energy = p + Vector((0, -1.2, .3)), 420 * ins
        cam((lerp(-5.5, 5.0, ease(u)), lerp(-2.6, -3.6, u), lerp(1.5, 3.0, u)), (lerp(-4.2, 5.4, ease(u)), 9, lerp(1.7, 2.7, u)), 22, roll=lerp(-.14, .14, u))
        return {}
    return anim


def s_skip(S, T):
    """A stone skips over a lake as wide as the sky: plip, plip, plip; the stars stand in the water; at the last leap it does not come down: its ring of water becomes a ring of stars."""
    K.world((.006, .014, .013), 1)
    H_.gradient((0, 120, -40), (460, 400), [(0, (.01, .02, .015)), (.105, (.30, .15, .03)), (.14, (.16, .16, .06)), (.24, (.02, .08, .065)), (.5, (.004, .025, .026)), (1, (.003, .015, .018))], 1.)
    d = np.random.default_rng(3).random((800, 4))
    SR = W.Dots(800, (1, .92, .72), 1.8, "sr")
    SR.set(np.column_stack([-90 + 180 * d[:, 0], np.full(800, 115.), 10 + 80 * d[:, 1]]), .05 + .16 * d[:, 2] ** 4)
    K.prim("cube", "lk", K.pbr("lkw", (.012, .045, .038), .03, coat=1.), None, loc=(0, 60, -.05), scale=(140, 80, .05), size=2)
    ST = A.Rock((0, 0, 0), .16, 3, face=False)
    HP = [(-1.9, 1.6), (-.9, 3.2), (.1, 5.6), (1.0, 9.2)]
    TT = [.10, .32, .50, .64]
    RG = [[K.prim("torus", "rg", R.mat("rgw2", (.62, .52, .28), .1, coat=1., emit=(.9, .6, .2), es=.35), None, major_radius=1, minor_radius=.010 / (1 + i), major_segments=90) for i in range(3)] for _ in HP]
    SP = W.Dots(400, (.75, .72, .46), .6, "sp")
    e = np.random.default_rng(5).random((400, 4))
    K.light("AREA", (-3, -2, 4), 240, (1, .74, .36), 1.6, (0, 3, .3))
    K.light("AREA", (3, 1, 3), 120, (.45, 1, .75), 1.6, (0, 4, .3))
    st = [Vector((-3.4, .1, .9))] + [Vector((*p, .06)) for p in HP]

    def anim(t, lt, u):
        if u < TT[0]:
            f = u / TT[0]
            p = st[0].lerp(st[1], f)
        elif u < TT[3]:
            i = sum(u >= x for x in TT) - 1
            f = (u - TT[i]) / (TT[i + 1] - TT[i])
            p = st[i + 1].lerp(st[i + 2], f) + Vector((0, 0, (1.1, 1.0, .9)[i] * 4 * f * (1 - f) * .6))
        else:
            f = (u - TT[3]) / (1 - TT[3])
            p = st[4] + Vector((3.0 * f, 30 * f, 22 * f ** 1.3))
        ST.E.location = p
        ST.E.rotation_euler = (.2, 0, lt * 14)
        ST.E.scale = (.17, .17, .07)
        for (x, y), t0, rr in zip(HP, TT, RG):
            for i, o in enumerate(rr):
                r = max(0, u - t0 - .035 * i) * 4.2
                o.location, o.scale = (x, y, .012), (r + 1e-4, r + 1e-4, max(.05, 1 - r * .3))
                o.hide_render = r <= 0 or r > 3.2
        j = (e[:, 0] * 4).astype(int)
        t0 = np.array(TT)[j]
        g = np.maximum(0, u - t0) * Du
        a = 6.283 * e[:, 1]
        z = (1.2 + 1.6 * e[:, 2]) * g - 3.4 * g * g
        H = np.array(HP)[j]
        SP.set(np.column_stack([H[:, 0] + (.08 + .8 * g * e[:, 3]) * np.cos(a), H[:, 1] + (.08 + .8 * g * e[:, 3]) * np.sin(a), z]), (.006 + .014 * e[:, 3]) * (g > 0) * (z > 0) + 1e-5)
        cam((lerp(-.6, .4, ease(u)), lerp(-1.6, -1.2, u), lerp(.75, 1.2, u)), (lerp(-.7, 1.0, ease(u)), 8, lerp(.35, 2.6, ease(seg(u, .55, 1)))), 21, roll=lerp(-.07, .06, u))
        return {}
    Du = T.w(6) - .3 - T.we(5)
    return anim


def lake(k=1.):
    """The shore at evening: pebbles, still water, the wood on the other side."""
    A.air("dusk", 1.1 * k)
    K.prim("cube", "lk", K.pbr("lkw2", (.02, .075, .055), .04, coat=1.), None, loc=(0, 30, -.06), scale=(60, 27.6, .05), size=2)
    K.terrain("sh", R.mat("shg", (.22, .15, .075), 1., bump=1., bscale=16), (40, 8), 120, lambda x, y: .05 * K.fbm(x, y, 3, 3) - .055 * (y + 1.0), None).location = (0, 0, 0)
    A.Wood(170, 5, (-34, 34, 57, 66), h=(4, 7))
    q = random.Random(4)
    for i in range(120):
        x, y = q.uniform(-4, 4), q.uniform(-1.2, 2.5)
        K.prim("uv_sphere", "pb", (A.STONE, A.MOSS, A.WOOD)[i % 3]() if i % 5 else A.CREAM(), None, loc=(x, y, .04 - .055 * (y + 1)), rot=(0, 0, i), scale=(q.uniform(.04, .10), q.uniform(.03, .07), .03), segments=18, ring_count=10)
    A.key(1.1 * k, (0, 1.2, 1.2))


def s_shore(S, T):
    """Like a stone that skips on the water! Burghi wants to do it too: swings, spins twice round his axis, throws: the stone goes plop straight down before his wheel."""
    lake()
    b = A.burghi()
    ST = A.Rock((0, 0, 0), .09, 3, face=False)
    RG = [K.prim("torus", "rg", R.mat("rgw2", (.62, .52, .28), .1, coat=1., emit=(.9, .6, .2), es=.35), None, major_radius=1, minor_radius=.010, major_segments=70) for _ in range(6)]

    def anim(t, lt, u):
        sp = ease(seg(u, .20, .56))
        rz = .3 + 4 * PI * sp
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.15, 1.35, rz, z=.0 + .08 * math.sin(PI * sp), look=(.2, -.7 * (u > .7)), wide=.9 + .2 * (u > .7), brow=.3 - .8 * (u > .7), nod=.16 * (u > .72), tilt=.08 * s, arms=(1.6, lerp(1.4, 2.0, sp)), blink=lt - 2.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation.copy()
        g = seg(u, .56, .70)
        ST.E.location = h if g <= 0 else Vector((.35, 1.0, 0)) + Vector((-.05, .1, 1.0)) * (1 - g) + Vector((0, 0, .5 * math.sin(PI * g) - .12 * (g >= 1)))
        for i, o in enumerate(RG):
            r = max(0, u - .70 - .04 * (i % 3)) * 3
            o.location, o.scale = (.35, 1.0, -.08), (r + 1e-4, r * .8 + 1e-4, 1)
            o.hide_render = r <= 0
        cam((lerp(-1.1, .75, ease(u)), lerp(-1.6, -1.35, u), lerp(1.2, 1.55, u)), (.02, 1.5, lerp(1.05, .98, u)), 22, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_maybe(S, T):
    """Exactly. A beautiful idea, but not proven yet. Ziad holds the glowing sheet over the lake: a soap bubble comes from it, in it the tiny iron one on its way; he balances it on one finger, very careful."""
    lake(.95)
    z = A.ziad((-.30, 1.15, 0), .12)
    BB = K.prim("uv_sphere", "bb", K.pbr("bbg", (.95, 1, .80), .02, coat=1., alpha=.10, emit=(.8, .9, .4), es=.10), None, radius=.26, segments=70, ring_count=44)
    IR = iron(.075)
    EA = K.prim("uv_sphere", "e2", R.mat("eag2", (.05, .24, .12), .4, coat=.6, bump=.4, bscale=14, col2=(.22, .20, .05), cscale=8), None, radius=.070, segments=40, ring_count=26)
    TL = W.Dots(140, (1, .60, .16), 2., "tl")
    d = np.random.default_rng(3).random((140, 4))

    def anim(t, lt, u):
        s = math.sin(lt * 2.2)
        k = ease(seg(u, .04, .28))
        g = Vector((.18, .70, 1.28 + .02 * s))
        c = g + Vector((0, 0, .06 + .27 * k))
        BB.location = c
        BB.scale = (k * (1 + .04 * math.sin(lt * 5)) + 1e-3, k * (1 + .04 * math.sin(lt * 5 + 2)) + 1e-3, k * (1 - .04 * math.sin(lt * 5)) + 1e-3)
        EA.location, EA.scale = c + Vector((0, 0, -.05)), (k + 1e-3,) * 3
        a = lt * 1.1
        f = lambda q: np.array([.18 * math.cos(q), .10 * math.sin(q), .04 + .05 * math.cos(q)])
        IR.E.location = c + Vector(f(a)) * k
        IR.E.scale = (.045 * k + 1e-4,) * 3
        IR.act(lt, (0, 0), 0, .2)
        TL.set(np.array([np.array(c) + f(a - 2.6 * q[0]) * k + (q[1:4] - .5) * .02 for q in d]), .0035 * (1 - d[:, 0]) * k + 1e-5)
        zi(T, t, z, (-.34, -.20, .96, -.9, .3), A.grip(z, g, -.9, .25), 1., brows=.35, yaw=-.12, pitch=.12, blink=lt - 2.1)
        cam((lerp(.95, -.20, ease(u)), lerp(-1.0, -.85, u), lerp(1.3, 1.5, u)), (.0, 1.0, 1.38), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_orbit(S, T):
    """You mean the accused still goes round the sun?! The sky as a merry go round: a brass sun in the middle, on rods earth with lamp posts, and the iron one with the monocle who greets each time round; Burghi rides behind on a wooden comet and does not catch him."""
    K.world((.010, .020, .017), 1)
    d = np.random.default_rng(3).random((700, 4))
    SR = W.Dots(700, (1, .92, .72), 1.6, "sr")
    SR.set(np.column_stack([-60 + 120 * d[:, 0], np.full(700, 70.), -30 + 80 * d[:, 1]]), .03 + .11 * d[:, 2] ** 4)
    C0 = Vector((0, 3.6, 1.0))
    SN = K.prim("uv_sphere", "sn", K.pbr("snm", (1, .7, .25), .4, emit=(1, .52, .10), es=2.2), None, loc=C0, radius=.62, segments=70, ring_count=44)
    for i in range(14):
        a = i * 2 * PI / 14
        K.prim("cone", "sn", A.BRASS(), None, loc=C0 + Vector((.86 * math.cos(a), 0, .86 * math.sin(a))), rot=(0, PI / 2 - a, 0), radius1=.11, radius2=.004, depth=.32, vertices=20)
    K.light("POINT", C0 + Vector((0, -.9, .2)), 160, (1, .72, .32), .5)
    K.light("AREA", (-2.5, -2.5, 3.5), 220, (1, .80, .46), 1.5, (0, 2, 1)).visible_glossy = False
    K.light("AREA", (3, -1.5, 2.5), 120, (.45, 1, .75), 1.5, (0, 2, 1)).visible_glossy = False
    for r in (1.55, 2.45):
        K.prim("torus", "or", A.BRASS(), None, loc=C0 - Vector((0, 0, .15)), major_radius=r, minor_radius=.012, major_segments=140)
    EA = K.prim("uv_sphere", "e2", R.mat("eag2", (.05, .24, .12), .4, coat=.6, bump=.4, bscale=14, col2=(.22, .20, .05), cscale=8), None, radius=.26, segments=50, ring_count=30)
    IR = iron(.34)
    b = A.burghi()
    CO = K.empty("wc", (0, 0, 0))
    K.prim("uv_sphere", "wc", A.WOOD(), CO, scale=(.42, .26, .24), segments=50, ring_count=30)
    for i in range(3):
        K.tube("wc", [(-.30, 0, .04 * (i - 1)), (-.70, .03 * i, .10 * (i - 1) + .02), (-1.05, .0, .20 * (i - 1) + .08)], .07, (A.RUST, A.AMBER, A.RUST)[i](), CO, [1, .8, .1])

    def anim(t, lt, u):
        a = -2.3 + 3.2 * u
        o = lambda r, q, z=0.: C0 + Vector((r * math.cos(q), r * math.sin(q), z))
        EA.location = o(1.55, a * .8 + 2.4)
        EA.rotation_euler = (.4, 0, lt)
        IR.E.location = o(2.45, a + .72, .06 * math.sin(lt * 3))
        IR.E.rotation_euler = (0, .12 * math.sin(lt * 2), .35 * math.sin(lt))
        IR.act(lt, (-.7, .1), .5, .2 + .2 * math.sin(lt * 3))
        p = o(2.45, a - .30, .02 + .05 * math.sin(lt * 5))
        h = a - .30 + PI / 2
        CO.location, CO.rotation_euler = p - Vector((0, 0, .12)), (0, .10 * math.sin(lt * 5), h)
        s = math.sin(lt * 6)
        bu(T, t, lt, b, p.x, p.y, h * .5 + .35, z=p.z - .10, look=(.7, .1), wide=1., brow=.6, tilt=.10 * s, arms=(1.5, 2.3 + .3 * s), blink=lt - 1.3)
        b.scale = (.62,) * 3
        cam((lerp(-.9, 1.1, ease(u)), lerp(-2.5, -2.2, u), lerp(1.5, 2.2, u)), (lerp(-.15, .25, u), 3.0, lerp(1.10, 1.05, u)), 21, roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_gap(S, T):
    """Perhaps. So do not close the file completely. Ziad slides a match between the lids; in the gap two eyes and a monocle glitter; Burghi looks in; the eyes close; he looks at us."""
    study(.95)
    F, L_ = folder(None, .70, .48)
    F.location = (-.05, 1.22, .765)
    MT = A.match(None, (0, 0, 0), .13)
    z = A.ziad((-.95, 1.35, 0), .62)
    b = A.burghi()
    EY = []
    for s in (-1, 1):
        e = K.empty("ey", (-.05 + s * .07, .745, .905))
        K.prim("uv_sphere", "ey", K.pbr("eyc", (.9, .85, .6), .2, emit=(1, .85, .45), es=.8), e, scale=(.034, .015, .026), segments=30, ring_count=18)
        K.prim("uv_sphere", "ey", A.BLACK(), e, loc=(0, -.013, 0), scale=(.012, .006, .015), segments=20, ring_count=12)
        if s > 0:
            K.prim("torus", "ey", A.BRASS(), e, loc=(0, -.012, 0), rot=(PI / 2, 0, 0), major_radius=.040, minor_radius=.005, major_segments=40)
        EY.append(e)

    def anim(t, lt, u):
        op = ease(seg(u, .06, .24))
        L_.rotation_euler.x = -.26 * op
        s = math.sin(lt * 2.4)
        g = Vector((-.33, .76, .90))
        MT.location = g + Vector((0, 0, -.02)) if u > .10 else g + Vector((-.15, -.1, .15))
        MT.rotation_euler = (0, .12, 0)
        zi(T, t, z, None, A.grip(z, g + Vector((-.06, .0, .06)), -1.2, .8), 1 - ease(seg(u, .40, .55)) * .7, brows=.3, yaw=-.30, pitch=.22, lean=.10, blink=lt - 2.4)
        o = ease(seg(u, .34, .42)) * (1 - ease(seg(u, .66, .70)))
        for e in EY:
            e.scale = (1, 1, max(.02, o * (1 - .95 * (.52 < u < .545))))
        k = ease(seg(u, .40, .58)) * (1 - ease(seg(u, .72, .84)))
        bu(T, t, lt, b, .62 - .15 * k, 1.52, -.45 + .2 * (1 - k), z=.10 - .10 * k, look=(-.6 * k, -.8 * k), wide=.8 + .3 * (u > .72), brow=-.4, nod=.24 * k, tilt=-.18 * k + .04 * s, arms=(1.2, 1.2), blink=lt - 1.1)
        cam((lerp(.75, -.32, ease(u)), lerp(-.55, -.20, u), lerp(1.45, 1.12, u)), (lerp(-.05, -.02, u), 1.15, lerp(1.08, 1.02, u)), 26, roll=lerp(-.07, .05, u))
        return {}
    return anim
