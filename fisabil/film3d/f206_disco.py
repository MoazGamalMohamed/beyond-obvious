"""FILM 2, scene 6: suspect two, the dancing crab that is really a farmer. Pacific: violet and hot pink.

Lines: 0 Z the Pacific, lower your voice | 1 B a party! and nobody invited us | 2 Z this is the yeti crab | 3 B why does it dance | 4 Z it is not dancing, this is farming | 5 B farming? where is the field | 6 Z on its arms, it raises bacteria in its hair |
7 B and then? | 8 Z then it combs them out... and eats them | 9 B I will not shake its hand | 10 Z its hands are busy, it is not the thief | 11 B Ziad, my arm is dancing alone | 12 Z that is not dancing either, the third screw is lost
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import f205_snail as M5
    import kit as K
    import sea5 as Z5
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(6, 6, "PLOS ONE (2011)"), (8, 8, "PLOS ONE (2011)")]
VIO, PINK = (.32, .06, .95), (1, .05, .38)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_peek)), dict(t0=w(1) - .3, f=live(s_party)), dict(t0=w(2) - .25, f=live(s_star)), dict(t0=w(3) - .25, f=live(s_groove)), dict(t0=w(4) - .25, f=live(s_strict)),
            dict(t0=w(4, 3) - .3, f=live(s_tractor)), dict(t0=w(5) - .25, f=live(s_field)), dict(t0=w(6) - .3, f=live(s_hair)), dict(t0=w(7) - .3, f=live(s_then)), dict(t0=w(8) - .25, f=live(s_comb)),
            dict(t0=w(9) - .3, f=live(s_shake)), dict(t0=w(10) - .25, f=live(s_busy)), dict(t0=w(11) - .3, f=live(s_arm)), dict(t0=w(12) - .25, f=live(s_fly))]


def club(seed=141, tgt=(0, 0, .8), amp=.35, k=1., n=6):
    """The same smoking towers, but the light comes from a dance floor."""
    M1.mood(7, 34, (.045, .008, .070), VIO, PINK, 1.0, (.010, .004, .020))
    g, h = V.ground(17., (60, 60), 220, (.035, .020, .050), (.16, .03, .12), 0, amp, 2.8)
    B = M1.back_city(seed, 9, n, 2.6)
    E = V.embers(110, ((-5, 5), (-3, 7), (0, 5)), 6, (1, .20, .65), (.006, .020))
    K.light("AREA", (-3.0, -4.0, 3.8), 150 * k, (1, .90, .86), 1.4, tgt)
    sp = []
    for i, c in enumerate(((1, .05, .35), (.15, .25, 1), (1, .55, .05), (.05, .95, .75))):
        l = K.light("SPOT", (-3 + 2 * i, 1.5 + .4 * i, 5.5), 1300 * k, c, .08, (0, 0, 0), None, 24, .5)
        l.visible_camera = False
        sp.append((l, i))
    K.light("AREA", (3.2, 2.0, 1.4), 150 * k, PINK, 1.5, tgt)
    K.light("AREA", (-3.6, 2.4, 2.2), 230 * k, VIO, 2., tgt)
    return h, B, E, sp


def tick(X, t, beat=2.):
    h, B, E, sp = X
    M1.run_smoke(B, t)
    V.ember_move(E, t, ((-5, 5), (-3, 7), (0, 5)), .5)
    for l, i in sp:
        tgt = Vector((1.8 * math.sin(t * 1.3 + i * 1.7), .6 + 1.4 * math.cos(t * 1.1 + i * 2.3), 0))
        l.rotation_euler = (tgt - l.location).to_track_quat("-Z", "Y").to_euler()


def ball(z=4.):
    """A mirror ball, naturally."""
    m = K.pbr("mb", (.92, .92, .96), .04, 1.)
    o = K.prim("uv_sphere", "ball", m, None, loc=(0, .8, z), segments=26, ring_count=16, scale=(.5,) * 3)
    o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    K.prim("cylinder", "bs", m, None, loc=(0, .8, z + 3), radius=.012, depth=5, vertices=12)
    return o


def s_peek(S, T):
    """Two pairs of eyes rise behind a black rock; pink light plays on them."""
    X = club(141, (0, -.3, 1.1), .3, 1.1)
    rock = V.rock("pk", 1.5)
    n = K.prim("ico_sphere", "rk", rock, None, loc=(0, -1.05, .10), scale=(1.9, .55, .72), subdivisions=6)
    for v in n.data.vertices:
        v.co *= 1 + .22 * K.fbm(v.co.x * 1.6, v.co.y * 1.6, v.co.z * 1.6, 5)
    b = M5.footless()
    b.scale = (.9,) * 3
    W = V.walker()
    V.stow(W)
    W["root"].location, W["root"].scale = (.70, .75, -.72), (.92,) * 3
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location = (0, 0, -.62)

    def anim(t, lt, u):
        tick(X, t)
        q = ease(seg(lt, .1, .8))
        b.location = (-.72, -.35, lerp(-1.0, -.12, q))
        V.walk(W, t, 0, lerp(1.2, .4, q))
        C.act(t, 0, look=(.8 * math.sin(t * 2), -.1), wide=.7, brow=.3, yaw=.2 * math.sin(t * 2), arms=(.4, .4), blink=lt - 1.2)
        hands(z, ((.18, -.44, 1.46, -1.3, .8), (-.30, -.16, .98, 1.3, 0)))
        K.face(z, brows=.5, lids=.3, jaw=T.amp(t, "Z") * .7, yaw=-.30, pitch=.08, blink=lt - .9)
        cam((lerp(-1.4, .1, ease(u)), lerp(-4.4, -4.0, u), lerp(.75, 1.15, u)), (0, 0, lerp(.9, 1.12, u)), 30, roll=lerp(.09, -.04, u))
        return {}
    return anim


def crowd(n, seed, box, s=(.75, 1.05), first=None):
    r = random.Random(seed)
    out = []
    cols = [(.93, .90, .80), (.95, .84, .76), (.86, .88, .90)]
    for i in range(n):
        Y = Z5.yeti("yt%d" % i, seed + i, cols[i % 3])
        p = first if (first and i == 0) else (r.uniform(*box[0]), r.uniform(*box[1]))
        Y["root"].location, Y["root"].rotation_euler, Y["root"].scale = (*p, .02), (0, 0, r.uniform(-.4, .4)), (r.uniform(*s),) * 3
        out.append((Y, r.uniform(-.25, .25)))
    return out


def s_party(S, T):
    """The whole floor jumps: rows of white hairy arms, left, right, left, right."""
    X = club(142, (0, .6, .6), .15, 1.1)
    bl = ball(3.6)
    r = random.Random(7)
    Q = []
    for i, p in enumerate([(-1.7, -.6), (0, -.9), (1.75, -.5), (-.9, .7), (.95, .8), (-2.6, 1.5), (2.7, 1.6), (0, 2.1)]):
        Y = Z5.yeti("yt%d" % i, 20 + i, [(.93, .90, .80), (.95, .84, .76), (.86, .88, .90)][i % 3])
        Y["root"].location, Y["root"].rotation_euler, Y["root"].scale = (*p, .02), (0, 0, r.uniform(-.3, .3)), (r.uniform(.85, 1.05),) * 3
        Q.append((Y, r.uniform(-.2, .2)))

    def anim(t, lt, u):
        tick(X, t)
        bl.rotation_euler = (0, 0, t * 1.2)
        for i, (Y, ph) in enumerate(Q):
            Z5.yeti_dance(Y, t, 2.2, 1.25, ph + PI * (i % 2), (.3 * math.sin(t + i), .2), .2, (t + i * .7) % 2.5, up=.3)
        cam((lerp(-2.6, 1.2, ease(u)), lerp(-5.2, -4.4, u), lerp(2.7, 1.3, ease(u))), (0, .3, lerp(.8, 1.2, u)), 26, roll=lerp(-.12, .07, u))
        return {}
    return anim


def s_star(S, T):
    """One dancer turns to the light: snow-white, whiskers of gold on both arms."""
    X = club(143, (0, 0, .7), .15)
    Y = Z5.yeti()

    def anim(t, lt, u):
        tick(X, t)
        Y["root"].rotation_euler = (0, 0, lerp(1.6, .15, ease(seg(lt, 0, .9))))
        Z5.yeti_dance(Y, t, 2.2, 1., 0, (0, .1), .3, lt - 1.1, up=.2)
        cam((lerp(1.0, -.7, u), lerp(-2.5, -3.2, ease(u)), lerp(.45, .95, u)), (0, -.05, lerp(.62, .72, u)), 30, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_groove(S, T):
    """Burghi has already joined in."""
    X = club(144, (0, -.3, .8), .15)
    Q = [(Z5.yeti("ya", 3), 0), (Z5.yeti("yb", 5, (.95, .84, .76)), PI)]
    Q[0][0]["root"].location, Q[1][0]["root"].location = (-1.35, .45, .02), (1.35, .55, .02)
    b = M5.footless()

    def anim(t, lt, u):
        tick(X, t)
        for Y, ph in Q:
            Z5.yeti_dance(Y, t, 2.2, 1.1, ph, (0, 0), .2)
        p = 2 * PI * 1.1 * t
        b.location, b.rotation_euler = (.08 * math.sin(p), -.45, .02 + .07 * abs(math.sin(p))), (0, .14 * math.sin(p), .08)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(p), .2), wide=.2, brow=.7, tilt=.16 * math.sin(p + .6), arms=(1.5 + 1.1 * math.sin(p), 1.5 - 1.1 * math.sin(p)), blink=lt - .8)
        cam((lerp(-1.0, .7, ease(u)), lerp(-3.6, -3.2, u), lerp(.55, .9, u)), (0, -.2, .82), 27, roll=lerp(-.09, .08, u))
        return {}
    return anim


def dome(seed=145):
    M1.mood(7, 34, (.045, .008, .070), VIO, PINK, 1.0, (.010, .004, .020))
    V.ground(17., (60, 60), 200, (.035, .020, .050), (.16, .03, .12), 0, .6, 2.6)
    B = M1.back_city(seed, 7, 6, 2.6)
    W = V.walker()
    V.stow(W)
    z = C.ziad((0, 0, 0), 0)
    z.parent = W["body"]
    z.location = (0, 0, -.62)
    K.light("AREA", (-1.8, -3.0, 3.3), 80, (1, .92, .88), .9, (0, 0, 2.2))
    a = K.light("AREA", (2.2, .4, 2.0), 90, PINK, 1., (0, 0, 2.2))
    K.light("AREA", (-2.4, 1.4, 3.0), 100, VIO, 1.2, (0, 0, 2.2))
    E = V.embers(70, ((-5, 5), (-3, 7), (0, 5)), 8, (1, .20, .65), (.006, .018))
    return B, W, z, E, a


def dtick(D, t):
    M1.run_smoke(D[0], t)
    V.ember_move(D[3], t, ((-5, 5), (-3, 7), (0, 5)), .5)
    D[4].data.energy = 90 * (1 + .5 * math.sin(t * 2 * PI * 1.1))


def s_strict(S, T):
    """Ziad's finger says no; his shoulders say yes."""
    D = dome()
    B, W, z, E, a = D

    def anim(t, lt, u):
        dtick(D, t)
        V.walk(W, t, 0, .2)
        p = 2 * PI * 1.1 * t
        k = ease(seg(lt, 0, .2))
        hands(z, HANG, ((.24 + .07 * math.sin(p * 2), -.44, 1.56, -1.3, .7), (-.30, -.16, .98, 1.3, 0)), k)
        z.location.x, z.location.z = .05 * math.sin(p), -.62 + .03 * abs(math.sin(p))
        K.face(z, brows=.1, lids=-.1, jaw=T.amp(t, "Z"), yaw=.14 * math.sin(p * 2), pitch=-.02, blink=lt - .5)
        cam((lerp(-.7, .2, u), lerp(-2.5, -2.1, u), lerp(2.25, 1.95, u)), (0, -.2, 2.02), 31, roll=lerp(-.06, .08, u))
        return {}
    return anim


def s_tractor(S, T):
    """A field: a tiny red tractor drives along a crab's arm and golden hair stands in rows behind it."""
    X = club(146, (0, 0, .4), .1, .8)
    sh = K.pbr("fs", (.93, .88, .76), .4, coat=.4, sss=.25, bump=.05)
    K.prim("uv_sphere", "arm", sh, None, loc=(0, 0, -1.0), scale=(5.5, 1.5, 1.35), segments=128, ring_count=64)
    hm = K.pbr("fh", (1, .76, .28), .5, sss=.2)
    tu = K.prim("cone", "hr", hm, None, radius1=.030, radius2=.003, depth=.5, vertices=6).data
    bpy.data.objects.remove(bpy.data.objects["hr"])
    H = []
    r = random.Random(3)
    for i in range(46):
        for j in range(9):
            x, y = -3.2 + .14 * i + r.uniform(-.02, .02), -.80 + .2 * j
            zt = -1.0 + 1.35 * math.sqrt(max(0, 1 - (x / 5.5) ** 2 - (y / 1.5) ** 2))
            o = K.link(bpy.data.objects.new("hr", tu))
            o.location = (x, y, zt)
            H.append((o, x, y, zt, r.uniform(.7, 1.2), r.uniform(0, 7)))
    G = K.empty("trac")
    rd, bk, yl = K.pbr("tr", (.88, .03, .02), .25, coat=.8), K.pbr("tk", (.02, .02, .025), .6), K.pbr("ty", (1, .70, .05), .3, coat=.5)
    K.prim("cube", "t1", rd, G, loc=(.18, 0, .30), scale=(.26, .13, .12), bevel=.04, size=2)
    K.prim("cube", "t2", rd, G, loc=(-.16, 0, .42), scale=(.15, .17, .20), bevel=.04, size=2)
    K.prim("cube", "t3", yl, G, loc=(-.16, 0, .66), scale=(.19, .20, .025), bevel=.02, size=2)
    K.prim("cylinder", "t4", bk, G, loc=(.30, .05, .50), radius=.022, depth=.22, vertices=20)
    WH = []
    for x, rr in ((.30, .13), (-.18, .22)):
        for s in (-1, 1):
            w = K.empty("w", (x, s * .19, rr), G)
            K.prim("cylinder", "wh", bk, w, rot=(PI / 2, 0, 0), radius=rr, depth=.10, vertices=14, bevel=.02)
            K.prim("cylinder", "wc", yl, w, rot=(PI / 2, 0, 0), radius=rr * .5, depth=.115, vertices=32, bevel=.01)
            WH.append((w, rr))
    P = V.smoke(8, 5, (.5, .4, .5), (1, .4, .8), .5)

    def anim(t, lt, u):
        tick(X, t)
        x0 = lerp(-2.4, 1.5, u)
        zt = -1.0 + 1.35 * math.sqrt(1 - (x0 / 5.5) ** 2)
        G.location = (x0, -.05, zt + .015 * abs(math.sin(t * 19)))
        G.rotation_euler = (0, .10 * x0 / 2, 0)
        for w, rr in WH:
            w.rotation_euler = (0, x0 / rr, 0)
        V.smoke_move(P, (x0 + .30, 0, zt + .60), t, .05, 1.1, .8, 1.2, (-.8, 0))
        for o, x, y, z_, s, ph in H:
            q = ease(seg(x0 - x, .15, .75))
            near = abs(y + .05) < .30 and abs(x - x0) < .5
            o.scale = (1, 1, max(1e-3, q * s * (0 if near else 1)))
            o.location.z = z_ + .25 * q * s
            o.rotation_euler = (.10 * math.sin(t * 2.4 + ph), .14 * math.sin(t * 2 + x), 0)
        cam((x0 + lerp(.6, 1.6, u), lerp(-2.7, -3.3, u), lerp(1.15, 1.7, u)), (x0 - .25, 0, .58), 29, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_field(S, T):
    """Farmer Burghi, straw hat, hand over the eyes, looks for the field."""
    X = club(147, (0, -.4, .9), .2)
    b = M5.footless()
    b.location, b.rotation_euler = (0, -.5, .02), (0, 0, .1)
    st = K.pbr("sth", (.95, .72, .30), .8, bump=.5, bscale=40)
    Hh = K.empty("hat", (0, .02, .47), bpy.data.objects["b_head"])
    Hh.rotation_euler = (-.08, .10, 0)
    K.prim("cylinder", "ha", st, Hh, radius=.42, depth=.02, vertices=64, bevel=.008)
    K.prim("uv_sphere", "hb", st, Hh, loc=(0, 0, .05), scale=(.22, .20, .17), segments=48, ring_count=30)
    K.prim("torus", "hc", K.pbr("rb", (.85, .03, .03), .5), Hh, loc=(0, 0, .035), major_radius=.215, minor_radius=.02, major_segments=48)

    def anim(t, lt, u):
        tick(X, t)
        k = ease(seg(lt, .1, .4))
        q = math.sin(lt * 2.6)
        C.act(t, T.amp(t, "B"), look=(.9 * q, .1), wide=.3, brow=-.3, yaw=.65 * q, arms=(2.6 * k, .9), blink=lt - .7)
        cam((lerp(.9, -.6, ease(u)), lerp(-2.8, -2.5, u), lerp(.75, 1.1, u)), (0, -.5, 1.0), 29, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_hair(S, T):
    """Down among the hairs: a village of bacteria hangs on every one."""
    K.world((.03, .008, .05), 1)
    K.Fog(3, 13, (.10, .02, .16), .75)
    V.glow("a1", VIO, .7, (-6, 14, 4), (16, 1, 12))
    V.glow("a2", PINK, .8, (6, 13, -2), (16, 1, 10))
    hm = K.pbr("hh", (1, .78, .34), .35, coat=.6, sss=.3)
    r = random.Random(12)
    hs = []
    for i in range(26):
        x, y = r.uniform(-3.4, 3.4), r.uniform(-.8, 5)
        pts = [(x + .25 * math.sin(k * .8 + i), y + .1 * math.cos(k + i), -3.2 + 1.1 * k) for k in range(7)]
        K.tube("hh", pts, r.uniform(.05, .09), hm, None)
        hs.append(pts)
    cols = [(.10, .85, .60), (1, .35, .10), (.95, .85, .15), (.35, .55, 1)]
    ms = [K.pbr("bc%d" % k, c, .25, coat=.8, sss=.3, emit=c, es=.10) for k, c in enumerate(cols)]
    base = [K.prim("uv_sphere", "bc", m, None, scale=(1, 1, 1), segments=28, ring_count=20).data for m in ms]
    for o in [o for o in bpy.data.objects if o.name.startswith("bc")]:
        bpy.data.objects.remove(o)
    Bg = []
    for i in range(230):
        p = hs[r.randrange(len(hs))]
        k = r.uniform(.6, 5.4)
        a, b_ = Vector(p[int(k)]), Vector(p[min(6, int(k) + 1)])
        c = a.lerp(b_, k % 1)
        q = r.uniform(0, 2 * PI)
        o = K.link(bpy.data.objects.new("bc", base[i % 4]))
        Bg.append((o, c + .12 * Vector((math.cos(q), math.sin(q), 0)), r.uniform(0, 7), r.uniform(.05, .085), q))
    V2 = []
    for i in range(5):
        e = K.empty("hero", ((-.9, -.35, .30, .95, .1)[i], (-1.4, -1.8, -1.6, -1.3, -1.2)[i], (-.1, .35, -.25, .3, .75)[i]))
        K.prim("uv_sphere", "hb", ms[i % 4], e, scale=(.17, .15, .21), segments=40, ring_count=28)
        V2.append((e, Z5.eyes(e, .055, .06, -.13, .05), i))
    K.light("AREA", (-2.6, -4, 3), 260, (1, .93, .9), 1.6, (0, 0, 0))
    K.light("AREA", (3, 2, 1), 260, PINK, 1.8, (0, 0, 0))
    K.light("AREA", (-3, 2, -1), 220, VIO, 1.8, (0, 0, 0))

    def anim(t, lt, u):
        for o, p, ph, s, q in Bg:
            j = 1 + .12 * math.sin(t * 6 + ph)
            o.location = p + Vector((.02 * math.sin(t * 3 + ph), 0, .03 * math.sin(t * 4 + ph)))
            o.scale = (s * j, s * j, s * 1.6 / j)
        for e, Ey, i in V2:
            e.rotation_euler = (0, .22 * math.sin(t * 6.9 + i), .3 * math.sin(t + i))
            e.scale = (1, 1, 1 + .10 * math.sin(t * 13.8 + i))
            Z5.look(Ey, .5 * math.sin(t * 1.4 + i), .1, .055, (t + i * .5) % 2)
        cam((lerp(1.2, -.8, u), lerp(-5.0, -3.6, ease(u)), lerp(-.5, .5, u)), (0, 0, .2), 31, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_then(S, T):
    """The robot leans into the dome, dying to know."""
    X = club(148, (0, -.5, 1.1), .15)
    b = M5.footless()
    b.location = (0, -.6, .02)

    def anim(t, lt, u):
        tick(X, t)
        k = ease(seg(lt, .0, .35))
        b.rotation_euler = (.16 * k, 0, -.12)
        C.act(t, T.amp(t, "B"), look=(.2, .4), wide=.4 + .3 * k, brow=.7, yaw=-.1, nod=-.12, tilt=-.14 * k, arms=(.5, .5), blink=lt - .4)
        cam((lerp(.6, .1, u), lerp(-2.1, -1.65, ease(u)), lerp(1.45, 1.2, u)), (0, -.65, 1.17), 33, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_comb(S, T):
    """It draws its mouth along the arm like a comb, chews, and is very pleased."""
    X = club(149, (0, 0, .8), .15, .9)
    Y = Z5.yeti()
    Y["root"].rotation_euler = (0, 0, .1)
    bt = K.pbr("bt", (.10, .85, .60), .3, coat=.6, emit=(.1, .85, .6), es=.5)
    Q = [K.prim("uv_sphere", "bt", bt, None, scale=(.018,) * 3, segments=16, ring_count=10) for _ in range(12)]
    p = T.w(8, 2) - T.w(8) + .2

    def anim(t, lt, u):
        tick(X, t)
        Z5.yeti_dance(Y, t, 2.2, .25, 0, (.7, .2), 0, 9)
        q = ease(seg(lt, .15, .6))
        s_ = ease(seg(lt, .5, p))
        U, F, C_, s = Y["arms"][1]
        U.rotation_euler = (-.10, lerp(-.2, .55, q), lerp(0, -.75, q))
        F.rotation_euler = (.35 * q, lerp(.1, -1.05 - .30 * s_, q), lerp(0, -.3 + .5 * s_, q))
        ch = (lt > p) * math.sin(t * 17)
        Y["eyes"][0][0].scale.z = Y["eyes"][1][0].scale.z = lerp(1, .18, ease(seg(lt, p, p + .25)))
        Y["body"].rotation_euler = (.03 * ch, .05 * math.sin(t * 4), .16 * q)
        for i, o in enumerate(Q):
            r = (t * 1.6 + i / 12) % 1
            o.location = (.18 * (1 - r) + .02 * math.sin(i * 5), -.36 + .06 * math.sin(i * 3), .50 + .30 * (1 - r) * math.sin(i * 2 + 1) ** 2)
            o.hide_render = not (.5 < lt < p + .3)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.95, -1.65, u), lerp(.85, .68, u)), (.06, -.2, .64), 33, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_shake(S, T):
    """A crab holds out a sticky claw; Burghi hides his own behind his back."""
    X = club(151, (0, -.3, .8), .15)
    Y = Z5.yeti()
    Y["root"].location, Y["root"].rotation_euler, Y["root"].scale = (.80, -.2, .02), (0, 0, -.9), (.95,) * 3
    b = M5.footless()
    b.location, b.rotation_euler = (-.62, -.3, .02), (0, 0, .7)

    def anim(t, lt, u):
        tick(X, t)
        Z5.yeti_dance(Y, t, 2.2, .35, 0, (-.4, .3), .3, lt - .9)
        U, F, C_, s = Y["arms"][0]
        q = ease(seg(lt, .0, .35))
        U.rotation_euler = (-.55 * q, .1, .35 * q)
        F.rotation_euler = (1.05 * q, .1 * math.sin(t * 5), 0)
        k = ease(seg(lt, .25, .5))
        b.location.x = -.62 - .16 * k
        C.act(t, T.amp(t, "B"), look=(.7, -.4), wide=.6, brow=-.9, yaw=.15 + .20 * math.sin(lt * 11) * (lt > .5), arms=(-.9 * k, -.9 * k), nod=-.06, blink=lt - .6)
        cam((lerp(-.9, .5, u), lerp(-3.3, -2.9, u), lerp(.55, .9, u)), (.02, -.25, .80), 29, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_busy(S, T):
    """The innocent goes back to the dance; its name is crossed out by its own claws."""
    X = club(152, (0, .2, .7), .15)
    bl = ball(3.2)
    Q = crowd(5, 50, ((-2.2, 2.2), (.4, 2.2)), (.7, .95), (0, -.35))

    def anim(t, lt, u):
        tick(X, t)
        bl.rotation_euler = (0, 0, t * 1.4)
        for i, (Y, ph) in enumerate(Q):
            Z5.yeti_dance(Y, t, 2.2, 1.35, ph + PI * (i % 2), (0, .2), .2, (t + i) % 2.6, up=.5)
        a = lerp(-2.2, -1.1, u)
        cam((4.2 * math.cos(a), 4.2 * math.sin(a), lerp(.35, 1.6, u)), (0, .2, .85), 28, roll=lerp(-.14, .08, u))
        return {}
    return anim


def s_arm(S, T):
    """His left arm has its own idea of rhythm."""
    X = club(153, (0, -.4, .9), .15)
    b = M5.footless()
    b.location, b.rotation_euler = (0, -.5, .02), (0, 0, .05)
    A = bpy.data.objects["b_arm.1"]

    def anim(t, lt, u):
        tick(X, t)
        C.act(t, T.amp(t, "B"), look=(.95, -.1 + .3 * math.sin(t * 7)), wide=.8, brow=-.9, yaw=.35, tilt=-.05, arms=(.15, 0), blink=lt - .6)
        A.rotation_euler = (-1.5 - 1.3 * math.sin(t * 8.5), .5 * math.sin(t * 13), t * 5.5)
        A.location = (.29 + .02 * math.sin(t * 31), 0, .27)
        cam((lerp(-.5, .55, ease(u)), lerp(-2.6, -2.2, u), lerp(1.2, .95, u)), (.08, -.5, .98), 30, roll=lerp(-.08, .10, u))
        return {}
    return anim


def s_fly(S, T):
    """The arm flies off, the crowd catches it, and cheers."""
    X = club(154, (0, .2, .8), .15, 1.1)
    bl = ball(3.4)
    Q = []
    for i, p in enumerate([(-1.5, .9), (-.2, 1.3), (1.2, .8), (2.4, 1.6)]):
        Y = Z5.yeti("yt%d" % i, 60 + i, [(.93, .90, .80), (.95, .84, .76)][i % 2])
        Y["root"].location, Y["root"].scale = (*p, .02), (.85,) * 3
        Q.append((Y, i * .3))
    b = M5.footless()
    b.location, b.rotation_euler = (-1.75, -.55, .02), (0, 0, .9)
    A = bpy.data.objects["b_arm.1"]
    A.parent = None
    A.rotation_mode = "XYZ"
    p0 = T.w(12, 5) - T.w(12) + .2 if len(T.lines[12]["words"]) > 5 else .9

    def anim(t, lt, u):
        tick(X, t)
        bl.rotation_euler = (0, 0, t * 1.4)
        f = seg(lt, .25, p0 + .5)
        q = ease(seg(lt, p0 + .3, p0 + .6))
        a0, a1 = Vector((-1.5, -.45, .72)), Vector((.55, 1.0, 1.35))
        hop = (lt - p0 - .5) * (lt > p0 + .5)
        A.location = a0.lerp(a1, f) + Vector((0, 0, 1.3 * math.sin(PI * f) + .30 * abs(math.sin(hop * 6))))
        A.rotation_euler = (t * 9 * (1 - q), t * 7, t * 3)
        for i, (Y, ph) in enumerate(Q):
            Z5.yeti_dance(Y, t, 2.2 + 1.2 * q, 1. + .5 * q, ph, (0, .8), .5 * q, 9, up=.3 + .7 * q)
        C.act(t, 0, look=(.7, .9 * (1 - q)), wide=.9, brow=-1, yaw=.2, nod=-.15, arms=(2.3, 0))
        cam((lerp(-2.8, -1.4, ease(u)), lerp(-3.9, -4.3, u), lerp(.8, 1.5, u)), (lerp(-.4, .2, u), .2, lerp(1.0, 1.3, u)), 26, roll=lerp(.10, -.08, u))
        return {}
    return anim
