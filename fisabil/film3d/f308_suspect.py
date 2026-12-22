"""FILM 3, scene 8: the first suspect.

Lines: 0 Z before we mend it we must know who broke it | 1 B I have a suspect! a rock! from space! | 2 Z a rock leaves a pit. so where is the pit? | 3 B no pits here, the place is new | 4 Z innocent. who is next? |
5 B the Sun! it melted the ice and ran | 6 Z the Sun is far. here it is a dot | 7 B THAT is the Sun? I took it for the street lamp | 8 Z and it cannot melt a cup of tea | 9 B then the list is finished | 10 Z no. we have a witness
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import vents as V
    from f303_powder import field, pair
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "NASA"), (6, 6, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_lens)), dict(t0=w(0, 6) - .3, f=live(s_scene)), dict(t0=w(1) - .3, f=live(s_board)), dict(t0=w(1, 2) - .3, f=live(s_rock)), dict(t0=w(2) - .3, f=live(s_pit)),
            dict(t0=w(3) - .3, f=live(s_rug)), dict(t0=w(3, 3) - .3, f=live(s_new)), dict(t0=w(4) - .3, f=live(s_free)), dict(t0=w(5) - .3, f=live(s_sun)), dict(t0=w(6) - .3, f=live(s_dot)),
            dict(t0=w(7) - .3, f=live(s_lamp)), dict(t0=w(8) - .3, f=live(s_tea)), dict(t0=w(9) - .3, f=live(s_cross)), dict(t0=w(10) - .3, f=live(s_witness))]


def s_lens(S, T):
    """A magnifying glass; behind it an eye that fills the glass."""
    g, h, F = field(41., sat=(15, 50, 12))
    z = S3.ziad((0, 0, h(0, 0)), .05)
    L = K.empty("lens")
    br = K.pbr("lb", (.95, .58, .16), .2, 1.)
    K.prim("torus", "l0", br, L, rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.022, major_segments=90)
    K.prim("cylinder", "l1", K.pbr("lh", (.35, .03, .04), .35, coat=.8), L, loc=(0, 0, -.40), radius=.030, depth=.36, vertices=32, bevel=.01)
    e = K.prim("uv_sphere", "ew", K.pbr("eyw", (1, .98, .95), .08, coat=1.), L, loc=(0, .02, 0), scale=(.185, .03, .15), segments=60, ring_count=40)
    ir = K.prim("uv_sphere", "ei", K.pbr("eir", (.24, .10, .03), .1, coat=1.), L, scale=(.085, .012, .085), segments=48, ring_count=30)
    pu = K.prim("uv_sphere", "ep", K.pbr("eyk", (.01, .01, .02), .04, coat=1.), L, scale=(.045, .010, .045), segments=40, ring_count=24)
    sk = K.pbr("esk", (.20, .085, .045), .6)
    U = [K.prim("uv_sphere", "lid", sk, L, loc=(0, .015, s * .16), scale=(.19, .035, .085), segments=48, ring_count=30) for s in (-1, 1)]
    S3.lights(1., (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        x = lerp(-.42, -.10, ease(seg(lt, .1, .8)))
        hands(z, HANG, (HANG[0], (x - .02, -.56, 1.25, 0, 1.)))
        q = .05 * math.sin(lt * 2.6)
        L.location = (x, -.66, h(0, 0) + 1.64 + .02 * math.sin(lt * 2))
        ir.location, pu.location = (q, -.012, .3 * q), (q, -.020, .3 * q)
        b = 1 - abs(2 * seg(lt, 1.3, 1.48) - 1) if 1.3 < lt < 1.48 else 0
        U[1].location.z, U[0].location.z = .165 - .09 * b, -.175 + .06 * b
        K.face(z, brows=.1, lids=-.2, jaw=T.amp(t, "Z"), yaw=-.05, pitch=.04, blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(.9, -.4, ease(u)), lerp(-2.8, -1.9, u), lerp(1.25, 1.55, u)), (-.02, 0, 1.55), 31, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_scene(S, T):
    """The scene of the crime from above: posts, red-white ribbon, a chalk drawing of a tap, numbered by nobody."""
    S3.sky()
    g, h = S3.snow(42., flat=5, amp=.4, n=230, size=(40, 40), crack=lambda x: 3.0 + .3 * math.sin(x), wide=.5)
    wh, rd = K.pbr("rw", (.95, .95, .93), .4, coat=.4), K.pbr("rr", (.85, .04, .03), .4, coat=.4)
    P = [(-2.2, -1.6), (2.3, -1.7), (2.5, 1.7), (-2.3, 1.8)]
    for x, y in P:
        for k in range(5):
            K.prim("cylinder", "po", rd if k % 2 else wh, None, loc=(x, y, .10 + .20 * k), radius=.05, depth=.20, vertices=32)
    B = []
    for a, b in zip(P, P[1:] + P[:1]):
        for k in range(16):
            o = K.prim("cube", "rb", rd if k % 2 else wh, None, scale=(math.dist(a, b) / 32, .006, .05), size=2)
            o.rotation_euler.z = math.atan2(b[1] - a[1], b[0] - a[0])
            B.append((o, a, b, (k + .5) / 16))
    ch = K.pbr("chk", (.05, .45, .85), .8, emit=(.02, .3, .7), es=.4)
    out = [(-1.0, .35), (-.55, .35), (-.55, .25), (-.15, .25), (-.15, .55), (-.55, .60), (-.55, .78), (.55, .78), (.55, .60), (.15, .55), (.15, .25), (.75, .22), (1.05, -.05), (1.08, -.65), (.72, -.65), (.70, -.18), (.45, -.12), (-.55, -.12), (-.55, -.22), (-1.0, -.22), (-1.0, .35)]
    K.tube("ch", [(x, y, h(x, y) + .02) for x, y in out], .035, ch)
    bt = K.prim("uv_sphere", "pd", K.pbr("pdm", (.10, .50, .90), .03, coat=1.), None, loc=(.90, -.98, .015), scale=(.26, .20, .02), segments=48, ring_count=20)
    b = S3.burghi()
    S3.lights(1.6, (0, 0, .4), (-5, -4, 5))

    def anim(t, lt, u):
        for o, a, c, q in B:
            p = Vector((lerp(a[0], c[0], q), lerp(a[1], c[1], q), .88 - .22 * math.sin(PI * q) + .03 * math.sin(t * 5 + q * 14)))
            o.location = p
        b.location, b.rotation_euler = (-1.35, 1.2, h(-1.35, 1.2)), (0, 0, .5)
        C.act(t, 0, look=(.5, -.8), nod=.12, wide=.3, brow=-.3, arms=(1.2, .3), blink=lt - .5)
        a = lerp(-2.3, -1.2, ease(u))
        cam((4.4 * math.cos(a), 4.6 * math.sin(a), lerp(5.6, 3.6, u)), (0, .05, .1), 26, roll=lerp(-.20, .06, u))
        return {}
    return anim


def photo(par, loc, rot, s=1.):
    P = K.empty("ph", loc, par)
    P.rotation_euler = (0, rot, 0)
    P.scale = (s,) * 3
    K.prim("cube", "pw", K.pbr("phw", (.95, .94, .90), .5), P, scale=(.24, .008, .29), bevel=.004, size=2)
    K.prim("cube", "pb", K.pbr("phb", (.03, .02, .09), .4), P, loc=(0, -.010, .04), scale=(.20, .004, .20), size=2)
    K.prim("uv_sphere", "pn", K.pbr("pnr", (.9, .04, .03), .25, coat=.8), P, loc=(0, -.03, .26), scale=(.025,) * 3, segments=24, ring_count=16)
    return P


def rockman(par=None, s=1., seed=3):
    """A grumpy space rock with a bandage of dust and shifty eyes."""
    R = K.empty("rock", (0, 0, 0), par)
    o = K.prim("ico_sphere", "rk", K.pbr("rkm", (.16, .10, .085), .9, bump=.9, bscale=5, col2=(.32, .20, .13), cscale=3), R, subdivisions=6)
    r = random.Random(seed)
    PT = [(Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(), r.uniform(.16, .34)) for _ in range(16)]
    for v in o.data.vertices:
        d = v.co.normalized()
        k = 1 + .22 * K.fbm(d.x * 1.3, d.y * 1.3, d.z * 1.3 + seed, 4)
        for p, w_ in PT:
            q = (d - p).length / w_
            if q < 1.3 and p.y > -.75:
                k += -.09 * max(0, 1 - q * q) + .03 * math.exp(-((q - 1.05) / .16) ** 2)
        v.co = d * k
    e = Z5.eyes(R, .20, .27, -.92, .18)
    bw = K.pbr("rkb", (.05, .03, .025), .9)
    B = [K.prim("cube", "bw", bw, R, loc=(q * .27, -1.06, .44), rot=(0, q * .32, 0), scale=(.20, .05, .045), bevel=.03, size=2) for q in (-1, 1)]
    K.tube("mo", [(-.24, -1.0, -.28), (0, -1.06, -.22), (.24, -1.0, -.30)], .025, bw, R)
    R.scale = (s,) * 3
    return R, e, B


def s_board(S, T):
    """A pin board in the snow: photographs, red wool, and a robot who has been waiting for this his whole life."""
    g, h, F = field(43., sat=(-17, 50, 13), blocks=8)
    E = K.empty("board", (.62, .55, h(.62, .55) + 1.30))
    E.rotation_euler = (0, 0, .10)
    K.prim("cube", "c0", K.pbr("ck", (.60, .33, .14), .9, bump=.5, bscale=60), E, scale=(1.05, .03, .72), size=2)
    for a, b_ in (((0, .74), (1.12, .05)), ((0, -.74), (1.12, .05)), ((-1.08, 0), (.05, .74)), ((1.08, 0), (.05, .74))):
        K.prim("cube", "c1", K.pbr("cw", (.24, .09, .03), .4, coat=.4), E, loc=(a[0], -.02, a[1]), scale=(b_[0], .05, b_[1]), bevel=.015, size=2)
    for s in (-.8, .8):
        K.tube("lg", [(s, .02, .6), (s * 1.1, .10, -1.5)], .035, K.pbr("cw", (.24, .09, .03), .4, coat=.4), E)
    PH = [((-.62, -.04, .30), .08), ((.10, -.04, .22), -.06), ((.70, -.04, .34), .10), ((-.45, -.04, -.36), -.10), ((.45, -.04, -.34), .05)]
    PP = [photo(E, p, a) for p, a in PH]
    R, e, B = rockman(PP[0], .10)
    R.location, R.scale = (0, -.04, .04), (.13, .05, .13)
    K.prim("uv_sphere", "su", K.pbr("sum", (1, .5, .04), .4, emit=(1, .36, .02), es=2.), PP[1], loc=(0, -.02, .04), scale=(.12, .01, .12), segments=48, ring_count=20)
    M = K.empty("m", (0, -.03, .04), PP[3])
    M14.moon(M, .13)
    M.scale = (1, .3, 1)
    Q = K.empty("q", (0, -.03, .04), PP[2])
    ye = K.pbr("qy", (1, .62, .04), .4, emit=(1, .5, .02), es=.6)
    # an Arabic question mark: its hook opens to the right
    K.tube("qm", [(.07 * math.cos(a) * -1, 0, .06 + .07 * math.sin(a)) for a in np.linspace(PI, -.35, 14)] + [(-.005, 0, -.03), (0, 0, -.07)], .016, ye, Q)
    K.prim("uv_sphere", "qd", ye, Q, loc=(0, 0, -.12), scale=(.02,) * 3, segments=20, ring_count=12)
    P2 = K.empty("p", (0, -.03, .0), PP[4])
    import f302_client as F2
    F2.tap(P2, (0, 0, .10), .28)
    wo = K.pbr("wo", (.85, .03, .04), .8)
    A = [Vector(p) + Vector((0, -.05, .26)) for p, a in PH]
    for i, j in ((0, 3), (1, 3), (0, 4), (1, 4), (2, 4), (2, 3)):
        K.tube("wo", [A[i], (A[i] + A[j]) / 2 + Vector((0, -.01, -.05)), A[j]], .008, wo, E)
    b = S3.burghi()
    b.location, b.rotation_euler = (-.75, -.25, h(-.75, -.25)), (0, 0, .35)
    st = K.tube("st", [(0, 0, 0), (.45, .20, .10), (.85, .38, .18)], .014, K.pbr("stk", (.75, .5, .2), .5), None)
    S3.lights(1.2, (.2, 0, 1.2), (-2.6, -5, 3.4))

    def anim(t, lt, u):
        F.move(t)
        q = math.exp(-5 * lt) * math.sin(lt * 30)
        C.act(t, T.amp(t, "B"), look=(-.1, .3), wide=.4, brow=.9, tilt=.10, arms=(1.75, 1.0 + .3 * math.sin(lt * 5)), blink=lt - .7)
        st.location = (-.42, -.42, h(0, 0) + .92)
        st.rotation_euler = (0, -.22 + .25 * q, 0)
        cam((lerp(-1.7, .9, ease(u)), lerp(-3.9, -3.4, u), lerp(1.0, 1.6, u)), (.05, 0, 1.18), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def wall():
    """The identity parade: pale wall with height lines, a lamp straight in the face."""
    K.world((.010, .008, .034), 1)
    wl, dk = K.pbr("iw", (.42, .52, .62), .85, bump=.1, bscale=10), K.pbr("il", (.03, .06, .14), .7)
    K.prim("cube", "w", wl, None, loc=(0, 1.2, 2), scale=(7, .05, 4), size=2)
    K.prim("cube", "f", K.pbr("ifl", (.10, .13, .20), .35, coat=.5), None, loc=(0, 0, -.05), scale=(7, 6, .05), size=2)
    for k in range(9):
        K.prim("cube", "l", dk, None, loc=(0, 1.14, .4 + .4 * k), scale=(6, .01, .012 if k % 2 else .028), size=2)
        for x in (-2.1, 2.1):
            K.prim("cube", "l2", dk, None, loc=(x, 1.14, .6 + .4 * k), scale=(.18, .01, .010), size=2)
    K.light("SPOT", (-.4, -5.5, 4.6), 2600, (1, .95, .82), .35, (0, 0, 1.4), angle=44, blend=.35)
    K.light("AREA", (3.4, -1.5, 2.5), 90, (.4, .3, 1), 2, (0, 0, 1.4))


def s_rock(S, T):
    """Suspect number one. He looks left. He looks right. He is sweating gravel."""
    wall()
    R, e, B = rockman(None, 1.05, 3)
    PL = K.empty("pl", (0, -1.55, .72))
    K.prim("cube", "p0", K.pbr("p0", (.03, .03, .04), .4), PL, scale=(.62, .02, .22), bevel=.02, size=2)
    for i in range(7):
        K.prim("cube", "p1", K.pbr("p1", (.95, .95, .92), .5), PL, loc=(-.42 + .14 * i, -.03, 0), scale=((.02, .045, .012, .03, .05, .015, .035)[i], .004, .14), size=2)
    r = random.Random(4)
    G = [(K.prim("ico_sphere", "gr", K.pbr("rkm2", (.2, .13, .1), .9), None, scale=(.03,) * 3, subdivisions=1), r.uniform(-.7, .7), r.random()) for _ in range(12)]

    def anim(t, lt, u):
        R.location = (0, 0, 1.42 + .03 * math.sin(t * 2.2))
        R.rotation_euler = (0, .05 * math.sin(t * 1.6), .28 * math.sin(lt * 1.9))
        Z5.look(e, math.sin(lt * 4.6), -.1, .20, lt - .9, .1)
        PL.rotation_euler = (0, .06 * math.sin(t * 2.7), 0)
        for o, x, ph in G:
            q = (ph + t * .9) % 1
            o.location = (x * 1.2, -.75, 1.5 - 1.5 * q * q)
        cam((lerp(-1.8, 1.1, ease(u)), lerp(-6.2, -5.4, u), lerp(.8, 1.7, u)), (0, 0, 1.42), 28, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_pit(S, T):
    """The experiment: a rock comes down, and what stays is a pit with a rim. Ziad had been standing quite close."""
    S3.sky((18, 60, 16), 13)
    sn = K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=20, sss=.15)
    n = 200
    X, Y = np.meshgrid(np.linspace(-14, 14, n), np.linspace(-9, 19, n))
    base = np.array([[.35 * K.fbm(x * .3, y * .3, 45, 5) for x in np.linspace(-14, 14, n)] for y in np.linspace(-9, 19, n)])
    o = K.mesh("pl", np.stack([X, Y, base], 2).reshape(-1, 3).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], sn)
    D = np.hypot(X, Y - .3)
    R, e, B = rockman(None, .55, 5)
    P = S3.puff(520, 3, .085)
    z = S3.ziad((-2.5, -.6, 0), .3)
    S3.lights(1.7, (0, 0, .5), (-5, -5, 4))
    d = max(.55, T.w(2, 1) - T.w(2) + .3)

    def anim(t, lt, u):
        k = seg(lt, d, d + .16)
        z_ = base + k * (-1.0 * np.clip(1 - (D / 1.35) ** 2, 0, 1) + .38 * np.exp(-((D - 1.5) / .32) ** 2) + .04 * np.sin(np.arctan2(Y, X) * 16) * np.exp(-((D - 2.3) / .8) ** 2))
        o.data.vertices.foreach_set("co", np.stack([X, Y, z_], 2).astype(np.float32).ravel())
        o.data.update()
        q = seg(lt, d - .5, d)
        up = seg(lt, d + .05, d + 1.7)
        R.location = (lerp(3.4, 0, q) - 2.2 * up, .3, lerp(5.8, 0, q) + (4 * 1.5 * up * (1 - up) + 2.8 * up))
        R.rotation_euler = (t * 3, t * 2, 0)
        sh = .10 * math.exp(-5 * max(0, lt - d)) * math.sin(lt * 80) * (lt > d)
        P((0, .3, 0), seg(lt, d, d + 1.8), 3.4)
        fl = seg(lt, d, d + .5)
        z.location = (-2.5 - .5 * fl, -.6, .05 + .7 * math.sin(PI * seg(lt, d, d + 1.4)))
        hands(z, HANG, ((.55, -.2, 1.85, -1, .2), (-.55, -.2, 1.85, -1, .2)), fl)
        K.face(z, brows=.8 * fl, lids=.8 * fl, jaw=T.amp(t, "Z"), yaw=.3, blink=9)
        S3.wear(z)
        cam((lerp(-3.2, .6, ease(u)), lerp(-7.6, -6.2, u), lerp(1.3, 4.2, ease(u)) + sh), (-.7, 0, lerp(1.3, .5, u) + sh), 25, roll=lerp(.10, -.06, u) + .3 * sh)
        return {}
    return anim


def s_rug(S, T):
    """He lifts the snow by one corner, like a carpet, and looks under it."""
    g, h, F = field(46., sat=(-15, 50, 13))
    b = S3.burghi()
    b.location, b.rotation_euler = (-.55, 0, h(-.55, 0)), (0, 0, .85)
    sn = K.pbr("sn", S3.SNOW, .55, bump=.2, bscale=20, sss=.15)
    n = 60
    m = K.mesh("rug", [(0, 0, 0)] * (n * n), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], sn, None)
    m.modifiers.new("s", "SOLIDIFY").thickness = .05
    fr = K.pbr("fr", (.90, .72, .20), .6)
    TS = [K.tube("ta", [(0, 0, 0), (0, -.05, -.02), (0, -.13, -.08)], .012, fr) for _ in range(20)]
    S3.lights(1., (0, 0, .9))

    def pt(x, y, k):
        d = max(0, (-x * .8 - y * .6) + .75)
        return (x + .42 * k * d * .5, y + .22 * k * d * .5, .08 + .50 * k * d ** 1.3)

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .1, .55)) * (1 + .06 * math.sin(lt * 7))
        v = []
        for j in range(n):
            for i in range(n):
                p = pt(lerp(-.9, 1.1, i / (n - 1)), lerp(-1.0, .8, j / (n - 1)), k)
                v.append((p[0] + .55, p[1] - .15, p[2] + h(.5, 0)))
        m.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        m.data.update()
        for i, o in enumerate(TS):
            p = pt(lerp(-.9, 1.1, i / 19), -1.0, k)
            o.location = (p[0] + .55, p[1] - .15, p[2] + h(.5, 0))
        C.act(t, T.amp(t, "B"), look=(.5, -.9), wide=.5, brow=.5, nod=.35, tilt=.2, arms=(.8, 1.5), blink=lt - .8)
        cam((lerp(1.9, -.4, ease(u)), lerp(-3.4, -3.0, u), lerp(.7, 1.2, u)), (.15, 0, .85), 28, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_new(S, T):
    """Low and fast over the plain: not a scratch, smooth as a bed just made."""
    S3.sky((0, 90, 19), 24)
    g, h = S3.snow(47., flat=0, amp=1.5, size=(120, 120), n=330)
    F = S3.Flakes(500, ((-9, 9), (-40, 20), (0, 7)), 4, size=.018)
    K.light("SUN", (0, 0, 0), 2.6, (1, .93, .82), .02, (.8, .35, -.32))
    K.light("AREA", (0, 40, 14), 3000, (.55, .25, 1), 14, (0, 0, 0))
    M14.matte()

    def anim(t, lt, u):
        F.move(t)
        x, y = 5 * math.sin(u * 2.4), lerp(-46, -14, u)
        cam((x, y, h(x, y) + lerp(1.9, 1.3, math.sin(PI * u))), (4 * math.sin(u * 2.4 + .7), y + 14, 2.6), 22, roll=.28 * math.cos(u * 2.4 + .3))
        return {}
    return anim


def s_free(S, T):
    """The rock is let go. He leaves whistling, hat on. Ziad ticks him off a list as long as his leg."""
    g, h, F = field(48., sat=(16, 50, 13))
    z = S3.ziad((.75, 0, h(.75, 0)), -.35)
    R, e, B = rockman(None, .42, 3)
    ht = K.empty("hat", (0, .05, .92), R)
    hm = K.pbr("htm", (.05, .05, .09), .5, coat=.3)
    K.prim("cylinder", "h0", hm, ht, radius=.72, depth=.06, vertices=64, bevel=.02)
    K.prim("cylinder", "h1", hm, ht, loc=(0, 0, .30), radius=.44, depth=.60, vertices=64, bevel=.05)
    K.prim("cylinder", "h2", K.pbr("htr", (.85, .05, .04), .5), ht, loc=(0, 0, .10), radius=.455, depth=.14, vertices=64)
    pp = K.pbr("pp", (.94, .92, .84), .8)
    L = K.mesh("list", [(0, 0, 0)] * 80, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(39)], pp)
    L.modifiers.new("s", "SOLIDIFY").thickness = .004
    S3.lights(1., (0, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        R.location = (lerp(-.55, -2.6, ease(u)), lerp(-.2, 1.6, u), h(0, 0) + 1.25 + .16 * math.sin(lt * 5) + .7 * u)
        R.rotation_euler = (0, .20 * math.sin(lt * 5), lerp(.1, -.7, u))
        ht.location.z = .92 + .14 * abs(math.sin(lt * 5))
        Z5.look(e, .3, .3, .20, lt - .4, -.1)
        hands(z, ((.30, -.46, 1.22 + .03 * math.sin(lt * 12), .3, .9), (-.28, -.46, 1.30, .3, .9)))
        v = []
        for i in range(40):
            q = i / 39
            for s in (-1, 1):
                v.append((.75 - .25 + s * .11, -.52 - .10 * math.sin(q * 5 + t * 2) * q, h(.75, 0) + 1.48 - 1.42 * q))
        L.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        L.data.update()
        K.face(z, brows=.2, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.10, pitch=.12 * (1 - seg(lt, .7, .9)), blink=lt - .8)
        S3.wear(z)
        cam((lerp(1.4, -.9, ease(u)), lerp(-3.7, -3.2, u), lerp(1.0, 1.5, u)), (-.05, 0, 1.30), 27, roll=lerp(-.09, .08, u))
        return {}
    return anim


def s_sun(S, T):
    """Suspect number two is hot, wears dark glasses, and holds an ice lolly shaped like the moon."""
    wall()
    E = K.empty("sun", (0, 0, 1.65))
    m = K.pbr("sm", (1, .50, .04), .5, emit=(1, .30, .01), es=1.5)
    K.prim("uv_sphere", "s0", m, E, scale=(.92, .80, .92), segments=90, ring_count=60)
    RY = []
    for i in range(14):
        a = 2 * PI * i / 14
        q = K.empty("ry", (0, 0, 0), E)
        q.rotation_euler = (0, a, 0)
        c = K.prim("cone", "r", K.pbr("sr", (1, .28, .02), .5, emit=(1, .16, .01), es=1.5), q, loc=(0, .1, 1.18), radius1=.17, radius2=.02, depth=.50, vertices=32)
        RY.append((c, i))
    bl = K.pbr("gl", (.01, .01, .015), .05, coat=1.)
    GL = K.empty("gl", (0, -.80, .18), E)
    for s in (-1, 1):
        K.prim("uv_sphere", "g0", bl, GL, loc=(s * .30, 0, 0), scale=(.27, .08, .19), segments=48, ring_count=30)
    K.tube("g1", [(-.10, -.02, .06), (0, -.05, .09), (.10, -.02, .06)], .025, bl, GL)
    K.tube("mo", [(-.28, -.74, -.32), (0, -.80, -.42), (.30, -.72, -.26)], .035, K.pbr("mk", (.35, .03, .01), .5), E)
    X = K.empty("lolly", (1.05, -1.0, 1.15))
    M14.moon(X, .34, seed=2)
    K.prim("cylinder", "st", K.pbr("stk", (.75, .5, .2), .5), X, loc=(0, 0, -.55), radius=.035, depth=.5, vertices=24)
    D = [K.prim("uv_sphere", "dr", K.pbr("wt", (.30, .80, 1), .04, coat=1., emit=(.03, .3, .5), es=.6), None, segments=24, ring_count=16) for _ in range(7)]
    K.light("POINT", (0, -.2, 1.65), 160, (1, .42, .08), .6)

    def anim(t, lt, u):
        E.rotation_euler = (0, .07 * math.sin(t * 2), .15 * math.sin(lt * 1.7))
        for c, i in RY:
            c.scale = (1, 1, 1 + .25 * math.sin(t * 5 + i * 2.1))
        GL.location.z = .18 - .10 * ease(seg(u, .55, .75))
        X.rotation_euler = (0, .15 * math.sin(t * 2.4), 0)
        k = lerp(1., .72, u)
        X.scale = (k, k, k * .95)
        for i, o in enumerate(D):
            q = (i / 7 + t * .8) % 1
            o.location = (1.05 + .22 * math.sin(i * 2.4), -1.15, 1.0 - 1.05 * q * q)
            o.scale = (.035, .035, .055)
        cam((lerp(1.9, -1.2, ease(u)), lerp(-6.2, -5.3, u), lerp(1.0, 1.9, u)), (.15, 0, 1.60), 28, roll=lerp(.12, -.09, u))
        return {}
    return anim


def s_dot(S, T):
    """Ziad's glove points past Saturn at one hard white star."""
    g, h, F = field(49., sat=(-20, 60, 10), r=12.)
    z = S3.ziad((.35, 0, h(.35, 0)), PI - .75)
    st = K.prim("ico_sphere", "sx", K.pbr("sxm", (1, 1, 1), .3, emit=(1, .95, .82), es=60), None, loc=(-4.4, 24, 10.4), scale=(.12,) * 3, subdivisions=3)
    ry = []
    for a in (0, PI / 2, PI / 4, -PI / 4):
        q = K.prim("cube", "ry", K.pbr("rym", (1, 1, 1), .3, emit=(1, .9, .7), es=7), None, loc=(-4.4, 24, 10.4), scale=(.9 if a in (0, PI / 2) else .4, .01, .014), size=2)
        q.rotation_euler.y = a
        ry.append((q, a))
    S3.lights(1., (0, 0, 1.3))

    def anim(t, lt, u):
        F.move(t)
        hands(z, HANG, ((.42, -.55, 1.95, -.6, 0.), HANG[1]), ease(seg(lt, .1, .5)))
        K.face(z, brows=.3, jaw=T.amp(t, "Z"), yaw=.45, pitch=-.25, blink=lt - .8)
        S3.wear(z)
        for q, a in ry:
            q.scale.x = (.9 if a in (0, PI / 2) else .4) * (1 + .25 * math.sin(t * 7 + a * 9))
        cam((lerp(1.9, .5, ease(u)), lerp(-3.3, -3.9, u), lerp(1.0, .85, u)), (lerp(.1, -.35, u), 0, lerp(1.6, 2.0, u)), 24, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_lamp(S, T):
    """He had even leaned a folding chair under it to read his newspaper by its light."""
    g, h, F = field(50., sat=(17, 60, 11), r=11.)
    b = S3.burghi()
    b.location, b.rotation_euler = (.05, 0, h(0, 0) + .10), (0, 0, .15)
    P = K.empty("post", (-1.15, .55, h(-1.15, .55)))
    gr = K.pbr("pg", (.03, .12, .09), .35, .3, coat=.6)
    K.tube("p0", [(0, 0, 0), (0, 0, 2.6), (.10, 0, 2.95), (.42, 0, 3.05)], .05, gr, P)
    K.prim("cylinder", "p1", gr, P, loc=(0, 0, .12), radius=.14, depth=.26, vertices=40, bevel=.03)
    K.prim("cone", "p2", gr, P, loc=(.48, 0, 3.0), radius1=.26, radius2=.06, depth=.20, vertices=48)
    st = K.prim("ico_sphere", "sx", K.pbr("sxm", (1, 1, 1), .3, emit=(1, .95, .82), es=50), None, scale=(.035,) * 3, subdivisions=3)
    ch, cl = K.pbr("ch", (.7, .72, .75), .25, 1.), K.pbr("chc", (.90, .25, .04), .7)
    E = K.empty("chair", (.05, .22, h(0, 0)))
    for s in (-.34, .34):
        K.tube("c0", [(s, -.35, 0), (s, .32, 1.15)], .018, ch, E)
        K.tube("c0", [(s, .35, 0), (s, -.30, .55)], .018, ch, E)
    K.prim("cube", "c1", cl, E, loc=(0, .28, .92), rot=(-.35, 0, 0), scale=(.34, .015, .20), bevel=.01, size=2)
    N = K.empty("news")
    pp = K.pbr("nw", (.86, .84, .78), .85)
    for s in (-1, 1):
        q = K.prim("cube", "n0", pp, N, loc=(s * .20, .03, 0), rot=(0, 0, s * .22), scale=(.21, .003, .27), size=2)
        for k in range(8):
            K.prim("cube", "n1", K.pbr("nk", (.16, .16, .18), .8), N, loc=(s * .20, -.004 + .03 * 1, .18 - .05 * k), rot=(0, 0, s * .22), scale=(.15 - .04 * (k % 3 == 2), .0055, .010), size=2)
    S3.lights(1., (-.2, 0, 1.2))

    def anim(t, lt, u):
        F.move(t)
        bpy.context.view_layer.update()
        st.location = P.matrix_world @ Vector((.50, 0, 2.86))
        k = ease(seg(lt, .5, .9))
        C.act(t, T.amp(t, "B"), look=(lerp(0, -.8, k), lerp(-.3, .9, k)), wide=lerp(0, 1., k), brow=lerp(.2, .9, k), nod=lerp(.1, -.18, k), yaw=lerp(0, -.35, k), arms=(1.35 - .5 * k, 1.35 - .5 * k), blink=lt - 1.2)
        N.location, N.rotation_euler = (.03, -.62, h(0, 0) + lerp(.98, .62, k)), (lerp(-.1, -.8, k), 0, .1)
        cam((lerp(1.6, -.5, ease(u)), lerp(-4.3, -4.0, u), lerp(1.0, .9, u)), (-.35, 0, lerp(1.35, 1.65, u)), 24, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_tea(S, T):
    """The tea comes out of the cup in one piece."""
    g, h, F = field(51., sat=(-16, 50, 13))
    z = S3.ziad((.25, 0, h(.25, 0)), .1)
    cu = K.empty("cup")
    cm = K.pbr("cm", (.95, .93, .86), .2, coat=.9)
    bl = K.pbr("cb", (.03, .20, .62), .3, coat=.8)
    n = 64
    pr = [(.10, 0), (.15, .02), (.19, .12), (.205, .26), (.185, .26), (.17, .12), (.13, .04), (0, .035)]
    v = [(a * math.cos(2 * PI * i / n), a * math.sin(2 * PI * i / n), c) for a, c in pr for i in range(n)]
    K.mesh("c0", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pr) - 1) for i in range(n)], cm, cu)
    K.prim("torus", "c1", bl, cu, loc=(0, 0, .21), major_radius=.200, minor_radius=.010, major_segments=80)
    K.tube("c2", [(.19, 0, .21), (.30, 0, .20), (.30, 0, .08), (.18, 0, .08)], .018, cm, cu)
    te = K.empty("tea")
    ic = K.pbr("ti", (.62, .20, .03), .06, coat=1., sss=.4, emit=(.30, .06, .005), es=.4)
    K.prim("cone", "t0", ic, te, loc=(0, 0, .12), radius1=.13, radius2=.178, depth=.20, vertices=72)
    K.tube("t1", [(.02, 0, .20), (.05, 0, .36), (.02, 0, .50)], .010, K.pbr("sp", (.8, .82, .85), .15, 1.), te)
    K.prim("cylinder", "ice", K.pbr("icp", (.80, .95, 1), .1, coat=1.), te, loc=(-.05, .03, .23), radius=.05, depth=.02, vertices=6)
    P = S3.puff(60, 3, .03)
    S3.lights(1., (0, 0, 1.3))
    d = .65

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, .15, .55))
        hands(z, HANG, (HANG[0], (-.40, -.50, 1.42, -.2 - .5 * k, .8)))
        z0 = h(.25, 0)
        cu.location, cu.rotation_euler = (-.22, -.58, z0 + 1.62), (0, -2.75 * k, 0)
        q = seg(lt, d, d + 1.5)
        bpy.context.view_layer.update()
        if q <= 0:
            te.location, te.rotation_euler = cu.location, cu.rotation_euler
        else:
            te.location = (-.22 - .06 * q, -.58, z0 + 1.62 - .95 * q)
            te.rotation_euler = (.5 * q, -2.75 - .5 * q, .3 * q)
        P((-.24, -.58, z0 + .9), 0, 1)
        K.face(z, brows=.3, lids=-.25, jaw=T.amp(t, "Z"), yaw=-.18, pitch=lerp(-.02, .16, q), blink=lt - .6)
        S3.wear(z)
        cam((lerp(-1.2, .4, ease(u)), lerp(-2.7, -2.3, u), lerp(1.35, 1.5, u)), (-.02, 0, 1.36), 29, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_cross(S, T):
    """Two photographs, two red crosses, and an empty nail."""
    g, h, F = field(43., sat=(17, 50, 13), blocks=8)
    E = K.empty("board", (.35, .45, h(.35, .45) + 1.30))
    K.prim("cube", "c0", K.pbr("ck", (.60, .33, .14), .9, bump=.5, bscale=60), E, scale=(.95, .03, .62), size=2)
    for a, b_ in (((0, .64), (1.02, .05)), ((0, -.64), (1.02, .05)), ((-.98, 0), (.05, .64)), ((.98, 0), (.05, .64))):
        K.prim("cube", "c1", K.pbr("cw", (.24, .09, .03), .4, coat=.4), E, loc=(a[0], -.02, a[1]), scale=(b_[0], .05, b_[1]), bevel=.015, size=2)
    A, B_ = photo(E, (-.42, -.04, .05), .06, 1.35), photo(E, (.42, -.04, .05), -.05, 1.35)
    R, e, B = rockman(A, .10)
    R.location, R.scale = (0, -.04, .04), (.13, .05, .13)
    K.prim("uv_sphere", "su", K.pbr("sum", (1, .5, .04), .4, emit=(1, .36, .02), es=2.), B_, loc=(0, -.02, .04), scale=(.12, .01, .12), segments=48, ring_count=20)
    rd = K.pbr("cr", (.90, .02, .02), .4, coat=.5, emit=(.8, .01, .01), es=.4)
    CR = [K.tube("cr", [Vector((x + a * -.24, -.13, .10 + b_ * -.22)), Vector((x, -.135, .10)), Vector((x + a * .24, -.13, .10 + b_ * .22))], .024, rd, E) for x in (-.42, .42) for a, b_ in ((1, -1), (-1, -1))]
    b = S3.burghi()
    b.location = (-1.05, -.55, h(-1.05, -.55))
    S3.lights(1.2, (0, 0, 1.2), (-2.6, -5, 3.4))

    def anim(t, lt, u):
        F.move(t)
        for i, c in enumerate(CR):
            c.data.bevel_factor_end = max(.001, seg(lt, .12 + .15 * i, .25 + .15 * i))
        k = ease(seg(lt, .8, 1.1))
        b.rotation_euler = (0, 0, lerp(.9, .05, k))
        C.act(t, T.amp(t, "B"), look=(lerp(.7, 0, k), lerp(.4, -.4, k)), brow=lerp(.4, -.8, k), nod=.14 * k, tilt=.10 * k, arms=(lerp(.4, -.1, k), lerp(1.9 + .3 * math.sin(lt * 20), -.1, k)), blink=lt - 1.)
        cam((lerp(1.4, -.8, ease(u)), lerp(-3.8, -3.3, u), lerp(1.5, 1.2, u)), (-.25, 0, 1.18), 28, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_witness(S, T):
    """The court is dark. A lamp goes on, high up, and something with a very big head stands there."""
    K.world((.010, .008, .034), 1)
    M14.stars()
    V.glow("w1", (.40, .08, .70), .30, (0, 18, 3), (12, 2, 9))
    X = S3.cassini(.95)
    X["root"].location = (.1, 3.6, 1.9)
    K.light("SPOT", (.1, 1.5, 8), 5200, (1, .93, .78), .25, (.1, 3.6, 1.6), angle=34, blend=.25)
    sp = K.light("SPOT", (-2.5, -2.4, 4.4), 1500, (1, .93, .78), .3, (.1, 3.6, 1.9), angle=30, blend=.4)
    V.glow("be", (1, .85, .55), .16, (.1, 4.4, 4.6), (1.3, 1, 3.6))
    K.prim("cylinder", "pf", K.pbr("pf", (.09, .03, .12), .3, coat=.7), None, loc=(.1, 3.6, .22), radius=1.6, depth=.44, vertices=90, bevel=.04)
    K.prim("torus", "pr", K.pbr("prg", (.95, .58, .16), .2, 1.), None, loc=(.1, 3.6, .44), major_radius=1.6, minor_radius=.03, major_segments=120)
    z = S3.ziad((-1.25, .3, 0), .55)
    K.light("AREA", (-3, -2.6, 2.4), 90, (1, .92, .82), 1.2, (-1.25, .3, 1.4))
    K.light("AREA", (.5, 2., 2.2), 70, (.45, .25, 1), 1.2, (-1.25, .3, 1.4))
    d = max(.4, T.w(10, 1) - T.w(10) + .1)

    def anim(t, lt, u):
        k = seg(lt, d, d + .06) * (1 - .6 * (d + .10 < lt < d + .16))
        for o in bpy.data.lights:
            if o.type == "SPOT":
                o.energy = (5200 if o.spot_size > .55 else 1500) * k
        bpy.data.objects["be"].hide_render = k < .5
        X["root"].rotation_euler = (.35, .05 * math.sin(t), lerp(-.5, .2, u))
        hands(z, HANG, ((.62, .30, 1.40, -.6, .1), HANG[1]), ease(seg(lt, d - .3, d + .1)))
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=-.35, pitch=0, blink=lt - .7)
        S3.wear(z)
        cam((lerp(-2.6, -.3, ease(u)), lerp(-4.4, -4.0, u), lerp(1.0, 1.6, u)), (lerp(-.7, -.25, u), 1, 1.65), 26, roll=lerp(-.09, .06, u))
        return {}
    return anim
