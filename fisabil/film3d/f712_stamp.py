"""FILM 7, scene 12: the stamp of the Sun. A freezer the size of a hall, four witnesses with chattering teeth, and a storm that has a sister.

Lines: 0 Z pieces of wood from the shore. they slept for years, in a freezer | 1 B how many pieces? | 2 Z four | 3 B four witnesses... shivering with cold! | 4 B and what is on them? | 5 Z the marks of an axe, of metal | 6 B and the people of the place? |
7 Z they had no axes of metal | 8 B so the Vikings cut it! but when? | 9 Z we look for a storm | 10 B our storm? | 11 Z her sister. the year nine hundred and ninety-three | 12 B the Sun has stamped the wood! | 13 Z it stamped it with a date. and now we count
"""
import math
import random

try:
    import bpy
    import cast as C
    import fiddle as FD
    import kit as K
    import norse as N
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from f703_rings import Snow
    from f705_chain import Eyes
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_axe", "s_stamp")
SOURCES = [(0, 0, "National Geographic (2021)"), (2, 2, "National Geographic (2021)"), (5, 5, "National Geographic (2021)"), (7, 7, "National Geographic (2021)"), (11, 11, "National Geographic (2021)")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_door)), dict(t0=w(1) - .3, f=live(s_many)), dict(t0=w(2) - .3, f=live(s_four)), dict(t0=w(3) - .3, f=live(s_shiver)), dict(t0=w(4) - .3, f=live(s_look)), dict(t0=w(5) - .3, f=live(s_axe)),
            dict(t0=w(6) - .3, f=live(s_place)), dict(t0=w(7) - .3, f=live(s_stone)), dict(t0=w(8) - .3, f=live(s_cut)), dict(t0=w(9) - .3, f=live(s_seek)), dict(t0=w(10) - .3, f=live(s_ours)), dict(t0=w(11) - .3, f=live(s_sister)),
            dict(t0=w(12) - .3, f=live(s_stamp)), dict(t0=w(13) - .3, f=live(s_count))]


ICE = (.10, .75, 1)


def freezer(k=1., door=False, y=2.4):
    """A hall of drawers in blue light, with orange labels, frost and icicles. Returns the drawers."""
    K.world((.05, .17, .26), 1.1 * k)
    K.light("AREA", (-3.4, -3.4, 3.2), 120 * k, (1, .78, .52), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 95 * k, (.30, .75, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, .6, 4.0), 150 * k, (.45, .85, 1), 2.4, (0, .8, 0))
    st, fr = K.pbr("fzs", (.42, .56, .64), .32, .8, bump=.08, bscale=30), K.pbr("fzf", (.85, .94, 1), .9, sss=.4, bump=.6, bscale=20)
    K.prim("cube", "fl", K.pbr("fzl", (.10, .24, .32), .14, coat=.8), None, loc=(0, 0, -.05), scale=(9, 6, .05), size=2)
    K.prim("cube", "wl", K.pbr("fzw", (.07, .20, .28), .6), None, loc=(0, y + .5, 2.2), scale=(9, .05, 2.4), size=2)
    cs = [K.pbr("fzd%d" % i, c, .4, .3, coat=.4) for i, c in enumerate(((.10, .42, .55), (.14, .50, .62), (.08, .34, .48)))]
    lb = K.pbr("fzo", (1, .46, .08), .5, emit=(1, .36, .04), es=.35)
    D_ = []
    q = random.Random(4)
    for r in range(4):
        for c in range(12):
            x, z = (c - 5.5) * .86, .42 + .80 * r
            E = K.empty("dw", (x, y, z))
            K.prim("cube", "d", cs[q.randrange(3)], E, scale=(.40, .05, .37), size=2, bevel=.03)
            K.prim("cube", "d", lb, E, loc=(0, -.055, .17), scale=(.13, .008, .05), size=2, bevel=.01)
            K.tube("d", [(-.12, -.05, -.10), (-.12, -.12, -.10), (.12, -.12, -.10), (.12, -.05, -.10)], .016, st, E)
            D_.append(E)
    for i in range(40):                                                                  # frost and icicles
        x = q.uniform(-5, 5)
        K.prim("cone", "ic", K.pbr("icc", (.75, .93, 1), .05, coat=1., alpha=.6), None, loc=(x, y - .12, 3.52 - .15), rot=(PI, 0, 0), radius1=q.uniform(.03, .06), radius2=.002, depth=q.uniform(.2, .6), vertices=16)
    K.prim("cube", "ic", fr, None, loc=(0, y - .05, 3.60), scale=(5.6, .16, .07), size=2, bevel=.05)
    for x in (-3.0, 0, 3.0):
        K.prim("cube", "lt", K.pbr("fzt", (.8, .95, 1), .4, emit=(.55, .88, 1), es=2.4), None, loc=(x, y - .3, 3.85), scale=(1.1, .06, .03), size=2, bevel=.01)
    return D_


def breath(n=16, seed=2):
    """Little clouds of cold."""
    q = random.Random(seed)
    m = K.pbr("brt", (.85, .95, 1), 1., alpha=.05, sss=.3, emit=(.7, .9, 1), es=.10)
    B = [(K.prim("uv_sphere", "br", m, None, segments=30, ring_count=20), [q.random() for _ in range(4)]) for _ in range(n)]
    for o, _ in B:
        o.visible_shadow = False

    def go(t, x0=-3., x1=3., y0=-.6, y1=1.8, z0=.05, up=.5):
        for o, r in B:
            k = (t * (.10 + .08 * r[0]) + r[1]) % 1
            o.location = (lerp(x0, x1, r[2]) + .5 * k, lerp(y0, y1, r[3]), z0 + up * k)
            s = .85 * math.sin(PI * k)
            o.scale = (1.3 * s + .001, .5 * s + .001, .35 * s + .001)
    return go


def piece(seed=1, r=.26, h=.52, col=((.62, .36, .14), (.40, .20, .07)), face=True, scarf=None):
    """A witness: a short round of old wood with a face, and sometimes a scarf. Returns (E, eyes, mouth)."""
    E = K.empty("pc", (0, 0, 0))
    bk = O.bark("pbk%d" % seed, col[1], col[0], 4.)
    n, m = 60, 16
    f = lambda a, z: r * (1 + .07 * K.fbm(1.6 * math.cos(a) + seed, 1.6 * math.sin(a), z * 1.5, 3))   # noqa: E731
    K.mesh("p", [(f(6.2832 * i / n, h * j / m) * math.cos(6.2832 * i / n), f(6.2832 * i / n, h * j / m) * math.sin(6.2832 * i / n), h * j / m) for j in range(m + 1) for i in range(n)],
           [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], bk, E)
    O.slab(E, r * 1.01, .04, 9, 50. + seed, (0, 0, h), (0, 0, 0), wob=.06)
    ey = Eyes(E, (0, -r * .93, h * .62), r * .30, 1.12, col[0]) if face else None
    mo = K.prim("uv_sphere", "mo", K.pbr("gmo", (.22, .01, .015), .4), E, loc=(0, -r * 1.0, h * .30), scale=(.055, .02, .02)) if face else None
    if scarf:
        sm = K.pbr("scf%.2f" % scarf[0], scarf, 1., bump=.8, bscale=50, sss=.1)
        K.prim("torus", "s", sm, E, loc=(0, 0, .06), scale=(1, 1, 1.4), major_radius=r * 1.05, minor_radius=.048, major_segments=60, minor_segments=20)
        K.tube("s", [(r * .5, -r * .98, .06), (r * .62, -r * 1.25, -.02), (r * .66, -r * 1.35, -.10)], .040, sm, E, [1, 1.1, 1.2])
    return E, ey, mo


def axe(stone=False, s=1.):
    """An axe, the blade towards +x."""
    E = K.empty("ax", (0, 0, 0))
    E.scale = (s,) * 3
    K.tube("a", [(0, 0, -.45), (.015, 0, 0), (0, 0, .45)], .026, K.pbr("axw", (.62, .34, .12), .6, bump=.3, bscale=12), E, [1.1, 1, 1])
    if stone:
        o = K.prim("ico_sphere", "a", K.pbr("stx", (.30, .32, .34), .75, bump=.9, bscale=9), E, loc=(.06, 0, .34), scale=(1.7, .55, .85), subdivisions=5, radius=.12)
        for v in o.data.vertices:
            v.co *= 1 + .12 * K.fbm(v.co.x * 9, v.co.y * 9, v.co.z * 9, 3)
        for i in range(5):
            K.prim("torus", "a", K.pbr("thx", (.42, .26, .08), 1., bump=1., bscale=18), E, loc=(.0, 0, .28 + .03 * i), rot=(.25 * (-1) ** i, 0, 0), major_radius=.042, minor_radius=.010, major_segments=24)
    else:
        K.mesh("a", [(-.05, 0, .28), (-.05, 0, .42), (.10, 0, .43), (.27, 0, .53), (.31, 0, .35), (.27, 0, .16), (.10, 0, .27)], [tuple(range(7))], K.pbr("rls", (.75, .76, .80), .18, 1.), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .035
    return E


def swing(AX, grip, th, rot, s=1.):
    """Hold an axe by its end: th = 0 upright, pi/2 straight ahead with the blade down; rot = the turn of the man."""
    R = Matrix.Rotation(rot, 3, "Z") @ Matrix.Rotation(th, 3, "X") @ Matrix.Rotation(-PI / 2, 3, "Z")
    AX.rotation_euler = R.to_euler()
    AX.location = Vector(grip) + R @ Vector((0, 0, .32 * s))


def storm(col=ICE, r=.42, seed=1, eyes=True):
    """A small storm: spiral arms of light with a face in the middle. Returns (E, spin(t), eyes)."""
    E = K.empty("sto", (0, 0, 0))
    m, c = K.pbr("sto%.2f%d" % (col[0], seed), col, .4, emit=col, es=.75), K.pbr("stk%.2f%d" % (col[0], seed), tuple(.55 * x for x in col), .5, emit=col, es=.30)
    q = random.Random(seed)
    P = []
    for i in range(120):                                                                 # two long arms, like a hurricane seen from above
        k = (i // 2) / 60
        P.append((K.prim("ico_sphere", "s", m if (i // 2) % 5 else c, E, subdivisions=3, radius=r * lerp(.25, .035, k ** .8)), r * (.42 + 1.25 * k), PI * (i % 2) + 3.3 * k ** .8, q.uniform(-.02, .02)))
    K.prim("ico_sphere", "s", m, E, subdivisions=5, radius=r * .52)
    y = Eyes(E, (0, -r * .50, r * .08), r * .17, 1.12, tuple(.7 * x for x in col)) if eyes else None

    def spin(t, w=1.8):
        for o, rr, a, z in P:
            aa = a - t * w                                                               # the arms trail behind the turn
            o.location = (rr * math.cos(aa), z + .05, rr * math.sin(aa) * .92)
    return E, spin, y


def s_door(S, T):
    """A door like a bank's, a cloud of cold, and behind it the longest nap in archaeology."""
    D_ = freezer()
    go = breath(26)
    st = K.pbr("fzs", (.42, .56, .64), .32, .8, bump=.08, bscale=30)
    HG = K.empty("hg", (2.05, .35, 0))
    K.prim("cube", "dr", st, HG, loc=(-.85, 0, 1.3), scale=(.85, .13, 1.3), size=2, bevel=.06)
    K.prim("torus", "dr", K.pbr("fzo", (1, .46, .08), .5, emit=(1, .36, .04), es=.35), HG, loc=(-.85, -.20, 1.3), rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.035, major_segments=60)
    WH = K.empty("wh", (-.85, -.20, 1.3), HG)
    for i in range(3):
        K.prim("cylinder", "dr", st, WH, rot=(0, i * PI / 3, 0), radius=.025, depth=.60, vertices=20)
    for x in (.28, 2.10):
        K.prim("cube", "df", K.pbr("fzo", (1, .46, .08), .5, emit=(1, .36, .04), es=.35), None, loc=(x, .52, 1.35), scale=(.06, .10, 1.35), size=2, bevel=.02)
    P = [piece(i + 1, .25, .50, face=True) for i in range(2)]
    z, b = O.ziad((-1.35, -.15, 0), .5), O.burghi()
    SN = Snow(60, ((-3, 3), (-1, 2), (0, 3)), 5)

    def anim(t, lt, u):
        go(t, -.5, 2.6, -.8, 1.2, .1, 1.2)
        SN.move(t)
        k = ease(seg(lt, .5, 1.6))
        WH.rotation_euler.y = 4 * ease(seg(lt, 0, .7))
        HG.rotation_euler.z = 1.95 * k
        for i, (E, y, mo) in enumerate(P):
            E.location = (1.05 + .62 * i, .95, .02)
            E.rotation_euler.y = .12 * math.sin(lt * 1.6 + i * 2)
            y.look(0, -.2, 1)
        q = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, q), -.34, lerp(1.05, 1.28, q), .1, .8), (-.36, -.32, 1.08, .1, .6)), q)
        K.face(z, brows=.6, lids=.04, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .4, .5 + .5 * math.sin(lt * 1.2)), blink=lt - 1.7)
        S3.wear(z)
        place(b, -.45, -.50, 0, lerp(-.3, .7, ease(seg(lt, .7, 1.2))))
        C.act(t, 0, look=(.4, 0), wide=lerp(.5, 1, k), brow=.3, tilt=.04 * math.sin(lt * 24) * k, arms=(1.2, 1.2), blink=lt - 1.3)
        cam((lerp(-1.8, .4, ease(u)), lerp(-4.0, -4.6, u), lerp(1.0, 1.7, u)), (.10, .1, lerp(1.18, 1.24, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_many(S, T):
    """Ten seconds inside, and he is already a snowman with a number problem."""
    freezer(1.05)
    go = breath(18)
    SN = Snow(90, ((-2.4, 2.4), (-1.6, 1.6), (0, 3)), 6)
    b = O.burghi()
    sn, ic = K.pbr("snc", (.92, .96, 1), .7, sss=.4), K.pbr("icc", (.75, .93, 1), .05, coat=1., alpha=.6)
    hd, bd = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    for i in range(9):
        K.prim("ico_sphere", "s", sn, hd, loc=(.20 * math.cos(i * 2.4) * (i / 9) ** .5, .06 + .18 * math.sin(i * 2.4) * (i / 9) ** .5, .45 - .03 * (i / 9)), scale=(1.2, 1.2, .6), subdivisions=4, radius=.095)
    for i in range(6):
        x = -.18 + .072 * i
        K.prim("cone", "i", ic, hd, loc=(x, -.24, -.18 - .02 * (i % 2)), rot=(PI, 0, 0), radius1=.022, radius2=.001, depth=.12 + .06 * (i % 3), vertices=14)

    def anim(t, lt, u):
        go(t)
        SN.move(t)
        sh = .025 * math.sin(lt * 42)
        n = int(lt * 3) % 3
        place(b, sh, -.15, 0, .20 * math.sin(lt * 2.2))
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 4), .5), wide=.8, brow=.7, tilt=.10 + sh, arms=(1.4 + .4 * n, 1.2), blink=lt - .8)
        cam((lerp(1.1, -.6, ease(u)), lerp(-2.8, -2.6, u), lerp(.8, 1.3, u)), (0, 0, lerp(1.14, 1.18, u)), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_four(S, T):
    """Four drawers. Four faces. Nobody was ready."""
    D_ = freezer()
    go = breath(20)
    idx = [3, 6, 8, 5]
    idx = [12 + 4, 12 + 7, 5, 8]
    P = [piece(i + 1, .24, .46, scarf=None) for i in range(4)]
    DR = [D_[i] for i in idx]
    wd = K.pbr("fzd1", (.14, .50, .62), .4, .3, coat=.4)
    for D in DR:                                                                         # these four have a floor and sides
        K.prim("cube", "db", wd, D, loc=(0, .50, -.33), scale=(.38, .50, .02), size=2)
        for q in (-1, 1):
            K.prim("cube", "db", wd, D, loc=(q * .38, .50, -.20), scale=(.015, .50, .14), size=2)
    P0 = [D.location.copy() for D in DR]
    z = O.ziad((-2.05, -.10, 0), .55)
    b = O.burghi()

    def anim(t, lt, u):
        go(t)
        for i, (D, p, (E, y, mo)) in enumerate(zip(DR, P0, P)):
            s = .12 + .12 * i
            k = seg(lt, s, s + .28)
            o = 1 - (1 - k) ** 3 + .12 * math.sin(PI * k)
            D.location = p + Vector((0, -1.05 * o, 0))
            E.location = D.location + Vector((.02 * math.sin(lt * 40 + i) * k, lerp(.38, .22, k), lerp(-.31, .36, ease(seg(lt, s + .10, s + .32))) + .22 * math.sin(PI * seg(lt, s + .10, s + .45))))
            E.rotation_euler.z = -.12 * (i - 1.5)
            E.hide_render = False
            y.look(.3 * math.sin(lt * 3 + i), 0, 1 - ease(seg(lt, s + .25, s + .45)))
            mo.scale = (.05, .02, .02 + .02 * abs(math.sin(lt * 18 + i)))
        k = ease(seg(lt, .05, .35))
        hands(z, HANG, ((lerp(.36, .56, k), -.36, lerp(1.05, 1.42, k), .1, .9), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=.30, blink=lt - .9)
        S3.wear(z)
        place(b, 2.12, -.25, 0, -.8)
        C.act(t, 0, look=(-.5, .2), wide=1, brow=-.6, nod=-.05, tilt=.03 * math.sin(lt * 38), arms=(2.0, 2.0), blink=9)
        cam((lerp(-.6, .6, ease(u)), lerp(-3.7, -4.5, u), lerp(1.5, 1.3, u)), (.05, .2, lerp(1.02, 1.08, u)), 27, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_shiver(S, T):
    """Blankets, tea, one very small stove. He is hugging the smallest witness; it helps neither of them."""
    freezer(.95)
    go = breath(22)
    SC = ((.86, .16, .08), (.95, .62, .10), (.10, .46, .42), (.10, .28, .62))
    P = [piece(i + 1, .25 - .02 * (i % 2), .50 + .08 * (i % 2), scarf=SC[i]) for i in range(4)]
    X = [(-1.45, .15), (-.72, .50), (.95, .45), (1.62, .05)]
    burn = N.fire((.12, -.55, 0), .42, 26)
    ST = []
    wh = K.pbr("plt", (.96, .97, .98), .12, coat=1.)
    for i, (x, y) in enumerate(X):
        E = K.empty("cp", (x + .10, y - .52, 0))
        V.lathe("c", [(0, 0), (.055, .0), (.075, .05), (.08, .11), (.07, .11), (.05, .02), (0, .02)], wh, E, n=40)
        K.prim("cylinder", "c", K.pbr("teaa", (.45, .16, .03), .1, coat=1.), E, loc=(0, 0, .095), radius=.068, depth=.008, vertices=36)
        for j in range(3):
            ST.append((K.prim("ico_sphere", "s", K.pbr("smk", (.90, .90, .92), 1., alpha=.30, sss=.4), None, subdivisions=3, radius=.035), x + .10, y - .52, j / 3 + i * .17))
    b = O.burghi()

    def anim(t, lt, u):
        go(t)
        burn(t)
        for o, x, y, p in ST:
            k = (lt * .8 + p) % 1
            o.location = (x + .03 * math.sin(k * 8), y, .13 + .32 * k)
            o.scale = (.4 + 1.2 * k,) * 3
            o.hide_render = k > .85
        for i, ((E, y, mo), (px, py)) in enumerate(zip(P, X)):
            s = .018 * math.sin(lt * 44 + i * 2)
            E.location = (px + s, py, .02 + .015 * abs(math.sin(lt * 22 + i)))
            E.rotation_euler = (0, s * 1.5, -.30 * px / 1.6)
            y.look(-.5 * px, -.3, .12 + (.9 if math.sin(lt * 2.2 + i * 1.9) > .95 else 0))
            mo.scale = (.06, .02, .012 + .022 * abs(math.sin(lt * 26 + i)))
        s = .018 * math.sin(lt * 46)
        place(b, .12 + s, .55, 0, .20 * math.sin(lt * 1.8))
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 1.8), -.3), wide=.8, brow=.8, tilt=.08 + s, arms=(1.5, 1.5), blink=lt - 1.4)
        cam((lerp(-1.6, .7, ease(u)), lerp(-3.4, -3.8, u), lerp(.75, 1.4, u)), (.08, .1, lerp(.80, .92, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def table(x=0., y=0., w=1.1, z=.74):
    st = K.pbr("fzs", (.42, .56, .64), .32, .8, bump=.08, bscale=30)
    K.prim("cube", "tb", st, None, loc=(x, y, z), scale=(w, .42, .03), size=2, bevel=.015)
    for q in (-1, 1):
        for r in (-1, 1):
            K.prim("cylinder", "tb", st, None, loc=(x + q * (w - .10), y + r * .32, z / 2), radius=.028, depth=z, vertices=20)


def s_look(S, T):
    """Under the lamp: a witness, a lens, and two very large eyes."""
    freezer(.80)
    table(.35, .05, .85)
    E, y, mo = piece(2, .26, .40, scarf=(.95, .62, .10))
    E.location = (.62, .05, .78)
    K.light("AREA", (.62, -.3, 2.3), 24, (1, .86, .62), .4, (.62, .05, .8))
    b = O.burghi()
    L = K.empty("lm", (0, 0, 0))
    O.glass(L, .17)
    ey = K.empty("be", (0, 0, 0), L)                                                     # his own eye, enlarged by the lens
    K.prim("uv_sphere", "e", K.pbr("eyw", (.95, .94, .90), .12, coat=1.), ey, scale=(.13, .03, .14))
    pu = K.prim("uv_sphere", "e", K.pbr("5k", (.01, .01, .02), .04, coat=1.), ey, loc=(0, -.03, 0), scale=(.055, .012, .065))

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .5))
        place(b, lerp(-.85, -.45, k), -.10, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, -.4), wide=1, brow=.5, tilt=.14, nod=.08, arms=(1.2, lerp(1.4, 2.0, k)), blink=lt - .8)
        O.hold(L, .10, .5)
        pu.location.x = .04 * math.sin(lt * 5)
        ey.rotation_euler.y = -.5
        y.look(-.8, .1, .1 if math.sin(lt * 5) < .95 else 1)
        E.location.x = .62 + .006 * math.sin(lt * 44)
        mo.scale = (.05, .02, .02)
        cam((lerp(1.1, -.3, ease(u)), lerp(-3.1, -2.9, u), lerp(1.7, 1.25, u)), (.08, 0, lerp(1.10, 1.12, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def cutwood(r=.62):
    """A big log end seen from the side: one clean, flat, shining cut. Returns E."""
    E = K.empty("cw", (0, 0, 0))
    bk = O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.)
    n, m = 70, 20
    v = []
    for j in range(m + 1):
        for i in range(n):
            a = 6.2832 * i / n
            rr = r * (1 + .05 * K.fbm(1.8 * math.cos(a), 1.8 * math.sin(a), j * .2, 3))
            x, z = rr * math.cos(a), rr * math.sin(a)
            v.append((-1.9 + (1.9 + .55 * z / r - .12) * j / m, x, z))
    K.mesh("l", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], bk, E)
    cf = O.rings("cwf", 11., seed=6., wob=.05, bump=.25, coat=.7)
    K.mesh("f", v[-n:], [tuple(range(n))], cf, E, smooth=False)
    return E


def s_axe(S, T):
    """One blow, one flat shining face. Stone cannot do that. Teeth cannot do that either."""
    freezer(.95)
    E = cutwood(.50)
    E.location, E.rotation_euler = (.72, -.05, .56), (0, 0, -1.12)
    AX = axe(False, 1.5)

    def held(G, th, yaw):
        """The robot holds the end of the handle at G; th = 0 upright, pi/2 the head lies to the left with its edge down."""
        R = Matrix.Rotation(yaw, 3, "Z") @ Matrix(((-math.cos(th), 0, -math.sin(th)), (0, -1, 0), (-math.sin(th), 0, math.cos(th))))
        AX.rotation_euler = R.to_euler()
        AX.location = Vector(G) + R @ Vector((0, 0, .36 * 1.5))
    q = random.Random(5)
    ch = K.pbr("chp", (.86, .56, .26), .8)
    CH = [(K.prim("cube", "c", ch, None, scale=(q.uniform(.02, .06), q.uniform(.02, .04), .008), size=2), [q.uniform(-1, 1) for _ in range(3)] + [q.random()]) for _ in range(36)]
    gw = K.pbr("gwg", (1, .92, .7), .3, emit=(1, .85, .55), es=2.5)
    GL = K.empty("gl", (0, 0, 0))
    for i in range(3):
        K.prim("cone", "g", gw, GL, rot=(0, i * PI / 3, 0), radius1=.018, radius2=.001, depth=.6, vertices=8)
        K.prim("cone", "g", gw, GL, rot=(0, i * PI / 3 + PI, 0), radius1=.018, radius2=.001, depth=.6, vertices=8)
    z = O.ziad((-1.45, -.10, 0), .5)
    b = O.burghi()
    K.light("AREA", (1.6, -2.4, 1.8), 40, (1, .86, .62), .5, (.7, -.1, .6))
    h0 = .75

    def anim(t, lt, u):
        g = lt - h0
        if g < 0:
            k = seg(lt, .1, h0) ** 3
            held((lerp(1.90, 1.98, k), -.30, lerp(1.25, 1.12, k)), lerp(-.25, 1.62, k), .10)
        else:
            e = ease(seg(g, .22, .75))
            held((lerp(1.98, 1.84, e), -.30, lerp(1.12, 1.16, e) + .02 * math.sin(g * 2)), lerp(1.62, .28, e) + .04 * math.sin(g * 2), .10)
        for o, r in CH:
            o.hide_render = g < 0 or g > 1.1
            o.location = (.85 + 1.5 * r[0] * max(0, g), -.25 - 1.2 * abs(r[1]) * max(0, g), max(.02, .75 + (2.4 + r[2]) * max(0, g) - 4.9 * max(0, g) ** 2))
            o.rotation_euler = (g * 9 * r[0], g * 9 * r[1], 0)
        s = seg(g, .5, .9)
        GL.location = (lerp(.45, .95, s), -.55, lerp(.35, .86, s))
        GL.scale = (max(.001, .8 * math.sin(PI * s)),) * 3
        GL.rotation_euler.y = lt * 2
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .58, k), -.36, lerp(1.05, 1.18, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.6, lids=.04 + .3 * math.exp(-abs(g) * 9), jaw=T.amp(t, "Z"), yaw=.35, blink=lt - 1.8)
        S3.wear(z)
        place(b, 2.35, .25, .10 * math.exp(-max(0, g) * 5) * (g > 0), -.6)
        C.act(t, 0, look=(-.5, -.1), wide=1, brow=-.7 if g < .3 else .5, arms=(2.2 if g < .5 else 1.2,) * 2, blink=9)
        sh = .035 * math.exp(-max(0, g) * 7) * math.sin(lt * 60) * (g > 0)
        cam((lerp(1.5, -.3, ease(u)), lerp(-3.5, -4.2, u), lerp(1.8, 1.3, u) + sh), (.20, .1, lerp(1.05, 1.10, u) + sh), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def show(k=1., col=(.40, .16, .06)):
    """A small gallery in warm ochre with a round spotlight. Different from every other hall in the film."""
    K.world((.16, .07, .05), 1.0 * k)
    K.light("AREA", (-3.2, -3.4, 3.2), 150 * k, (1, .78, .50), 1.0, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 90 * k, (.35, .72, .95), 1.4, (0, 0, 1))
    K.light("AREA", (0, 1.4, 4), 150 * k, (1, .62, .30), 1.4, (0, .4, .6))
    K.prim("cube", "wl", K.pbr("ocw", col, .9, bump=.15, bscale=12), None, loc=(0, 2.3, 2.2), scale=(8, .05, 2.6), size=2)
    K.prim("cube", "fl", K.pbr("ocf", (.12, .22, .22), .22, coat=.6), None, loc=(0, 0, -.05), scale=(8, 6, .05), size=2)
    K.prim("cube", "sk", K.pbr("ocs", (.06, .22, .22), .5), None, loc=(0, 2.22, .10), scale=(8, .05, .14), size=2)


def s_place(S, T):
    """The tools of the shore: antler, bone, stone. All lovely. He is looking for the wrong thing."""
    show()
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    K.prim("cube", "sh", wd, None, loc=(0, 1.0, .78), scale=(2.4, .30, .04), size=2, bevel=.02)
    K.prim("cube", "sh", wd, None, loc=(0, 1.0, .38), scale=(2.3, .26, .36), size=2, bevel=.02)
    bn, sto = K.pbr("bnn", (.90, .82, .64), .5, sss=.2, bump=.2, bscale=16), K.pbr("stx", (.30, .32, .34), .75, bump=.9, bscale=9)
    T_ = []
    for i in range(6):
        E = K.empty("to", (-1.95 + .78 * i, .92, .86))
        K.prim("cylinder", "t", K.pbr("mrb", (.86, .84, .80), .18, coat=.7, col2=(.62, .62, .64), cscale=2.5), E, loc=(0, 0, -.01), radius=.17, depth=.05, vertices=44, bevel=.01)
        if i % 3 == 0:                                                                   # a harpoon point
            K.mesh("t", [(0, 0, .02), (.05, 0, .10), (.045, 0, .30), (.10, 0, .30), (.05, 0, .42), (0, 0, .56), (-.05, 0, .42), (-.10, 0, .30), (-.045, 0, .30), (-.05, 0, .10)], [tuple(range(10))], bn, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .035
        elif i % 3 == 1:                                                                 # a stone blade
            o = K.prim("ico_sphere", "t", sto, E, loc=(0, 0, .26), scale=(.62, .25, 1.25), subdivisions=5, radius=.19)
            for v in o.data.vertices:
                v.co *= 1 + .16 * K.fbm(v.co.x * 9 + i, v.co.y * 9, v.co.z * 9, 3)
        else:                                                                            # an antler
            K.tube("t", [(0, 0, .02), (.05, 0, .22), (-.02, 0, .44), (.08, 0, .60)], .035, bn, E, [1.2, 1, .8, .2])
            for z_, d in ((.20, .20), (.36, -.18)):
                K.tube("t", [(.03, 0, z_), (.03 + d * .6, 0, z_ + .06), (.03 + d, 0, z_ + .20)], .025, bn, E, [1, .8, .15])
        T_.append((E, i))
    b = O.burghi()
    L = K.empty("lm", (0, 0, 0))
    O.glass(L, .13)

    def anim(t, lt, u):
        for E, i in T_:
            E.rotation_euler.z = .6 * math.sin(lt * .9 + i)
        x = lerp(-.9, .7, ease(u))
        place(b, x, -.05, 0, lerp(1.3, .3, ease(seg(lt, .5, 1.1))))
        C.act(t, T.amp(t, "B"), look=(lerp(.5, 0, u), 0), wide=.7, brow=.3, tilt=.10, arms=(1.9, 1.1), blink=lt - .9)
        O.hold(L, .08, .2)
        cam((x + lerp(-1.1, .6, ease(u)), lerp(-3.0, -3.2, u), lerp(1.6, 1.3, u)), (x * .8 + .05, 0, lerp(1.10, 1.14, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_stone(S, T):
    """Two axes on two pillows. One tick, one cross; the log in the middle votes with its scar."""
    show(1., (.10, .26, .26))
    wd, vl = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3), K.pbr("vlv", (.45, .03, .05), .9, sss=.1)
    A = []
    for i, x in enumerate((-.35, 1.55)):
        K.prim("cylinder", "pd", wd, None, loc=(x, .45, .28), radius=.44, depth=.56, vertices=70, bevel=.03)
        K.prim("cube", "pl", vl, None, loc=(x, .45, .62), scale=(.34, .30, .08), size=2, bevel=.075)
        a = axe(i == 0, 1.35)
        A.append((a, x))
    gn, rd = K.pbr("tgn", (.10, .85, .35), .4, emit=(.08, .85, .30), es=.9), K.pbr("trd", (1, .10, .06), .4, emit=(1, .08, .04), es=.9)
    MK = []
    for i, x in enumerate((-.35, 1.55)):
        E = K.empty("mk", (x, .30, 2.12))
        FD.tick("yes" if i else "no", gn if i else rd, E, 1.0, .035)
        MK.append(E)
    z = O.ziad((-1.55, -.25, 0), .5)
    b = O.burghi()
    H = N.helmet(bpy.data.objects["b_head"], (.36, .38, .42), 1.04)                      # no horns this time
    H.location = (0, .02, .27)
    for o in bpy.data.objects["stk"].children_recursive:
        o.hide_render = True

    def anim(t, lt, u):
        for i, (a, x) in enumerate(A):
            a.location = (x, .40, 1.28 + .04 * math.sin(lt * 2 + i * 2))
            a.rotation_euler = (0, .10 * math.sin(lt * 1.7 + i), .9 * math.sin(lt * .9 + i))
        for i, E in enumerate(MK):
            s = .55 + .45 * i
            k = seg(lt, s, s + .25)
            E.scale = (max(.001, ease(k) + .3 * math.sin(PI * k)),) * 3
            E.rotation_euler.y = .10 * math.sin(lt * 3 + i)
        k = ease(seg(lt, .1, .45))
        hands(z, HANG, ((lerp(.36, .54, k), -.34, lerp(1.05, 1.36, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.6, lids=.04, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - 1.3)
        S3.wear(z)
        place(b, .60, -.20, 0, lerp(-.6, .6, ease(seg(lt, .7, 1.1))))
        C.act(t, 0, look=(lerp(-.4, .4, ease(seg(lt, .7, 1.1))), .5), wide=.8, brow=.4, tilt=.08, nod=-.05, arms=(1.2, 1.2), blink=lt - 1.5)
        cam((lerp(1.6, -.4, ease(u)), lerp(-3.9, -4.4, u), lerp(1.0, 1.6, u)), (.20, .1, lerp(1.20, 1.24, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_cut(S, T):
    """The culprit, caught in the act on a green shore. Burghi holds up a stopped clock."""
    N.north(1.0, sky=(.30, .62, .74), warm=(1, .74, .42))
    h = N.shore(9.)
    SE = N.Sea(y0=4.5, y1=26, k=.6)
    SE.o.location.z = -.75
    FG = N.Fog(8, 21, (9, 18), al=.12, z=.4)
    F = O.person("viking1", (.78, 1.20, 0), -.38, 1.08)
    ST = O.stump((.30, .15, 0), .30, .42, 5., 12.)
    q = random.Random(5)
    ch = K.pbr("chp", (.86, .56, .26), .8)
    CH = [(K.prim("cube", "c", ch, None, scale=(q.uniform(.02, .05), q.uniform(.015, .03), .008), size=2), [q.uniform(-1, 1) for _ in range(3)] + [q.random()]) for _ in range(26)]
    AX = axe(False, 1.15)
    for x, y in ((1.85, 1.3), (2.17, 1.3), (2.01, 1.3)):
        E = K.tube("lg", [(x, y, .16 + .28 * (x == 2.01)), (x + .1, y + 1.4, .16 + .28 * (x == 2.01))], .16, O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.))
        O.slab(None, .158, .03, 6, x * 9, (x, y - .01, .16 + .28 * (x == 2.01)), (PI / 2, 0, 0), wob=.05)
    b = O.burghi()
    CK = K.empty("ck", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "c", go, CK, rot=(PI / 2, 0, 0), radius=.20, depth=.07, vertices=60, bevel=.02)
    K.prim("cylinder", "c", K.pbr("plt", (.96, .97, .98), .12, coat=1.), CK, loc=(0, -.036, 0), rot=(PI / 2, 0, 0), radius=.165, depth=.01, vertices=60)
    HD = []
    for l, r in ((.12, .010), (.08, .014)):
        e = K.empty("hd", (0, -.048, 0), CK)
        K.tube("c", [(0, 0, -.02), (0, 0, l)], r, K.pbr("5k", (.01, .01, .02), .04, coat=1.), e)
        HD.append(e)
    for q_ in (-1, 1):
        K.prim("uv_sphere", "c", go, CK, loc=(q_ * .11, 0, .21), scale=(.07, .05, .055))

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        p = (lt * 1.25 + .3) % 1
        up = ease(seg(p, .15, .75)) * (1 - seg(p, .80, .92) ** 2)
        F.pose(t, look=(-.2, -.6 + .8 * up), wide=.4, brow=-.8, lean=.10 - .16 * up, a=(.16, -.44, .62 + .72 * up), b=(-.02, -.46, .56 + .66 * up), blink=lt - 1.)
        bpy.context.view_layer.update()
        swing(AX, F.R.matrix_world @ Vector((.06, -.52, .64 + .72 * up)), 1.62 - 2.1 * up, -.38, 1.15)
        g = ((p - .92) % 1) / 1.25
        for o, r in CH:
            o.hide_render = g > .40
            o.location = (.30 + 1.6 * r[0] * g, .12 - 1.3 * abs(r[1]) * g, max(.02, .46 + (2.2 + r[2]) * g - 4.9 * g * g))
            o.rotation_euler = (g * 12 * r[0], g * 12 * r[1], 0)
        place(b, -.72, -.25, .10 * abs(math.sin(lt * 7)) * (lt < 1.2), lerp(.6, .1, ease(seg(lt, .9, 1.3))))
        C.act(t, T.amp(t, "B"), look=(lerp(.6, .0, ease(seg(lt, .9, 1.3))), .1), wide=.9, brow=lerp(.9, -.5, seg(lt, .9, 1.3)), tilt=.12, arms=(1.2, 2.2), blink=lt - 1.6)
        O.hold(CK, .16, .1 * math.sin(lt * 9))
        HD[0].rotation_euler.y, HD[1].rotation_euler.y = lt * 14, lt * 1.6
        cam((lerp(-1.5, .6, ease(u)), lerp(-3.5, -3.9, u), lerp(.9, 1.5, u)), (.05, .1, lerp(1.08, 1.14, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def space_(k=1.):
    """The inside of the wood at night: rings like hills of light."""
    K.world((.055, .030, .10), 1.1 * k)
    K.light("AREA", (-3.4, -3.4, 3.2), 140 * k, (1, .70, .38), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 85 * k, (.30, .72, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 4, 4), 180 * k, (.80, .35, .70), 2., (0, .5, .8))


def s_seek(S, T):
    """A wall of rings, two metres high, and a spot of light that slides from year to year."""
    space_()
    E, m = O.slab(None, 1.55, .24, 26, 61., (.75, 1.15, 1.35), (PI / 2, 0, 0), wob=.05)
    SP = K.light("SPOT", (-.4, -1.6, 1.5), 300, (1, .92, .74), .05, (.75, 1.15, 1.35))
    SP.data.spot_size, SP.data.spot_blend = .24, .25
    RG = K.empty("rg", (0, 0, 0))
    K.prim("torus", "r", K.pbr("gol", (1, .66, .22), .22, 1.), RG, rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.022, major_segments=70)
    K.tube("r", [(.22, 0, -.22), (.46, -.02, -.46)], .035, K.pbr("trs", (.30, .14, .06), .3, coat=.7), RG)
    z, b = O.ziad((-1.35, -.15, 0), .5), O.burghi()

    def anim(t, lt, u):
        a = lerp(2.6, .4, ease(u))
        r = lerp(1.15, .75, u)
        p = Vector((.75 + r * math.cos(a), 1.0, 1.35 + r * math.sin(a)))
        d = p - SP.location
        SP.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        RG.location = p + Vector((0, -.10, 0))
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .54, k), -.32, lerp(1.05, 1.50, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.10, jaw=T.amp(t, "Z"), yaw=lerp(.1, .45, u), pitch=-.05, blink=lt - 1.1)
        S3.wear(z)
        place(b, 2.0, -.25, 0, -.65)
        C.act(t, 0, look=(lerp(-.7, -.2, u), .4), wide=.8, brow=-.3, nod=-.05, arms=(1.2, 1.2), blink=lt - 1.4)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.7, -4.2, u), lerp(1.0, 1.6, u)), (.15, .1, lerp(1.24, 1.28, u)), 27, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_ours(S, T):
    """He has kept it. It is on a lead."""
    space_(1.05)
    K.prim("cube", "fl", K.pbr("spf", (.10, .06, .16), .2, coat=.6), None, loc=(0, 1, -.05), scale=(9, 6, .05), size=2)
    ST, spin, y = storm(ICE, .36, 1)
    b = O.burghi()
    rd = K.pbr("ldr", (.90, .12, .05), .5, coat=.3)
    LD = K.tube("ld", [(0, 0, 0)] * 6, .014, rd, None, [1] * 6)
    CO = K.prim("torus", "co", rd, ST, loc=(0, 0, 0), rot=(PI / 2, 0, 0), major_radius=.215, minor_radius=.022, major_segments=60)
    L = K.light("POINT", (.8, -.3, 1.), 22, ICE, .3)

    def anim(t, lt, u):
        spin(t, 2.2)
        ST.location = (.80 + .06 * math.sin(lt * 3), -.02, .98 + .10 * abs(math.sin(lt * 4.5)))
        ST.rotation_euler = (0, .12 * math.sin(lt * 4.5), -.15)
        y.look(-.7, .3, 1 if math.sin(lt * 3) > .96 else 0)
        L.location = ST.location + Vector((0, -.5, .1))
        place(b, -.52, -.10, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, -.1), wide=.8, brow=.6, tilt=.14, arms=(1.2, 1.6), blink=lt - .6)
        bpy.context.view_layer.update()
        p = max((bpy.data.objects["b_hand.%d" % s].matrix_world.translation for s in (1, -1)), key=lambda v: v.x).copy()
        q = ST.location + Vector((-.20, -.02, 0))
        for i, bp in enumerate(LD.data.splines[0].bezier_points):
            k = i / 5
            bp.co = p.lerp(q, k) - Vector((0, 0, .16 * math.sin(PI * k)))
            bp.handle_left_type = bp.handle_right_type = "AUTO"
        cam((lerp(.9, -.4, ease(u)), lerp(-3.0, -3.2, u), lerp(.8, 1.3, u)), (.12, 0, lerp(1.04, 1.10, u)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_sister(S, T):
    """The other one is golden, a head taller, and brings her own year, cut in ice."""
    space_()
    K.prim("cube", "fl", K.pbr("spf", (.10, .06, .16), .2, coat=.6), None, loc=(0, 1, -.05), scale=(9, 6, .05), size=2)
    A, spA, yA = storm(ICE, .30, 1)
    B, spB, yB = storm((1, .50, .08), .40, 2)
    ic = K.pbr("amb", (1, .56, .10), .3, coat=.8, emit=(1, .42, .05), es=.55)
    D = []
    for i, c in enumerate("993"):
        e = K.empty("d9", (0, 0, 0))
        V.digits(c, ic, 1.55, .10, .014, e, (0, 0, 0))
        D.append(e)
    z, b = O.ziad((-1.50, -.15, 0), .5), O.burghi()
    w = T.lines[11]["words"]
    tt = [T.w(11, min(len(w) - 1, i)) - T.w(11) for i in (2, 3, 4)]
    L = K.light("POINT", (1.0, -.4, 1.9), 26, (.72, .28, 1), .3)

    def anim(t, lt, u):
        spA(t, 2.2)
        spB(t, 1.7)
        k = ease(seg(lt, .1, .7))
        A.location = (.18, .35, 2.02 + .06 * math.sin(lt * 3))
        B.location = (lerp(3.2, 1.28, k), .35, 2.12 + .07 * math.sin(lt * 2.6 + 1))
        yA.look(.7, 0, 0)
        yB.look(-.6, -.1, 1 if math.sin(lt * 2.4) > .97 else 0)
        for i, e in enumerate(D):
            s = tt[i] - .1
            q = seg(lt, s, s + .30)
            e.location = (.06 + .72 * i, .05, lerp(-1.0, .06, ease(q)) + .16 * math.sin(PI * q))
            e.rotation_euler.z = .08 * math.sin(lt * 1.6 + i)
        q = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, q), -.34, lerp(1.05, 1.36, q), .1, .8), (-.36, -.32, 1.08, .1, .6)), q)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .42, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.6)
        S3.wear(z)
        place(b, 2.28, -.20, 0, -.55)
        C.act(t, 0, look=(-.4, .7), wide=1, brow=.5, nod=-.10, arms=(1.4, 1.4), blink=lt - 2.)
        cam((lerp(-1.5, .5, ease(u)), lerp(-4.0, -4.7, u), lerp(.9, 1.6, u)), (.38, .1, lerp(1.30, 1.36, u)), 26.5, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_stamp(S, T):
    """BANG. A blue ring, still wet."""
    K.world((.55, .26, .12), .9)
    K.light("AREA", (-3.4, -3.4, 3.4), 150, (1, .78, .48), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 90, (.40, .72, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 4, 4), 200, (1, .50, .18), 2., (0, .5, .8))
    K.prim("cube", "fl", K.pbr("dkt2", (.30, .10, .04), .35, bump=.3, bscale=4, coat=.4), None, loc=(0, 1, -.05), scale=(9, 6, .05), size=2)
    E, m = O.slab(None, .92, .22, 16, 71., (.55, .10, .12), (0, 0, 0), wob=.05, glow=(.60, .055, ICE), es=0)
    SU = K.empty("sn", (0, 0, 0))
    a, c = K.pbr("sna", (1, .50, .05), .7, bump=.7, bscale=5, emit=(1, .36, .03), es=.8), K.pbr("snb", (1, .74, .16), .6, emit=(1, .56, .08), es=.95)
    K.prim("ico_sphere", "s", a, SU, subdivisions=6, radius=.62)
    FL = []
    for i in range(14):
        e = K.empty("fl", (0, .05, 0), SU)
        e.rotation_euler.y = 2 * PI * i / 14
        K.tube("f", [(0, 0, .56), (.05, 0, .74), (-.02, 0, .88), (.05, 0, 1.02)], .085, c, e, [1.3, .9, .5, .06])
        FL.append((e, i))
    y = Eyes(SU, (0, -.58, .12), .14, 1.12, (.95, .42, .04))
    K.tube("s", [(-.20, -.60, -.20), (0, -.63, -.27), (.20, -.60, -.20)], .028, K.pbr("mst7", (.50, .13, .02), .8), SU)
    SP = K.empty("sp", (0, 0, 0))                                                        # the stamp
    gn = K.pbr("smp", (.02, .16, .12), .3, coat=.7)                                      # a wide block with a bridge handle; the sun holds it with both hands
    V.lathe("t", [(0, 0), (.60, 0), (.61, .05), (.60, .13), (.57, .16), (0, .17)], gn, SP, n=70)
    for q_ in (-1, 1):
        K.prim("cube", "t", K.pbr("smb", (.85, .60, .22), .25, metal=1), SP, loc=(.34 * q_, 0, .27), scale=(.035, .045, .12), bevel=.01, size=2)
        K.tube("t", [(.22 * q_, .0, .40), (.52 * q_, .06, .52), (.66 * q_, .25, .85), (.44 * q_, .45, 1.10)], .055, c, SP)
        K.prim("uv_sphere", "t", a, SP, loc=(.20 * q_, -.01, .41), scale=(.10, .085, .085))
    K.prim("cube", "t", gn, SP, loc=(0, 0, .40), scale=(.40, .045, .035), bevel=.02, size=2)
    K.prim("torus", "t", K.pbr("inkb", ICE, .1, coat=1., emit=ICE, es=1.0), SP, loc=(0, 0, .0), major_radius=.55, minor_radius=.035, major_segments=90)
    b = O.burghi()
    q = random.Random(3)
    DR = [(K.prim("ico_sphere", "d", K.pbr("inkb", ICE, .1, coat=1., emit=ICE, es=1.0), None, subdivisions=3, radius=q.uniform(.015, .04)), [q.uniform(-1, 1) for _ in range(2)] + [q.random()]) for _ in range(40)]
    h0 = max(.55, T.w(12, 1) - T.w(12) + .15)

    def anim(t, lt, u):
        g = lt - h0
        k = seg(lt, h0 - .30, h0) ** 3
        zz = lerp(1.35, .24, k) if g < 0 else .24 + 1.25 * ease(seg(g, .30, .75))
        SP.location = (.55, .10, zz)
        SP.rotation_euler = (0, 0 if g < .3 else -.12 * ease(seg(g, .3, .75)), 0)
        SU.location = (.55 + (0 if g < .3 else .15 * ease(seg(g, .3, .75))), .55, zz + 1.28)
        SU.rotation_euler.y = .08 * math.sin(lt * 5)
        y.look(-.2, -.7, 0)
        for e, i in FL:
            e.scale = (1, 1, 1 + .16 * math.sin(lt * 6 + i * 2.1))
        O.ring_glow(m, 0 if g < 0 else 1.5 + .8 * math.exp(-g * 2))
        for o, r in DR:
            o.hide_render = g < 0 or g > .8
            a_ = r[2] * 6.283
            o.location = (.55 + (.58 + 1.6 * max(0, g)) * math.cos(a_), .10 + (.58 + 1.6 * max(0, g)) * math.sin(a_), max(.02, .25 + (1.6 + r[0]) * max(0, g) - 4.9 * max(0, g) ** 2))
        place(b, -.98, -.20, .22 * math.exp(-max(0, g) * 4) * abs(math.sin(g * 9)) * (g > 0), .55)
        C.act(t, T.amp(t, "B"), look=(.6, lerp(.4, -.3, seg(g, 0, .5))), wide=1, brow=-.5 if g < .2 else .8, tilt=.10, arms=(2.2, 2.2) if g > 0 else (1.2, 1.2), blink=9)
        sh = .05 * math.exp(-max(0, g) * 6) * math.sin(lt * 60) * (g > 0)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.7, -4.0, u), lerp(1.5, 2.1, u) + sh), (.0, .1, lerp(1.34, 1.42, u) + sh), 23.5, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_count(S, T):
    """They stand on the stamped ring. From here to the bark, every step is a year."""
    K.world((.10, .20, .30), 1.0)
    K.light("SUN", (-5, -3, 6), 2.2, (1, .80, .52), .05, (0, 0, 0))
    K.light("AREA", (3.6, -2.6, 2.8), 85, (.35, .72, 1), 1.5, (0, 0, 1))
    K.light("AREA", (0, 6, 4), 220, (1, .55, .28), 2., (0, 2, .3))
    E, m = O.slab(None, 9., .5, 13, 81., (0, 5.6, -.50), (0, 0, 0), wob=.03, glow=(5.55, .085, ICE), es=1.6)
    DG = K.empty("dg", (1.45, .55, .02))
    V.digits("993", K.pbr("amb", (1, .56, .10), .3, coat=.8, emit=(1, .42, .05), es=.55), 1.25, .08, .012, DG, (0, 0, 0))
    q = random.Random(4)
    MO = [(K.prim("ico_sphere", "mo", K.pbr("mote", (1, .8, .4), .4, emit=(1, .66, .25), es=1.6), None, subdivisions=2, radius=q.uniform(.010, .025)), [q.random() for _ in range(4)]) for _ in range(60)]
    z, b = O.ziad((-.62, .0, .02), .2), O.burghi()
    n = len(T.lines[13]["words"])
    a = T.w(13, n - 1) - T.w(13)

    def anim(t, lt, u):
        for o, r in MO:
            o.location = (lerp(-3, 3, r[0]) + .2 * math.sin(lt + r[1] * 9), lerp(-1, 5, r[1]), .2 + 2.4 * ((r[2] + .06 * lt) % 1))
        O.ring_glow(m, 1.5 + .3 * math.sin(lt * 5))
        DG.rotation_euler.z = .10 * math.sin(lt * 1.4)
        k = ease(seg(lt, .1, .5))
        g = ease(seg(lt, a - .2, a + .2))                                                # he points along the road
        hands(z, HANG, ((lerp(.36, .52, k), lerp(-.32, -.48, g), lerp(1.05, lerp(1.24, 1.14, g), k), .1, lerp(.8, .4, g)), (lerp(-.36, -.44, k), -.34, lerp(1.08, 1.12, k), .1, .8)), k)
        K.face(z, brows=lerp(.4, .8, g), lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.3, -.05, g), blink=lt - 1.5)
        S3.wear(z)
        s = abs(math.sin(lt * 7)) * g
        place(b, .28, -.25, .02 + .14 * s, lerp(-.6, -.1, g))
        C.act(t, 0, look=(lerp(-.5, 0, g), .1), wide=.6, brow=.9, tilt=.08, arms=(1.2 + 1.0 * g, 1.2 + 1.0 * g), blink=lt - 1.)
        cam((lerp(-1.9, .7, ease(u)), lerp(-3.6, -4.6, u), lerp(1.9, 1.5, u)), (.10, .1, lerp(1.0, 1.10, u)), 27, roll=lerp(-.07, .04, u))
        return {}
    return anim
