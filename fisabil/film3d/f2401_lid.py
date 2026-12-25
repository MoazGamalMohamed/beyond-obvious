"""FILM 24, scene 1: who is knocking from the inside? Dusk on a stubble field, an iron lid, and an estate agent with a very quiet house for sale."""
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
SOURCES = [(0, 0, "BBC Wildlife")]
KN = (.55, .98, 1.41)


def shots(T):
    w, e = T.w, T.we
    d = e(3) - w(3)
    m0 = w(0) + (e(0) - w(0)) * .42
    m1 = w(1) + (e(1) - w(1)) * .55
    return [dict(t0=0, f=live(s_knock)), dict(t0=w(0) - .25, f=live(s_ear)), dict(t0=m0, f=live(s_down)), dict(t0=w(1) - .3, f=live(s_agent)), dict(t0=m1, f=live(s_hush)), dict(t0=w(2) - .3, f=live(s_where)), dict(t0=w(3) - .3, f=live(s_sale)), dict(t0=w(3) + d * .24, f=live(s_sun)),
            dict(t0=w(3) + d * .53, f=live(s_window)), dict(t0=w(3) + d * .82, f=live(s_nobody)), dict(t0=e(3) + .1, f=live(s_tock)), dict(t0=w(4) - .3, f=live(s_who)), dict(t0=w(5) - .3, f=live(s_pipes)), dict(t0=w(6) - .3, f=live(s_plan)), dict(t0=w(7) - .3, f=live(s_price))]


def knock(t, K_):
    """How hard the lid jumps at time t when it is struck at the times K_."""
    return max([math.exp(-9 * (t - k)) * abs(math.cos(26 * (t - k))) for k in K_ if t >= k] or [0.])


def dust(n=130, seed=1, c=(0, .6, .16), r=.5):
    """Dust that jumps off the lid. Returns set(t, K_)."""
    D_ = W.Dots(n, (.78, .55, .20), .25, "u_dst")
    q = np.random.default_rng(seed).random((n, 4))

    def f(t, K_):
        a = [t - k for k in K_ if t >= k]
        s = a[-1] if a else 9
        an, rr = 6.283 * q[:, 0], r * np.sqrt(q[:, 1])
        z = np.maximum(0, (.5 + 1.3 * q[:, 2]) * s - 4.5 * s * s)
        D_.set(np.column_stack([c[0] + rr * (1 + .5 * s) * np.cos(an), c[1] + rr * (1 + .5 * s) * np.sin(an), c[2] + z]), (.004 + .007 * q[:, 3]) * (z > 0) + 1e-6)
    return f


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def s_knock(S, T):
    """Wind, gold stubble, last sun. The lens lies on the ground: a round iron lid, bigger and bigger. Tock: rust jumps. Tock: a beetle on it jumps too. Tock... from the inside."""
    h = U.field("harvest", 1., 1)
    LD = U.Lid((0, .6, h(0, .6)))
    ds = dust()
    BT = K.empty("bt", (0, 0, 0))
    g = K.pbr("u_btl", (.03, .16, .09), .2, coat=1.)
    K.prim("uv_sphere", "bt", g, BT, loc=(0, 0, .035), scale=(.045, .062, .036), segments=30, ring_count=20)
    K.prim("uv_sphere", "bt", U.INK(), BT, loc=(0, -.066, .028), scale=(.028, .024, .022), segments=22, ring_count=14)
    for q in (-1, 1):
        for i in range(3):
            K.tube("bt", [(q * .035, -.035 + .035 * i, .03), (q * .075, -.05 + .045 * i, .04), (q * .095, -.06 + .055 * i, 0)], .005, U.INK(), BT)
        K.tube("bt", [(q * .012, -.085, .035), (q * .03, -.12, .055), (q * .05, -.135, .05)], .003, U.INK(), BT)
    U.key(.35, (0, .6, .2))
    z0 = h(0, .6)

    def anim(t, lt, u):
        k = knock(t, KN)
        LD.set(0, k)
        ds(t, KN)
        a = [t - q for q in KN if t >= q]
        s = a[-1] if a else 9
        n = len(a)
        BT.location = (.16 - .07 * min(n, 3) + .0 * s, .26 + .05 * n, z0 + .152 + max(0, 1.0 * s - 4.5 * s * s))
        BT.rotation_euler = (.0, 0, .5 + .9 * n + 6 * s * (s < .22))
        cam((lerp(-.9, -.18, ease(u)), lerp(-2.0, -.95, ease(u)), lerp(.20, .42, ease(u)) + z0), (lerp(.1, .0, u), .6, lerp(.30, .16, ease(u)) + z0), 24, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_ear(S, T):
    """Behind this door... Ziad kneels, wipes earth from the lid, puts his ear close to the iron; behind him the straw hat of somebody bobs through the field."""
    h = U.field("harvest", 1., 2)
    z0 = h(0, .6)
    LD = U.Lid((0, .6, z0))
    z = U.ziad()
    b = U.burghi()
    U.key(.55, (0, .5, .5))
    L_ = K.light("AREA", (.75, -.55, z0 + .35), 30, (1, .72, .40), .6, (-.6, .8, z0 + .75))
    L_.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        z.location, z.rotation_euler = (-.72, .98, z0 - .60), (lerp(.12, .42, k), 0, lerp(.55, .75, k))
        zi(T, t, z, (.26, -.52, lerp(.98, .90, k), -.3, .3), (-.10, -.46, .92, -.3, .4), 1, yaw=lerp(.0, -.35, k), pitch=lerp(.10, .12, k), tilt=.25 * k, brows=.6, blink=lt - .9)
        x = lerp(4.2, 1.9, u)
        bu(T, t, lt, b, x, lerp(5.6, 3.4, u), -.5, z=h(x, 4) + .05 * abs(math.sin(9 * lt)), look=(-.4, 0), wide=.5, tilt=.06 * math.sin(9 * lt), arms=(1.0, 1.5), blink=9)
        cam((lerp(.95, .45, ease(u)), lerp(-1.35, -1.05, u), lerp(.62, .72, u) + z0), (lerp(-.25, -.30, u), .75, lerp(.62, .55, u) + z0), 24, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_down(S, T):
    """...is air that has been locked in for five million years. Straight through the iron and down: gold earth, brown clay, ochre, cream; the light from above grows small; below hangs a slow, green-gold breath."""
    LL = U.shaft(1.15, -21, .2, seed=2, k=1., lamps=6)
    LD = U.Lid((0, 0, .1), 1.6)
    HZ = U.Haze(10, ((-.6, .6), (-.6, .6), (-21, -16)), 3, a=.32, r=(.5, .9))
    n = 260
    D_ = W.Dots(n, (.86, .62, .22), .5, "u_mot")
    r_ = np.random.default_rng(4).random((n, 4))
    G = K.light("POINT", (0, 0, -20), 160, (.50, 1, .50), .4)

    def anim(t, lt, u):
        k = ease(u)
        z = lerp(.9, -14.5, k)
        LD.set(seg(u, .0, .18) * .9 if u < .3 else 1)
        a = 6.283 * (r_[:, 0] + .10 * t * (r_[:, 2] - .3))
        q = .95 * np.sqrt(r_[:, 1])
        D_.set(np.column_stack([q * np.cos(a), q * np.sin(a), -21 + 20 * r_[:, 3] + .15 * np.sin(t + 9 * r_[:, 2])]), .004 + .008 * r_[:, 2])
        HZ.set(t)
        cam((.35 * math.sin(3 * u), -.35 * math.cos(3 * u), z), (0, .05, z - 3.2), 19, roll=lerp(-.5, 1.0, k))
        return {}
    return anim


def s_agent(S, T):
    """And that is the best part! Into the picture jumps Burghi: straw hat, a tie that arrives after him, a ring with thirty keys; he presents the lid like a palace."""
    h = U.field("harvest", 1., 3)
    z0 = h(0, .6)
    LD = U.Lid((.62, .55, z0))
    b = U.burghi()
    TI = bpy.data.objects["btie"]
    U.key(.7, (0, .4, 1.))

    def anim(t, lt, u):
        j = seg(lt, .0, .42)
        H = .7 * 4 * j * (1 - j)
        s = max(0, lt - .42)
        q = .10 * math.exp(-6 * s) * math.sin(20 * s) * (s > 0)
        bu(T, t, lt, b, lerp(-1.6, -.20, j), .55, .15, z=z0 + H - max(0, q) * .4, look=(.25, .05), wide=.9, brow=1, tilt=.08 * math.sin(4 * lt), arms=(2.3 + .15 * math.sin(5 * lt), 1.3 + .2 * math.sin(5 * lt + 1)), blink=lt - 1.1)
        TI.rotation_euler = (-1.7 * H - .5 * q, .25 * math.sin(6 * lt), 0)
        cam((lerp(-.55, .35, ease(u)), lerp(-1.95, -1.70, u), lerp(.80, 1.02, u) + z0), (lerp(-.10, .08, u), .5, lerp(.92, .95, u) + z0), 23, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_hush(S, T):
    """A very quiet house. He whispers it. On his hat a cricket chirps; he puts a finger to his mouth; the cricket stops and looks offended."""
    h = U.field("harvest", 1., 4)
    z0 = h(0, .4)
    b = U.burghi()
    HD = bpy.data.objects["b_head"]
    CR = K.empty("cri", (.12, -.10, .575), HD)
    g = K.pbr("u_cri", (.20, .30, .03), .4, coat=.6)
    K.prim("uv_sphere", "cr", g, CR, loc=(0, .03, .03), scale=(.026, .070, .026), rot=(.25, 0, 0), segments=26, ring_count=16)
    K.prim("uv_sphere", "cr", g, CR, loc=(0, -.048, .036), radius=.024, segments=20, ring_count=14)
    LG = []
    for q in (-1, 1):
        K.prim("uv_sphere", "cr", U.CREAM(), CR, loc=(q * .016, -.064, .046), radius=.010, segments=14, ring_count=10)
        K.prim("uv_sphere", "cr", U.INK(), CR, loc=(q * .017, -.073, .046), radius=.005, segments=12, ring_count=8)
        LG.append(K.tube("cr", [(q * .02, .03, .03), (q * .035, .10, .10), (q * .035, .13, .0)], .006, g, CR, [1.4, 1, .6]))
        K.tube("cr", [(q * .008, -.065, .056), (q * .03, -.12, .10), (q * .05, -.17, .09)], .0025, g, CR)
    U.key(.7, (0, .3, 1.))

    def anim(t, lt, u):
        s = u < .55
        for i, o in enumerate(LG):
            o.rotation_euler.x = .18 * math.sin(60 * lt + i) * s
        CR.rotation_euler.z = lerp(.4, -.5, ease(seg(u, .60, .75)))
        k = ease(seg(u, .25, .50))
        bu(T, t, lt, b, .0, .35, .05, z=z0 - .05 * k, look=(lerp(.0, .15, k), lerp(0, .75, k)), wide=.5, brow=.7, tilt=lerp(0, -.08, k), nod=.06, arms=(1.2, lerp(1.2, 2.62, k)), blink=lt - .5)
        cam((lerp(.45, .22, ease(u)), lerp(-1.35, -.95, ease(u)), lerp(1.25, 1.35, u) + z0), (lerp(.0, .04, u), .3, lerp(1.10, 1.20, u) + z0), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_where(S, T):
    """What house? From above: an endless field, not one wall, not one roof; two tiny people turn round and look."""
    h = U.field("harvest", 1., 5, n=12000)
    z0 = h(0, .6)
    U.Lid((0, .6, z0))
    z, b = U.ziad(), U.burghi()

    def anim(t, lt, u):
        a = ease(seg(u, .1, .85)) * 5.2
        z.location, z.rotation_euler = (-.75, .35, h(-.75, .35)), (0, 0, a - .5)
        zi(T, t, z, (.30, -.30, 1.18, -.1, .5), (-.30, -.30, 1.18, -.1, .5), .8, yaw=.2, brows=1., blink=9)
        bu(T, t, lt, b, .75, .5, -.3, z=h(.75, .5), look=(-.3, 0), wide=.6, arms=(1.1, 1.1), blink=9)
        cam((lerp(2.2, -.8, ease(u)), lerp(-3.4, -4.4, u), lerp(2.4, 4.6, ease(u))), (0, lerp(.8, 2.4, u), lerp(.9, .5, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_sale(S, T):
    """A house for sale! He pulls a cloth from a board: big letters; the cloth flies away over the field."""
    h = U.field("harvest", 1., 6)
    z0 = h(0, .4)
    E, P = U.board("s24_sale.png", (.48, .55, h(.48, .55)), -.08, 1.12)
    b = U.burghi()
    n, m = 34, 22
    CL = K.mesh("clo", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], mat("u_clo", (.34, .10, .018), .9, bump=.5, bscale=50), None)
    I_, J_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    L_ = K.light("AREA", (.3, -1.6, 1.9), 26, (1, .82, .52), .6, (.5, .5, 1.1))
    L_.visible_glossy = False
    U.key(.7, (0, .4, 1.))

    def anim(t, lt, u):
        k = seg(lt, .28, 1.05)
        g = ease(k)
        wv = .06 * np.sin(5 * I_ + 9 * t) * (1 + 3 * k)
        x = .48 + .78 * I_ * (1 - .45 * g) - 2.6 * g ** 1.5 + .2 * g * J_
        y = .45 + wv * J_ - .5 * math.sin(PI * g) * (1 - J_ * .5) + 1.5 * g * g
        z = z0 + 1.42 - .74 * J_ + .02 * np.cos(9 * I_) * J_ + 1.5 * g * (1 - .6 * J_) + .5 * g * np.sin(3 * I_ + 6 * t)
        CL.data.vertices.foreach_set("co", np.stack([x, y, z], -1).astype(np.float32).ravel())
        CL.data.update()
        bu(T, t, lt, b, -.52, .35, .22, z=z0, look=(.5, .1), wide=.9, brow=1, tilt=-.07 * math.sin(5 * lt), arms=(lerp(1.6, 2.7, g), lerp(1.8, 1.45, g)), blink=9)
        cam((lerp(-.35, .15, ease(u)), lerp(-1.95, -1.75, u), lerp(1.0, 1.1, u) + z0), (lerp(-.05, .08, u), .4, lerp(1.02, 1.05, u) + z0), 23, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_sun(S, T):
    """No sun that disturbs you: he reaches up into the sky and pulls a roller blind down over the evening sun. Click."""
    h = U.field("harvest", 1., 7)
    z0 = h(0, .6)
    b = U.burghi()
    SN_ = K.prim("uv_sphere", "sun", K.pbr("u_sun", (1, .52, .10), .5, emit=(1, .40, .05), es=1.6), None, loc=(.62, 9, 2.55), radius=.62, segments=60, ring_count=40)
    SN_.visible_shadow = False
    n = 44
    st = mat("u_bli", (.50, .38, .15), .8, bump=.4, bscale=40, col2=(.16, .17, .05), cscale=2)
    BL = K.mesh("bli", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], st, None)
    K.prim("cylinder", "bl", U.BRASS(), None, loc=(.32, 1.6, 2.62 + z0), rot=(0, PI / 2, 0), radius=.045, depth=1.30, vertices=30)
    BR = K.prim("cylinder", "bl", U.WALN(), None, rot=(0, PI / 2, 0), radius=.022, depth=1.20, vertices=20)
    RG = K.prim("torus", "bl", U.BRASS(), None, rot=(PI / 2, 0, 0), major_radius=.035, minor_radius=.008, major_segments=30)
    LS = K.light("AREA", (1.6, 5.5, 2.6), 220, (1, .60, .22), 1.2, (0, .5, .9))
    LS.visible_glossy = False
    U.key(.5, (0, .5, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .62)) + .03 * math.exp(-14 * max(0, u - .62)) * math.sin(50 * u) * (u > .62)
        zb = lerp(2.50, 1.28, k) + z0
        P = []
        for i in range(n):
            f = i / (n - 1)
            z = lerp(2.62 + z0, zb, f)
            P += [(.32 - .58, 1.56 + .02 * math.sin(14 * f) * f, z), (.32 + .58, 1.56 + .02 * math.sin(14 * f + 1) * f, z)]
        BL.data.vertices.foreach_set("co", np.array(P, np.float32).ravel())
        BL.data.update()
        BR.location, RG.location = (.32, 1.55, zb), (.32, 1.53, zb - .06)
        LS.data.energy = lerp(240, 30, k)
        bu(T, t, lt, b, -.10, 1.05, .0, z=z0 + .12 * math.sin(PI * seg(u, .10, .26)), look=(.4, lerp(.8, .1, k)), wide=.5, brow=.6, tilt=.1, arms=(1.2, 1.2) if u > .78 else (lerp(2.9, 2.1, k), 1.1), blink=9)
        cam((lerp(-.75, -.45, u), lerp(-2.0, -1.75, u), lerp(.85, 1.0, u) + z0), (lerp(.05, .10, u), 1.3, lerp(1.45, 1.50, u) + z0), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_window(S, T):
    """And no windows to wash. In the middle of the field stands one window frame; he wipes the glass that is not there, puts his whole arm through, and throws the sponge away."""
    h = U.field("harvest", 1., 8)
    z0 = h(0, .4)
    b = U.burghi()
    E = K.empty("wf", (.20, -.02, z0 + .98))
    E.rotation_euler.z = .10
    w_ = K.pbr("u_wfr", (.70, .60, .36), .6, coat=.3, bump=.2, bscale=14)
    for x in (-.52, 0, .52):
        K.prim("cube", "wf", w_, E, loc=(x, 0, 0), scale=(.028, .03, .58), size=2, bevel=.008)
    for z_ in (-.56, 0, .56):
        K.prim("cube", "wf", w_, E, loc=(0, 0, z_), scale=(.545, .03, .028), size=2, bevel=.008)
    K.prim("cube", "wf", U.WALN(), None, loc=(.20, 0, z0 + .20), scale=(.03, .03, .24), size=2)
    SP = K.prim("cube", "sp", mat("u_spg", (.80, .50, .08), .95, bump=1.6, bscale=30), None, scale=(.075, .035, .05), size=2, bevel=.02)
    n = 60
    D_ = W.Dots(n, (.88, .92, .70), .2, "u_bub")
    r_ = np.random.default_rng(3).random((n, 4))
    U.key(.75, (0, .2, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        g = seg(u, .55, .72)
        bu(T, t, lt, b, .22, .55, .02, z=z0, look=(.35 * s * (1 - g), .1), wide=.7 + .5 * g, brow=.5 + .5 * g, tilt=.07 * s * (1 - g), arms=(1.55 + .35 * s if g == 0 else lerp(1.55, 2.3, g), 1.0), blink=9)
        bpy.context.view_layer.update()
        p = claw(1) + Vector((.0, -.12, .0))
        f = seg(u, .72, 1.)
        SP.location = p if f == 0 else p + Vector((2.6 * f, -.6 * f, 1.0 * f - 2.2 * f * f))
        SP.rotation_euler = (0, .4 * s + 9 * f, 0)
        q = (lt * .8 + r_[:, 0]) % 1
        D_.set(np.column_stack([p.x + .5 * (r_[:, 1] - .5), np.full(n, p.y - .02) - .2 * q * r_[:, 3], p.z + .1 * (r_[:, 2] - .5) - .5 * q * q]), (.005 + .012 * r_[:, 3]) * (1 - q) * (u < .74) + 1e-6)
        cam((lerp(.75, .20, ease(u)), lerp(-1.75, -1.55, u), lerp(1.10, 1.02, u) + z0), (.20, .2, lerp(1.02, 1.05, u) + z0), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_nobody(S, T):
    """And no neighbours! He turns once round himself with open arms: only field, field, field. The lens goes with him."""
    h = U.field("harvest", 1., 9, lid_at=(0, .9))
    z0 = h(0, .9)
    LD = U.Lid((0, .9, z0))
    b = U.burghi()
    U.key(.5, (0, .5, 1.))

    def anim(t, lt, u):
        k = ease(u)
        bu(T, t, lt, b, -.05, .15, .05, z=z0, look=(lerp(-.8, .8, k), .05), wide=1., brow=1, tilt=.05, arms=(1.75, 1.75), blink=9)
        a = lerp(-.55, .50, k)
        cam((1.55 * math.sin(a), .15 - 1.60 * math.cos(a), lerp(.65, .80, u) + z0), (0, .3, lerp(1.10, 1.02, u) + z0), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_tock(S, T):
    """Tock... tock. Behind the proud Burghi the lid lifts a finger's breadth, twice; his arms stay in the air, only his eyes go down."""
    h = U.field("harvest", .9, 10, lid_at=(.45, .95))
    z0 = h(.45, .95)
    LD = U.Lid((.45, .95, z0))
    b = U.burghi()
    ds = dust(c=(.45, .95, z0 + .16))
    L_ = K.light("POINT", (.45, .95, z0 - .05), 0, (.55, 1, .45), .3)
    U.key(.5, (0, .5, .8))

    def anim(t, lt, u):
        K_ = (.35, .95)
        k = knock(lt, K_)
        LD.set(.07 * min(1, k * 1.6), k)
        L_.data.energy = 40 * k
        ds(lt, K_)
        q = ease(seg(u, .30, .42)) + ease(seg(u, .66, .76))
        bu(T, t, lt, b, -.42, .15, .10, z=z0, look=(.45 * min(1, q), -.75 * min(1, q)), wide=lerp(.6, 1.2, min(1, q)), brow=1, tilt=.03 * q, arms=(1.75, 1.75), blink=9)
        cam((lerp(.75, .55, u), lerp(-1.35, -1.05, ease(u)), lerp(.48, .40, u) + z0), (lerp(.0, .06, u), .55, lerp(.86, .74, u) + z0), 19, roll=lerp(.03, -.05, u))
        return {}
    return anim


def s_who(S, T):
    """Burghi... who is knocking from the inside? Ziad comes up over the lid, very slowly, eyes wide; the light of the evening from below his chin."""
    h = U.field("harvest", .9, 11)
    z0 = h(0, .6)
    LD = U.Lid((0, .35, z0))
    z = U.ziad()
    L_ = K.light("AREA", (.1, -.3, z0 + .35), 16, (.70, 1, .50), .5, (0, .6, 1.2))
    L_.visible_glossy = False
    U.key(.6, (0, .6, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .50))
        z.location, z.rotation_euler = (.0, .98, z0 - lerp(.62, .20, k)), (lerp(.22, .10, k), 0, .0)
        q = ease(seg(u, .55, .72))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.16, lerp(-.40, -.50, q), lerp(1.0, .92, q), -.3, .6), 1, yaw=lerp(-.25, .30, ease(seg(u, .3, .55))), pitch=lerp(.25, .0, k), brows=lerp(.5, 1., k), lids=.5 * k, blink=lt - .4)
        cam((lerp(-.35, .20, ease(u)), lerp(-.95, -.55, ease(u)), lerp(.85, 1.15, u) + z0), (0, .8, lerp(.95, 1.12, u) + z0), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_pipes(S, T):
    """This is... the sound of the pipes. Burghi sits down on the lid with crossed arms; at every knock he hops a hand high and keeps smiling."""
    h = U.field("harvest", .9, 12)
    z0 = h(0, .6)
    LD = U.Lid((0, .6, z0))
    b = U.burghi()
    HT, TI = bpy.data.objects["bhat"], bpy.data.objects["btie"]
    ds = dust(c=(0, .6, z0 + .16), seed=5)
    r0 = HT.location.copy()
    U.key(.7, (0, .5, .8))

    def anim(t, lt, u):
        K_ = [.30 + .52 * i for i in range(12)]
        k = knock(lt, K_)
        a = [lt - q for q in K_ if lt >= q]
        s = a[-1] if a else 9
        H = max(0, 1.5 * s - 4.6 * s * s)
        LD.set(.05 * min(1, k), k)
        ds(lt, K_)
        bu(T, t, lt, b, 0, .55, .06 * math.sin(3 * lt), z=z0 + .02 + H, look=(.5 * math.sin(2.2 * lt), .0), wide=.6 + .6 * (H > .02), brow=.8, tilt=.05 * math.sin(5 * lt), arms=(1.9 + .5 * H, 1.9 + .5 * H), blink=9)
        HT.location = r0 + Vector((0, 0, max(0, .9 * (s - .08) - 3.2 * (s - .08) ** 2) * (s < .40) * (s > .08)))
        TI.rotation_euler.x = -2.5 * H
        cam((lerp(-.70, .40, ease(u)), lerp(-1.70, -1.50, u), lerp(.62, .80, u) + z0), (0, .5, lerp(.92, .98, u) + z0), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_plan(S, T):
    """There are no pipes in it. Ziad holds the plan of the house in both hands: one round scribble with many question marks, and nothing else."""
    h = U.field("harvest", .9, 13)
    z0 = h(0, .6)
    z = U.ziad()
    PL = K.empty("pln", (0, 0, 0))
    pp = K.pbr("u_pap", (.74, .64, .40), .85, bump=.2, bscale=20, sss=.15)
    n, m = 30, 18
    V_ = [(lerp(-.36, .36, i / (n - 1)), .035 * math.sin(3.2 * i / (n - 1) + 1) + .02 * (j / (m - 1)) ** 2, lerp(-.24, .24, j / (m - 1))) for j in range(m) for i in range(n)]
    K.mesh("pl", V_, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], pp, PL).modifiers.new("s", "SOLIDIFY").thickness = .006
    fy = lambda x, z_: .035 * math.sin(3.2 * (x + .36) / .72 + 1) + .02 * ((z_ + .24) / .48) ** 2 - .008
    q = random.Random(2)
    P = []
    for i in range(40):
        a = 2 * PI * i / 39
        r = 1 + .16 * math.sin(3 * a) + .08 * math.sin(7 * a + 1)
        P.append((.20 * r * math.cos(a), 0, .13 * r * math.sin(a)))
    K.tube("pl", [(x, fy(x, z_), z_) for x, _, z_ in P], .0045, U.INK(), PL)
    from f1210_diamonds import qmark
    for x, z_, s in ((.0, .0, .16), (-.12, .03, .09), (.12, -.02, .10)):
        e = K.empty("qm", (x, fy(x, z_) - .002, z_ - s * .5), PL)
        K.tube("pl", [(a_ * s, 0, b_ * s) for a_, b_ in ((-.22, .74), (-.12, .94), (.10, .98), (.24, .82), (.16, .62), (.02, .48), (0, .30))], .0055, U.RUST(), e)
        K.prim("uv_sphere", "pl", U.RUST(), e, loc=(0, 0, .10 * s), radius=.009, segments=14, ring_count=8)
    U.key(.75, (0, .5, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .28))
        g = .10 * math.sin(6 * lt) * (1 - seg(u, .7, 1))
        z.location, z.rotation_euler = (0, .55, z0), (0, 0, .06)
        L_, R_ = (.36, -.42, lerp(1.0, 1.13, k), .0, .9), (-.36, -.42, lerp(1.0, 1.13, k), .0, .9)
        zi(T, t, z, L_, R_, 1, yaw=g, pitch=lerp(.25, .02, seg(u, .25, .5)), brows=.8, blink=lt - .7)
        bpy.context.view_layer.update()
        PL.location = z.matrix_world @ Vector((0, -.50, lerp(1.0, 1.13, k) + .02))
        PL.rotation_euler = (-.10, .03 * math.sin(2 * lt), .06)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.45, -1.20, u), lerp(1.45, 1.38, u) + z0), (.0, .3, lerp(1.34, 1.38, u) + z0), 24, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_price(S, T):
    """I will lower the price! He crosses out the figure on the tag; behind him the lid opens a crack, a green light, and two long, white feelers come out and feel the evening."""
    h = U.field("harvest", .85, 14, lid_at=(.50, 1.05))
    z0 = h(.50, 1.05)
    LD = U.Lid((.50, 1.05, z0))
    b = U.burghi()
    TG = U.Tag(None, (0, 0, 0), .9)
    PN = K.prim("cylinder", "pn", U.RUST(), None, radius=.012, depth=.18, vertices=14)
    L_ = K.light("POINT", (.5, .95, z0 + .05), 0, (.5, 1, .40), .2)
    FE = [K.tube("fe", [(0, 0, 0)] * 6, .011, U.PALE(), None, [1.2, 1, .85, .7, .5, .25]) for _ in range(2)]
    U.key(.65, (-.2, .3, .9))

    def anim(t, lt, u):
        c = seg(u, .12, .34)
        TG.set(c)
        g = ease(seg(u, .38, .62))
        LD.set(.16 * g)
        L_.data.energy = 55 * g
        for i, o in enumerate(FE):
            q = 2 * i - 1
            l = .75 * ease(seg(u, .46 + .06 * i, .80))
            A.pts(o, [(.50 + q * (.05 + .22 * l * f) + .06 * math.sin(3 * t + 3 * f + i) * f, .62 - .55 * l * f, z0 + .16 + l * (.95 * f - .55 * f * f) + .04 * math.sin(4 * t + 4 * f) * f) for f in (0, .2, .4, .6, .8, 1)])
        bu(T, t, lt, b, -.45, .22, .18, z=z0, look=(-.25, -.25 + .3 * (u > .4)), wide=.8, brow=1, tilt=.06, arms=(1.45, lerp(1.7, 1.45, c)), blink=9)
        bpy.context.view_layer.update()
        TG.E.location = claw(-1) + Vector((-.02, -.10, .10))
        p = claw(-1) + Vector((lerp(-.10, .10, c), -.17, .02))
        PN.location, PN.rotation_euler = p + Vector((.05, -.03, .06)), (.5, .6, 0)
        PN.hide_render = u > .42
        cam((lerp(-.25, .15, ease(u)), lerp(-1.70, -1.45, ease(u)), lerp(.92, .72, u) + z0), (lerp(-.30, .02, ease(u)), .5, lerp(.92, .70, ease(u)) + z0), 23, roll=lerp(-.04, .05, u))
        return {}
    return anim
