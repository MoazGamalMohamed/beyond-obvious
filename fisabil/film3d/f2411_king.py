"""FILM 24, scene 11: the king of the cave. Forty-two feet, two saws, a crown; and then a fingertip."""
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
SOURCES = [(1, 1, "Courthouse News"), (3, 3, "BBC Wildlife"), (8, 8, "Courthouse News")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .50
    m1 = w(1) + (e(1) - w(1)) * .50
    m3 = w(3) + (e(3) - w(3)) * .58
    m8 = w(8) + (e(8) - w(8)) * .42
    m9 = w(9) + (e(9) - w(9)) * .42
    return [dict(t0=0, f=live(s_over)), dict(t0=w(0) - .3, f=live(s_count)), dict(t0=m0, f=live(s_lost)), dict(t0=w(1) - .3, f=live(s_throne)), dict(t0=m1, f=live(s_name)), dict(t0=w(2) - .3, f=live(s_saws)), dict(t0=w(3) - .3, f=live(s_grip)), dict(t0=m3, f=live(s_venom)), dict(t0=w(4) - .3, f=live(s_bow)),
            dict(t0=e(4) + .1, f=live(s_snap)), dict(t0=w(5) - .3, f=live(s_run)), dict(t0=w(6) - .3, f=live(s_grow)), dict(t0=e(6) + .1, f=live(s_quiet)), dict(t0=w(7) - .3, f=live(s_this)), dict(t0=w(8) - .3, f=live(s_ruler)), dict(t0=m8, f=live(s_biggest)), dict(t0=w(9) - .3, f=live(s_salute)), dict(t0=m9, f=live(s_secret))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def room(seed, k=.8, doors=((-1.9, 1.4, .95), (2.0, 1.3, .85)), kind=0, **kw):
    return U.hall((5.4, 4.8, 3.2), (0, 1.4), seed=seed, kind=kind, k=k, doors=doors, puddles=0, stones=kw.pop("stones", 5), **kw)


def finger(par=None):
    """Ziad's fingertip, very close: along +x, the tip at x = 1.05, thickness .30, the nail up at the tip."""
    E = K.empty("fng", (0, 0, 0), par)
    sk = K.pbr("u_fsk", (.150, .062, .026), .52, bump=.55, bscale=26, sss=.12, coat=.12)
    V.lathe("fg", [(.33, -3.2), (.335, -1.9), (.350, -1.55), (.335, -1.2), (.318, -.7), (.322, -.1), (.318, .35), (.290, .70), (.225, .93), (.12, 1.04), (0, 1.07)], sk, E, n=110).rotation_euler = (0, PI / 2, 0)
    for i, x in enumerate((-1.62, -1.52, -1.42)):
        K.prim("torus", "fg", sk, E, loc=(x, 0, .0), rot=(0, PI / 2, 0), major_radius=.338, minor_radius=.018, major_segments=80)
    K.prim("uv_sphere", "fg", K.pbr("u_nal", (.36, .185, .095), .22, coat=.8, sss=.2), E, loc=(.66, 0, .185), rot=(0, .20, 0), scale=(.33, .215, .125), segments=50, ring_count=32)
    return E


def s_over(S, T):
    """Legs. The lens lies between two stones; over it runs a belly of amber plates, pair after pair of feet, and it does not end."""
    h = U.hall((5.0, 4.6, 3.2), (0, 1.4), seed=181, kind=0, k=.45, doors=((0, 1.0, 1.2),), puddles=0, stones=3)
    KG = U.King(5.2, .30, crown=True)
    L_ = K.light("AREA", (.8, -.8, .15), 26, (1, .66, .30), .5, (0, .6, 1.2))
    L_.visible_glossy = False

    def anim(t, lt, u):
        f = lerp(-.8, 5.4, u)
        KG.lay(lambda s: (.22 * math.sin(1.2 * (f - s)), 3.2 - 1.0 * (f - s), .92 + .06 * math.sin(2.2 * (f - s))), t, 15 * lt)
        cam((lerp(-.45, .30, ease(u)), lerp(-1.6, -1.15, u), .22), (0, lerp(1.3, .7, u), lerp(.82, .98, u)), 17, roll=lerp(-.08, .10, u))
        return {}
    return anim


def s_count(S, T):
    """How many legs?! Burghi counts with a claw while they run past his nose: his eyes go left, right, left, faster and faster."""
    h = room(182, .75)
    b = U.burghi(lamp=False)
    KG = U.King(5.0, .24, crown=True)
    U.key(.55, (0, .4, 1.1))

    def anim(t, lt, u):
        f = lerp(1.6, 5.6, u)
        KG.lay(lambda s: (-2.4 + 1.05 * (f - s), -.18 + .05 * math.sin(2 * (f - s)), h(0, -.2) + .34 + .05 * math.sin(1.6 * (f - s))), t, 17 * lt)
        r = lerp(5, 14, u)
        bu(T, t, lt, b, .0, .75, 0, z=h(0, .7) + .10, look=(.9 * math.sin(r * lt), -.55), wide=1.15, brow=1, tilt=.07 * math.sin(r * lt), nod=.14, arms=(1.4, 1.7 + .25 * math.sin(r * lt)), blink=9)
        cam((lerp(.55, -.25, ease(u)), lerp(-1.95, -1.70, u), lerp(1.0, 1.15, u)), (0, .4, lerp(.80, .86, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_lost(S, T):
    """I stopped counting! On the abacus he pushes the last bead; the whole row flies off; beads rain."""
    h = room(183, .75)
    b = U.burghi(lamp=False)
    E = K.empty("aba", (0, 0, 0))
    for x in (-.36, .36):
        K.prim("cube", "ab", U.WALN(), E, loc=(x, 0, 0), scale=(.022, .022, .26), size=2, bevel=.006)
    for z in (-.24, .24):
        K.prim("cube", "ab", U.WALN(), E, loc=(0, 0, z), scale=(.38, .022, .020), size=2, bevel=.006)
    B_ = []
    cs = [K.pbr("u_bd%d" % i, c, .25, coat=1.) for i, c in enumerate(((.70, .36, .04), (.10, .42, .18), (.62, .15, .04), (.72, .60, .30)))]
    q = random.Random(4)
    for j in range(4):
        z = -.15 + .10 * j
        K.prim("cylinder", "ab", U.BRASS(), E, loc=(0, 0, z), rot=(0, PI / 2, 0), radius=.006, depth=.72, vertices=12)
        for i in range(8):
            o = K.prim("uv_sphere", "ab", cs[j], None, scale=(.034, .044, .044), segments=22, ring_count=14)
            B_.append((o, -.30 + .070 * i, z, Vector((q.uniform(-1.6, 1.6), q.uniform(-1.3, .3), q.uniform(1.2, 3.0)))))
    U.key(.6, (0, .3, 1.1))

    def anim(t, lt, u):
        d = lt / max(u, 1e-3)
        g = max(0, lt - .42 * d)
        k = seg(u, .16, .38)
        j_ = .02 * math.exp(-5 * g) * math.sin(40 * g) * (g > 0)
        bu(T, t, lt, b, 0, .55, .05, z=h(0, .5), look=(.1, -.5 if g == 0 else .5), wide=.6 + .7 * (g > 0), brow=1, tilt=.05 * math.sin(6 * lt), nod=.10 * (g == 0), arms=(1.72 + .5 * min(1, 4 * g), 1.72 + .5 * min(1, 4 * g)), blink=9)
        E.location, E.rotation_euler = (j_, .02, h(0, 0) + 1.02), (.12, 0, .04)
        for i, (o, x, z, v) in enumerate(B_):
            x += .14 * ease(seg(k * 1.6 - .08 * (7 - i % 8), 0, .4))
            p = Vector((x + j_, .02 - z * .12, h(0, 0) + 1.02 + z))
            if g > 0:
                p = p + v * g - Vector((0, 0, 4.9 * g * g))
                fl = h(p.x, p.y) + .045
                if p.z < fl:
                    p.z = fl + .10 * abs(math.sin(9 * g + i)) * math.exp(-2.5 * g)
            o.location = p
        cam((lerp(-.35, .30, ease(u)), lerp(-1.55, -1.45, u), 1.30), (0, .2, lerp(1.05, 1.0, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_throne(S, T):
    """The mother of forty-four. He has rolled himself up like a throne: a spiral of amber plates; from the middle rises the head, slowly, with the crown, high above us."""
    h = room(184, .75, kind=1)
    KG = U.King(6.4, .19, crown=True)
    U.key(.55, (0, 1.2, 1.0))
    G = K.light("POINT", (0, 2.7, .9), 60, (1, .55, .16), .4)
    G.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, 0, .85))
        def fn(s):
            if s < 1.7:                                               # the raised part, an S
                f = 1 - s / 1.7
                return (.18 * math.sin(3 * f + .8 * t) * f, 1.55 - .62 * k * f ** 1.6, h(0, 1.5) + .50 + 1.35 * k * f - .32 * k * f ** 4)
            g = s - 1.7
            a, r = 2.5 * g + .12 * math.sin(t), .30 + .155 * g
            return (r * math.sin(a), 1.55 + r * (1 - math.cos(a)) * .8 - .1, h(0, 1.5) + max(.12, .50 - .13 * g))
        KG.lay(fn, t, 2.6 * lt, mad=.3 + .3 * math.sin(2 * lt))
        cam((lerp(-1.0, .35, ease(u)), lerp(-1.75, -1.45, u), lerp(.55, .72, u)), (0, 1.1, lerp(.72, 1.15, k)), 21, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_name(S, T):
    """His scientific name means: king of the cave. Two cooks unroll a red carpet, one blows a horn; he walks over it as at a coronation."""
    h = room(185, 1.0, kind=2, doors=((0, 1.2, 1.3),))
    KG = U.King(4.4, .19, crown=True)
    z0 = h(0, 1.) + .02
    n, m = 60, 12
    q = np.zeros((n * m, 3))
    CP = K.mesh("crp", [tuple(p) for p in q], [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], mat("u_crp", (.42, .055, .012), .95, bump=.8, bscale=60, col2=(.30, .035, .008), cscale=8), None)
    for x in (-.50, .50):
        K.tube("crp", [(x, 4.6 - .66 * i, z0 + .022) for i in range(9)], .022, U.BRASS(), None)
    P = [(lerp(-.52, .52, i / (m - 1)), lerp(4.6, -.7, j / (n - 1)), max(z0, h(lerp(-.52, .52, i / (m - 1)), lerp(4.6, -.7, j / (n - 1))) + .015)) for j in range(n) for i in range(m)]
    CP.data.vertices.foreach_set("co", np.array(P, np.float32).ravel())
    CP.data.update()
    CS = [U.Cook((s * .92, y, h(s * .92, y)), -s * .9, .95, i) for i, (s, y) in enumerate(((-1, .55), (1, .75), (-1, 1.7), (1, 1.9)))]
    HN = K.empty("hrn", (0, 0, 0))
    V.lathe("hr", [(.012, 0), (.014, .34), (.030, .46), (.095, .56), (.100, .565), (.026, .46), (0, .40)], U.BRASS(), HN, n=50)
    U.key(.65, (0, .9, .8))

    def anim(t, lt, u):
        f = lerp(-.4, 2.1, u)
        KG.lay(lambda s: (.10 * math.sin(1.5 * (f - s)), 2.7 - 1.0 * (f - s), z0 + .16 + (.55 * ease(seg(f - s, f - 1.1, f)) if s < 1.1 else 0)), t, 9 * lt)
        for i, c in enumerate(CS):
            c.set(t + i, talk=.2, look=(0, .4), L=(.19, -.12, .40) if i == 0 else (.18, .02, .52), R=(-.19, -.12, .40) if i == 0 else (-.18, .02, .52), hop=abs(math.sin(5 * lt + i)) * (i > 0), lean=.05)
        HN.location = Vector((-.92, .55, h(-.9, .5))) + Vector((.12, -.12, .26))
        HN.rotation_euler = (0, 1.05 + .05 * math.sin(9 * lt), -.72)
        cam((lerp(.75, -.45, ease(u)), lerp(-1.75, -1.55, u), lerp(1.25, .95, u)), (0, 1.0, lerp(.55, .62, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_saws(S, T):
    """And what are these saws on his legs? The last pair, quite close: brown, bent, with teeth; they open and close; in the brass of a key Burghi's eye."""
    h = room(186, .8, kind=1)
    KG = U.King(4.4, .40, crown=False)
    b = U.burghi(lamp=False)
    U.key(.6, (0, .4, .9))

    def anim(t, lt, u):
        KG.lay(lambda s: (.05 * math.sin(3 * s), 1.2 + (4.4 - s) * .98, h(0, 1.5) + .62 + .05 * math.sin(2 * s + t)), t, 1.5 * math.sin(2 * lt))
        k = .5 + .5 * math.sin(5.5 * lt)
        KG.T.scale = (lerp(.55, 1.15, k), 1, 1)
        KG.T.rotation_euler.z += .05 * math.sin(11 * lt)
        bu(T, t, lt, b, -.95, .95, .55, z=h(-.9, .9), look=(.7, -.25), wide=1.2, brow=1, tilt=.12, arms=(1.2, 1.5), blink=lt - 1.2)
        cam((lerp(.95, .30, ease(u)), lerp(-1.55, -1.75, u), lerp(1.05, .95, u)), (lerp(.05, -.15, u), .5, lerp(.70, .80, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_grip(S, T):
    """With them he holds his prey. The prey today: Burghi's briefcase. Saws left and right; he pulls, the king pulls; the case grows long like chewing gum."""
    h = room(187, .85, kind=0)
    KG = U.King(3.6, .26, crown=False)
    b = U.burghi(lamp=False)
    n = 24
    CA = K.mesh("cas", [(0, 0, 0)] * (n * 24), [(j * 24 + i, j * 24 + (i + 1) % 24, (j + 1) * 24 + (i + 1) % 24, (j + 1) * 24 + i) for j in range(n - 1) for i in range(24)] + [tuple(range(24)), tuple(range(n * 24 - 1, (n - 1) * 24 - 1, -1))], mat("u_cas", (.36, .15, .035), .5, bump=.6, bscale=26, coat=.4), None)
    HD_ = K.prim("torus", "cs", U.BRASS(), None, rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.013, major_segments=40)
    U.key(.62, (0, .4, .9))

    def anim(t, lt, u):
        pl = .5 + .5 * math.sin(3.2 * lt - 1.3)
        L_ = lerp(.42, .98, ease(u) * .6 + .4 * pl)
        z_ = h(0, .3) + .74
        x1 = -.62 - .10 * pl
        bu(T, t, lt, b, x1 - .42, .45, .85 - .1 * pl, z=h(-1., .4), look=(.6, -.1), wide=.7, brow=-.8, tilt=-.16 - .10 * pl, arms=(1.5, 1.5), blink=9)
        bpy.context.view_layer.update()
        c = claw(1)
        a = Vector((c.x + .10, c.y - .03, c.z))
        e_ = Vector((a.x + L_, .30, z_))
        V_ = []
        for j in range(n):
            f = j / (n - 1)
            p = a.lerp(e_, f)
            sq = 1 - .55 * (L_ - .42) / .56 * math.sin(PI * f)
            for i in range(24):
                an = 2 * PI * i / 24
                cx, cy = math.cos(an), math.sin(an)
                V_.append((p.x, p.y + .055 * sq * math.copysign(abs(cy) ** .4, cy), p.z + .165 * sq * math.copysign(abs(cx) ** .35, cx)))
        CA.data.vertices.foreach_set("co", np.array(V_, np.float32).ravel())
        CA.data.update()
        HD_.location = a + Vector((-.045, 0, 0))
        KG.lay(lambda s: (e_.x + .62 + (3.6 - s) * .92, .30 + .28 * (3.6 - s) * .6, z_ - .16 * min(1, (3.6 - s) * .8) - .08), t, 4 * lt)
        KG.T.rotation_euler.z += .03 * math.sin(20 * lt)
        KG.T.scale = (.62, 1, 1)
        cam((lerp(.40, -.20, ease(u)), lerp(-1.75, -1.60, u), lerp(1.25, 1.10, u)), (lerp(.10, -.02, u), .3, .84), 21, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_venom(S, T):
    """And in his mouth is poison. Face to face: the two claws open, on one tip hangs a green drop, long, longer; it falls on a stone; the stone says pfff."""
    h = room(188, .6, kind=1)
    KG = U.King(4.4, .46, crown=True)
    DR = K.prim("uv_sphere", "ven", K.pbr("u_ven", (.30, .62, .05), .04, coat=1., emit=(.30, .80, .06), es=.5), None, radius=1, segments=30, ring_count=22)
    HZ = U.Haze(5, ((-.10, .10), (-.62, -.50), (.30, .75)), 7, a=.35, r=(.06, .14))
    K.light("AREA", (-1.3, -1.6, 1.8), 42, (1, .76, .42), .5, (0, .2, 1.)).visible_glossy = False
    K.light("AREA", (1.5, .4, 1.9), 60, (.55, 1, .55), .5, (0, .3, 1.)).visible_glossy = False

    def anim(t, lt, u):
        KG.lay(lambda s: (.06 * math.sin(2 * s + t), .15 + s * .92, h(0, .3) + 1.02 - .42 * ease(min(1, s / 1.8)) + .02 * math.sin(2 * t)), t, 1.2 * lt, mad=.55 + .45 * math.sin(2.4 * lt))
        bpy.context.view_layer.update()
        a, q = KG.F[0]
        w = KG.w
        p = a.matrix_world @ Vector((-q * w * .28, -w * 1.05, -.04 * w))
        g = seg(u, .58, .80)
        s = .016 + .024 * seg(u, .05, .55)
        zf = h(0, -.3) + .06
        DR.location = (p.x, p.y, lerp(p.z - s * 1.5, zf, g * g))
        DR.scale = (s, s, s * lerp(1.7, 1., g)) if g < 1 else (s * 2.2, s * 2.2, .006)
        HZ.set(t)
        for o in getattr(HZ, "o", []):
            o.hide_render = u < .80
        cam((lerp(-.55, .30, ease(u)), lerp(-1.55, -1.25, u), lerp(.92, .80, u)), (lerp(-.03, .04, u), .0, lerp(1.0, .86, u)), 24, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_bow(S, T):
    """Hello, Your Majesty! Burghi bows to the ground, hat in hand; the king bends down too: crown against bald head; we only came to measure the house."""
    h = room(189, .85, kind=0)
    KG = U.King(5.2, .23, crown=True)
    b, z = U.burghi(lamp=False), U.ziad()
    HT = bpy.data.objects["bhat"]
    r0 = HT.location.copy()
    TP = U.Tape()
    U.key(.62, (0, .4, 1.0))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .28)) - .55 * ease(seg(u, .50, .70))
        z.location, z.rotation_euler = (-1.15, .85, h(-1.1, .8)), (0, 0, .75)
        zi(T, t, z, None, None, 1, yaw=.25, pitch=-.05, brows=1., lids=.2, blink=lt - .8)
        bu(T, t, lt, b, -.30, .45, .85, z=h(-.3, .4) - .05 * k, look=(.7, .5 * k), wide=1., brow=1, tilt=.0, nod=.42 * k, arms=(1.7, 1.5), blink=lt - 1.5)
        bpy.context.view_layer.update()
        c = claw(1)
        TP.set(c + Vector((.03, -.07, .0)), c + Vector((.42 + .25 * k, -.10, .10)), sag=.02)
        q = ease(seg(u, .25, .80))
        KG.lay(lambda s: (lerp(1.35, .62, q) + .34 * s if s < 1.6 else lerp(1.35, .62, q) + .544 + .30 * (s - 1.6), .35 + .42 * s, h(.8, .5) + lerp(1.95, 1.35, q) - 1.05 * ease(min(1, s / 2.0)) * (1.1 if q > .5 else 1.25)), t, 1.4 * lt, mad=.2 + .2 * math.sin(3 * lt))
        cam((lerp(.35, -.10, ease(u)), lerp(-2.05, -1.85, u), lerp(1.20, 1.30, u)), (lerp(-.02, .05, u), .4, lerp(1.10, 1.05, u)), 20, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_snap(S, T):
    """The tape snaps back: zzzip, clack. One second nobody moves. On the king's nose sits the end of the tape."""
    h = room(190, .8, kind=0)
    KG = U.King(4.6, .34, crown=True)
    TP = U.Tape()
    b = U.burghi(lamp=False)
    U.key(.62, (0, .3, 1.0))

    def anim(t, lt, u):
        s = seg(u, .22, .36)
        KG.lay(lambda s_: (.55 + .30 * s_, .35 + .62 * s_, h(.6, .5) + 1.12 - .5 * ease(min(1, s_ / 1.8))), t if u > .8 else .3, 0, mad=.1 + .8 * ease(seg(u, .72, .90)))
        nose = Vector((.42, .02, h(.6, .5) + 1.12))
        bu(T, t, lt, b, -.72, .35, .75, z=h(-.7, .3), look=(lerp(.6, -.2, seg(u, .55, .65)), .1), wide=1.2, brow=1, tilt=.03 * math.sin(50 * lt) * (u > .4), arms=(1.3, 1.55), blink=9)
        bpy.context.view_layer.update()
        c = claw(1) + Vector((.04, -.07, 0))
        a = c.lerp(nose + Vector((-.05, -.03, 0)), ease(s))
        TP.set(a, nose, sag=.10 * (1 - s) * (1 + .3 * math.sin(30 * lt)))
        cam((lerp(-.25, .20, ease(u)), lerp(-1.65, -1.15, ease(u)), lerp(1.10, 1.18, u)), (lerp(-.05, .28, ease(u)), .25, lerp(1.0, 1.10, u)), 22, roll=lerp(-.04, .07, u))
        return {}
    return anim


def s_run(S, T):
    """Let us run! We are still small! Straight at the lens: Ziad and Burghi with flying tie, behind them the whole corridor full of legs; stones hop."""
    h = U.hall((3.0, 8.0, 3.2), (0, 3.0), seed=191, kind=3, k=.85, doors=((0, 1.4, 1.35),), puddles=0, stones=2)
    KG = U.King(6.0, .34, crown=True)
    z, b = U.ziad(), U.burghi(lamp=False)
    TI = bpy.data.objects["btie"]
    RK = [K.prim("ico_sphere", "rk", mat("u_rkk", (.34, .24, .09), .9, bump=1.2, bscale=8), None, radius=.05 + .03 * (i % 3), subdivisions=2) for i in range(12)]
    U.key(.55, (0, .5, 1.1))
    LK = K.light("AREA", (0, -1.8, 1.7), 34, (1, .78, .46), .9, (0, .6, 1.1))
    LK.visible_glossy = False

    def anim(t, lt, u):
        ph = 13 * lt
        z.location, z.rotation_euler = (-.48 + .06 * math.sin(ph / 2), .85, h(-.5, .8) + .09 * abs(math.sin(ph))), (.20, .03 * math.sin(ph), .10 * math.sin(ph))
        s = math.sin(ph)
        zi(T, t, z, (.30, -.28 - .22 * s, 1.12 + .10 * s, -.3, .5), (-.30, -.28 + .22 * s, 1.12 - .10 * s, -.3, .5), 1, yaw=.25 * math.sin(2 * lt), pitch=-.05, brows=1., lids=.25, blink=9)
        bu(T, t, lt, b, .50, .70 + .08 * math.sin(3 * lt), .0, z=h(.5, .7) + .07 * abs(math.sin(ph + 1)), look=(.6 * math.sin(4 * lt), 0), wide=1.2, brow=1, tilt=.10 * math.sin(ph / 2), nod=-.05, arms=(2.3 + .3 * s, 2.3 - .3 * s), blink=9)
        TI.rotation_euler = (-1.9 + .25 * math.sin(2 * ph), .3 * math.sin(ph), 0)
        KG.lay(lambda s_: (.42 * math.sin(1.1 * s_ - 3.4 * lt), lerp(3.6, 2.5, u) + .92 * s_, h(0, 2.) + 1.05 + .10 * math.sin(2 * s_ - 9 * lt) + .65 * (1 - min(1, s_ / 1.3))), t, 22 * lt, mad=.6 + .4 * math.sin(9 * lt))
        for i, o in enumerate(RK):
            g = (1.9 * lt + i / 12) % 1
            o.location = (-1.1 + .2 * i + .3 * math.sin(i * 7), 3.4 - 4.4 * g, .10 + .55 * abs(math.sin(PI * 2 * g + i)))
            o.rotation_euler = (9 * g, i, 5 * g)
        j = .012 * math.sin(31 * lt)
        cam((lerp(-.18, .20, ease(u)) + j, lerp(-1.75, -1.60, u), lerp(.95, 1.10, u) + .02 * abs(math.sin(ph))), (.02, .9, lerp(1.12, 1.05, u) + j), 19, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_grow(S, T):
    """We have grown! We have grown now! The cave shrinks around them: stalactites become little teeth, the king a thread between their feet; Burghi's hat bumps against the ceiling."""
    h = U.hall((4.2, 4.4, 3.0), (0, 1.4), seed=192, kind=1, k=.95, doors=((-1.6, 1.2, .9),), puddles=0, stones=6)
    z, b = U.ziad(), U.burghi(lamp=False)
    KG = U.King(1.0, .045, crown=True)
    ST = []
    q = random.Random(3)
    dr = mat("u_dst", (.60, .42, .15), .4, bump=.6, bscale=9, coat=.7)
    for i in range(26):
        x, y, l = q.uniform(-1.9, 1.9), q.uniform(.9, 3.2), q.uniform(.3, .8)
        ST.append((K.prim("cone", "stl", dr, None, rot=(PI, 0, 0), radius1=.16 * l + .03, radius2=.008, depth=l, vertices=20), x, y, l))
    U.key(.65, (0, .5, 1.1))
    n = 120
    SP_ = W.Dots(n, (1, .78, .28), .9, "u_mag")
    r_ = np.random.default_rng(3).random((n, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .50))
        k += .10 * math.exp(-9 * max(0, u - .5)) * math.sin(30 * (u - .5)) * (u > .5)
        s = lerp(.24, 1., k)
        z.location, z.rotation_euler, z.scale = (-.42, .75, h(-.4, .7)), (0, 0, .15), (s,) * 3
        bpy.context.view_layer.update()
        zi(T, t, z, None, None, 1, yaw=.25, pitch=-.12, brows=1., blink=lt - .9)
        bu(T, t, lt, b, .45, .65, -.1, z=h(.4, .6), look=(-.2, .1), wide=1., brow=1, tilt=.06 * math.sin(7 * lt), arms=(1.4 + 1.1 * k, 1.4 + 1.1 * k), blink=lt - 1.4)
        root = bpy.data.objects["b_body"]
        while root.parent:
            root = root.parent
        root.scale = (s,) * 3
        for o, x, y, l in ST:
            f = lerp(2.6, .55, k)
            o.location = (x * lerp(1.5, 1, k), y, lerp(3.1, 2.62, k) - l * f / 2)
            o.scale = (f, f, f)
        a = 6.283 * r_[:, 0] + 5 * lt
        rr = (.25 + .7 * r_[:, 1]) * (.4 + s)
        SP_.set(np.column_stack([rr * np.cos(a), .7 + rr * np.sin(a) * .6, ((r_[:, 2] + lt * .9) % 1) * 2.0 * s + .1]), (.004 + .009 * r_[:, 3]) * math.sin(PI * seg(u, 0, .75)) + 1e-6)
        f = lerp(.0, 1.4, u)
        KG.lay(lambda s_: (-.5 + .9 * (f - s_) , .15 + .10 * math.sin(6 * (f - s_)), h(0, .1) + .04), t, 24 * lt)
        cam((lerp(-.35, .30, ease(u)), lerp(-1.35, -2.05, ease(u)), lerp(.45, 1.15, ease(u))), (0, .6, lerp(.32, .98, ease(seg(u, .05, .55)))), 21, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_quiet(S, T):
    """Silence. A drop falls. Down there, on a grey-gold stone, something small runs, stops, and shakes a crown as small as a grain."""
    h = room(193, .55, kind=1, stones=0)
    E = K.prim("uv_sphere", "stn", mat("u_rkk", (.34, .24, .09), .9, bump=1.2, bscale=8), None, loc=(0, .5, .16), scale=(.95, .60, .30), segments=60, ring_count=40)
    KG = U.King(.95, .040, crown=True)
    DR = K.prim("uv_sphere", "drp", U.CREAM(), None, radius=.02, segments=20, ring_count=14)
    U.key(.45, (0, .4, .5))
    LS = K.light("SPOT", (-.9, -1.1, 2.4), 260, (1, .78, .42), .06, (0, .4, .4), None, 22, .5)

    def top(x, y):
        q = 1 - (x / .95) ** 2 - ((y - .5) / .60) ** 2
        return .16 + .30 * math.sqrt(max(0, q))

    def anim(t, lt, u):
        f = lerp(-.1, 1.25, ease(seg(u, 0, .62)))
        KG.lay(lambda s: (lambda x, y: (x, y, top(x, y) + .032))(-.62 + .82 * (f - s) if f - s > -.25 else -.82, .30 + .10 * math.sin(5 * (f - s))), t, 26 * lt if u < .62 else 0, up=.5 * ease(seg(u, .66, .8)))
        DR.location = (.60, -.10, lerp(1.6, 0, seg(u, .05, .35) ** 2))
        cam((lerp(-.65, .20, ease(u)), lerp(-1.25, -.62, ease(u)), lerp(1.15, .78, u)), (lerp(-.15, .22, u), .35, lerp(.38, .46, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def on_finger(F, x0=-1.0, y=.0):
    """A point on the back of the finger (local), at x, at the side angle a."""
    def f(x, a):
        r = float(np.interp(x, (-3.2, -1.9, -1.55, -1.2, -.7, -.1, .35, .70, .93, 1.04), (.33, .335, .350, .335, .318, .322, .318, .290, .225, .12)))
        return (x, -r * math.sin(a), r * math.cos(a))
    return f


def s_this(S, T):
    """This... is he? A huge brown fingertip in the lamp light; on it, from nail to joint, the terrible king; behind it Burghi's enormous eyes."""
    h = room(194, .7, kind=0)
    F = finger()
    KG = U.King(1.62, .070, crown=True)
    p = on_finger(F)
    b = U.burghi(lamp=False)
    K.light("AREA", (-.9, -1.6, 2.2), 46, (1, .80, .50), .5, (0, 0, 1.)).visible_glossy = False
    K.light("AREA", (1.3, .2, 2.0), 40, (.60, 1, .62), .5, (0, 0, 1.)).visible_glossy = False

    def anim(t, lt, u):
        F.location, F.rotation_euler = (-.05, -.35, .92 + .008 * math.sin(2 * t)), (0, -.06, 0)
        bpy.context.view_layer.update()
        M_ = F.matrix_world
        def fn(s):
            x = .86 - s * .96 + .02 * math.sin(2 * t)
            q = p(x, .32 * math.sin(3.2 * x + .8 * t))
            v = M_ @ Vector(q)
            return (v.x, v.y, v.z + .040 + .16 * max(0, 1 - s / .32) ** 1.5 * (.5 + .5 * math.sin(3 * lt)))
        KG.lay(fn, t, 5 * lt * (1 + math.sin(2 * lt)), mad=.5 + .5 * math.sin(6 * lt))
        bu(T, t, lt, b, .02, 1.25, .0, z=h(0, 1.2) + .06, look=(.15 * math.sin(lt), -.35), wide=1.25, brow=1, tilt=.06 * math.sin(2 * lt), nod=.12, arms=(1.1, 1.1), blink=lt - 1.)
        cam((lerp(-.40, .30, ease(u)), lerp(-1.95, -1.70, u), lerp(1.42, 1.30, u)), (lerp(-.04, .06, u), .2, lerp(1.12, 1.10, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_ruler(S, T):
    """Yes. Five centimetres. A wooden ruler with ten notches lies beside him; he stretches, one leg more, and does not reach any further."""
    h = room(195, .75, kind=0)
    RU = K.empty("rul", (0, .25, .60))
    K.prim("cube", "ru", K.pbr("u_rlr", (.72, .52, .20), .45, coat=.6, bump=.2, bscale=12), RU, loc=(0, 0, 0), scale=(1.15, .22, .022), size=2, bevel=.012)
    for i in range(51):                                               # 5 big steps and the small ones between them, 0.4 a centimetre
        x = -1.0 + .04 * i
        l = .20 if i % 10 == 0 else .13 if i % 5 == 0 else .08
        K.prim("cube", "ru", U.INK(), RU, loc=(x, -.215 + l / 2 + .01, .0235), scale=(.0045 if i % 10 else .008, l / 2, .001), size=2)
    K.prim("cube", "tbx", mat("u_clg", (.10, .28, .15), .85, bump=.3, bscale=40, col2=(.14, .36, .19), cscale=9), None, loc=(0, .35, .52), scale=(1.9, 1.0, .055), size=2, bevel=.03)
    KG = U.King(2.0, .088, crown=True)
    U.key(.65, (0, .2, .7))

    def anim(t, lt, u):
        st = lerp(.80, 1.0, ease(seg(u, .15, .75)))
        KG.lay(lambda s: (1.0 * st - (s * st) * 1.0 + .0, .34 + .10 * (1 - st) * 5 * math.sin(5 * s + 2 * t) * .8, .665), t, 7 * lt * (u < .8), up=.25 + .15 * math.sin(5 * lt))
        cam((lerp(-.95, .55, ease(u)), lerp(-1.15, -.95, u), lerp(1.55, 1.35, u)), (lerp(-.25, .28, ease(u)), .22, .62), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_biggest(S, T):
    """And he is the biggest animal here. The family photo of the cave: spider, snail, worms, leech in a row, all small; in the middle, on a matchbox throne, he."""
    h = room(196, 1.0, kind=2)
    z0 = .12
    K.prim("cylinder", "pod", K.pbr("u_wst", (.60, .44, .18), .5, bump=.6, bscale=6, coat=.4), None, loc=(0, 1.1, .02), scale=(1, .62, 1), radius=1.55, depth=.20, vertices=90, bevel=.04)
    MB = K.empty("mbx", (0, 1.15, z0))
    K.prim("cube", "mb", mat("u_mbx", (.62, .26, .05), .7), MB, loc=(0, 0, .15), scale=(.42, .22, .14), size=2, bevel=.010)
    K.prim("cube", "mb", K.pbr("u_brd", (.70, .60, .36), .7, bump=.3, bscale=16), MB, loc=(0, -.222, .15), scale=(.36, .004, .10), size=2)
    K.prim("uv_sphere", "mb", U.COPPER(), MB, loc=(0, -.226, .15), scale=(.06, .006, .06), segments=30, ring_count=18)
    KG = U.King(2.7, .115, crown=True)
    SP = U.Spider((-.92, .95, z0), .35, .55)
    SE, st = U.snail(.36)
    WM = [U.Worm(.022, mouth=True) for _ in range(3)]
    LE = U.Leech(.05, .7, 26)
    FR = K.light("AREA", (.0, -2.0, 1.6), 0, (1, .92, .70), .8, (0, 1.1, .5))
    U.key(.7, (0, 1.0, .6))

    def anim(t, lt, u):
        def fn(s):
            if s < .75:
                f = 1 - s / .75
                return (.10 * math.sin(2 * t) * f, 1.10 - .22 * f, z0 + .42 + .55 * f - .12 * f ** 4)
            g = s - .75
            a = 2.1 * g
            r = .34 + .16 * g
            return (r * math.sin(a), 1.16 + .40 * r * (1 - math.cos(a)), z0 + max(.07, .40 - .20 * g))
        KG.lay(fn, t, 1.5 * lt, mad=.2)
        SP.set(t, feel=1., wag=.6)
        SE.location, SE.rotation_euler = (.88, .90, z0 + .01), (0, 0, PI + .5)
        st(t)
        for i, wm in enumerate(WM):
            x = (-.52, .52, 1.18)[i]
            wm.set([(x + .03 * math.sin(3 * t + i + 5 * f) * f, 1.28, z0 + .02 + .46 * f) for f in [1 - j / 6 for j in range(7)]])
        LE.set([(-1.22 + .05 * math.sin(2 * t + 3 * f) * f, 1.25, z0 + .02 + .60 * f) for f in [1 - j / 8 for j in range(9)]], .2)
        fl = math.exp(-14 * max(0, u - .62)) * (u > .62)
        FR.data.energy = 420 * fl
        cam((lerp(.75, .0, ease(u)), lerp(-1.25, -.95, u), lerp(.85, .72, u)), (0, 1.0, lerp(.50, .54, u)), 23, roll=lerp(.06, .0, ease(u)))
        return {}
    return anim


def s_salute(S, T):
    """A king as big as a finger! Burghi bends over the fingertip and salutes; the king salutes back with twenty-one legs on one side."""
    h = room(197, .8, kind=1)
    b, z = U.burghi(lamp=False), U.ziad()
    KG = U.King(.30, .013, crown=True)
    U.key(.65, (0, .4, 1.2))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.50, .62, h(-.5, .6)), (0, 0, .45)
        g = Vector((-.10, -.22, h(0, 0) + 1.22))
        zi(T, t, z, A.grip(z, g, -.9, .0), None, 1, yaw=.25, pitch=.18, brows=.6, lids=-.1, blink=lt - .7)
        k = ease(seg(u, .20, .36))
        bu(T, t, lt, b, .70, .42, -.70, z=h(.5, .4), look=(-.65, -.35), wide=.8, brow=.8, tilt=-.06, nod=.14 + .05 * math.sin(3 * lt), arms=(1.2, lerp(1.3, 2.75, k)), blink=lt - 1.3)
        KG.lay(lambda s: (g.x - .13 + s * .9, g.y - .02, g.z + .10 + .01 * math.sin(20 * s + 5 * t)), t, 0)
        if u > .45:
            for a, q, i in KG.G:
                if q < 0:
                    a.rotation_euler.y = .8
        cam((lerp(-.28, .16, ease(u)), lerp(-1.35, -1.12, u), lerp(1.45, 1.40, u)), (lerp(-.0, .08, u), .2, lerp(1.24, 1.28, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_secret(S, T):
    """Do not tell anybody that I screamed. He whispers it past his claw; behind him, on the wall, the enormous shadow of the tiny king opens its claws."""
    h = U.hall((4.4, 3.4, 3.2), (0, 1.0), seed=198, kind=0, k=.22, doors=((-1.7, 1.0, .8),), puddles=0, stones=2)
    b = U.burghi(lamp=False)
    KG = U.King(.52, .030, crown=True)
    LS = K.light("SPOT", (.58, -1.95, .62), 620, (1, .74, .38), .006, (1.15, 2.7, 1.55), None, 44, .3)
    L2 = K.light("AREA", (-.9, -1.2, 1.7), 26, (1, .84, .58), .5, (-.2, .4, 1.1))
    L2.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25))
        KG.lay(lambda s: (.72 + .02 * math.sin(11 * s + 2 * t), -.92, 1.02 - .92 * s), t, 4 * lt, mad=.5 + .5 * math.sin(5 * lt))
        bu(T, t, lt, b, -.35, .35, .22, z=h(-.3, .3), look=(lerp(.7, .25, k), .05), wide=.6, brow=.9, tilt=-.10 * k, nod=.05, arms=(1.2, lerp(1.3, 2.62, k)), blink=lt - .8)
        cam((lerp(-.15, .12, ease(u)), lerp(-1.65, -1.45, u), 1.22), (lerp(.0, .06, u), .5, lerp(1.10, 1.16, u)), 22, roll=lerp(-.04, .06, u))
        return {}
    return anim
