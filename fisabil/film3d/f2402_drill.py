"""FILM 24, scene 2: 1986. A drill looks for firm ground and finds a room without a door."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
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
SOURCES = [(1, 1, "BBC Wildlife"), (3, 3, "Courthouse News")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .30
    m3 = w(3) + (e(3) - w(3)) * .26
    f3 = w(3) + (e(3) - w(3)) * .66
    m7 = w(7) + (e(7) - w(7)) * .52
    m9 = w(10) + (e(10) - w(10)) * .5
    return [dict(t0=0, f=live(s_back)), dict(t0=w(0) - .3, f=live(s_dig)), dict(t0=w(1) - .3, f=live(s_luck)), dict(t0=m1, f=live(s_plant)), dict(t0=e(1) + .1, f=live(s_free)), dict(t0=w(2) - .3, f=live(s_ground)), dict(t0=w(3) - .3, f=live(s_void)), dict(t0=m3, f=live(s_man)),
            dict(t0=f3, f=live(s_nodoor)), dict(t0=w(4) - .3, f=live(s_gold)), dict(t0=w(5) - .3, f=live(s_legs)), dict(t0=w(6) - .3, f=live(s_nobody)), dict(t0=w(7) - .3, f=live(s_same)), dict(t0=m7, f=live(s_advert)), dict(t0=w(8) - .3, f=live(s_forgot)), dict(t0=w(9) - .3, f=live(s_what)),
            dict(t0=w(10) - .3, f=live(s_wrote)), dict(t0=w(11) - .3, f=live(s_go))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def worker(x, y, rot=0., k=0, h=None):
    """A drill man: an ochre or green jacket, a round helmet."""
    M_ = A.Man((x, y, h(x, y) if h else 0), rot, ((.55, .30, .05), (.06, .22, .12), (.42, .16, .04))[k % 3], hat="cap", beard=((.16, .08, .03), None, (.36, .30, .20))[k % 3], skin=((.60, .36, .22), (.42, .24, .14), (.66, .44, .28))[k % 3], pants=(.10, .12, .08))
    V.lathe("wh", [(.255, .10), (.26, .115), (.205, .125), (.19, .20), (.12, .29), (0, .325)], K.pbr("u_whl%d" % (k % 2), ((.70, .46, .05), (.70, .62, .40))[k % 2], .35, coat=.8), M_.H, n=50, sy=1.05)
    return M_


def dirt(n=160, seed=1, col=(.46, .28, .08)):
    """Earth that flies from a point. Returns set(t since the start, centre, power)."""
    D_ = W.Dots(n, col, .05, "u_drt%d" % seed)
    q = np.random.default_rng(seed).random((n, 4))

    def f(t, c, k=1.):
        a = 6.283 * q[:, 0]
        s = (t * 1.1 + q[:, 1]) % 1
        v = .5 + 1.1 * q[:, 2]
        z = 1.9 * v * s - 2.6 * s * s
        D_.set(np.column_stack([c[0] + v * s * np.cos(a), c[1] + v * s * np.sin(a), c[2] + np.maximum(z, 0)]), (.010 + .022 * q[:, 3]) * k * (z > -.05) + 1e-6)
    return f


def s_back(S, T):
    """The field runs back: sun up, sun down, stubble, green corn, stubble; the lid closes to grass; an old lorry comes backwards out of the dust and unloads a tower that builds itself."""
    h = U.field("noon24", 1., 21)
    z0 = h(0, .6)
    RG = U.Rig((.2, 3.6, h(.2, 3.6)), 1.)
    LD = U.Lid((-1.1, .7, h(-1.1, .7)))
    SU = K.light("SUN", (0, 0, 10), 3, (1, .80, .48), .03, (0, 0, 0))
    CO = [bpy.data.objects.new("crn", None) for _ in range(0)]
    q = random.Random(4)
    gr = mat("u_cor", (.10, .26, .035), .8, col2=(.24, .34, .05), cscale=3)
    CR = K.empty("crn", (0, 0, 0))
    for i in range(420):
        x, y = q.uniform(-5, 5), q.uniform(-.6, 9)
        if math.hypot(x + 1.1, y - .7) > .8 and math.hypot(x - .2, y - 3.6) > 1.1:
            K.tube("crn", [(x, y, h(x, y)), (x + q.uniform(-.05, .05), y, h(x, y) + .30), (x + q.uniform(-.2, .2), y - .05, h(x, y) + .52)], .012, gr, CR, [1, 1, .2])

    def anim(t, lt, u):
        p = (u * 3.5) % 1
        SU.rotation_euler = (.5, lerp(1.25, -1.25, p), 0)
        SU.data.energy = 4.2 * math.sin(PI * p) ** .7
        CR.scale = (1, 1, max(.001, math.sin(PI * seg(u, .15, .75)) ** .8))
        k = ease(seg(u, .55, .95))
        RG.E.scale = (1, 1, max(.001, k + .06 * math.sin(14 * k) * (1 - k)))
        RG.set(.2, 4 * lt)
        LD.E.location.z = h(-1.1, .7) - .5 * ease(seg(u, .25, .5))
        cam((lerp(-1.6, -.2, ease(u)), lerp(-1.6, -2.7, ease(u)), lerp(.7, 1.0, u) + z0), (lerp(-.9, .15, ease(u)), 2.2, lerp(.35, 1.75, ease(u)) + z0), 20, roll=lerp(-.09, .04, u))
        return {}
    return anim


def s_dig(S, T):
    """How did they find this house at all? In the middle of 1986: the drill roars, earth flies, Burghi stands beside it with a parasol against the clods and shouts his question."""
    h = U.field("noon24", 1., 22, lid_at=(.75, 1.4))
    z0 = h(0, .6)
    RG = U.Rig((.95, 1.9, h(.95, 1.9)), .80)
    b = U.burghi()
    df = dirt(200)
    n = 28
    UM = K.empty("um", (0, 0, 0))
    v = [(0, 0, .16)] + [(.42 * math.cos(2 * PI * i / n) * r, .42 * math.sin(2 * PI * i / n) * r, .16 - .15 * r * r - .012 * (r == 1) * (i % 4 == 0)) for r in (.35, .7, 1) for i in range(n)]
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(2) for i in range(n)]
    K.mesh("um", v, f, mat("u_umb", (.52, .20, .03), .8, col2=(.70, .54, .22), cscale=5), UM).modifiers.new("s", "SOLIDIFY").thickness = .006
    K.prim("cylinder", "um", U.WALN(), UM, loc=(0, 0, -.18), radius=.010, depth=.66, vertices=14)
    U.key(.6, (0, .5, 1.))

    def anim(t, lt, u):
        s = .012 * math.sin(60 * lt)
        RG.set(.3 + .25 * lt, 9 * lt)
        RG.E.location.x = .95 + s
        df(lt, (.95, 1.9, h(.95, 1.9) + .1), 1.)
        bu(T, t, lt, b, -.45 + .3 * s, .45, .25, z=z0, look=(lerp(.7, -.1, ease(seg(u, .3, .5))), .1), wide=.8, brow=.8, tilt=.05 * math.sin(7 * lt), arms=(1.4, 2.55), blink=lt - 1.)
        bpy.context.view_layer.update()
        UM.location = claw(1) + Vector((.0, 0, .50))
        UM.rotation_euler = (.10 * math.sin(5 * lt), .30 + .06 * math.sin(8 * lt), 2 * lt)
        cam((lerp(-.85, .05, ease(u)), lerp(-1.95, -1.75, u), lerp(.85, 1.0, u) + z0), (lerp(.0, .22, u), .7, lerp(1.15, 1.10, u) + z0), 20, roll=lerp(.06, -.05, u) + s)
        return {}
    return anim


def s_luck(S, T):
    """By chance. Ziad throws a coin; it falls on its edge, runs over the drill table and drops straight into the bore hole."""
    h = U.field("noon24", 1., 23)
    z0 = h(0, .4)
    z = U.ziad()
    TB = K.prim("cylinder", "tb", U.IRON(), None, loc=(.42, -.12, z0 + .62), radius=.30, depth=.06, vertices=60, bevel=.012)
    K.prim("cylinder", "tb", U.IRON(), None, loc=(.42, -.12, z0 + .30), radius=.06, depth=.64, vertices=30)
    K.prim("cylinder", "tb", U.INK(), None, loc=(.42, -.12, z0 + .651), radius=.045, depth=.006, vertices=36)
    K.prim("torus", "tb", U.COPPER(), None, loc=(.42, -.12, z0 + .652), major_radius=.050, minor_radius=.009, major_segments=40)
    CN = K.prim("cylinder", "cn", U.BRASS(), None, radius=.036, depth=.007, vertices=44, bevel=.002)
    U.key(.75, (0, .3, 1.))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.32, .50, z0), (0, 0, .30)
        f = seg(u, .16, .52)
        zi(T, t, z, None, (-.06, -.46, lerp(1.10, 1.30, math.sin(PI * seg(u, .05, .28))), -.2, .2), 1, yaw=.25, pitch=lerp(.0, .22, seg(u, .4, .7)), brows=.8, blink=lt - 1.3)
        a = Vector((-.26, -.02, z0 + 1.30))
        if f < 1:
            p = a.lerp(Vector((.62, -.28, z0 + .69)), f) + Vector((0, 0, 1.5 * f * (1 - f)))
            CN.location, CN.rotation_euler = p, (PI / 2, 0, 16 * f)
        else:
            g = seg(u, .52, .88)
            r, an = .24 * (1 - g) ** .8, -.6 + 9 * g ** 1.5
            CN.location = (.42 + r * math.cos(an), -.12 + r * math.sin(an), z0 + .69 - .5 * seg(u, .88, .96))
            CN.rotation_euler = (PI / 2, 14 * g, an + PI / 2)
        cam((lerp(.05, .35, ease(u)), lerp(-2.45, -1.15, ease(u)), lerp(1.40, 1.15, u) + z0), (lerp(-.05, .30, ease(u)), .2, lerp(1.22, .78, ease(u)) + z0), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_plant(S, T):
    """Workers were looking for ground for a power plant. Three round men carry a model of the plant over the field, set it down here, shake their heads, carry it on; the model is heavier than they are."""
    h = U.field("noon24", 1., 24)
    W_ = [worker(0, 0, 0, i) for i in range(3)]
    PM = K.empty("pm", (0, 0, 0))
    c = K.pbr("u_pml", (.66, .56, .34), .6, bump=.2, bscale=14)
    K.prim("cube", "pm", U.WALN(), PM, loc=(0, 0, .02), scale=(.80, .34, .03), size=2, bevel=.01)
    for x, s in ((-.48, 1.), (-.06, .85)):
        e = K.empty("pmt", (x, .02, .05), PM)
        V.lathe("pm", [(.20 * s, 0), (.155 * s, .16 * s), (.128 * s, .32 * s), (.140 * s, .47 * s), (.128 * s, .47 * s), (.115 * s, .32 * s)], c, e, n=60)
    K.prim("cube", "pm", K.pbr("u_pmg", (.10, .30, .16), .6), PM, loc=(.44, .0, .17), scale=(.26, .20, .13), size=2, bevel=.01)
    for i in range(4):
        K.prim("cube", "pm", X.AMB(1.2), PM, loc=(.27 + .115 * i, -.202, .18), scale=(.032, .004, .045), size=2)
    SM = [K.prim("uv_sphere", "psm", X.PUFF(.5, (.86, .84, .66)), None, segments=26, ring_count=16) for _ in range(10)]
    for o in SM:
        X.thin(o)
    U.key(.6, (0, 1, .8))

    def anim(t, lt, u):
        a, b = seg(u, .0, .38), seg(u, .62, 1.)
        x = lerp(-1.6, .0, ease(a)) + 1.5 * b ** 1.4
        dn = ease(seg(u, .36, .44)) * (1 - ease(seg(u, .60, .66)))
        go = (u < .37) or (u > .64)
        for i, m in enumerate(W_):
            xx = x - .62 + .62 * i
            m.E.location = (xx, 1.25 + .30 * (i == 1), h(xx, 1.3))
            m.E.rotation_euler.z = lerp(.9, .0, dn)
            m.walk(9 * t + i, 1. if go else 0)
            m.arm(-1, (-.20, -.30, lerp(.95, .60, dn)))
            m.arm(1, (.20, -.30, lerp(.95, .60, dn)))
            m.look(.5 * math.sin(9 * lt + i) * dn, -.2 * dn)
        z_ = h(x, 1.) + lerp(.86, .10, dn) + .02 * abs(math.sin(9 * t)) * go
        PM.location, PM.rotation_euler = (x, .90, z_), (0, .04 * math.sin(9 * t) * go, 0)
        for i, o in enumerate(SM):
            f = (lt * .5 + i / 10) % 1
            s = (-.48, -.06)[i % 2]
            o.location = (x + s - .3 * f, .92, z_ + .5 + .55 * f)
            o.scale = (.05 + .16 * f,) * 3
        cam((lerp(-.9, .5, ease(u)), lerp(-2.4, -2.1, u), lerp(1.2, 1.0, u)), (lerp(-.35, .45, ease(u)), 1.1, lerp(.80, .72, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def cut(seed=1, room=True):
    """The ground cut open: grass, layers of rock, and in the middle of the rock a dark empty room. Returns the drill's x."""
    K.world((.05, .06, .04), 1)
    n, m = 190, 120
    v, c = [], []
    for j in range(m):
        z = lerp(.0, -7.0, j / (m - 1))
        for i in range(n):
            x = lerp(-7, 7, i / (n - 1))
            f = K.fbm(x * .55, z * .7, seed, 4)
            y = .16 * K.fbm(x * 1.7, z * 1.7, seed + 3, 4)
            d = math.hypot(x / 2.5, (z + 4.75) / 1.05) + .16 * f
            y += 2.4 * (1 - ease(seg(d, .82, 1.06))) if room else 0
            v.append((x, y, z + (.06 * K.fbm(x, 0, seed, 3) if j == 0 else 0)))
            c.append(U.strata(max(0, -z * 3.0 + 1.1 * f)) * (1 + .3 * f) * lerp(1, .55, 1 - ease(seg(d, .82, 1.06)) if room else 0))
    o = K.mesh("cut", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .8, 1.3, 7), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    H_.gradient((0, 40, -24), (130, 60), [(0, (.90, .72, .36)), (.46, (.90, .72, .36)), (.62, (.42, .64, .46)), (1, (.03, .30, .32))], 1.)
    K.mesh("cug", [(-7, 0, .02), (7, 0, .02), (14, 30, .3), (-14, 30, .3)], [(0, 1, 2, 3)], mat("u_gr", (.40, .26, .075), .95, bump=1.4, bscale=10, col2=(.25, .16, .05), cscale=1.4), None, smooth=False)
    K.light("AREA", (-2.5, -6, 2.5), 900, (1, .80, .50), 2.5, (0, 0, -3)).visible_glossy = False
    K.light("AREA", (4, -5, -3), 260, (.45, 1, .70), 2., (0, 0, -4)).visible_glossy = False


def s_free(S, T):
    """The drill howls... and spins free. The earth cut open: the pipe eats through brown, ochre, cream; one last shell of stone; it breaks through into a dark room and hangs in nothing, turning."""
    cut(2)
    RG = U.Rig((0, .35, .02), .62)
    P = RG.P
    P.parent = None
    P.scale = (.62,) * 3
    BT = K.empty("bit", (0, 0, 0))
    K.prim("cone", "bit", U.STEEL(), BT, loc=(0, 0, .0), rot=(PI, 0, 0), radius1=.085, radius2=.02, depth=.20, vertices=30)
    for i in range(3):
        a = 2.094 * i
        K.prim("uv_sphere", "bit", U.COPPER(), BT, loc=(.045 * math.cos(a), .045 * math.sin(a), -.05), radius=.040, segments=18, ring_count=12)
    df = dirt(180, 3, (.56, .40, .16))
    for i in range(12):
        K.prim("cylinder", "ppl", U.STEEL(), BT, loc=(0, 0, .35 + .55 * i), radius=.034, depth=.55, vertices=24)
        K.prim("cylinder", "ppl", U.COPPER(), BT, loc=(0, 0, .10 + .55 * i), radius=.044, depth=.05, vertices=24)
    P.hide_render = True
    for o in P.children:
        o.hide_render = True
    L_ = K.light("POINT", (0, -.6, -4.4), 0, (.6, 1, .55), .3)

    def anim(t, lt, u):
        k = seg(u, .0, .50)
        z = lerp(-1.6, -3.62, k)
        g = seg(u, .50, .62)
        z -= .75 * ease(g) + .10 * math.exp(-5 * max(0, u - .62)) * math.sin(40 * u) * (u > .62)
        BT.location = (.0, -.02, z)
        BT.rotation_euler = (.02 * math.sin(5 * lt) * g, .03 * math.sin(4 * lt) * g, 22 * lt)
        df(lt, (0, -.05, z - .05), 1. if u < .56 else 0)
        L_.data.energy = 60 * g
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.4, -3.9, u), lerp(-1.2, -3.8, ease(u))), (0, 0, lerp(-1.7, -4.2, ease(seg(u, 0, .8)))), 24, roll=lerp(-.08, .06, u) + .006 * math.sin(50 * lt) * (u < .5))
        return {}
    return anim


def s_ground(S, T):
    """Where has the ground gone?! Burghi lies flat on the drill table and looks down the hole; from below, up through the pipe hole: his eye fills the round light."""
    K.world((.012, .010, .005), 1)
    b = U.burghi()
    n, m = 70, 40
    v = [((.32 + .06 * K.fbm(math.cos(2 * PI * i / n), math.sin(2 * PI * i / n), j * .14, 3)) * math.cos(2 * PI * i / n), (.32 + .06 * K.fbm(math.cos(2 * PI * i / n), math.sin(2 * PI * i / n), j * .14, 3)) * math.sin(2 * PI * i / n), 2.4 - .10 * j) for j in range(m) for i in range(n)]
    K.mesh("hol", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], U.HONEY(0), None)
    sk = K.mesh("sky", [(-9, -9, 7), (9, -9, 7), (9, 9, 7), (-9, 9, 7)], [(0, 1, 2, 3)], K.pbr("u_sky", (.10, .36, .32), 1., emit=(.22, .62, .50), es=.8), None, smooth=False)
    K.light("AREA", (.16, -.14, 1.5), 34, (1, .76, .42), .22, (0, 0, 3.0)).visible_glossy = False
    K.light("POINT", (-.12, .10, .4), 9, (1, .62, .24), .12).visible_glossy = False
    D_ = W.Dots(60, (.80, .56, .20), .3, "u_fal")
    r_ = np.random.default_rng(3).random((60, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .35))
        bu(T, t, lt, b, .0, .0, .0, z=0, look=(.35 * math.sin(3 * lt), .25 * math.sin(2.2 * lt)), wide=1.2, brow=1, tilt=.05 * math.sin(3 * lt), arms=(2.4, 2.4), blink=lt - 1.0)
        b.location, b.rotation_euler = (0, 0, 0), (PI / 2, 0, 0)
        bpy.context.view_layer.update()
        q = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.25, .20))
        b.location = Vector((lerp(.7, 0, k), 0, 2.62)) - q
        q = (lt * .6 + r_[:, 0]) % 1
        D_.set(np.column_stack([.26 * (r_[:, 1] - .5) * 2, .26 * (r_[:, 2] - .5) * 2, 2.3 - 3.2 * q * q]), .003 + .007 * r_[:, 3])
        cam((.05 * math.sin(lt), .05 * math.cos(lt), lerp(-.3, .75, ease(u))), (0, .001, 3), 24, roll=lerp(-.4, .3, u))
        return {}
    return anim


def s_void(S, T):
    """Beneath them: nothing. The whole crew stands on a thin shell of earth, tiny, round the tower; under their boots the dark room yawns, as wide as the picture."""
    cut(5)
    RG = U.Rig((0, .9, .02), .50)
    W_ = [worker(x, .55, r, i) for i, (x, r) in enumerate(((-1.0, .5), (.85, -.4), (1.5, -.7)))]
    for m in W_:
        m.E.scale = (.62,) * 3
    for i in range(9):
        K.prim("cylinder", "ppl", U.STEEL(), None, loc=(0, -.02, .0 - .55 * i), radius=.028, depth=.55, vertices=24)
    HZ = U.Haze(8, ((-1.8, 1.8), (.2, 1.4), (-5.4, -4.4)), 4, a=.30, r=(.5, 1.))
    L_ = K.light("POINT", (0, .5, -5.2), 90, (.50, 1, .45), .4)

    def anim(t, lt, u):
        RG.set(.2, 2 * lt)
        HZ.set(t)
        for i, m in enumerate(W_):
            m.look(.3 * math.sin(2 * lt + i), -.5)
            m.arm(1, (.30, -.20, .9 + .3 * math.sin(6 * lt + i)))
        L_.data.energy = 90 * (1 + .1 * math.sin(3 * lt))
        cam((lerp(.8, -.4, ease(u)), lerp(-5.2, -6.6, u), lerp(-.2, -2.2, ease(u))), (0, 0, lerp(-.2, -2.6, ease(u))), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_man(S, T):
    """One man went down to look. A small round man with a lamp hangs on a rope and turns slowly, bigger and bigger the dark round him; his light finds stone, far away."""
    h = U.hall((6.5, 7, 4.6), (0, 1.), seed=22, k=.8, doors=((2.6, 1.6, .9),), stones=8)
    M_ = worker(0, 0, 0, 0)
    M_.E.scale = (.85,) * 3
    RO = U.Rope(.014)
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=60)
    LL.data.color = (1, .66, .30)
    KS = K.light("AREA", (-1.6, -1.6, 3), 110, (1, .78, .46), .7, (0, 1., 1.6))
    KS.visible_glossy = False
    n = 160
    D_ = W.Dots(n, (.90, .70, .32), .4, "u_mot")
    r_ = np.random.default_rng(5).random((n, 4))

    def anim(t, lt, u):
        z = lerp(3.6, 1.1, ease(u) * .85 + .15 * u)
        KS.location = (-1.6, -1.6, z + 1.2)
        a = .9 * math.sin(.9 * lt) + .4
        p = Vector((.12 * math.sin(1.3 * lt), 1.0, z))
        M_.E.location, M_.E.rotation_euler = p, (0, .08 * math.sin(1.7 * lt), a)
        M_.sit(.5)
        M_.arm(-1, (-.10, -.12, 1.55))
        M_.arm(1, (.36, -.34, .95))
        M_.look(.5 * math.sin(1.1 * lt), -.15)
        q = p + Matrix.Rotation(a, 3, "Z") @ Vector((.36, -.38, .95)) * .85
        CL.location = q - Vector((0, 0, .34))
        RO.set((0, 1., 6.5), p + Vector((0, 0, 1.30)))
        D_.set(np.column_stack([-3 + 6 * r_[:, 0] + .1 * np.sin(t + 9 * r_[:, 1]), -.5 + 4 * r_[:, 1], .2 + 4 * r_[:, 2] + .1 * np.sin(.7 * t + 9 * r_[:, 3])]), .003 + .006 * r_[:, 3])
        cam((lerp(-1.6, 1.1, ease(u)), lerp(-2.5, -2.2, u), lerp(2.3, 1.3, u)), (0, 1., lerp(3.9, 1.8, ease(u))), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_nodoor(S, T):
    """And found a cave that has no door. He walks along the wall with his lamp, knocks here, knocks there, presses a bell that he has drawn himself; no door."""
    h = U.hall((4.6, 3.6, 2.8), (0, .9), seed=23, k=.75, doors=(), stones=10)
    M_ = worker(0, 0, 0, 0)
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=70)
    DR = K.tube("dr", [(1.02, 2.55, .15), (1.0, 2.6, 1.0), (1.12, 2.62, 1.55), (1.5, 2.62, 1.75), (1.88, 2.62, 1.55), (1.95, 2.6, 1.0), (1.93, 2.55, .15)], .016, U.CREAM(), None)
    KN_ = K.prim("uv_sphere", "dr", U.CREAM(), None, loc=(1.80, 2.50, .92), radius=.035, segments=20, ring_count=14)
    U.key(.35, (0, 1.4, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .62))
        x = lerp(-1.4, .95, k)
        g = seg(u, .62, .70)
        M_.E.location = (x, 1.75, h(x, 1.75))
        M_.E.rotation_euler.z = lerp(PI - .7, PI - .25, g) if u < .84 else lerp(PI - .25, .1, ease(seg(u, .84, .95)))
        M_.walk(8 * t, 1 - g)
        M_.arm(-1, (-.28, -.34, 1.0))
        M_.arm(1, (.22, -.42 - .06 * math.sin(16 * lt), 1.15))
        M_.look(0, .1)
        a = M_.E.rotation_euler.z
        CL.location = Vector((x, 1.75, .62)) + Matrix.Rotation(a, 3, "Z") @ Vector((-.30, -.38, 0))
        DR.data.bevel_factor_end = max(.001, seg(u, .40, .60))
        KN_.hide_render = u < .6
        cam((lerp(-1.0, .7, ease(u)), lerp(-2.1, -1.7, u), lerp(1.2, 1.1, u)), (lerp(-.7, .95, ease(u)), 1.8, lerp(.95, 1.0, u)), 22, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_gold(S, T):
    """And what did he find in there? Gold? Burghi's eyes are two coins; a treasure chest that he has brought with him opens: a sandwich."""
    h = U.field("noon24", 1., 25)
    z0 = h(0, .4)
    b = U.burghi()
    HD = bpy.data.objects["b_head"]
    CO = []
    for q in (-1, 1):
        e = K.empty("coi", (q * .115, -.292, .27), HD)
        K.prim("cylinder", "co", U.BRASS(), e, rot=(PI / 2, 0, 0), radius=.080, depth=.014, vertices=60, bevel=.004)
        K.prim("torus", "co", U.BRASS(), e, loc=(0, -.008, 0), rot=(PI / 2, 0, 0), major_radius=.064, minor_radius=.005, major_segments=50)
        K.prim("uv_sphere", "co", U.BRASS(), e, loc=(0, -.008, 0), scale=(.026, .006, .036), segments=22, ring_count=14)
        CO.append(e)
    CH = K.empty("chs", (.52, -.05, z0 + .30))
    CH.rotation_euler.z = -.35
    wd = mat("u_chs", (.25, .115, .035), .7, bump=.6, bscale=12, col2=(.15, .065, .02), cscale=4)
    K.prim("cube", "ch", wd, CH, loc=(0, 0, .11), scale=(.24, .15, .11), size=2, bevel=.012)
    LI = K.empty("chl", (0, .15, .22), CH)
    n, m = 20, 2
    v = [(x, -.15 - .15 * math.cos(PI * i / (n - 1)), .10 * math.sin(PI * i / (n - 1))) for x in (-.24, .24) for i in range(n)]
    K.mesh("ch", v, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))], wd, LI)
    for x in (-.17, .17):
        K.prim("cube", "ch", U.BRASS(), CH, loc=(x, -.004, .11), scale=(.020, .152, .114), size=2, bevel=.004)
    import ants as AN
    SW = AN.Sandwich(CH, s=.9) if False else None
    BRD = mat("u_brd2", (.66, .42, .14), .9, bump=.6, bscale=30)
    SA = K.empty("snd", (0, 0, .24), CH)
    for i, (mm, zz, ss) in enumerate(((BRD, 0, 1), (K.pbr("u_lef", (.12, .34, .04), .6), .030, 1.1), (K.pbr("u_chz", (.80, .48, .05), .5), .050, 1.05), (BRD, .080, 1))):
        K.prim("cube", "sa", mm, SA, loc=(0, 0, zz), rot=(0, 0, .1 * i), scale=(.105 * ss, .095 * ss, .020 if i in (0, 3) else .007), size=2, bevel=.008)
    GL = K.light("POINT", (.52, -.05, z0 + .62), 0, (1, .74, .25), .1)
    U.key(.75, (0, .3, .95))

    def anim(t, lt, u):
        o = ease(seg(u, .38, .58))
        LI.rotation_euler.x = -1.9 * o
        SA.location.z = .16 + .24 * o + .02 * math.sin(4 * lt)
        SA.rotation_euler.z = 2 * lt
        GL.data.energy = 14 * o
        for e, q in zip(CO, (-1, 1)):
            e.rotation_euler.z = 7 * lt * (u < .55) + (0 if u < .55 else 0)
            e.scale = (1 if u < .70 else max(.01, 1 - seg(u, .70, .76)),) * 3
        bu(T, t, lt, b, -.28, .35, .20, z=z0, look=(.45, -.3), wide=1., brow=1, tilt=.06 * math.sin(6 * lt), arms=(1.5, lerp(1.2, 1.7, o)), blink=9)
        cam((lerp(-.35, .25, ease(u)), lerp(-1.65, -1.35, u), lerp(1.25, 1.10, u) + z0), (lerp(-.15, .12, ease(u)), .2, lerp(1.0, .82, u) + z0), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_legs(S, T):
    """No. He found legs. Many. In the round light of a lamp on a stone wall: one leg; two; twenty; they run out of the light, all in one direction, without a sound."""
    h = U.hall((4.2, 3.4, 2.7), (0, .8), seed=24, k=.16, doors=(), puddles=0, stones=6)
    wl = K.prim("uv_sphere", "wll", U.HONEY(0), None, loc=(0, 2.6, 1.1), scale=(3.6, .9, 2.4), segments=80, ring_count=50)
    SPi = [U.Spider(s=.42 + .10 * (i % 3)) for i in range(7)]
    KG = U.King(2.4, .10, crown=False)
    LS = K.light("SPOT", (.2, -1.6, 1.0), 420, (1, .76, .42), .05, (0, 1.8, 1.1), None, 34, .25)

    def anim(t, lt, u):
        LS.data.energy = 420 * (1 + .06 * math.sin(23 * lt))
        sx = lerp(-.45, .35, ease(u))
        L_ = Vector((sx, 1.7, lerp(1.0, 1.15, u))) - LS.location
        LS.rotation_euler = L_.to_track_quat("-Z", "Y").to_euler()
        wy = lambda x, z_: 2.6 - .9 * math.sqrt(max(.02, 1 - (x / 3.6) ** 2 - ((z_ - 1.1) / 2.4) ** 2))
        for i, s in enumerate(SPi):
            d = seg(u, .10 + .09 * i, .55 + .09 * i)
            x, z_ = lerp(-1.5, 1.5, d), .62 + .16 * i + .10 * math.sin(5 * d + i)
            s.E.location = (x, wy(x, z_) - .05, z_)
            s.E.rotation_euler = (PI / 2, PI / 2, 0)
            s.set(t, walk=22 * lt if 0 < d < 1 else None, feel=.5)
        f = lerp(-3.6, 2.6, seg(u, .35, 1.))

        def fn(s):
            x = f - s + 1.2
            z_ = 1.28 + .16 * math.sin(2.2 * x)
            return (x, wy(x, z_) - .06, z_)
        KG.lay(fn, t, 26 * lt)
        for e in KG.S + [KG.H, KG.T]:
            e.rotation_euler = (e.rotation_euler.to_matrix().to_4x4() @ Matrix.Rotation(PI / 2, 4, "Y")).to_euler() if False else e.rotation_euler
        cam((lerp(.35, -.10, ease(u)), lerp(-1.25, -.75, u), lerp(1.0, 1.1, u)), (lerp(-.15, .12, u), 1.8, lerp(1.05, 1.12, u)), 24, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_nobody(S, T):
    """And why did nobody notice before them? Burghi walks over the field with a hearing horn on the ground; exactly over the lid he stops, listens, shrugs his shoulders, goes on."""
    h = U.field("noon24", 1., 26, lid_at=(.1, .9))
    LD = U.Lid((.1, .9, h(.1, .9) - .04), wheel=False)
    b = U.burghi()
    HN = K.empty("hrn", (0, 0, 0))
    V.lathe("hn", [(.015, .50), (.022, .30), (.040, .15), (.085, .04), (.115, .0), (.105, .0), (.075, .05), (.03, .16)], U.BRASS(), HN, n=50)
    U.key(.5, (0, .5, .8))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .36)) * .5 + ease(seg(u, .74, 1.)) * .5
        x = lerp(-1.5, 1.5, k)
        d = ease(seg(u, .30, .42)) * (1 - ease(seg(u, .62, .72)))
        z_ = h(x, .5)
        bu(T, t, lt, b, x, .55, lerp(1.0, .1, d), z=z_ - .10 * d, look=(.2, -.3 * d), wide=.5 + .4 * d, brow=.6, tilt=.30 * d, nod=.12 * d, arms=(1.25 + .9 * math.sin(PI * seg(u, .56, .70)), 1.55), blink=lt - 1.4)
        bpy.context.view_layer.update()
        p = claw(1)
        HN.location = (p.x + .05, p.y - .06, max(z_ + .03, p.z - .48))
        HN.rotation_euler = (0, .10, 0)
        cam((lerp(-1.1, .6, ease(u)), lerp(-2.0, -1.8, u), lerp(.45, .85, u)), (lerp(-.7, .55, ease(u)), .6, lerp(.85, .80, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_same(S, T):
    """Because the field above it looks like every field. The lens rises like a lark: field, field, field, a chess board of gold and green, and nowhere a cross."""
    h = U.field("noon24", 1., 27, n=4000)
    q = random.Random(6)
    ms = [mat("u_fd%d" % i, c, .95, bump=1., bscale=1.6, col2=d, cscale=.5) for i, (c, d) in enumerate((((.40, .26, .075), (.30, .19, .05)), ((.16, .24, .05), (.22, .28, .06)), ((.50, .36, .12), (.40, .27, .08)), ((.20, .13, .05), (.15, .10, .04)), ((.30, .34, .08), (.24, .27, .06))))]
    for i in range(-7, 8):
        for j in range(0, 11):
            x, y = i * 5.2 + .8 * math.sin(j), j * 4.4 - 6
            K.prim("cube", "fd", ms[q.randrange(5)], None, loc=(x, y, -.12 if (i, j) != (0, 1) else -.30), scale=(2.45, 2.05, .24 + .02 * q.random()), size=2, bevel=.05)
    RG = U.Rig((.4, 3.4, .1), .5)

    def anim(t, lt, u):
        k = ease(u)
        RG.set(.2, 3 * lt)
        cam((lerp(.6, -2.6, k), lerp(-1.6, -7.5, k), lerp(1.3, 11.5, k ** 1.2)), (lerp(.3, .0, k), lerp(3., 7.5, k), 0.), 22, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_advert(S, T):
    """But your advertisement did not mention the legs! Ziad holds the paper under Burghi's eye, with a finger on an empty place; in the drawing of the house sits a many-legged thing, badly crossed out."""
    h = U.field("noon24", 1., 28)
    z0 = h(0, .4)
    z, b = U.ziad(), U.burghi()
    PL = K.empty("adv", (0, 0, 0))
    K.prim("cube", "ad", K.pbr("u_pap", (.74, .64, .40), .85, bump=.2, bscale=20, sss=.15), PL, scale=(.19, .004, .24), size=2)
    K.tube("ad", [(-.12, -.006, .02), (-.12, -.006, .12), (0, -.006, .19), (.12, -.006, .12), (.12, -.006, .02), (-.12, -.006, .02)], .005, U.INK(), PL)
    K.prim("uv_sphere", "ad", U.INK(), PL, loc=(0, -.006, .085), scale=(.035, .003, .020), segments=20, ring_count=12)
    for i in range(8):
        a = -1.2 + 2.4 * (i % 4) / 3
        q = 1 if i < 4 else -1
        K.tube("ad", [(q * .03, -.007, .085), (q * .06, -.007, .085 + .045 * math.sin(a) + .02), (q * .085, -.007, .085 + .05 * math.sin(a) - .02)], .0028, U.INK(), PL)
    K.tube("ad", [(-.09, -.010, .125), (.08, -.010, .05), (-.07, -.010, .07), (.09, -.010, .115)], .007, U.RUST(), PL)
    for i in range(4):
        K.tube("ad", [(-.13 + .26 * j / 9, -.006, -.05 - .045 * i + .007 * math.sin(2.4 * j + i)) for j in range(10 - 2 * (i == 3))], .003, U.INK(), PL)
    U.key(.8, (0, .3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .30))
        z.location, z.rotation_euler = (-.52, .45, z0), (0, 0, .50)
        bu(T, t, lt, b, .48, .42, -.35, z=z0, look=(lerp(-.4, .6, seg(u, .45, .6)), .05), wide=1., brow=1, tilt=-.10 * k, arms=(1.2, 1.2), blink=lt - 1.2)
        P = Vector((-.05, -.10, z0 + 1.28))
        zi(T, t, z, A.grip(z, P + Vector((-.02, .02, -.22)), -.9, .7), None, 1, yaw=.35, pitch=.05, brows=.9, tilt=.05 * math.sin(8 * lt), blink=lt - .5)
        PL.location = P + Vector((0, 0, lerp(-.4, 0, k)))
        PL.rotation_euler = (-.05, .04 * math.sin(3 * lt), .10)
        cam((lerp(-.25, .12, ease(u)), lerp(-1.45, -1.15, ease(u)), lerp(1.20, 1.30, u) + z0), (lerp(.0, -.02, u), .2, lerp(1.18, 1.24, u) + z0), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_forgot(S, T):
    """I forgot that line! He writes with a tiny pencil on the edge of the paper, smaller and smaller, and covers it with his thumb."""
    h = U.field("noon24", 1., 29)
    z0 = h(0, .4)
    b = U.burghi()
    PL = K.empty("adv", (0, 0, 0))
    K.prim("cube", "ad", K.pbr("u_pap", (.74, .64, .40), .85, bump=.2, bscale=20, sss=.15), PL, scale=(.20, .15, .004), size=2)
    SQ = K.tube("ad", [(-.17 + .30 * j / 24, -.11, .006 + 0 * j) if j % 2 else (-.17 + .30 * j / 24, -.11 + .035 * (1 - j / 26), .006) for j in range(25)], .003, U.INK(), PL)
    PN = K.prim("cylinder", "pn", U.RUST(), PL, radius=.008, depth=.10, vertices=12)
    U.key(.8, (0, .3, 1.))

    def anim(t, lt, u):
        k = seg(u, .05, .70)
        SQ.data.bevel_factor_end = max(.001, k)
        bu(T, t, lt, b, 0, .35, .0, z=z0, look=(lerp(-.2, .2, k), lerp(-.55, .1, seg(u, .72, .85))), wide=.6, brow=.7, tilt=.08, nod=.10, arms=(1.5, 1.5), blink=lt - .2)
        bpy.context.view_layer.update()
        PL.location = (0, -.16, claw(1).z + .05)
        PL.rotation_euler = (.55, 0, 0)
        PN.location, PN.rotation_euler = (-.17 + .30 * k, -.10, .045 + .01 * math.sin(30 * lt)), (.3, .5, 0)
        cam((lerp(.45, .05, ease(u)), lerp(-1.25, -.95, u), lerp(1.45, 1.25, u) + z0), (0, .15, lerp(.95, 1.0, u) + z0), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_what(S, T):
    """And what did you write, then? Ziad pushes his helmet back and leans in, very close, one eyebrow higher than the other."""
    h = U.field("noon24", 1., 30)
    z0 = h(0, .4)
    z = U.ziad()
    U.key(.8, (0, .3, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .45))
        z.location, z.rotation_euler = (0, lerp(.75, .55, k), z0), (lerp(0, .16, k), 0, .1)
        zi(T, t, z, (.16, -.24, 1.02, -.1, 1.), (-.16, -.24, 1.02, -.1, 1.), 1, yaw=.1 * math.sin(2 * lt), pitch=-.06, tilt=.16 * k, brows=1., lids=-.25, blink=lt - .8)
        cam((lerp(-.35, .15, ease(u)), lerp(-1.05, -.80, u), lerp(1.45, 1.52, u) + z0), (0, .3, lerp(1.42, 1.48, u) + z0), 24, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_wrote(S, T):
    """I wrote: a furnished house. And I did not lie! He sits in the middle of the field in a velvet armchair, a floor lamp beside him, a carpet of stubble; the armchair begins to walk: it has many legs."""
    h = U.field("noon24", 1., 31, lid_at=(0, .8))
    z0 = h(0, .8)
    b = U.burghi()
    AC = K.empty("ach", (0, 0, 0))
    vv = X.VELV()
    K.prim("cube", "ac", vv, AC, loc=(0, 0, .44), scale=(.36, .30, .10), size=2, bevel=.07)
    K.prim("cube", "ac", vv, AC, loc=(0, .30, .84), scale=(.38, .10, .44), size=2, bevel=.09)
    for q in (-1, 1):
        K.prim("cube", "ac", vv, AC, loc=(q * .42, .02, .58), scale=(.09, .32, .20), size=2, bevel=.07)
    LG = []
    for i in range(5):
        for q in (-1, 1):
            e = K.empty("acl", (q * .30, -.26 + .14 * i, .36), AC)
            K.tube("ac", [(0, 0, 0), (q * .30, 0, .06), (q * .40, 0, -.35)], .026, U.PALE(), e, [1.2, 1, .4])
            LG.append((e, q, i))
    FL = K.empty("flm", (.95, .95, z0))
    K.prim("cylinder", "fl", U.BRASS(), FL, loc=(0, 0, .70), radius=.014, depth=1.4, vertices=20)
    K.prim("cylinder", "fl", U.BRASS(), FL, loc=(0, 0, .02), radius=.14, depth=.03, vertices=40, bevel=.008)
    V.lathe("fl", [(.10, 1.68), (.23, 1.36), (.225, 1.36), (.095, 1.68)], K.pbr("u_shd", (.80, .52, .16), .8, emit=(1, .58, .16), es=.8), FL, n=50)
    U.key(.6, (0, .6, .9))

    def anim(t, lt, u):
        g = ease(seg(u, .55, .66))
        x = -.95 * seg(u, .64, 1.) ** 1.3
        s = .015 * math.sin(16 * lt) * g
        AC.location = (x, .85, z0 - .30 * (1 - g) + s)
        for e, q, i in LG:
            ph = 13 * lt + PI * ((i + (q > 0)) % 2)
            e.rotation_euler = (.0, 0, .35 * math.sin(ph) * g)
            e.scale = (max(.05, g), 1, max(.05, g))
        bu(T, t, lt, b, x, .72, .0, z=z0 - .30 * (1 - g) + s + .26, look=(.35 * math.sin(2 * lt), .1 - .6 * g), wide=.6 + .6 * g, brow=.5 + .5 * g, tilt=.05, arms=(1.7 + .7 * g, 1.7 + .7 * g), blink=lt - 1.1)
        cam((lerp(.75, -.35, ease(u)), lerp(-1.95, -1.80, u), lerp(1.05, .85, u) + z0), (lerp(.10, -.35, ease(u)), .7, lerp(.92, .88, u) + z0), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_go(S, T):
    """Come, let us go down. I want to see the furniture. Dusk again; the lid stands open, green light comes up; Ziad switches on his lamp and swings a leg over the rim; Burghi's keys tremble."""
    h = U.field("harvest", .9, 32)
    z0 = h(0, .6)
    LD = U.Lid((0, .6, z0))
    z, b = U.ziad(), U.burghi(lamp=True)
    L_ = K.light("POINT", (0, .6, z0 + .05), 60, (.55, 1, .42), .25)
    LS = K.light("SPOT", (0, 0, 2), 60, (1, .80, .46), .03, (0, .6, 0), None, 46, .6)
    KR = bpy.data.objects["bkey"]
    U.key(.55, (0, .6, .9))

    def anim(t, lt, u):
        LD.set(1.)
        L_.data.energy = 60 * (1 + .12 * math.sin(3 * lt))
        k = ease(seg(u, .08, .62))
        z.location, z.rotation_euler = (lerp(-.95, -.30, k), .62, z0 - .75 * ease(seg(u, .45, 1.))), (0, 0, lerp(.9, .35, k))
        zi(T, t, z, (.34, -.30, .98, -.2, .4), (-.28, -.34, 1.05, -.2, .5), 1, yaw=.15, pitch=.18, brows=.7, blink=lt - 1.)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((0, -.18, 1.80))
        LS.location = p
        LS.rotation_euler = (Vector((0, .6, z0 - .6)) - p).to_track_quat("-Z", "Y").to_euler()
        bu(T, t, lt, b, .92, .75, -.50, z=z0, look=(-.5, -.5), wide=1.1, brow=1, tilt=.06 * math.sin(11 * lt), arms=(1.9, 1.9), blink=9)
        KR.rotation_euler = (.5 * math.sin(40 * lt), 0, .3 * math.sin(33 * lt))
        cam((lerp(-.6, .35, ease(u)), lerp(-2.05, -1.55, ease(u)), lerp(1.20, .85, u) + z0), (lerp(-.10, .15, u), .6, lerp(.95, .72, u) + z0), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim
