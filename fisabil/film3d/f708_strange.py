"""FILM 7, scene 8: the ring that is not like its sisters. A cedar in Japan, a scientist with a chisel, and a jump that every tree in the world wrote down.

Lines: 0 B Ziad! this ring is not like its sisters! | 1 Z the year seven hundred and seventy-four. this is our night! | 2 Z a scientist from Japan, Fusa Miyake, opened the wood of a cedar | 3 B and what did she find? | 4 Z heavy carbon. it jumped all at once! | 5 B how far? | 6 Z twenty times more than usual! |
7 B maybe its dinner was off | 8 Z and in Germany? and in Russia? and in America? | 9 B there too?! | 10 Z all the trees. in the very same year | 11 B the whole world... ate the same meal!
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
    from f703_rings import Snow
    from f704_drillme import trunk
    from f705_chain import Eyes
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(2, 2, "Miyake et al., Nature 2012"), (4, 4, "Miyake et al., Nature 2012"), (6, 6, "Miyake et al., Nature 2012"), (8, 8, "B\u00fcntgen et al., 2018"), (10, 10, "B\u00fcntgen et al., 2018")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_odd)), dict(t0=w(1) - .3, f=live(s_night)), dict(t0=w(2) - .3, f=live(s_open)), dict(t0=w(3) - .3, f=live(s_drawer)), dict(t0=w(4) - .3, f=live(s_jump)), dict(t0=w(5) - .3, f=live(s_how)),
            dict(t0=w(6) - .3, f=live(s_twenty)), dict(t0=w(7) - .3, f=live(s_food)), dict(t0=w(8) - .3, f=live(s_domes)), dict(t0=w(9) - .3, f=live(s_there)), dict(t0=w(10) - .3, f=live(s_all)), dict(t0=w(11) - .3, f=live(s_meal))]


ICE = (.10, .75, 1)


def lantern(loc=(0, 0, 0), s=1., col=(1, .42, .10), par=None, txt=None, es=1.1):
    """A paper lantern (with a digit if asked)."""
    E = K.empty("ln", loc, par)
    E.scale = (s,) * 3
    pa = K.pbr("lnp%.2f" % col[1], (1, .80, .55), .8, emit=col, es=es)
    v, N_, M = [], 40, 48
    for j in range(M + 1):
        z = lerp(-.24, .24, j / M)
        r = .20 * math.sqrt(max(.18, 1 - (z / .27) ** 2)) + .006 * math.sin(j * PI / 2.)
        v += [(r * math.cos(2 * PI * i / N_), r * math.sin(2 * PI * i / N_), z) for i in range(N_)]
    K.mesh("l", v, [(j * N_ + i, j * N_ + (i + 1) % N_, (j + 1) * N_ + (i + 1) % N_, (j + 1) * N_ + i) for j in range(M) for i in range(N_)], pa, E)
    bk = K.pbr("lnk", (.03, .015, .01), .4, coat=.5)
    for z in (-.245, .245):
        K.prim("cylinder", "l", bk, E, loc=(0, 0, z), radius=.105, depth=.035, vertices=36, bevel=.008)
    if txt:
        V.digits(txt, K.pbr("lnt", (.05, .01, .01), .6), .34, .012, .003, E, (0, -.215, -.125))
    return E


def mist(n=9, seed=1, y=(1.5, 9), z=.35, col=(.35, .62, .70)):
    """Layers of slow fog between the trunks: soft flat discs."""
    q = random.Random(seed)
    m = K.pbr("mst", col, 1., sss=.3, alpha=.13, emit=col, es=.12)
    M = []
    for i in range(n):
        o = K.prim("uv_sphere", "ms", m, None, loc=(q.uniform(-6, 6), lerp(y[0], y[1], i / n), z + q.uniform(-.1, .5)), scale=(q.uniform(2.5, 4.5), .7, q.uniform(.22, .42)), segments=50, ring_count=30)
        o.visible_shadow = False
        M.append((o, o.location.x, q.uniform(0, 6)))
    return M


def drift(M, t):
    for o, x, p in M:
        o.location.x = x + .5 * math.sin(t * .25 + p)


def cedars(seed=1, k=1., n=22, r0=3.4, lan=5):
    """A cedar forest in Japan at night: straight giants, fog, lanterns on ropes."""
    K.world((.015, .070, .095), 1.2 * k)
    K.light("SUN", (-4, 6, 7), 1.3 * k, (.45, .82, 1), .03, (0, 0, 0))
    K.light("AREA", (-3.4, -3.4, 3.0), 105 * k, (1, .62, .30), 1.1, (0, 0, 1))
    K.light("AREA", (3.6, -2.6, 2.8), 85 * k, (.30, .80, .95), 1.4, (0, 0, 1))
    K.light("AREA", (0, 5, 5), 260 * k, (.25, .85, .90), 2.2, (0, 1, .5))
    h = O.ground(seed, 3.5, col=(.04, .11, .06), col2=(.07, .17, .06), amp=.7)
    q = random.Random(int(seed * 13))
    bk = O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.)
    lf = [K.pbr("cdl%d" % i, c, .9, bump=.6, bscale=16, sss=.1) for i, c in enumerate(((.03, .15, .09), (.05, .21, .11)))]
    for i in range(n):
        a = q.uniform(.05, .95) * PI
        r = r0 + (i / n) ** .8 * 12
        x, y, rr = r * 1.2 * math.cos(a), r * math.sin(a), q.uniform(.24, .46)
        z = h(x, y)
        K.tube("cd", [(x, y, z - .3), (x + .02, y, z + .5), (x, y, z + 4), (x, y, z + 11)], rr, bk, None, [1.7, 1.05, .9, .45])
        for j in range(7):
            K.prim("cone", "cd", lf[(i + j) % 2], None, loc=(x + q.uniform(-.1, .1), y, z + 4.3 + 1.0 * j), rot=(q.uniform(-.1, .1), q.uniform(-.1, .1), q.uniform(0, 6)), radius1=1.75 - .17 * j, radius2=.15, depth=1.35, vertices=14)
    LN = []
    for i in range(lan):
        x, y = lerp(-3.2, 3.2, i / max(1, lan - 1)), 1.9 + .6 * (i % 2)
        LN.append((lantern((x, y, 2.35 - .22 * math.sin(PI * i / max(1, lan - 1))), 1.05), i))
    K.tube("rp", [(-4.2, 2.1, 2.95), (0, 2.1, 2.42), (4.2, 2.1, 2.95)], .010, K.pbr("rop", (.75, .60, .40), .9))
    return h, LN, mist(9, int(seed * 3))


def sway(LN, t):
    for E, i in LN:
        E.rotation_euler = (.05 * math.sin(t * 1.6 + i), .08 * math.sin(t * 1.3 + i * 1.7), 0)


def s_odd(S, T):
    """One ring in the wood is blue. The other thousand pretend not to notice."""
    h, LN, M = cedars(1.)
    E, m = O.slab(None, 1.35, .26, 22, 21., (.62, .95, 1.28), (PI / 2, 0, 0), wob=.05, glow=(.86, .040, ICE), es=0)
    b = O.burghi()
    L = lantern((0, 0, 0), .62)
    P = K.light("POINT", (0, 0, 0), 16, (1, .60, .25), .1)

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        k = ease(seg(lt, .7, 1.1))
        O.ring_glow(m, 1.3 * k * (.85 + .15 * math.sin(lt * 7)))
        place(b, -.62, -.10, .06 * abs(math.sin(lt * 7)) * k, lerp(1.1, .25, k) + .06 * math.sin(lt * 5))
        C.act(t, T.amp(t, "B"), look=(lerp(.6, -.2, k), .1), wide=lerp(.4, 1, k), brow=lerp(-.3, -.8, k), tilt=.10 * math.sin(lt * 5), arms=(1.9, 1.1), blink=lt - .4)
        O.hold(L, -.16, .10 * math.sin(lt * 6))
        P.location = L.location + Vector((0, -.25, 0))
        cam((lerp(-1.7, .7, ease(u)), lerp(-3.2, -4.0, u), lerp(.75, 1.45, u)), (.05, .1, lerp(1.15, 1.22, u)), 27, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_night(S, T):
    """Three lanterns climb out of the fog and hang a year in the sky: 774."""
    h, LN, M = cedars(2., lan=0)
    D = [lantern((0, 0, 0), 2.5, txt=c) for c in "774"]
    q = random.Random(4)
    SM = [(lantern((0, 0, 0), q.uniform(.30, .55)), [q.random() for _ in range(4)]) for _ in range(20)]
    z, b = O.ziad((-1.55, -.35, 0), .5), O.burghi()
    w = T.lines[1]["words"]
    tt = [T.w(1, min(len(w) - 1, i)) - T.w(1) for i in (1, 2, 3)]

    def anim(t, lt, u):
        drift(M, t)
        for i, E in enumerate(D):
            k = ease(seg(lt, tt[i] - .1, tt[i] + .7))
            E.location = (.62 + 1.12 * (i - 1), .85, lerp(-.8, 1.72 + .05 * math.sin(lt * 1.6 + i), k))
            E.rotation_euler = (0, .06 * math.sin(lt * 1.8 + i * 2), .10 * math.sin(lt * 1.2 + i))
        for E, r in SM:
            k = (lt * .10 * (.6 + r[0]) + r[1]) % 1
            E.location = (lerp(-5, 5, r[2]) + .3 * math.sin(lt + r[0] * 9), 2.2 + 4 * r[3], .3 + 6.5 * k)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, k), -.34, lerp(1.05, 1.42, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(.0, .45, .5 + .5 * math.sin(lt * 1.3)), pitch=-.06, blink=lt - 1.7)
        S3.wear(z)
        place(b, 2.35, -.25, 0, -.65)
        C.act(t, 0, look=(-.4, .7), wide=1, brow=.4, tilt=.10, nod=-.12, arms=(1.2, 1.2), blink=lt - 2.1)
        cam((lerp(1.6, -.4, ease(u)), lerp(-4.0, -4.8, u), lerp(.6, 1.2, u)), (.25, 0, lerp(1.45, 1.42, u)), 26, roll=lerp(.08, -.04, u))
        return {}
    return anim


def halves(loc, r=.62):
    """A piece of cedar that opens like a book; in the crack, blue light. Returns (E, left, right, material, light)."""
    E = K.empty("hv", loc)
    out = []
    m = O.rings("hvr", 9., seed=5., wob=.04, glow=(.66, .035, ICE), es=0, bump=.4)
    bk = O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.)
    for s in (-1, 1):
        H = K.empty("hh", (0, 0, 0), E)
        N_, v = 48, []
        for z in (-.12, .12):
            v += [(s * r * math.sin(PI * i / N_), -r * math.cos(PI * i / N_), z) for i in range(N_ + 1)]
        n = N_ + 1
        o = K.mesh("h", v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1)), (0, n, 2 * n - 1, n - 1)] + [(i, i + 1, n + i + 1, n + i) for i in range(N_)], m, H, smooth=False)
        o.data.materials.append(bk)
        for p in list(o.data.polygons)[3:]:
            p.material_index = 1
        out.append(H)
    L = K.light("AREA", (loc[0], loc[1] - .1, loc[2] + .1), 0, ICE, .5, (loc[0], loc[1] - .2, loc[2] + 2))
    return E, out[0], out[1], m, L


def bench(x=0., y=-.2, w=1.35):
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    K.prim("cube", "bn", wd, None, loc=(x, y, .68), scale=(w, .46, .05), bevel=.02, size=2)
    for s in (-1, 1):
        K.prim("cube", "bn", wd, None, loc=(x + s * (w - .2), y, .32), scale=(.07, .36, .32), bevel=.02, size=2)


def s_open(S, T):
    """Tap, tap with a chisel; the cedar opens like a book that waited for her."""
    h, LN, M = cedars(3.)
    bench(.30, -.25)
    E, A, B, m, L = halves((.32, -.28, .86))
    F = O.person("cedar", (.32, .42, 0), 0, 1.12)
    st, wd = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("axw", (.62, .34, .12), .6)
    CH, HM = K.empty("chs", (0, 0, 0)), K.empty("hmr", (0, 0, 0))
    K.prim("cube", "c", st, CH, loc=(0, 0, -.13), scale=(.030, .010, .10), bevel=.004, size=2)
    K.prim("cylinder", "c", wd, CH, loc=(0, 0, .05), radius=.028, depth=.17, vertices=24, bevel=.008)
    K.prim("cylinder", "h", wd, HM, loc=(0, 0, 0), radius=.022, depth=.34, vertices=20)
    K.prim("cylinder", "h", wd, HM, loc=(0, 0, .18), rot=(0, PI / 2, 0), radius=.07, depth=.18, vertices=36, bevel=.015)
    z = O.ziad((-1.28, .0, 0), .55)
    n = len(T.lines[2]["words"])
    a = T.w(2, max(1, n - 4)) - T.w(2) + .4

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        o = ease(seg(lt, a, a + .6))
        A.location.x, B.location.x = -.07 * o, .07 * o
        A.rotation_euler.y, B.rotation_euler.y = .55 * o, -.55 * o
        A.location.z = B.location.z = .10 * o
        O.ring_glow(m, 1.2 * o)
        L.data.energy = 34 * o
        p = (lt * 1.9) % 1
        hit = (math.exp(-((p - .5) * 9) ** 2)) * (lt < a)
        CH.location, CH.rotation_euler = (.32 + .40 * o, -.60 + .1 * o, 1.13 - .02 * hit), (.2, .5 * o, 0)
        HM.location, HM.rotation_euler = (.50 + .3 * o, -.52, 1.42 - .13 * hit), (0, -.75 + .6 * hit, 0)
        F.pose(t, look=(0, -.6), wide=.1 + .8 * o, brow=.4, nod=.10 - .06 * o, tilt=.05 * math.sin(lt * 2), lean=.06, a=(.20 + .26 * o, -.80, (1.42 - .13 * hit) / 1.12 - .02), b=(-.02 + -.34 * o, -.84, 1.02), blink=lt - 1.2)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .52, k), -.40, lerp(1.05, 1.26, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.1, -.35, ease(u)), blink=lt - 1.8)
        S3.wear(z)
        cam((lerp(1.8, -.4, ease(u)), lerp(-3.2, -3.9, u), lerp(1.9, 1.55, u)), (-.12, 0, lerp(1.10, 1.14, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_drawer(S, T):
    """He puts his whole head between the two halves. The halves glow through his ears."""
    h, LN, M = cedars(4.)
    bench(0, -.15, 1.2)
    E, A, B, m, L = halves((0, -.22, .95), .70)
    b = O.burghi()

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        O.ring_glow(m, 1.2)
        L.data.energy = 40 * (.85 + .15 * math.sin(lt * 9))
        o = .75 + .08 * math.sin(lt * 5)
        A.location.x, B.location.x = -.16, .16
        A.rotation_euler.y, B.rotation_euler.y = o, -o
        A.location.z = B.location.z = .14
        k = ease(seg(lt, .0, .35))
        place(b, 0, .55, lerp(-.35, .02, k), .10 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 3), -.7), wide=1, brow=.5, tilt=.14 * math.sin(lt * 3), nod=.16, arms=(1.7, 1.7), blink=lt - 1.1)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.7, -2.5, u), lerp(1.95, 1.55, u)), (0, 0, lerp(1.10, 1.18, u)), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def atom(r, col, es=0., eyes=True, par=None, seed=1, n=13):
    """A nucleus: a bunch of marbles with a face."""
    E = K.empty("at", (0, 0, 0), par)
    q = random.Random(seed)
    m = [K.pbr("am%.2f%d" % (col[0], i), tuple(min(1, c * k) for c in col), .22, coat=.8, emit=col, es=es * k) for i, k in enumerate((1, .62))]
    for i in range(n):
        z = 1 - 2 * (i + .5) / n
        a = i * 2.399963
        c = math.sqrt(1 - z * z)
        K.prim("ico_sphere", "a", m[i % 2], E, loc=(.60 * r * c * math.cos(a), .60 * r * c * math.sin(a), .60 * r * z), subdivisions=4, radius=r * .46)
    y = Eyes(E, (0, -r * .98, r * .12), r * .24, 1.1, tuple(c * .7 for c in col)) if eyes else None
    return E, y


def s_jump(S, T):
    """The light ones play on the seesaw. Then the heavy one arrives."""
    h, LN, M = cedars(5.)
    B_ = K.empty("bd", (.35, -.10, .42))
    K.prim("cube", "s", K.pbr("ssw", (.92, .16, .06), .4, coat=.5), B_, scale=(1.55, .26, .035), bevel=.02, size=2)
    K.prim("cone", "s", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(.35, -.10, .19), radius1=.26, radius2=.05, depth=.38, vertices=40)
    S_ = [atom(.17, (1, .62, .16), .10, True, None, i, 12) for i in range(4)]
    Hv, hy = atom(.40, ICE, .75, True, None, 9, 14)
    z = O.ziad((-1.75, .15, 0), .6)
    a = T.w(4, max(0, len(T.lines[4]["words"]) - 2)) - T.w(4) + .1

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        g = lt - a
        hit = g > 0
        tl = lerp(.06 * math.sin(lt * 4), .27, ease(seg(g, 0, .10))) if hit else .06 * math.sin(lt * 4)
        B_.rotation_euler.y = tl
        zz = lerp(4.2, .42 + .40, seg(lt, a - .45, a) ** 2)
        x = 1.35
        zz = zz if not hit else .42 - math.sin(tl) * 1.35 + .30 + .28 * abs(math.sin(g * 6)) * math.exp(-g * 2)
        Hv.location = (.35 + x - .15, -.10, zz)
        sq = .22 * math.exp(-max(0, g) * 6) * hit
        Hv.scale = (1 + sq, 1 + sq, 1 - sq)
        hy.look(-.5, .1, .06)
        for i, (E, y) in enumerate(S_):
            x0 = -1.15 + .36 * i
            if not hit:
                E.location = (.35 + x0 - .3, -.10, .62 + .06 * abs(math.sin(lt * 5 + i)) - math.sin(tl) * x0)
            else:
                E.location = (.35 + x0 - .3 - .25 * g, -.10 + .15 * i * g, max(.17, .65 + (5.8 - .5 * i) * g - 4.6 * g * g))
                E.rotation_euler = (0, -4 * g, 0)
            y.look(.5, .6 * (not hit), .05)
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .54, k), -.38, lerp(1.05, 1.32, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=lerp(.3, 1, hit), lids=.04, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .3, ease(seg(lt, a - .3, a))), blink=lt - .8)
        S3.wear(z)
        sh = .03 * math.exp(-max(0, g) * 6) * math.sin(lt * 60) * hit
        cam((lerp(-1.4, .9, ease(u)), lerp(-3.7, -4.4, u), lerp(.8, 1.4, u) + sh), (-.05, 0, lerp(1.05, 1.18, u) + sh), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_how(S, T):
    """A tape measure, a small robot, and a mark that is too low."""
    h, LN, M = cedars(6.)
    b = O.burghi()
    ye, bk, rd = K.pbr("tpy", (1, .72, .05), .35, coat=.6), K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("rdk", (.90, .03, .03), .5, emit=(1, .05, .03), es=.5)
    TP = K.prim("cube", "tp", ye, None, loc=(.62, -.12, 1.6), scale=(.085, .008, 1.6), size=2)
    for i in range(32):
        K.prim("cube", "tk", bk if i % 5 else rd, None, loc=(.58 if i % 5 else .60, -.130, .1 * i), scale=(.035 if i % 5 else .062, .002, .006), size=2)
    BX = K.empty("bx", (0, 0, 0))
    K.prim("cylinder", "b", K.pbr("tlp", (.02, .42, .42), .3, coat=.7), BX, rot=(PI / 2, 0, 0), radius=.15, depth=.14, vertices=40, bevel=.03)
    K.prim("cylinder", "b", ye, BX, loc=(0, -.075, 0), rot=(PI / 2, 0, 0), radius=.07, depth=.02, vertices=30)

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        k = ease(seg(lt, .0, .6))
        TP.location.z, TP.scale.z = 1.6 - 1.6 * (1 - k), 1.6 * k + .01
        place(b, -.10, -.10, .10 * abs(math.sin(lt * 6)), .55)
        C.act(t, T.amp(t, "B"), look=(.4, .9), wide=1, brow=.4, tilt=.12, nod=-.16, arms=(2.5, 1.2), blink=lt - .7)
        BX.location = (.62, -.16, .14)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.9, -2.7, u), lerp(.35, .55, u)), (.12, 0, lerp(1.15, 1.32, u)), 27, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_twenty(S, T):
    """One block: a normal year. Twenty blocks: 774. The camera needs a moment to get to the top."""
    h, LN, M = cedars(7., lan=0)
    am, bl = K.pbr("bka", (1, .52, .10), .3, coat=.8, emit=(1, .40, .06), es=.15), K.pbr("bkb", (.06, .55, .90), .2, coat=1., emit=ICE, es=.55)
    hh = .30
    K.prim("cube", "o", am, None, loc=(-.75, -.05, hh / 2), scale=(.30, .22, hh / 2 - .012), bevel=.03, size=2)
    BL = [K.prim("cube", "o", bl, None, loc=(.35, -.05, hh * (i + .5)), scale=(.30, .22, hh / 2 - .012), bevel=.03, size=2) for i in range(20)]
    z, b = O.ziad((-1.45, .05, 0), .55), O.burghi()
    e = T.we(6) - T.w(6)

    def anim(t, lt, u):
        drift(M, t)
        for i, o in enumerate(BL):
            s = lerp(.15, max(.8, e - .1), i / 19)
            k = seg(lt, s - .14, s)
            o.hide_render = k <= 0
            o.location.z = hh * (i + .5) + 1.2 * (1 - k) ** 2
            o.rotation_euler.z = .03 * math.sin(i * 2.1) + .02 * math.sin(lt * 5 + i * .3) * i / 20
        k = ease(seg(lt, .05, .4))
        hands(z, HANG, ((lerp(.36, .50, k), -.32, lerp(1.05, 1.45, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.8, lids=.02, jaw=T.amp(t, "Z"), yaw=.35, pitch=lerp(0, -.3, ease(u)), blink=9)
        S3.wear(z)
        place(b, 1.15, -.15, 0, -.45)
        C.act(t, 0, look=(-.4, lerp(0, .95, ease(u))), wide=1, brow=-.5, nod=lerp(0, -.22, ease(u)), arms=(1.6, 1.6), blink=9)
        q = ease(seg(u, .10, .95))
        cam((lerp(.4, -1.9, q), lerp(-3.2, -6.2, q), lerp(.9, 1.0, q)), (lerp(-.10, .0, q), 0, lerp(.95, 2.75, q)), lerp(27, 24, q), roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_food(S, T):
    """Dinner of the cedar, as reconstructed by the robot. He smells it so that you do not have to."""
    h, LN, M = cedars(8.)
    E, ey, m = trunk((.85, .75, 0), .55, 6., 5., True)
    gr = O.bark("brkg", (.26, .30, .10), (.36, .40, .14), 3.)
    for o in E.children:
        if o.name.startswith("bt"):
            o.material_slots[0].material = gr
    BW = K.empty("bw", (0, 0, 0))
    V.lathe("b", [(.10, 0), (.12, .02), (.24, .14), (.26, .20), (.245, .20), (.10, .05), (0, .05)], K.pbr("bwl", (.75, .05, .04), .15, coat=1.), BW, n=60)
    K.prim("cylinder", "b", K.pbr("sup", (.35, .50, .05), .1, coat=1., emit=(.4, .7, .02), es=.25), BW, loc=(0, 0, .165), radius=.235, depth=.01, vertices=50)
    q = random.Random(3)
    nd = K.pbr("ndl", (1, .82, .40), .5, sss=.3)
    for i in range(9):
        a = q.uniform(0, 6)
        K.tube("b", [(.16 * math.cos(a + j * .9) * (1 - .06 * j), .16 * math.sin(a + j * .9) * (1 - .06 * j), .178 + .006 * math.sin(j * 2)) for j in range(7)], .012, nd, BW)
    K.prim("cylinder", "b", K.pbr("nrt", (.98, .95, .94), .5), BW, loc=(.08, -.06, .185), radius=.06, depth=.015, vertices=14)
    gs = K.pbr("fmg", (.45, .85, .10), .9, sss=.4, alpha=.5, emit=(.4, .8, .05), es=.25)
    GS = [K.prim("ico_sphere", "g", gs, None, subdivisions=3, radius=.09) for _ in range(12)]
    TH = K.empty("th", (.93, .15, 1.13))
    TH.rotation_euler = (.30, 1.0, 0)
    K.prim("cube", "t", K.pbr("thg", (.93, .84, .62), .35, coat=.6), TH, loc=(0, 0, .27), scale=(.075, .014, .19), bevel=.03, size=2)   # a wide wall thermometer with marks: a thin white stick reads as a cigarette
    rd = K.pbr("rdk", (.85, .05, .03), .4, coat=.6)
    K.prim("cube", "t", rd, TH, loc=(0, -.018, .25), scale=(.013, .006, .13), size=2)
    K.prim("uv_sphere", "t", rd, TH, loc=(0, -.015, .12), scale=(.036, .02, .036))
    for j in range(6):
        K.prim("cube", "t", K.pbr("tkk", (.05, .10, .10), .6), TH, loc=(.045, -.017, .19 + .045 * j), scale=(.018, .004, .004), size=2)
    b = O.burghi()

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        for p, l, s in ey:
            l.scale, l.location.z = (.145, .115, .13), 1.675 + .01 * math.sin(lt * 3)
        m.scale = (.10, .05, .06)
        E.rotation_euler.y = .02 * math.sin(lt * 2.5)
        k = ease(seg(lt, .3, .7))
        place(b, -.55, -.25, 0, .45)
        C.act(t, T.amp(t, "B"), look=(.2, -.6 + .5 * k), wide=.2 * (1 - k), brow=lerp(.4, -1, k), tilt=lerp(.05, -.22, k), nod=lerp(.10, -.10, k), arms=(1.45, 1.75 if k > .3 else 1.0), blink=lt - .55)
        O.hold(BW, -.02, .0, 1)
        for i, o in enumerate(GS):
            a = (lt * .5 + i / 12) % 1
            o.location = BW.location + Vector((.14 * math.sin(a * 7 + i), .05 * math.cos(i), .22 + .95 * a))
            o.scale = (.3 + 1.1 * math.sin(PI * a),) * 3
        cam((lerp(1.0, -.4, ease(u)), lerp(-3.0, -3.3, u), lerp(1.7, 1.25, u)), (.12, 0, lerp(1.18, 1.22, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def dome(loc, kind, s=1.):
    """A glass dome with a piece of the world: an oak on a German hill, a larch in the snow of Russia, an old pine in the American desert."""
    E = K.empty("dm", loc)
    E.scale = (s,) * 3
    K.prim("cylinder", "d", K.pbr("trs", (.30, .14, .06), .3, coat=.7), E, loc=(0, 0, .05), radius=.60, depth=.10, vertices=80, bevel=.02)
    K.prim("torus", "d", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, 0, .11), major_radius=.57, minor_radius=.018, major_segments=80)
    g = K.prim("uv_sphere", "d", K.pbr("dmg", (.80, .94, 1), .02, coat=1., alpha=.10), E, loc=(0, 0, .42), scale=(.56, .56, .62), segments=80, ring_count=50)
    g.visible_shadow = False
    col = dict(oak=(.18, .38, .06), larch=(.90, .95, 1), pine=(.85, .42, .16))[kind]
    K.prim("uv_sphere", "d", K.pbr("dgr" + kind, col, .9, bump=.6, bscale=12), E, loc=(0, 0, .02), scale=(.50, .50, .17), segments=60, ring_count=30)
    if kind == "oak":
        t = O.tree((0, 0, 0), .24, 2, (.24, .46, .07))
        t.parent, t.location = E, (0, 0, .16)
        ho = K.pbr("hsw", (.95, .90, .80), .8)
        K.prim("cube", "d", ho, E, loc=(-.27, -.16, .22), scale=(.075, .06, .06), size=2)
        K.prim("cone", "d", K.pbr("trf", (.80, .28, .12), .9), E, loc=(-.27, -.16, .325), rot=(0, 0, PI / 4), radius1=.125, radius2=.01, depth=.11, vertices=4)
    elif kind == "larch":
        t = O.tree((0, 0, 0), .27, 5, (.86, .46, .04))                                  # round and golden: never a fir in the snow
        t.parent, t.location = E, (0, 0, .15)
        for x, y in ((-.28, -.12), (.26, -.18)):
            K.prim("ico_sphere", "d", K.pbr("snc", (.92, .96, 1), .7, sss=.4), E, loc=(x, y, .16), scale=(1.4, 1, .8), subdivisions=4, radius=.09)
    else:
        t = O.bristle((0, 0, 0), .34, 3, .5)
        if t:
            t.parent, t.location = E, (0, 0, .15)
        for x, y, r in ((-.28, -.10, .07), (.27, -.16, .09), (.18, .2, .10)):
            K.prim("ico_sphere", "d", K.pbr("rkd", (.72, .26, .09), .9, bump=.8, bscale=8), E, loc=(x, y, .18), scale=(1, .8, 1.3), subdivisions=3, radius=r)
    return E


def s_domes(S, T):
    """Three glass domes: an oak, a larch, a bristlecone. In each trunk, the same blue year."""
    K.world((.03, .08, .11), 1.1)
    K.light("AREA", (-3.4, -3.4, 3.4), 200, (1, .74, .46), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.2, 2.8), 100, (.30, .78, .95), 1.4, (0, 0, 1))
    K.light("AREA", (0, 3, 4), 230, (.25, .80, .95), 1.6, (0, 0, 1))
    K.prim("cube", "fl", K.pbr("flt2", (.05, .15, .15), .25, coat=.5), None, loc=(0, 0, -.05), scale=(14, 10, .05), size=2)
    D_ = []
    for i, k in enumerate(("oak", "larch", "pine")):
        x = -.75 + 1.38 * i
        K.prim("cylinder", "pd", K.pbr("mrb", (.86, .84, .80), .18, coat=.7, col2=(.62, .62, .64), cscale=2.5), None, loc=(x, .30 - .10 * (i == 1), .30), radius=.36, depth=.60, vertices=70, bevel=.02)
        d = dome((x, .30 - .10 * (i == 1), .60), k, 1.10)
        r = K.prim("torus", "bl", K.pbr("blr", ICE, .3, emit=ICE, es=2.4), d, loc=(0, 0, .30), major_radius=.12, minor_radius=.012, major_segments=60)
        D_.append((d, r))
    SN = Snow(26, ((.30, .96), (.0, .45), (.80, 1.55)), 4)
    z = O.ziad((-2.05, -.10, 0), .55)
    n = len(T.lines[8]["words"])
    tt = [T.w(8, min(n - 1, i)) - T.w(8) + .25 for i in (1, 3, 5)] if n >= 6 else [T.w(8, min(n - 1, i)) - T.w(8) + .25 for i in range(3)]

    def anim(t, lt, u):
        SN.move(t)
        for i, (d, r) in enumerate(D_):
            k = ease(seg(lt, tt[i] - .15, tt[i] + .2))
            d.location.z = .60 + .16 * math.sin(PI * k)
            d.rotation_euler.z = .5 * (lt - 1)
            s = 1.6 * ease(seg(lt, tt[i], tt[i] + .5))
            r.scale = (.3 + s * (1 + .12 * math.sin(lt * 6 + i)),) * 2 + (1,)
            r.hide_render = lt < tt[i]
        j = sum(lt > s - .1 for s in tt)
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .60, k), -.34, lerp(1.05, 1.24 + .05 * j, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.04, jaw=T.amp(t, "Z"), yaw=.35, blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.9, .9, ease(u)), lerp(-3.4, -3.9, u), lerp(1.5, 1.7, u)), (lerp(-.75, .30, ease(u)), .1, lerp(1.10, 1.12, u)), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_there(S, T):
    """His face, very large, through the glass of the snow dome."""
    K.world((.03, .08, .11), 1.1)
    K.light("AREA", (-3.0, -2.8, 3.0), 150, (1, .74, .46), 1.1, (0, 0, 1))
    K.light("AREA", (3.0, -2.2, 2.4), 90, (.30, .78, .95), 1.4, (0, 0, 1))
    K.light("AREA", (0, 3, 3.6), 200, (.9, .45, .20), 1.4, (0, 0, 1))
    K.prim("cube", "fl", K.pbr("flt2", (.05, .15, .15), .25, coat=.5), None, loc=(0, 0, -.05), scale=(14, 10, .05), size=2)
    d = dome((0, -.85, .52), "larch", .95)
    K.prim("cylinder", "pd", K.pbr("mrb", (.86, .84, .80), .18, coat=.7, col2=(.62, .62, .64), cscale=2.5), None, loc=(0, -.85, .26), radius=.40, depth=.52, vertices=70, bevel=.02)
    SN = Snow(34, ((-.36, .36), (-1.15, -.55), (.72, 1.45)), 4)
    b = O.burghi()

    def anim(t, lt, u):
        SN.move(t * 2)
        d.rotation_euler.z = .4 * lt
        k = ease(seg(lt, .0, .22))
        place(b, .42 * math.cos(lt * 2) * 0 + .46, lerp(.4, .05, k), lerp(-.6, .0, k), -.30)
        C.act(t, T.amp(t, "B"), look=(-.6, -.2), wide=1, brow=-.9, tilt=-.16 + .06 * math.sin(lt * 9), arms=(1.8, 1.8), blink=9)
        cam((lerp(.6, -.5, ease(u)), lerp(-3.1, -2.7, u), lerp(1.0, 1.35, u)), (.16, 0, lerp(1.12, 1.18, u)), 28, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_all(S, T):
    """Forty slabs in the dark, from forty places. He lifts his hands, and one ring lights up in all of them."""
    K.world((.02, .05, .075), 1.1)
    K.light("AREA", (-3.2, -3.4, 3.2), 150, (1, .70, .40), 1.1, (0, 0, 1))
    K.light("AREA", (3.6, -2.2, 2.6), 90, (.30, .78, .95), 1.4, (0, 0, 1))
    K.light("AREA", (0, -1, 6), 380, (1, .60, .32), 2.4, (0, 4, 1.4))
    K.prim("cube", "fl", K.pbr("flt2", (.05, .15, .15), .25, coat=.5), None, loc=(0, 3, -.05), scale=(14, 12, .05), size=2)
    q, SL = random.Random(6), []
    for r in range(5):
        for c in range(9):
            x = (c - 4) * 1.18 + .5 * (r % 2)
            E, m = O.slab(None, q.uniform(.42, .54), .10, 10, 40. + r * 9 + c, (x, 1.3 + .95 * r, .55 + .72 * r), (PI / 2 - .10, 0, q.uniform(-.1, .1)), wob=.06, glow=(q.uniform(.26, .34), .030, ICE), es=0)
            SL.append((E, m, math.hypot(x, r * .8)))
    z, b = O.ziad((0, -.25, 0), 0), O.burghi()

    def anim(t, lt, u):
        for E, m, d in SL:
            s = .45 + .11 * d
            k = ease(seg(lt, s, s + .3))
            O.ring_glow(m, 1.5 * k * (.88 + .12 * math.sin(lt * 5 + d)))
            E.rotation_euler.y = .25 * lt + d
        k = ease(seg(lt, .1, .6))
        hands(z, HANG, ((lerp(.36, .62, k), -.24, lerp(1.05, 1.62, k), .1, .8), (lerp(-.36, -.62, k), -.24, lerp(1.05, 1.62, k), .1, .8)), k)
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=.15 * math.sin(lt * 1.5), blink=lt - 1.5)
        S3.wear(z)
        place(b, 1.30, -.35, 0, lerp(-.5, PI + .4, ease(seg(lt, .8, 1.2))))
        C.act(t, 0, look=(0, .5), wide=1, brow=.4, arms=(1.1, 1.1), blink=9)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.4, -5.2, ease(u)), lerp(1.0, 2.1, u)), (0, .6, lerp(1.35, 1.55, u)), lerp(27, 25, u), roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_meal(S, T):
    """A long table under the lanterns. Every tree has a napkin. Every bowl has the same blue soup."""
    h, LN, M = cedars(9., lan=7)
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    K.prim("cube", "tb", wd, None, loc=(0, .35, .56), scale=(2.5, .38, .045), bevel=.02, size=2)
    for x in (-2.2, 0, 2.2):
        K.prim("cube", "tb", wd, None, loc=(x, .35, .26), scale=(.06, .28, .26), bevel=.02, size=2)
    TR, BW = [], []
    sp = K.pbr("sup2", ICE, .1, coat=1., emit=ICE, es=1.3)
    for i in range(5):
        x = -1.9 + .95 * i
        E, ey, m = trunk((x, 1.02, 0), .60, 3.0, 11. + i, True)
        E.scale = (.52,) * 3
        c = O.LEAF[i] if i % 2 else (.10, .34, .10)
        g = K.pbr("tpf%d" % i, c, .85, bump=.6, bscale=14)
        rq = random.Random(40 + i)                                              # a bushy head of many small tufts that covers the top of the trunk
        for j in range(46):
            zf = 1 - 1.55 * (j + .5) / 46
            an, rr = j * 2.39996, math.sqrt(max(0, 1 - zf * zf))
            K.prim("ico_sphere", "g", g, E, loc=(.74 * rr * math.cos(an), .74 * rr * math.sin(an), 2.95 + .68 * zf), subdivisions=3, radius=rq.uniform(.19, .29))
        K.prim("ico_sphere", "g", g, E, loc=(0, 0, 2.95), scale=(1, 1, .92), subdivisions=3, radius=.72)
        K.mesh("n", [(-.42, -.66, 1.0), (.42, -.66, 1.0), (.0, -.86, .42)], [(0, 1, 2)], K.pbr("cre", (.96, .88, .76), .9), E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .03
        TR.append((E, ey, m, i))
        B_ = K.empty("bw", (x, .22, .605))
        V.lathe("b", [(.07, 0), (.08, .01), (.15, .08), (.165, .12), (.155, .12), (.07, .03), (0, .03)], K.pbr("bwl", (.75, .05, .04), .15, coat=1.), B_, n=50)
        K.prim("cylinder", "b", sp, B_, loc=(0, 0, .10), radius=.150, depth=.008, vertices=50)
        K.light("POINT", (x, .10, .95), 5, ICE, .1)
    b = O.burghi()
    TW = K.empty("tw", (0, 0, 0))
    K.prim("cube", "t", K.pbr("cre", (.96, .88, .76), .9), TW, scale=(.13, .02, .17), bevel=.015, size=2)

    def anim(t, lt, u):
        sway(LN, t)
        drift(M, t)
        for E, ey, m, i in TR:
            s = math.sin(lt * 5 + i * 1.3)
            for p, l, q_ in ey:
                l.location.z = 1.78 + .02 * s
                p.location.x = .20 * q_ + .035 * math.sin(lt * 1.7 + i)
                p.location.z = 1.58
            m.scale = (.10 + .05 * abs(s), .05, .05 + .05 * abs(s))
            E.rotation_euler = (.05 * abs(s), .02 * s, 0)
        place(b, lerp(-.9, .55, ease(u)), -.55, 0, .25 * math.sin(lt * 3))
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 2), .2), wide=.8, brow=lerp(.5, -.4, u), tilt=.10 * math.sin(lt * 3), arms=(1.9 + .3 * math.sin(lt * 5), 1.45), blink=lt - 1.6)
        O.hold(TW, -.14, .1, -1)
        cam((lerp(-1.9, .5, ease(u)), lerp(-3.5, -4.6, u), lerp(1.0, 1.7, u)), (lerp(-.4, .1, u), .2, lerp(1.10, 1.20, u)), 26, roll=lerp(-.07, .04, u))
        return {}
    return anim
