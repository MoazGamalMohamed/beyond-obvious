"""FILM 7, scene 5: dead wood talks too. Two trees, one rain, the same lines; and a chain more than ten thousand years long.

Lines: 0 Z and dead wood speaks as well | 1 B how? | 2 Z two trees that lived together. so they saw the same rain | 3 B so they wrote the same lines! | 4 Z we put the end of this one on the beginning of that one... and they match! | 5 B then an older tree. then older! |
6 Z a chain, more than ten thousand years long | 7 B without one missing year? | 8 Z without one missing year | 9 B so... this door is a witness! and this chair is a witness! | 10 Z well done. and now we have a case
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(4, 4, "UCAR"), (6, 6, "Radiocarbon (Hohenheim)")]


def shots(T):
    w = T.w
    ch = next((i for i, x in enumerate(T.lines[9]["words"]) if i >= 4), 3)
    return [dict(t0=0, f=live(s_dead)), dict(t0=w(1) - .3, f=live(s_how)), dict(t0=w(2) - .3, f=live(s_rain)), dict(t0=w(3) - .3, f=live(s_same)), dict(t0=w(4) - .3, f=live(s_match)), dict(t0=w(5) - .3, f=live(s_train)),
            dict(t0=w(6) - .3, f=live(s_chain)), dict(t0=w(7) - .3, f=live(s_eye)), dict(t0=w(8) - .3, f=live(s_none)), dict(t0=w(9) - .3, f=live(s_door)), dict(t0=w(9, ch) - .1, f=live(s_chair)), dict(t0=w(10) - .3, f=live(s_case))]


def workshop(k=1., seed=1, y=2.6):
    """An old carpenter's shop: gold light through one window, tools on the wall, shavings on the floor."""
    K.world((.10, .13, .15), .9 * k)
    wl, fl = K.pbr("wsw", (.20, .27, .24), .8, bump=.5, bscale=5, col2=(.14, .20, .19), cscale=2), K.pbr("wsf", (.36, .19, .08), .55, bump=.4, bscale=6, coat=.15)
    q = random.Random(seed)
    for i in range(22):
        K.prim("cube", "w", wl, None, loc=(-5.25 + .5 * i, y + .02 * (i % 2), 2), scale=(.243, .05, 2.4), bevel=.02, size=2)
    for i in range(16):
        K.prim("cube", "f", fl, None, loc=(-5.6 + .75 * i, 0, -.05), scale=(.367, 5, .05), bevel=.012, size=2)
    gl = K.pbr("wgl", (1, .80, .45), .3, emit=(1, .66, .26), es=1.0)
    fr = K.pbr("wfr", (.42, .20, .07), .6, bump=.4, bscale=7)
    wx = -1.9 + .3 * (seed % 3)
    K.prim("cube", "w", gl, None, loc=(wx, y - .05, 1.95), scale=(.62, .02, .72), size=2)
    for x, z, a, b in ((-.64, 0, .05, .80), (.64, 0, .05, .80), (0, 0, .03, .74), (0, .76, .70, .05), (0, -.76, .74, .06), (0, 0, .62, .03)):
        K.prim("cube", "w", fr, None, loc=(wx + x, y - .09, 1.95 + z), scale=(a, .05, b), bevel=.015, size=2)
    st, wd = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("axw", (.62, .34, .12), .6)
    for i in range(6):                                                                   # saws and hammers
        x, z = 1.1 + .55 * i, 2.15 + .12 * (i % 2)
        if i % 2:
            K.prim("cylinder", "t", wd, None, loc=(x, y - .1, z - .1), radius=.022, depth=.55, vertices=20)
            K.prim("cube", "t", st, None, loc=(x, y - .1, z + .18), scale=(.13, .04, .045), bevel=.012, size=2)
        else:
            K.mesh("t", [(x - .07, y - .1, z + .30), (x + .09, y - .1, z + .30), (x + .02, y - .1, z - .42), (x - .05, y - .1, z - .42)], [(0, 1, 2, 3)], st, None, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
            K.prim("cube", "t", wd, None, loc=(x, y - .1, z + .36), scale=(.10, .025, .09), bevel=.03, size=2)
    sh = K.pbr("shv", (.95, .66, .34), .7, sss=.3)
    for i in range(26):
        x, yy, a, r = q.uniform(-3, 3), q.uniform(-1.6, 2.2), q.uniform(0, 6), q.uniform(.03, .055)
        K.tube("sv", [(x + r * math.cos(a + j * 1.1) + .012 * j, yy + .012 * j, .05 + r * math.sin(a + j * 1.1)) for j in range(9)], .008, sh)
    K.light("AREA", (-3.6, -2.8, 3.4), 170 * k, (1, .72, .40), 1.2, (0, 0, .9))
    K.light("AREA", (3.6, -2.4, 2.6), 80 * k, (.30, .75, .85), 1.4, (0, 0, .9))
    K.light("AREA", (.5, 2.2, 3.7), 110 * k, (1, .60, .28), 1.4, (0, 0, .9))


class Eyes:
    """Two eyes for a thing that had none."""

    def __init__(self, par, loc, r=.09, gap=1.05, lid=(.42, .22, .09)):
        wh, bk, ld = K.pbr("eyw", (.95, .94, .90), .12, coat=1.), K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("lid%.2f" % lid[0], lid, .7, bump=.3, bscale=12)
        self.r, self.P, self.L, self.loc = r, [], [], loc
        for q in (-1, 1):
            x = loc[0] + q * r * gap
            K.prim("uv_sphere", "e", wh, par, loc=(x, loc[1], loc[2]), scale=(r, r * .7, r * 1.1))
            self.P.append((K.prim("uv_sphere", "e", bk, par, scale=(r * .42, r * .20, r * .50)), x))
            self.L.append((K.prim("uv_sphere", "e", ld, par, loc=(x, loc[1] + .06 * r, loc[2]), scale=(r * 1.12, r * .80, r * 1.2)), x))

    def look(self, x=0., z=0., shut=0.):
        for o, x0 in self.P:
            o.location = (x0 + .42 * self.r * x, self.loc[1] - .62 * self.r, self.loc[2] + .42 * self.r * z)
        for o, x0 in self.L:                                                             # the lid slides down from behind
            o.location.z = self.loc[2] + self.r * lerp(1.05, .0, shut)
            o.location.y = self.loc[1] + self.r * lerp(.45, -.02, shut)


def years(L, seed=5, n=60):
    """The weather, as a list of ring widths."""
    q = random.Random(seed)
    return [q.choice((.035, .05, .07, .10, .13)) for _ in range(n)][:max(1, L)]


def plank(W, h=.20, d=.05, par=None, tone=1., name="pk"):
    """A sawn beam that shows its years as stripes along +x. Returns (E, length, left edges)."""
    E, x, X = K.empty(name, (0, 0, 0), par), 0., []
    pl = [K.pbr("ypl%.2f%d" % (tone, i), tuple(c * tone * k for c in (.88, .56, .25)), .6, bump=.4, bscale=9, sss=.12) for i, k in enumerate((1, .92))]
    dk = K.pbr("ydk%.2f" % tone, tuple(c * tone for c in (.30, .10, .03)), .65, bump=.4, bscale=9)
    for i, w in enumerate(W):
        X.append(x)
        K.prim("cube", "p", pl[i % 2], E, loc=(x + w / 2, 0, 0), scale=(w / 2, d, h), size=2)
        K.prim("cube", "p", dk, E, loc=(x + w + .010, 0, 0), scale=(.010, d * 1.02, h * 1.004), size=2)
        x += w + .02
    return E, x, X


def s_dead(S, T):
    """The planks were only resting their eyes."""
    workshop(1., 1)
    q, PL = random.Random(3), []
    for i in range(6):
        E = K.empty("dp", (-2.35 + .62 * i + (.55 if i > 2 else 0), 1.55 + .12 * (i % 2), -.02))
        hh = q.uniform(1.45, 2.3)
        m = K.pbr("dpl%d" % i, tuple(c * q.uniform(.6, 1.15) for c in (.52, .27, .10)), .75, bump=.9, bscale=5, col2=(.24, .10, .04), cscale=2.5)
        K.prim("cube", "p", m, E, loc=(0, 0, hh / 2), scale=(.22, .06, hh / 2), bevel=.02, size=2)
        for k in range(2):
            K.prim("torus", "p", K.pbr("ydk1.00", (.30, .10, .03), .65), E, loc=(q.uniform(-.08, .08), -.06, hh * (.25 + .16 * k)), rot=(PI / 2, 0, 0), scale=(1, 1.6, 1), major_radius=.04 + .02 * k, minor_radius=.008, major_segments=30)
        y = Eyes(E, (0, -.07, hh * .78), .085)
        M = K.prim("uv_sphere", "p", K.pbr("mth", (.16, .03, .02), .6), E, loc=(0, -.06, hh * .78 - .22), scale=(.07, .02, .04))
        E.rotation_euler.x = -.09
        PL.append((E, y, M, .5 + .16 * ((i * 5) % 6)))
    z, b = O.ziad((-.15, -.15, 0), -.15), O.burghi()

    def anim(t, lt, u):
        for i, (E, y, M, s) in enumerate(PL):
            k = ease(seg(lt, s, s + .15))
            y.look(math.sin(lt * 2 + i), .1, 1 - k * (1 - .9 * (abs(lt - s - 1.1) < .07)))
            M.scale = (.05 + .03 * k, .02, .008 + k * .05 * abs(math.sin(lt * (7 + i) + i)))
            E.rotation_euler.y = .05 * k * math.sin(lt * 5 + i * 2)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .58, k), -.28, lerp(1.05, 1.30, k), .1, .8), (-.34, -.34, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.06, jaw=T.amp(t, "Z"), yaw=.12 * math.sin(lt * 2), blink=lt - 1.2)
        S3.wear(z)
        place(b, 1.55, -.55, 0, lerp(-.9, -2.5, ease(seg(lt, .8, 1.1))))
        C.act(t, 0, look=(-.4, .4), wide=1, brow=-.7, tilt=.05, arms=(1.1, 1.1), blink=9)
        cam((lerp(-1.6, .7, ease(u)), lerp(-3.4, -4.5, u), lerp(1.0, 1.6, u)), (.1, .3, lerp(1.20, 1.15, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_how(S, T):
    """A sheet, two holes, and a wheel that gives him away."""
    workshop(.8, 2)
    b = O.burghi()
    sh = K.pbr("gst", (.95, .55, .08), .85, sss=.25, bump=.15, bscale=8)      # an orange blanket
    E = K.empty("gs", (0, 0, 0))
    N_, M, v = 96, 34, []
    for j in range(M + 1):
        u_ = j / M
        for i in range(N_):
            a = 2 * PI * i / N_
            if u_ < .4:
                p = u_ / .4 * PI / 2
                r, z = .42 * math.sin(p), 1.38 + .42 * math.cos(p)
            else:
                k = (u_ - .4) / .6
                r, z = .42 + .05 * k + .045 * k * math.sin(9 * a), 1.38 - 1.12 * k + .05 * k * math.sin(5 * a)
            v.append((r * math.cos(a), r * math.sin(a), z))
    o = K.mesh("gs", v, [(j * N_ + i, (j + 1) * N_ + i, (j + 1) * N_ + (i + 1) % N_, j * N_ + (i + 1) % N_) for j in range(M) for i in range(N_)], sh, E)
    y = Eyes(E, (0, -.40, 1.38), .13, 1.05, (.80, .83, .88))
    K.prim("uv_sphere", "e", K.pbr("5k", (.01, .01, .02), .04, coat=1.), E, loc=(0, -.44, 1.13), scale=(.06, .03, .08))
    h = O.stalker(E)
    h.location, h.rotation_euler = (0, 0, 1.68), (-.1, .10, 0)

    def anim(t, lt, u):
        s = math.sin(lt * 38)
        place(b, .05 + .012 * s, 0, 0, 0)
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=1, arms=(.4, .4), blink=9)
        E.location = (.05 + .014 * s, 0, .02 * abs(math.sin(lt * 9)))
        E.rotation_euler = (.02 * s, .05 * math.sin(lt * 3), .12 * math.sin(lt * 2))
        y.look(.9 * math.sin(lt * 6), 0, .85 if abs(lt - .8) < .07 else .04)
        cam((lerp(.8, -.4, ease(u)), lerp(-3.0, -2.5, u), lerp(.7, 1.1, u)), (.05, 0, lerp(1.02, 1.12, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_rain(S, T):
    """One cloud for two. Under the grass, for our eyes only, they both draw the same circles."""
    K.world((.30, .52, .60), .85)
    K.light("SUN", (-5, -5, 6), 2.6, (1, .86, .62), .04, (0, 0, 0))
    K.light("AREA", (3.6, -3.4, 2.0), 80, (.40, .80, .90), 1.6, (0, 0, .5))
    gr, ea = K.pbr("grs", (.24, .42, .10), .95, bump=.8, bscale=12, col2=(.34, .46, .10)), K.pbr("eart", (.20, .10, .05), .95, bump=.8, bscale=5, col2=(.28, .14, .06))
    K.prim("cube", "g", ea, None, loc=(0, 4.1, -2.1), scale=(12, 4.0, 2.0), size=2)
    K.prim("cube", "g", gr, None, loc=(0, 4.1, -.06), scale=(12, 4.08, .08), bevel=.05, size=2)
    TR = [O.tree((x, .75, -.02), .92, s, c, tall=1.) for x, s, c in ((-1.15, 11, (.30, .55, .10)), (1.15, 14, (.42, .60, .08)))]
    SL = [O.slab(None, .62, .10, 9, 4., (x, .06, -.86), (PI / 2, 0, 0), wob=.05)[0] for x in (-1.15, 1.15)]
    m = K.pbr("cld", (1, 1, 1), 1., sss=.5, emit=(.8, .9, 1), es=.2)
    CL = K.empty("cl", (0, 0, 0))
    for i in range(9):
        K.prim("ico_sphere", "c", m, CL, loc=(-1.5 + .375 * i, .55, 4.15 + .22 * math.sin(i * 1.4)), scale=(1, .8, .75), subdivisions=4, radius=.42 + .14 * math.sin(i * .4))
    EY = Eyes(CL, (0, .02, 4.1), .13, 1.15, (.92, .95, 1))
    RN = V.Rain(((-1.9, 1.9), (.1, 1.3), (0, 3.9)), 170, 3, .20, (.60, .82, 1))
    b = O.burghi()
    z = O.ziad((-2.55, .45, .02), .5)

    def anim(t, lt, u):
        RN.move(t, 5., .1)
        CL.location.x = lerp(-3.4, 0, ease(seg(lt, 0, .9))) + .05 * math.sin(lt * 2)
        EY.look(math.sin(lt * 1.8), -.8, .15)
        for o, *_ in RN.O:
            o.hide_render = lt < .75
        for i, E in enumerate(SL):
            s = lerp(.25, 1, ease(seg(lt, .9, T.we(2) - T.w(2))))
            E.scale = (s, s, 1)
        for i, E in enumerate(TR):
            E.rotation_euler.y = .02 * math.sin(lt * 3 + i)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, k), -.36, lerp(1.05, 1.36, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.35, .0, ease(u)), blink=lt - 1.6)
        S3.wear(z)
        place(b, 2.45, .35, .02, -.6)
        C.act(t, 0, look=(-.5, .7), wide=.7, brow=.4, tilt=.08, nod=-.1, arms=(.9, .9), blink=lt - 1.9)
        cam((lerp(1.4, -.5, ease(u)), lerp(-6.0, -7.2, u), lerp(2.0, .9, u)), (0, .2, lerp(1.9, 1.02, ease(seg(u, .1, .8)))), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_same(S, T):
    """Both hands write at once. The left one checks the right one for cheating."""
    K.world((.22, .30, .30), .9)
    K.light("AREA", (-3.4, -3.4, 3.2), 190, (1, .80, .54), 1.2, (0, 0, 1))
    K.light("AREA", (3.6, -2.4, 2.4), 80, (.35, .80, .90), 1.4, (0, 0, 1))
    K.prim("cube", "w", K.pbr("wal7", (.62, .26, .12), .9), None, loc=(0, 1.0, 2), scale=(8, .05, 3), size=2)
    K.prim("cube", "fl", K.pbr("wsf", (.36, .19, .08), .55, bump=.4, bscale=6, coat=.15), None, loc=(0, 0, -.05), scale=(8, 4, .05), size=2)
    K.prim("cube", "b", K.pbr("bbd", (.02, .12, .10), .8, bump=.1, bscale=30), None, loc=(0, .90, 1.45), scale=(1.95, .03, .95), size=2)
    for x, z, a, c in ((0, 2.42, 2.02, .05), (0, .48, 2.02, .05), (-1.98, 1.45, .05, 1.0), (1.98, 1.45, .05, 1.0)):
        K.prim("cube", "b", K.pbr("wfr", (.42, .20, .07), .6, bump=.4, bscale=7), None, loc=(x, .87, z), scale=(a, .05, c), bevel=.015, size=2)
    ch = [K.pbr("chk%d" % i, c, .95, emit=c, es=.35) for i, c in enumerate(((.96, .94, .86), (1, .75, .20)))]
    LN = []
    W = years(13, 9)
    for side in (-1, 1):
        z = 2.22
        for i, w in enumerate(W):
            z -= .05 + w
            wv = [(side * 1.12 + side * (-.62 + 1.24 * k / 12), .855, z + .016 * math.sin(k * 1.9 + i)) for k in range(13)]
            LN.append((K.tube("ln", wv, .009 + .10 * w, ch[i % 4 == 3]), i))
    b = O.burghi()
    CK = [K.prim("cylinder", "ck", ch[0], None, radius=.028, depth=.16, vertices=20, bevel=.006) for _ in range(2)]

    def anim(t, lt, u):
        n = len(W) * seg(u, .0, .82)
        for o, i in LN:
            o.hide_render = i > n
        f = lt * 9
        place(b, .05 * math.sin(f), .15, 0, PI + .35 * math.sin(lt * 2.5))
        C.act(t, T.amp(t, "B"), look=(.5, .3), wide=.6, brow=.5, tilt=.12 * math.sin(lt * 2.5), arms=(1.75 + .16 * math.sin(f), 1.75 + .16 * math.sin(f)), blink=9)
        if u > .55:
            q = ease(seg(u, .55, .70))
            place(b, 0, .05, 0, lerp(PI, .15, q))
            C.act(t, T.amp(t, "B"), look=(0, .1), wide=.8, brow=.7, tilt=.10, arms=(2.0, 2.0), blink=lt - 2)
        bpy.context.view_layer.update()
        for o, s in zip(CK, (1, -1)):
            o.location = bpy.data.objects["b_hand.%d" % s].matrix_world.translation + Vector((0, 0, .08))
            o.rotation_euler = (.6, .3 * s, 0)
        cam((lerp(-1.2, .5, ease(u)), lerp(-3.0, -4.2, u), lerp(1.2, 1.5, u)), (0, .4, lerp(1.32, 1.36, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_match(S, T):
    """The end of one is the beginning of the other. Click."""
    workshop(.75, 3)
    W = years(40, 5)
    A, la, XA = plank(W[16:36], .24, .05, None, 1.1, "pa")                                # the younger wood
    B, lb, XB = plank(W[4:24], .24, .05, None, .62, "pb")                                 # the older one; years 16 to 24 are in both
    tr = K.pbr("trs", (.30, .14, .06), .6, bump=.3, bscale=7)
    for x in (-1.5, 1.5):
        K.prim("cube", "t", tr, None, loc=(x, .25, .42), scale=(.06, .30, .42), bevel=.02, size=2)
    K.prim("cube", "t", tr, None, loc=(0, .25, .86), scale=(2.3, .34, .04), bevel=.015, size=2)
    ov = XB[12]                                                                          # where W[16] starts in B
    wide = lb - ov
    xb = -(lb + la - wide) / 2
    gm = K.pbr("gln", (1, .75, .3), .5, emit=(1, .62, .18), es=2.2)
    GL = [K.prim("cube", "g", gm, None, loc=(xb + ov + XA[i] + W[16 + i] + .010, -.075, 1.37), scale=(.011, .012, .50), size=2) for i in range(8)]
    z, b = O.ziad((-1.0, .80, .52), .1), O.burghi()
    K.prim("cube", "t", tr, None, loc=(-1.0, .85, .25), scale=(.45, .40, .25), bevel=.02, size=2)
    n = len(T.lines[4]["words"])
    a = T.w(4, n - 1) - T.w(4) + .25

    def anim(t, lt, u):
        k, c = ease(seg(lt, .1, .8)), ease(seg(lt, a - .75, a))
        B.location = (xb - 1.6 * (1 - k), -.02, 1.62)
        A.location = (lerp(xb + ov + .95 + 1.4 * (1 - k), xb + ov, c), -.02, 1.12)
        hit = math.exp(-max(0, lt - a) * 5) * (lt > a)
        A.location.z += .03 * hit
        for i, o in enumerate(GL):
            q = seg(lt, a + .05 * i, a + .05 * i + .2)
            o.hide_render = q <= 0
            o.scale.z = .50 * ease(q)
        hands(z, HANG, ((.38, -.62, lerp(1.10, 1.26, c), .1, .5), (-.36, -.62, 1.40, .1, .5)), ease(seg(lt, 0, .3)))
        K.face(z, brows=lerp(.1, .8, c), lids=.05, jaw=T.amp(t, "Z"), yaw=.2, pitch=lerp(.12, 0, c), blink=lt - 1.4)
        S3.wear(z)
        place(b, 1.35, .95, .30 + .10 * abs(math.sin(lt * 7)) * c, -.25)
        C.act(t, 0, look=(-.4, -.5 * (1 - c)), wide=lerp(.3, 1, c), brow=.5, tilt=.08, arms=(lerp(1.0, 2.3, c), lerp(1.0, 2.3, c)), blink=lt - 1.9)
        q = ease(u)
        cam((lerp(1.3, -.2, q), lerp(-4.4, -4.0, q), lerp(2.0, 1.75, q)), (0, .1, lerp(1.45, 1.52, q)), 25, roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_train(S, T):
    """All aboard for the past: every wagon is a tree that is older than the last."""
    K.world((.40, .62, .74), .85)
    K.light("SUN", (-4, -5, 7), 3.0, (1, .84, .60), .04, (0, 0, 0))
    K.light("AREA", (3.6, -3.4, 2.4), 60, (.40, .80, .90), 1.6, (0, 0, 1))
    h = O.ground(3., 5., col=(.30, .22, .07), col2=(.40, .30, .08))
    O.forest(22, 21, 6., 17, h)
    O.litter(700, ((-7, 7), (-2.4, 5)), h, 4)
    st, sl = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("trs", (.30, .14, .06), .6)
    for y in (-.28, .28):
        K.prim("cube", "r", st, None, loc=(0, y, .10), scale=(14, .025, .03), size=2)
    for i in range(50):
        K.prim("cube", "r", sl, None, loc=(-12 + .5 * i, 0, .05), scale=(.10, .48, .03), size=2, bevel=.01)
    TR, WH = K.empty("tr", (0, 0, 0)), []
    q = random.Random(8)
    for i in range(6):                                                                   # logs on wheels, darker with age
        x = 1.75 * i
        tone = lerp(1.05, .35, i / 5)
        W = years(60, 30 + i)[:15]
        E, L, _ = plank(W, .26, .24, TR, tone, "lg%d" % i)
        s = 1.55 / L
        E.scale, E.location = (s, 1, 1), (x - .78, 0, .58)
        for dx in (-.5, .5):
            for y in (-.28, .28):
                w = K.empty("wh", (x + dx, y, .25), TR)
                K.prim("cylinder", "w", K.pbr("wrd", (.78, .10, .03), .35, coat=.5), w, rot=(PI / 2, 0, 0), radius=.14, depth=.05, vertices=40, bevel=.012)
                K.prim("cube", "w", K.pbr("gol", (1, .66, .22), .22, 1.), w, scale=(.11, .032, .018), size=2)
                WH.append(w)
    go, gn = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("lcg", (.02, .28, .26), .35, coat=.6)
    LO = K.empty("lo", (-1.85, 0, 0), TR)
    K.prim("cylinder", "l", gn, LO, loc=(-.15, 0, .68), rot=(0, PI / 2, 0), radius=.30, depth=1.0, vertices=60, bevel=.03)
    K.prim("cylinder", "l", go, LO, loc=(-.66, 0, .68), rot=(0, PI / 2, 0), radius=.31, depth=.05, vertices=60, bevel=.02)
    V.lathe("l", [(.09, 0), (.09, .24), (.16, .36), (.13, .36), (.07, .22)], go, LO, n=40).location = (-.42, 0, .92)
    K.prim("cube", "l", gn, LO, loc=(.45, 0, .82), scale=(.22, .32, .46), bevel=.04, size=2)
    EY = Eyes(LO, (0, 0, 0), .12, 1.05, (.02, .20, .19))
    b = O.burghi()
    sm = K.pbr("smk", (.98, .97, .95), 1., sss=.5)
    SM = [K.prim("ico_sphere", "sm", sm, None, subdivisions=3, radius=.22) for _ in range(12)]

    def anim(t, lt, u):
        x = lerp(.6, -4.6, u)
        TR.location = (x, 0, .012 * math.sin(lt * 22))
        for w in WH:
            w.rotation_euler.y = x / .14
        EY.look(0, 0, 0)
        bx = lerp(1.0, 2.6, u)
        place(b, x + bx, 0, .86 + .10 * abs(math.sin(lt * 8)), -.3 + .4 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(-.5, .2), wide=.9, brow=.6, tilt=.10 * math.sin(lt * 6), arms=(2.3, 1.3 + .4 * math.sin(lt * 8)), blink=lt - 1.3)
        for i, o in enumerate(SM):
            k = (lt * .8 + i / 12) % 1
            o.location = (x - 2.27 + 1.6 * k, .1 * math.sin(i * 3), 1.38 + 1.0 * k)
            o.scale = (.3 + 1.4 * k,) * 3
        cam((x + lerp(-2.6, 2.2, ease(u)), lerp(-3.4, -4.3, u), lerp(.6, 2.0, u)), (x + lerp(-.6, 1.8, ease(u)), .1, lerp(1.05, 1.15, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_chain(S, T):
    """A road of overlapping planks, out of the workshop, past the pyramids, past the last cold of the ice age."""
    K.world((.020, .055, .090), 1.1)
    K.light("AREA", (-3.2, -3.4, 3.4), 190, (1, .72, .40), 1.2, (0, 0, 1))
    K.light("AREA", (3.4, -1.8, 2.6), 90, (.30, .80, .90), 1.3, (0, 0, 1))
    K.light("AREA", (0, 9, 6), 900, (.35, .75, 1), 3., (0, 14, 0))
    q = random.Random(9)
    sm = K.pbr("st7", (.8, .9, 1), .5, emit=(.8, .9, 1), es=2.2)
    for i in range(170):
        a, e = q.uniform(.05, .95) * PI, q.uniform(-.5, .75)
        K.prim("ico_sphere", "s", sm, None, loc=(48 * math.cos(a) * math.cos(e), 48 * math.sin(a) * math.cos(e), 48 * math.sin(e)), subdivisions=1, radius=q.uniform(.05, .13))

    def path(s):
        return Vector((1.9 * math.sin(s * .34) * min(1, s / 5), s, -.02 + .012 * s * s * .5))
    N_ = 30
    PL = []
    for i in range(N_):
        s = -1.6 + .92 * i
        p, p2 = path(max(0, s)) if s > 0 else Vector((0, s, 0)), path(max(0, s) + .5)
        E, L, _ = plank(years(60, 100 + i)[:9], .58, .035, None, lerp(1.05, .42, i / N_), "ch%d" % i)
        a = math.atan2(p2.x - p.x, .5) if s > 0 else 0
        E.rotation_euler = (PI / 2 + .0, 0, PI / 2 - a)
        E.rotation_mode = "XYZ"
        E.location = p + Vector((0, 0, .02 * (i % 2)))
        E.scale = (1.06 / L, 1, 1)
        PL.append((E, i, E.location.z))
    # the pyramid beside the road at 4500 years, a mammoth shape of ice at the far end
    py = K.pbr("pyr", (.95, .62, .26), .9, bump=.5, bscale=6)
    p = path(9.5)
    for k in range(9):
        K.prim("cube", "py", py, None, loc=(p.x - 2.2, 9.5, p.z + .10 + .2 * k), scale=(1.1 - .12 * k, 1.1 - .12 * k, .10), bevel=.015, size=2)
    ic = K.pbr("ice", (.55, .85, 1), .08, coat=1., sss=.4, emit=(.2, .6, 1), es=.4)
    p = path(21)
    for k in range(9):
        K.prim("cone", "ic", ic, None, loc=(p.x - 3 + .8 * k, 21.5 + (k % 3) * .8, p.z + .8), rot=(.1 * math.sin(k), .15 * math.cos(k), k), radius1=.55, radius2=.05, depth=q.uniform(2.4, 4.6), vertices=6)
    z, b = O.ziad((-.28, -.1, .06), .1), O.burghi()
    BL = K.empty("bl", (0, 0, 0))
    K.prim("uv_sphere", "bl", K.pbr("blg", (1, .8, .4), .3, emit=(1, .70, .28), es=2.4), BL, scale=(.07, .07, .09))
    BLl = K.light("POINT", (0, 0, 0), 30, (1, .72, .34), .1)

    def anim(t, lt, u):
        for E, i, z0 in PL:
            k = ease(seg(lt, .10 + .055 * i, .45 + .055 * i))
            E.location.z = z0 - 3.0 * (1 - k)
            E.hide_render = k <= 0
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .42, k), -.38, lerp(1.05, 1.58, k), .1, .3), (-.40, -.30, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .3, ease(u)), blink=lt - 1.7)
        S3.wear(z)
        BL.location = (.14, -.52, 1.74)
        BLl.location = (.14, -.60, 1.74)
        place(b, .62, .25, .06, lerp(-.2, PI + .5, ease(seg(lt, .9, 1.3))))
        C.act(t, 0, look=(0, .3), wide=1, brow=.4, tilt=.08, arms=(1.0, 1.0), blink=9)
        q = ease(u)
        cam((lerp(1.6, -1.0, q), lerp(-3.4, -4.6, q), lerp(1.1, 3.1, q)), (lerp(.1, .15, q), lerp(.4, 3.0, q), lerp(1.2, 1.05, q)), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_eye(S, T):
    """One eye, enormous. The inspector of missing years."""
    workshop(.8, 4)
    b = O.burghi()
    G = O.glass(None, .24)
    P, L, _ = plank(years(60, 41)[:22], .16, .05, None, .9)
    P.location = (-L / 2, -.72, .62)
    wh, bk, tl = K.pbr("eyw", (.95, .94, .90), .12, coat=1.), K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("tlp", (.02, .42, .42), .3, coat=.7)
    BE = K.empty("be", (0, 0, 0))
    K.prim("cylinder", "e", tl, BE, loc=(0, .03, 0), rot=(PI / 2, 0, 0), radius=.226, depth=.01, vertices=60)
    K.prim("uv_sphere", "e", wh, BE, loc=(0, .02, -.01), scale=(.20, .035, .19))
    PU = K.prim("uv_sphere", "e", bk, BE, loc=(0, -.012, 0), scale=(.095, .012, .11))
    K.prim("uv_sphere", "e", wh, BE, loc=(.035, -.026, .05), scale=(.026, .006, .03))

    def anim(t, lt, u):
        x = .20 * math.sin(lt * 2.2)
        place(b, x, 0, -.02, .08 * math.sin(lt * 2.2))
        C.act(t, T.amp(t, "B"), look=(.2, -.4), wide=.9, brow=-.3, tilt=.16, nod=.12, arms=(1.75, 1.0), blink=9)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_head"].matrix_world.translation
        G.location = (e.x - .13, -.62, e.z + .03)
        G.rotation_euler.y = .10
        BE.location = (e.x - .13, -.585, e.z + .03)
        PU.location.x, PU.location.z = .06 * math.sin(lt * 5), -.05
        cam((lerp(.7, -.5, ease(u)), lerp(-2.9, -2.3, u), lerp(1.0, 1.3, u)), (x * .4, -.1, lerp(1.10, 1.16, u)), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_none(S, T):
    """The last plank goes into the last gap. There is no gap."""
    workshop(.7, 5)
    q = random.Random(4)
    H_ = []
    for r in range(5):
        x = -2.3 + .25 * (r % 2)
        for c in range(3):
            if r == 2 and c == 1:
                H_.append((r, x))
                x += 1.52
                continue
            E, L, _ = plank(years(60, 200 + r * 7 + c)[:16], .19, .06, None, (1.0, .7, .5, .85, .6)[(r + c) % 5], "wp%d%d" % (r, c))
            E.scale, E.location = (1.5 / L, 1, 1), (x, 1.15, .42 + .41 * r)
            x += 1.52
    r, x0 = H_[0]
    M, L, _ = plank(years(60, 299)[:16], .19, .06, None, 1.15, "wm")
    M.scale = (1.5 / L, 1, 1)
    gm = K.pbr("gln", (1, .75, .3), .5, emit=(1, .62, .18), es=2.2)
    GL = [K.prim("cube", "g", gm, None, loc=(x0 + .75, 1.10, .42 + .41 * r + s * .20), scale=(.76, .02, .012), size=2) for s in (-1, 1)]
    z = O.ziad((.05, .12, 0), 0)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .62))
        M.location = (x0, lerp(.35, 1.15, k), .42 + .41 * r)
        for o in GL:
            o.hide_render = k < 1
            o.scale.x = .76 * ease(seg(lt, .62, .85))
        g = ease(seg(lt, .62, 1.0))
        z.rotation_euler.z = lerp(PI * .72, -.1, ease(seg(lt, .45, .95)))
        hands(z, HANG, ((lerp(.34, .20, g), lerp(-.50, -.34, g), lerp(1.26, 1.18, g), .1, .4), (lerp(-.34, -.20, g), lerp(-.50, -.34, g), lerp(1.26, 1.18, g), .1, .4)), 1)
        K.face(z, brows=.1, lids=.18, jaw=T.amp(t, "Z"), yaw=.05, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.5, .4, ease(u)), lerp(-3.4, -2.8, u), lerp(1.7, 1.45, u)), (.05, .2, lerp(1.25, 1.36, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def lamp_on(tgt, k=1.):
    """An interrogation lamp on a wire. Returns the thing to swing."""
    E = K.empty("il", (0, 0, 3.1))
    V.lathe("i", [(.05, .10), (.09, .06), (.27, -.12), (.26, -.12), (.07, .05)], K.pbr("ilm", (.02, .22, .20), .35, coat=.6), E, n=50).location.z = -1.05
    K.tube("i", [(0, 0, 0), (0, 0, -.5), (0, 0, -.95)], .010, K.pbr("5k", (.01, .01, .02), .04, coat=1.), E)
    K.prim("uv_sphere", "i", K.pbr("blg", (1, .8, .4), .3, emit=(1, .70, .28), es=2.4), E, loc=(0, 0, -1.13), scale=(.07, .07, .09))
    L = K.light("SPOT", (0, 0, 2), 260 * k, (1, .82, .55), .12, tgt)
    L.data.spot_size, L.data.spot_blend = 1.5, .5
    return E, L


def s_door(S, T):
    """The door has something to tell. The door would rather not."""
    workshop(.40, 1, 2.0)
    D = K.empty("dr", (.62, .85, 0))
    wd = K.pbr("odr", (.50, .13, .05), .6, bump=.7, bscale=4, col2=(.34, .08, .04), cscale=2)
    K.prim("cube", "d", wd, D, loc=(0, 0, 1.05), scale=(.50, .05, 1.05), bevel=.025, size=2)
    for x in (-.24, .24):
        for z, h in ((.48, .34), (1.18, .20)):
            K.prim("cube", "d", K.pbr("odr2", (.34, .08, .04), .6, bump=.5, bscale=5), D, loc=(x, -.05, z), scale=(.17, .012, h), bevel=.02, size=2)
    K.prim("uv_sphere", "d", K.pbr("gol", (1, .66, .22), .22, 1.), D, loc=(.40, -.11, 1.0), scale=(.05, .05, .05))
    y = Eyes(D, (0, -.06, 1.66), .13, 1.15, (.40, .10, .05))
    M = K.tube("mo", [(-.14, -.075, 1.38), (-.05, -.08, 1.41), (.05, -.08, 1.37), (.14, -.075, 1.40)], .016, K.pbr("5k", (.01, .01, .02), .04, coat=1.), D)
    dp = K.pbr("ter", (.45, .85, 1), .05, coat=1., emit=(.3, .75, 1), es=.35)
    SW = [K.prim("ico_sphere", "sw", dp, D, scale=(1, .6, 1.4), subdivisions=3, radius=.030) for _ in range(3)]
    b = O.burghi()
    E, L = lamp_on((.4, .4, 1.1), 1.)

    def anim(t, lt, u):
        s = .22 * math.sin(lt * 3.2)
        E.location = (.05, -.15, 3.1)
        E.rotation_euler = (0, s, 0)
        L.location = (.05 - 1.1 * math.sin(s), -.15, 2.0)
        D.rotation_euler = (0, .012 * math.sin(lt * 30), .02 * math.sin(lt * 26))
        y.look(.9 * math.sin(lt * 4), -.2, .1)
        for i, o in enumerate(SW):
            k = (lt * .8 + i / 3) % 1
            o.location = ((-.34, .36, .30)[i], -.075, 1.85 - .5 * k)
        k = ease(seg(lt, .3, .6))
        place(b, -.62, -.05, 0, 1.15)
        C.act(t, T.amp(t, "B"), look=(.5, .3), wide=.3, brow=-1, tilt=.12, nod=.04, arms=(lerp(1.0, 2.0, k), 1.0), blink=lt - 1.5)
        cam((lerp(-1.7, .4, ease(u)), lerp(-3.2, -3.0, u), lerp(1.8, 1.25, u)), (.05, .2, lerp(1.15, 1.25, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_chair(S, T):
    """The chair puts all four legs up."""
    workshop(.40, 2, 2.0)
    A = K.empty("ch", (.60, .10, 0))
    wd = K.pbr("chw", (.85, .42, .08), .5, bump=.4, bscale=6, coat=.2)
    K.prim("cube", "c", wd, A, loc=(0, 0, .62), scale=(.32, .30, .045), bevel=.02, size=2)
    LG = []
    for x in (-.26, .26):
        for yy in (-.24, .24):
            e = K.empty("lg", (x, yy, .60), A)
            K.prim("cylinder", "c", wd, e, loc=(0, 0, -.29), radius=.036, depth=.58, vertices=24, bevel=.008)
            LG.append((e, x, yy))
        K.prim("cylinder", "c", wd, A, loc=(x, .27, 1.10), rot=(-.08, 0, 0), radius=.034, depth=1.0, vertices=24, bevel=.008)
    for z, h in ((1.42, .13), (1.05, .06)):
        K.prim("cube", "c", wd, A, loc=(0, .28, z), scale=(.27, .025, h), bevel=.02, size=2)
    y = Eyes(A, (0, .235, 1.44), .105, 1.12, (.72, .34, .06))
    M = K.prim("uv_sphere", "c", K.pbr("mth", (.16, .03, .02), .6), A, loc=(0, .24, 1.06), scale=(.06, .02, .04))
    b = O.burghi()
    E, L = lamp_on((.4, 0, .9), 1.)

    def anim(t, lt, u):
        s = .24 * math.sin(lt * 3.2 + 1)
        E.location = (.35, -.35, 3.1)
        E.rotation_euler = (0, s, 0)
        L.location = (.35 - 1.1 * math.sin(s), -.35, 2.0)
        k = ease(seg(lt, .35, .6))
        A.location.z = .35 * math.sin(PI * min(1, k)) * (k < 1) + .02 * abs(math.sin(lt * 30)) * k
        A.rotation_euler = (0, .03 * math.sin(lt * 34), .06 * math.sin(lt * 8))
        for e, x, yy in LG:
            up = k if yy < 0 else 0                                                       # the front legs are hands now
            e.rotation_euler = (-2.3 * up, .25 * up * (1 if x > 0 else -1), 0)
        y.look(-.6, .1, .0)
        M.scale = (.06, .02, .03 + .03 * abs(math.sin(lt * 12)))
        place(b, -.72, -.20, 0, 1.0)
        C.act(t, T.amp(t, "B"), look=(.6, .1), wide=.4, brow=-1, tilt=-.10, nod=.05, arms=(1.75, 1.0), blink=lt - 1.2)
        cam((lerp(1.5, -.2, ease(u)), lerp(-3.4, -2.9, u), lerp(1.0, 1.3, u)), (-.03, 0, lerp(1.0, 1.10, u)), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def fiddle_case(par=None):
    """A violin case. Returns (E, lid)."""
    E = K.empty("vc", (0, 0, 0), par)
    lt_, ve, go = K.pbr("vcl", (.05, .035, .04), .45, coat=.5, bump=.3, bscale=50), K.pbr("vlv", (.015, .085, .050), .9, bump=.2, bscale=60), K.pbr("gol", (1, .66, .22), .22, 1.)
    n, P = 80, []
    for i in range(n):
        a = 2 * PI * i / n
        x, y = .80 * math.cos(a), 0
        w = lerp(.13, .27, ease(seg(-x, -.35, .35))) * (1 - .22 * math.exp(-((x + .30) / .10) ** 2))
        P.append((x, w * (1 if math.sin(a) > 0 else -1) * min(1, abs(math.sin(a)) * 2.4) ** .6))

    def shell(par_, z0, z1, mat, sc=1.):
        v = [(x * sc, y * sc, z0) for x, y in P] + [(x * sc, y * sc, z1) for x, y in P]
        return K.mesh("v", v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat, par_, smooth=False)
    shell(E, 0, .14, lt_)
    shell(E, .135, .145, ve, .93)
    L = K.empty("vl", (0, .27, .15), E)
    a = shell(L, 0, .07, lt_)
    a.location.y = -.27
    c = shell(L, -.006, .003, ve, .93)
    c.location.y = -.27
    for x in (-.45, .25):
        K.prim("cube", "v", go, E, loc=(x, -.27 if x < 0 else -.15, .13), scale=(.05, .015, .035), bevel=.008, size=2)
    return E, L


def s_case(S, T):
    """A black case slides into the light and opens by itself. Something red and gold looks out."""
    workshop(.30, 3)
    K.prim("cylinder", "tb", K.pbr("tbg", (.03, .16, .13), .5, coat=.5), None, loc=(0, -.35, .74), radius=.98, depth=.06, vertices=90, bevel=.02)
    K.prim("cylinder", "tb", K.pbr("trs", (.30, .14, .06), .6), None, loc=(0, -.35, .36), radius=.10, depth=.72, vertices=40)
    E, L = fiddle_case()
    import fiddle as D
    VI, _, _ = D.violin(E, False, False, .8)                                            # what looks out: red and gold
    VI.scale, VI.location, VI.rotation_euler = (.245, .245, .14), (-.27, 0, .13), (0, 0, -PI / 2)
    z, b = O.ziad((-.78, .52, 0), .35), O.burghi()
    La, Lb = lamp_on((0, -.3, .8), 1.3)
    La.location, Lb.location = (0, -.1, 3.55), (0, -.1, 2.35)
    G = K.light("AREA", (0, -.30, .95), 0, (1, .52, .14), .6, (0, -.35, 3))
    n = len(T.lines[10]["words"])
    a = T.w(10, min(2, n - 1)) - T.w(10) + .3

    def anim(t, lt, u):
        s = .10 * math.sin(lt * 2.4)
        La.rotation_euler.y = s
        k = ease(seg(lt, .15, .8))
        E.location, E.rotation_euler = (lerp(2.0, .02, k), -.35, .77), (0, 0, .12 + .5 * (1 - k))
        o = ease(seg(lt, a, a + .6))
        L.rotation_euler.x = 1.75 * o
        VI.scale.z, VI.location.z = lerp(.02, .17, min(1, 2.5 * o)), lerp(.10, .175, min(1, 2.5 * o))
        G.data.energy = 2.2 * o
        hands(z, HANG, ((lerp(.36, .44, k), -.52, lerp(1.05, 1.18, k), .1, .8), (-.34, -.34, 1.05, .1, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=lerp(.1, .5, o), lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(.2, -.1, u), pitch=.06, blink=lt - 1.3)
        S3.wear(z)
        place(b, .92, .50, .16, -.55)
        C.act(t, 0, look=(-.4, -.7), wide=lerp(.3, 1, o), brow=.3, tilt=-.10, nod=.12, arms=(1.0, 1.0), blink=lt - .8)
        cam((lerp(-1.3, .25, ease(u)), lerp(-3.6, -3.2, u), lerp(1.4, 2.25, u)), (.02, 0, lerp(1.12, 1.10, u)), 27, roll=lerp(-.06, .04, u))
        return {}
    return anim
