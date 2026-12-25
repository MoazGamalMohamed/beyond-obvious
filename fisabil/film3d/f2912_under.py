"""FILM 29, scene 12: is one under us? A search under the kitchen floor; why it cannot happen today; and who was the first to light this fire.

Lines: 0 B Ziad... is there one under our kitchen? | 1 Z no; today this does not happen by itself | 2 B are you sure? very sure? | 3 Z remember: three raisins have become less than one | 4 B a poor cake... it does not light! | 5 Z that is why we add raisins in the factories | 6 B and the Earth did it without a factory! | 7 Z we thought we were the first to light this fire; and we are late... by two billion years! | 8 B the greatest delay in history!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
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
import f2904_mine as E4
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Scientific American"), (5, 5, "ScienceABC")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_creak)), dict(t0=w(0) - .3, f=live(s_board)), dict(t0=w(1) - .3, f=live(s_not)), dict(t0=w(2) - .3, f=live(s_sure)), dict(t0=w(3) - .3, f=live(s_three)), dict(t0=w(4) - .3, f=live(s_poor)),
            dict(t0=w(5) - .3, f=live(s_factory)), dict(t0=w(6) - .3, f=live(s_earth)), dict(t0=w(7) - .3, f=live(s_flag)), dict(t0=w(7) + .52 * (e(7) - w(7)), f=live(s_late)), dict(t0=w(8) - .3, f=live(s_delay))]


def torch(par=None):
    """A brass torch, its light goes along -y of its empty. Returns (E, light)."""
    E = K.empty("tch", (0, 0, 0), par)
    V.lathe("tch", [(0, 0), (.030, 0), (.030, .20), (.055, .27), (.058, .31), (.048, .31), (.03, .27), (0, .26)], O.BRASS(), E, n=40).rotation_euler.x = PI / 2
    K.prim("cylinder", "tch", K.pbr("o_tcl", (1, .9, .6), .2, emit=(1, .78, .42), es=2.), E, loc=(0, -.30, 0), rot=(PI / 2, 0, 0), radius=.046, depth=.01, vertices=40)
    bpy.ops.object.light_add(type="SPOT")
    l = bpy.context.object
    l.data.energy, l.data.spot_size, l.data.spot_blend, l.data.color, l.data.shadow_soft_size = 420, .85, .5, (1, .80, .48), .03
    l.parent, l.location, l.rotation_euler = E, (0, -.34, 0), (-PI / 2, 0, 0)
    return E, l


def s_creak(S, T):
    """Night in the kitchen: a floor board lifts by itself like a lid, a beam of light comes out, then the torch, then Burghi's hat."""
    P.kitchen(.45, win=1.55, look="nite27")
    b = U.burghi("sleuth")
    H_b = K.empty("hbd", (-.42, 1.75, .02))
    K.prim("cube", "hbd", O.WOOD(1), H_b, loc=(.42, 0, .01), scale=(.44, .24, .018), size=2, bevel=.006)
    K.prim("cube", "hol", K.pbr("o_blk", (.012, .009, .006), .95), None, loc=(0, 1.75, .003), scale=(.43, .235, .004), size=2)
    g_ = K.light("AREA", (0, 1.75, .06), 0, (1, .74, .36), .5, (0, 1.75, 3))
    U.lamplight(.35, (0, 1.6, .8))

    def anim(t, lt, u):
        k = ease(seg(u, .14, .42)) + .05 * math.sin(20 * lt) * (u < .4)
        H_b.rotation_euler.y = -1.75 * k
        g_.data.energy = 45 * k
        h = ease(seg(u, .46, .86))
        bu(T, t, lt, b, .06, 1.75, .1, z=lerp(-2.0, -.98, h), look=(.7 * math.sin(4 * lt), .1), brow=-.6, wide=.6, tilt=.05 * math.sin(3 * lt), arms=(1.6, 1.6), blink=lt - 1.9)
        cam((lerp(.85, -.15, ease(u)), lerp(-.55, -.15, u), lerp(1.15, .72, u)), (.0, 1.75, lerp(.25, .52, u)), 22, roll=lerp(.09, -.04, u))
        return {}
    return anim


def cellarfloor(k=1.):
    """Under the floor boards: joists above, pipes, earth below, old lost things (spoon, button, raisin)."""
    P.air("nite27", .8 * k, (0, 3, .8))
    K.prim("cube", "ert", K.pbr("o_ert", (.20, .13, .06), .95, bump=1.2, bscale=9, col2=(.12, .08, .04), cscale=3), None, loc=(0, 3, -.05), scale=(6, 5, .05), size=2)
    for i in range(15):
        K.prim("cube", "jst", O.WOOD(i % 2), None, loc=(-3.5 + .5 * i, 3, 2.32), scale=(.235, 5, .03), size=2, bevel=.006)
    for j in range(5):
        K.prim("cube", "jst", O.WOOD(0), None, loc=(0, .9 + 1.0 * j, 2.18), scale=(5, .06, .11), size=2, bevel=.012)
    K.prim("cube", "bkw", K.pbr("o_slb", (.30, .24, .13), .7, bump=.7, bscale=7, col2=(.20, .15, .08), cscale=3), None, loc=(0, 5.2, 1.2), scale=(6, .1, 1.4), size=2)
    for x, r in ((-1.9, .07), (1.75, .10), (2.1, .05)):
        K.tube("ppe", [(x, 3.4, 0), (x, 3.4, 1.7), (x * .8, 3.4, 1.95), (0, 3.6, 1.98)], r, U.COPPER(), None)
    q = random.Random(4)
    for i in range(26):
        U.raisin(None, .28, (q.uniform(-2, 2), q.uniform(1.4, 4), .04), i) if i % 4 == 0 else K.prim("ico_sphere", "pbl", mat("o_pb%d" % (i % 3), ((.33, .24, .12), (.14, .20, .13), (.42, .27, .10))[i % 3], .8), None, loc=(q.uniform(-2.4, 2.4), q.uniform(1.2, 4), .02), radius=q.uniform(.03, .09), subdivisions=3)
    K.light("AREA", (-2.0, -.6, 2.0), 130 * k, (1, .74, .38), .8, (0, 1.9, .9)).visible_glossy = False
    K.light("AREA", (2.4, 4.4, 1.8), 110 * k, (.45, 1, .66), .8, (0, 2, 1.)).visible_glossy = False


def s_board(S, T):
    """Ziad... is there one under our kitchen? Between the joists, torch in the claw, the beam wanders over pipes and old spoons; a clang: he jumps."""
    cellarfloor()
    b = U.burghi("sleuth")
    E, l = torch()

    def anim(t, lt, u):
        a = .8 * math.sin(2.1 * lt)
        j = math.sin(PI * seg(u, .70, .82))
        E.location, E.rotation_euler = (.42, 1.10, 1.05 + .1 * j), (.10 * math.sin(3 * lt), 0, a * .5 + 2.6)
        bu(T, t, lt, b, -.05, 1.60, .25 * math.sin(2.1 * lt), z=.10 * j, look=(.8 * math.sin(2.1 * lt + .5), .1), brow=-.7, wide=.3 + .7 * j, tilt=.05 * math.sin(4 * lt), arms=(1.2 + j, 1.7), blink=lt - .9)
        cam((lerp(-.75, .30, ease(u)), lerp(-.95, -.65, u), lerp(.95, 1.25, u)), (.05, 1.6, 1.10), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_not(S, T):
    """No; today this does not happen by itself. Ziad's head hangs down through the hatch, upside down, calm, scarf over his ear."""
    cellarfloor(1.25)
    K.prim("cube", "htc", K.pbr("o_htc", (1, .8, .5), .5, emit=(1, .74, .36), es=.7), None, loc=(.05, 1.9, 2.36), scale=(.50, .36, .01), size=2)
    hl = K.light("AREA", (.25, .5, 1.9), 60, (1, .78, .44), .6, (.05, 1.7, 1.4))
    z = P.ziad((0, 0, 0), 0)
    R_ = K.empty("ups", (.05, 1.75, 2.72))
    z.parent = R_

    def anim(t, lt, u):
        s = .07 * math.sin(2.0 * lt)
        R_.rotation_euler = (PI, s, PI)
        R_.location.z = lerp(3.4, 2.95, ease(seg(u, 0, .22)))
        zi(T, t, z, (.36, -.30, 1.70, -1.1, .2), (-.36, -.30, 1.66, -1.1, .2), 0, yaw=.12 * math.sin(1.7 * lt), brows=.4, blink=lt - 1.0)
        cam((lerp(.55, -.15, u), lerp(-.45, -.20, u), lerp(1.10, 1.30, u)), (.05, 1.7, 1.42), 23, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_sure(S, T):
    """Are you sure? Very sure? Burghi lies with his ear on the ground and the magnifier, his eye huge in the lens; a beetle passes with a crumb."""
    cellarfloor(1.15)
    b = U.burghi("sleuth")
    g_ = U.glass_(None, 1.3)
    g_ = g_[0] if isinstance(g_, tuple) else g_
    bt = K.empty("btl", (0, 0, 0))
    K.prim("uv_sphere", "btl", mat("o_btl", (.02, .15, .08), .15, coat=1.), bt, loc=(0, 0, .05), scale=(.075, .05, .042), segments=40, ring_count=24)
    K.prim("uv_sphere", "btl", G.INK(), bt, loc=(.075, 0, .045), radius=.030, segments=30, ring_count=20)
    LG = [K.tube("btl", [(x, .0, .04), (x, s * .07, .06), (x + .01, s * .10, 0)], .006, G.INK(), bt) for x in (-.04, 0, .04) for s in (-1, 1)]
    K.prim("cube", "crb", U.SPONGE(), bt, loc=(0, 0, .13), rot=(.3, .2, .4), scale=(.05, .04, .04), size=2, bevel=.012)

    def anim(t, lt, u):
        g_.location, g_.rotation_euler = (.36, .92, 1.02 + .02 * math.sin(2 * lt)), (0, .2, 0)
        bt.location = (lerp(-.9, 1.1, u), .62, .60)
        for i, o in enumerate(LG):
            o.rotation_euler.z = .3 * math.sin(26 * t + 2.1 * i)
        bu(T, t, lt, b, .05, 1.55, .0, z=-.12, look=(.5, lerp(.1, -.3, seg(u, .4, .6))), brow=-.8, wide=.9, tilt=lerp(.0, .28, ease(u)), arms=(1.0, 1.7), blink=lt - .7)
        cam((lerp(-.35, .20, u), lerp(-.70, -.50, u), lerp(1.05, 1.12, u)), (.08, 1.4, 1.02), 21, roll=lerp(.04, -.06, u))
        return {}
    return anim


def s_three(S, T):
    """Remember: three raisins have become less than one. Two round cakes float: the old one, three raisins in it wake up and glow; it turns, shrinks to today's: the raisins fade out like lamps until a single small one is left."""
    P.air("nite27", .6, (0, 3, 1))
    U.lamplight(1.05, (0, 1.9, 1.1))
    c = U.Cake(.80, .30, 0, (.30, 2.05, .86))
    R_ = [U.raisin(None, 1.25, (.30 + .46 * math.cos(a), 2.05 + .40 * math.sin(a), 1.24), i) for i, a in enumerate((-1.9, -.5, 1.7))]
    z = P.ziad((-.80, 2.25, 0), .35)

    def anim(t, lt, u):
        c.E.rotation_euler.z = .5 * lt
        for i, (r, m) in enumerate(R_):
            k = [1, 1 - seg(u, .42, .56), 1 - seg(u, .60, .74)][i]
            s = 1.25 * (lerp(1, .55, seg(u, .72, .86)) if i == 0 else max(.0001, k))
            r.scale = (s * (1 + .06 * math.sin(6 * t + i)),) * 3
            r.location.z = 1.24 - .14 * (1 - s / 1.25)
            U.ES(m, .55 * k * (1 - .6 * seg(u, .72, .86) * (i == 0)))
        zi(T, t, z, (lerp(.40, .56, u), -.36, 1.22 + .10 * math.sin(3 * lt), -.5, .5), (-.30, -.19, .98, 1.05, .35), 1, yaw=.40, pitch=.08, brows=.5, blink=lt - 1.3)
        cam((lerp(-.50, .35, ease(u)), lerp(-.80, -.50, u), lerp(1.85, 1.70, u)), (lerp(-.12, .05, u), 2.1, 1.15), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_poor(S, T):
    """A poor cake... it does not light! The chef's hat back on; he strikes match after match on the cake: pfft; the single raisin shrugs."""
    P.kitchen(.75, win=None)
    P.table(.1, .95, .63)
    c = U.Cake(.32, .15, 0, (.30, .95, .665))
    r, rm = U.raisin(None, .62, (.30, .86, .90), 3)
    b = U.burghi("chef")
    ms = []
    for i in range(6):
        ms.append(K.tube("mtc", [(-.42 + .06 * i, .62 + .03 * (i % 2), .672), (-.36 + .06 * i, .72, .680)], .006, O.WOOD(1), None))
    mt = K.empty("mtc", (0, 0, 0))
    K.tube("mtc", [(0, 0, .20), (0, 0, 0)], .008, O.WOOD(1), mt)
    fl = K.prim("ico_sphere", "flm", K.pbr("o_fz", (1, .6, .1), .4, emit=(1, .52, .08), es=6), mt, loc=(0, 0, -.02), scale=(.020, .020, .040), subdivisions=3)
    B_ = CO.Bub(24, .35, .014, .05, 2)

    def anim(t, lt, u):
        p = (u * 3) % 1
        k = ease(seg(p, .2, .55)) * (1 - ease(seg(p, .8, 1)))
        mt.location, mt.rotation_euler = (lerp(.10, .22, k), .84, lerp(1.22, .92, k)), (0, .5, 0)
        fl.scale = (.020, .020, .040 + .008 * math.sin(25 * t)) if p < .52 else (.0001,) * 3
        B_.set(t, (.24, .84, .92), float(.52 < p < .98))
        r.location.z = .90 + .02 * abs(math.sin(9 * lt)) * (p > .55)
        bu(T, t, lt, b, -.26, 1.50, .35, look=(.8, -.4), brow=lerp(.1, -.9, u), wide=.3, tilt=.06 + .05 * math.sin(5 * lt), arms=(1.0, 1.65 - .2 * k), blink=lt - .9)
        cam((lerp(.45, -.15, u), lerp(-.90, -.60, u), lerp(1.35, 1.25, u)), (.03, 1.3, 1.10), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_factory(S, T):
    """That is why we add raisins in the factories. A clean machine of glass and brass: grey cakes go in on a belt, a wheel of claws puts raisins on, cakes come out rich; Ziad turns the crank."""
    P.air("noon27", .7, (0, 3, 1))
    K.prim("cube", "flr", K.pbr("o_ffl", (.12, .20, .13), .4, coat=.5), None, loc=(0, 4, -.05), scale=(9, 7, .05), size=2)
    K.prim("cube", "fwl", mat("o_fwl", (.40, .36, .20), .7), None, loc=(0, 5.2, 2), scale=(9, .1, 2.4), size=2)
    for i in range(9):
        K.prim("cube", "fwn", K.pbr("o_fwn", (.8, .8, .5), .4, emit=(1, .85, .5), es=.5), None, loc=(-4 + i, 5.08, 2.5), scale=(.36, .02, .62), size=2, bevel=.01)
    K.prim("cube", "blt", K.pbr("o_blt", (.05, .05, .04), .6), None, loc=(.2, 2.3, .62), scale=(3.4, .30, .05), size=2, bevel=.03)
    for i in range(12):
        K.prim("cylinder", "blt", O.BRASS(), None, loc=(-2.9 + .56 * i, 1.99, .62), rot=(PI / 2, 0, 0), radius=.055, depth=.03, vertices=40, bevel=.008)
    WH = K.empty("whl", (.35, 2.3, 1.62))
    K.prim("torus", "whl", U.COPPER(), WH, rot=(PI / 2, 0, 0), major_radius=.46, minor_radius=.03, major_segments=90)
    K.prim("cylinder", "whl", O.BRASS(), WH, rot=(PI / 2, 0, 0), radius=.09, depth=.16, vertices=50, bevel=.02)
    for i in range(8):
        a = i * PI / 4
        K.tube("whl", [(0, 0, 0), (.46 * math.cos(a), 0, .46 * math.sin(a))], .016, O.BRASS(), WH)
        U.raisin(WH, .55, (.56 * math.cos(a), 0, .56 * math.sin(a)), i)
    for x in (-.28, .98):
        K.tube("whl", [(x, 2.52, .6), (x, 2.52, 1.62), (.35, 2.52, 1.62)], .035, O.WOOD(0), None)
    KC = [U.Cake(.25, .12, 40, (0, 0, 0), None, i) for i in range(6)]
    z = P.ziad((-.98, 1.80, 0), .35)
    ck = K.empty("crk", (-.52, 1.55, 1.12))
    K.tube("crk", [(0, .5, 0), (0, 0, 0), (.18, 0, 0), (.18, -.10, 0)], .018, O.BRASS(), ck)
    U.lamplight(1., (0, 1.8, 1.1))

    def anim(t, lt, u):
        WH.rotation_euler.y = -1.4 * lt
        ck.rotation_euler.y = 4.5 * lt
        for i, c in enumerate(KC):
            x = -2.4 + ((.62 * lt + .95 * i) % 5.7)
            c.E.location, c.E.rotation_euler.z = (x, 2.3, .672), .4 * lt + i
            c.show(int(lerp(3, 40, seg(x, .15, .60))))
        a = 4.5 * lt
        zi(T, t, z, (.46 + .10 * math.cos(a), -.44, 1.12 - .10 * math.sin(a), -.6, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.35, brows=.5, blink=lt - 1.0)
        cam((lerp(-.95, .55, ease(u)), lerp(-1.25, -.85, u), lerp(1.75, 1.45, u)), (lerp(-.25, .15, u), 2.2, 1.10), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_earth(S, T):
    """And the Earth did it without a factory! The Earth as a baker: the globe with a chef's hat on, eyes shut in pride, a warm spot glows on it; Burghi circles it on a flying spoon."""
    P.air("nite27", .8, (0, 3, 1.2))
    q = random.Random(9)
    for i in range(150):
        K.prim("ico_sphere", "str", K.pbr("o_str2", (1, .9, .7), .5, emit=(1, .88, .62), es=1.6), None, loc=(q.uniform(-7, 7), q.uniform(8, 10), q.uniform(-3, 6)), radius=q.uniform(.008, .022), subdivisions=1)
    E = K.empty("glb", (.15, 3.3, 1.15))
    n, h = 120, 70
    a, b_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(-PI / 2, PI / 2, h))
    X_, Y_, Z_ = np.cos(b_) * np.cos(a), np.cos(b_) * np.sin(a), np.sin(b_)
    K.prim("uv_sphere", "gls", K.pbr("o_ocn", (.02, .24, .17), .15, coat=1.), E, radius=.955, segments=100, ring_count=60)
    r = .93 + .10 * np.clip(CO.noise(2.2 * X_ + 3, 2.2 * Z_ + 1.7 * Y_, 4) * 1.4 - .1, 0, .6)
    K.mesh("glb", np.stack([r * X_, r * Y_, r * Z_], -1).reshape(-1, 3), U.grid(n, h), K.pbr("o_lnd2", (.38, .19, .06), .9, bump=.8, bscale=9, col2=(.14, .27, .06), cscale=2.2), E)
    K.light("SUN", (0, 0, 9), 2.6, (1, .80, .50), .05, (.55, .9, -.25))
    HT = K.empty("hat", (.05, 3.28, 2.04))
    w_ = K.pbr("o_cht", (.66, .60, .46), .8, sss=.2)
    K.prim("cylinder", "cht", w_, HT, loc=(0, 0, .10), radius=.42, depth=.26, vertices=80, bevel=.02)
    for i in range(8):
        K.prim("ico_sphere", "cht", w_, HT, loc=(.33 * math.cos(i * PI / 4), .33 * math.sin(i * PI / 4), .33), scale=(.24, .24, .20), subdivisions=4)
    K.prim("ico_sphere", "cht", w_, HT, loc=(0, 0, .42), scale=(.34, .34, .22), subdivisions=4)
    HT.rotation_euler.y = -.06
    for s in (-1, 1):
        K.tube("eys", [(.15 + s * .30 - .13, 2.40, 1.28), (.15 + s * .30, 2.36, 1.20), (.15 + s * .30 + .13, 2.40, 1.28)], .022, G.INK(), None)
    K.tube("eys", [(-.05, 2.37, .92), (.15, 2.34, .84), (.35, 2.37, .92)], .020, G.INK(), None)
    hs = K.prim("ico_sphere", "hsp", K.pbr("o_hsp", (1, .5, .1), .4, emit=(1, .42, .05), es=1.2), None, loc=(.62, 2.52, .82), radius=.05, subdivisions=3)
    b = U.burghi("chef")
    sp = P.spoon((0, 0, 0))
    sp = sp[0] if isinstance(sp, tuple) else sp

    def anim(t, lt, u):
        E.rotation_euler.z = .35 * lt
        hs.scale = (1 + .4 * math.sin(7 * t),) * 3
        a = lerp(PI + .5, 2 * PI + .3, ease(u))
        x, y = .15 + 1.35 * math.cos(a), 3.2 + 1.45 * math.sin(a)
        zz = .55 + .12 * math.sin(3 * lt)
        bu(T, t, lt, b, x, y, .3 * math.cos(a), z=zz - .28, look=(.5, .2), brow=.9, wide=.5, tilt=-.14, arms=(1.8, 2.3 + .2 * math.sin(8 * lt)), blink=lt - .7)
        b.scale = (.62,) * 3
        sp.location, sp.rotation_euler, sp.scale = (x + .1, y, zz - .24), (PI / 2, 0, PI / 2), (1.6,) * 3
        cam((lerp(-.75, .55, ease(u)), lerp(-1.6, -1.2, u), lerp(1.0, 1.45, u)), (.12, 3.0, 1.32), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_flag(S, T):
    """We thought we were the first to light this fire. Ziad climbs a rock with a small flag, plants it proudly: first!; behind him in the dark..."""
    P.air("nite27", .8, (0, 3, 1.4))
    o_ = V.lathe("rck", [(2.2, -1), (1.5, .1), (1.1, .5), (.75, .82), (.5, .92), (0, .95)], K.pbr("o_slb", (.30, .24, .13), .7, bump=1., bscale=5, col2=(.20, .15, .08), cscale=3), None, n=40)
    o_.location = (0, 2.4, -.75)
    U.lamplight(.95, (0, 2.2, 1.4))
    z = P.ziad((-.10, 2.35, .18), .15)
    F = K.empty("flg", (0, 0, 0))
    K.tube("flg", [(0, 0, 0), (0, 0, 1.35)], .018, O.WOOD(1), F)
    n = 24
    a, c = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, 12))
    o = K.mesh("flg", np.zeros((n * 12, 3)), U.grid(n, 12), mat("o_flg", (.05, .34, .20), .7), F)
    o.modifiers.new("t", "SOLIDIFY").thickness = .006

    def anim(t, lt, u):
        k = ease(seg(u, .20, .45))
        A.put(o, np.stack([.52 * a, .06 * a * np.sin(8 * a - 7 * t), 1.0 + .32 * c + .02 * a * np.sin(6 * a - 6 * t)], -1).reshape(-1, 3))
        F.location, F.rotation_euler = (.34, 1.98, lerp(.55, .12, k)), (0, .06 * math.sin(3 * lt), 0)
        zi(T, t, z, (.42, -.36, lerp(1.35, 1.0, k), -1.2, .1), (-.30, -.10, .98, .4, .2), 1, yaw=-.1, pitch=-.10, brows=.9, blink=lt - 1.0)
        cam((lerp(.55, -.35, ease(u)), lerp(-.75, -1.05, u), lerp(1.05, 1.25, u)), (.10, 2.2, 1.35), 20, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_late(S, T):
    """And we are late... by two billion years! The light comes on behind him: a whole wall of glowing ovens with dust and cobwebs, and Sir Alga in front, with a cup of tea, lifts his hat: good evening."""
    E7.rock(3.4, .55, (0, 3, 1.4))
    OV = [U.Oven((-1.9 + .95 * i, 3.4 + .1 * (i % 2), 0), .9, 0, i + 1, 13) for i in range(5)]
    A_ = U.Alga(1.15)
    A_.set(0, .62, 1.75)
    z = P.ziad((-.45, 1.85, 0), .10)
    l = K.light("AREA", (0, 1.2, 3.0), 0, (1, .74, .36), 1.6, (0, 2.4, .6))
    F = K.empty("flg", (0, 0, 0))
    K.tube("flg", [(0, 0, 0), (0, 0, 1.0)], .016, O.WOOD(1), F)
    K.prim("cube", "flg", mat("o_flg", (.05, .34, .20), .7), F, loc=(.17, 0, .86), scale=(.16, .006, .12), size=2)

    def anim(t, lt, u):
        for i, o in enumerate(OV):
            o.heat(seg(u, .05 + .06 * i, .12 + .06 * i) * (.75 + .25 * math.sin(3 * t + i)))
        l.data.energy = 110 * seg(u, .05, .35)
        h = ease(seg(u, .55, .72))
        A_.set(t, .52, 1.55, 0, -.35, bow=.5 * h, hat=1.1 * h, wide=.1, blink=lt - .7, look=(-.5, .5))
        F.location, F.rotation_euler = (.02, 1.42, lerp(.55, .10, seg(u, .3, .5))), (0, lerp(.1, 1.0, ease(seg(u, .35, .6))), 0)
        zi(T, t, z, (.42, -.40, lerp(1.1, .92, seg(u, .3, .6)), -1.0, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(-.1, .55, ease(seg(u, .20, .45))), pitch=lerp(-.05, .12, seg(u, .3, .5)), brows=lerp(.3, 1, seg(u, .25, .4)), blink=lt - 1.3)
        cam((lerp(-.20, .15, u), lerp(-.35, -1.05, ease(u)), lerp(1.45, 1.20, u)), (.05, 2.0, lerp(1.25, .98, u)), 20, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_delay(S, T):
    """The greatest delay in history! Burghi writes a late note for all mankind on a long strip that unrolls to the floor and out of the picture; a stamp; a sigh."""
    P.kitchen(.8, win=None)
    P.table(.1, .95, .63)
    b = U.burghi("sleuth")
    n = 90
    pp = mat("o_pp", (.72, .62, .40), .8)
    a, c = np.meshgrid(np.linspace(-1, 1, 6), np.linspace(0, 1, n))
    o = K.mesh("stp", np.zeros((6 * n, 3)), U.grid(6, n), pp, None)
    o.modifiers.new("t", "SOLIDIFY").thickness = .003
    LN = [K.prim("cube", "lns", G.INK(), None, scale=(.07 + .03 * math.sin(3 * i), .008, .002), size=2) for i in range(9)]
    pn = K.empty("pen", (0, 0, 0))
    K.tube("pen", [(0, 0, 0), (0, 0, .28)], .011, O.GOLD(), pn)

    def anim(t, lt, u):
        L_ = lerp(.35, 3.2, ease(u))
        s = c * L_
        y = np.where(s < .55, 1.10 - s, np.where(s < 1.2, .55 - .05 * np.sin((s - .55) * 5), .55 - (s - 1.2) * .7))
        zz = np.where(s < .55, .672, np.where(s < 1.2, .672 - (s - .55), .02 + .02 * np.sin(9 * s)))
        A.put(o, np.stack([.18 + .13 * a, y, zz], -1).reshape(-1, 3))
        d = (.9 * lt) % .10
        for i, l in enumerate(LN):
            sy = .10 + .10 * i * .5 + d * .5
            l.location = (.18, 1.10 - sy, .677)
        pn.location, pn.rotation_euler = (.24 + .05 * math.sin(13 * lt), 1.06, .68 + .008 * math.sin(21 * lt)), (.5, .35, 0)
        bu(T, t, lt, b, -.12, 1.55, .15, look=(.4, lerp(-.6, .1, seg(u, .65, .8))), brow=.2, wide=.2 + .4 * (u > .7), tilt=.07, arms=(1.0, 1.55), blink=lt - .7)
        cam((lerp(-.65, .30, ease(u)), lerp(-1.15, -.90, u), lerp(1.55, 1.30, u)), (.05, 1.3, lerp(1.05, 1.0, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim
