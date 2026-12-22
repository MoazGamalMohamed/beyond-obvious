"""FILM 4, scene 6: a thin black line in the rock, the same line all over the world. And it is tasty.

Lines: 0 B I have evidence! found it in the wall | 1 Z that is rock. with a line in it | 2 B below the line: dinosaurs. above it: nobody | 3 Z where did you find it | 4 B in Italy, in Denmark, everywhere | 5 Z the same line? the whole world |
6 B yes. and I tasted it. strange taste | 7 Z you tasted the evidence?! | 8 B there is a metal in it, called iridium | 9 Z iridium? we hardly find it in Earth's rocks | 10 B then where do we find it | 11 Z in the rocks that fall from the sky | (all look up) 12 B Ziad... don't look up
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f402_crowd import place
    from f404_charge import globe
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_found",)
SOURCES = [(2, 2, "Berkeley Lab"), (4, 5, "Berkeley Lab"), (8, 9, "UC Berkeley"), (11, 11, "UC Berkeley")]
SKY = dict(top=(.05, .01, .16), mid=(.38, .06, .34), low=(1., .40, .16), sun=(-.6, 1, .14))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_found)), dict(t0=w(1) - .3, f=live(s_nose)), dict(t0=w(2) - .3, f=live(s_layers)), dict(t0=w(3) - .3, f=live(s_where)), dict(t0=w(4) - .3, f=live(s_slices)),
            dict(t0=w(5) - .3, f=live(s_shell)), dict(t0=w(6) - .3, f=live(s_taste)), dict(t0=w(7) - .3, f=live(s_shock)), dict(t0=w(8) - .3, f=live(s_grains)), dict(t0=w(9) - .3, f=live(s_heap)),
            dict(t0=w(10) - .3, f=live(s_ask)), dict(t0=w(11) - .3, f=live(s_fall)), dict(t0=T.we(11) + .35, f=live(s_heads)), dict(t0=w(12) - .3, f=live(s_above))]


ROCK = [((.62, .34, .16), (.44, .20, .08)), ((.78, .56, .34), (.62, .40, .22)), ((.50, .18, .12), (.36, .12, .09)), ((.86, .72, .52), (.70, .54, .36)), ((.58, .28, .18), (.44, .18, .12))]
PALE = [((.72, .74, .70), (.54, .58, .58)), ((.56, .62, .62), (.42, .50, .52)), ((.82, .82, .74), (.66, .68, .62))]


def cliff(w=6., top=4., line=1.7, seed=1, th=.055, parent=None, depth=.5, back=1.2):
    """Bedded rock, one dark line. Faces -y at y=0; every bed stands out by its own amount."""
    r = random.Random(seed)
    Z = [0.]
    while Z[-1] < line - .30:
        Z.append(min(line, Z[-1] + r.uniform(.13, .36)))
    Z[-1] = line
    k0 = len(Z) - 1
    Z.append(line + th)
    while Z[-1] < top:
        Z.append(Z[-1] + r.uniform(.12, .34))
    n = int(w * 26)
    dk = K.pbr("kpg", (.012, .010, .014), .75, bump=.8, bscale=40, col2=(.05, .04, .05), cscale=9)
    lo = [K.pbr("rk%d" % i, a, .85, bump=.8, bscale=11, col2=b, cscale=2.5) for i, (a, b) in enumerate(ROCK)]
    hi = [K.pbr("rp%d" % i, a, .85, bump=.8, bscale=11, col2=b, cscale=2.5) for i, (a, b) in enumerate(PALE)]
    E = K.empty("clf", (0, 0, 0), parent)
    bend = lambda x: .05 * math.sin(x * .8 + seed) + .02 * math.sin(x * 2.3 + seed)
    for i in range(len(Z) - 1):
        a, b, m = Z[i], Z[i + 1], 5
        o = 0. if i == k0 else r.uniform(-.09, .05)
        v, f = [], []
        rows = [(back, a), (o + .03, a + .002)] + [(o, lerp(a, b, q)) for q in (.12, .35, .65, .88)] + [(o + .03, b - .002), (back, b)]
        for y, z in rows:
            for j in range(n + 1):
                x = -w / 2 + w * j / n
                d = depth * K.fbm(x * .45 + seed, z * .25, seed * 1.7, 4) + .10 * K.fbm(x * 2.2, z * 2.6, seed, 5)
                v.append((x, y + (d if y < back else 0), z + bend(x)))
        c = n + 1
        f = [(p * c + j, p * c + j + 1, (p + 1) * c + j + 1, (p + 1) * c + j) for p in range(len(rows) - 1) for j in range(n)]
        K.mesh("bed", v, f, dk if i == k0 else (lo[i % len(lo)] if i < k0 else hi[i % len(hi)]), E, smooth=False)
    return E, bend


def bones():
    return K.pbr("bnm", (.93, .82, .60), .55, bump=.5, bscale=22, col2=(.72, .54, .32), cscale=4)


def fossil(kind, loc, s=1., par=None, rot=(0, 0, 0)):
    """Drawn in bone, lying in the rock."""
    m = bones()
    E = K.empty("fos", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    if kind == "fish":
        K.tube("f0", [(-.5 + .1 * i, 0, .03 * math.sin(i)) for i in range(10)], .022, m, E, taper=(1, .5))
        for i in range(9):
            h = .20 * math.sin(PI * (i + 1.2) / 11)
            for q in (-1, 1):
                K.tube("f1", [(-.44 + .09 * i, 0, 0), (-.40 + .09 * i, -.01, q * h)], .011, m, E, taper=(1, .3))
        K.prim("ico_sphere", "f2", m, E, loc=(-.60, 0, 0), scale=(.16, .06, .12), subdivisions=4)
        for q in (-1, 1):
            K.tube("f3", [(.42, 0, 0), (.62, 0, q * .20)], .020, m, E, taper=(1, .4))
    elif kind == "ribs":
        K.tube("r0", [(-.8, 0, .02), (-.3, 0, .16), (.3, 0, .16), (.9, 0, -.04), (1.35, 0, -.02)], .055, m, E, taper=(1, 1, .9, .6, .25))
        for i in range(8):
            x = -.55 + .15 * i
            h = .46 * math.sin(PI * (i + 1.5) / 10)
            K.tube("r1", [(x, -.01, .12), (x + .10, -.06, .10 - .5 * h), (x + .02, -.02, .10 - h)], .026, m, E, taper=(1, .8, .4))
        for x, z in ((-.62, -.55), (-.48, -.50), (.55, -.52)):
            K.tube("r2", [(x + .06, 0, 0), (x + .02, -.02, z * .5), (x, 0, z)], .04, m, E, taper=(1.1, .7, 1))
        K.tube("r3", [(-.8, 0, .02), (-1.05, 0, .14), (-1.25, 0, .12)], .05, m, E, taper=(1, .8, .7))
    elif kind == "skull":
        Q.beast("rex_head", m, E, s=.42)
    elif kind == "shell":
        for k in range(26):
            a = k * .42
            q = .04 * math.exp(a * .165)
            K.prim("uv_sphere", "s0", m, E, loc=(q * math.cos(a) * 1.25, -.01, q * math.sin(a) * 1.25), scale=(q * .42 + .008, .05, q * .42 + .008), segments=16, ring_count=10)
    return E


def rockplace(seed=61, n=26, **kw):
    h, P = Q.jungle(seed, n=n, r0=7., **SKY)
    E, b = cliff(seed=3, **kw)
    return h, P, E, b


def warm(k=1., tgt=(0, 0, 1.4)):
    return [K.light("AREA", (-4.5, -5, 4.5), 700 * k, (1, .72, .42), 2., tgt), K.light("AREA", (4, -4, 2.5), 230 * k, (.55, .40, 1), 3., tgt), K.light("AREA", (0, 5, 6), 500 * k, (1, .45, .5), 3., tgt)]


def s_found(S, T):
    """He pulls away the curtain of the jungle."""
    h, P, E, bd = rockplace(w=9, top=4.4, line=1.75)
    E.location.y = 1.3
    b = Q.burghi(True)
    fossil("ribs", (-1.5, 1.22, 1.02), .9)
    fossil("shell", (1.55, 1.18, .62), 1.2)
    fossil("skull", (2.55, 1.42, 1.02), .9, rot=(0, .25, .9))
    warm(1.0, (0, .8, 1.4))
    gm = Q.greens()
    LV = []
    r = random.Random(5)
    for i in range(26):                                                               # hanging leaves, drawn apart like a curtain
        s = -1 if i % 2 else 1
        x = s * (.10 + .26 * (i // 2))
        v, f = Q.leaf("cu", L=r.uniform(2.6, 3.4), W=.30, n=20, bend=.10, fold=.25)
        A = K.empty("cv", (x, r.uniform(-.75, -.45), 3.9))
        o = K.mesh("cl", v, f, gm[i % len(gm)] if isinstance(gm, (list, tuple)) else gm, A)
        o.rotation_euler = (PI / 2 + .02, 0, 0)
        o.scale.z = 1
        A.rotation_euler.z = r.uniform(-.3, .3)
        o.rotation_euler = (-PI / 2, 0, 0)
        LV.append((A, s, x, r.uniform(-.06, .06)))
    g = T.w(0) - .15

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, g, g + .55))
        for A, s, x, j in LV:
            A.location.x = x + s * k * 3.6
            A.rotation_euler.y = -s * (.35 * math.sin(PI * seg(lt, g, g + .7))) + j + .03 * math.sin(lt * 2 + x)
        place(b, .15, -.15, .10 * math.sin(PI * seg(lt, g + .1, g + .4)), lerp(PI, 0, ease(seg(lt, g + .3, g + .6))) if lt > g else PI)
        C.act(t, 1.1 * T.amp(t, "B"), look=(0, .1), wide=.4, brow=1, tilt=.06 * math.sin(lt * 4), arms=(lerp(.6, 2.0, k), lerp(.6, 2.0, k)), blink=lt - 1.9)
        cam((lerp(-.6, .5, ease(u)), lerp(-3.3, -4.6, ease(u)), lerp(1.1, 1.6, u)), (0, .4, lerp(1.2, 1.45, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_nose(S, T):
    """Ziad inspects it, very closely, along the line."""
    h, P, E, bd = rockplace(62, 14, w=7, top=3.4, line=1.52)
    E.location.y = .55
    z = Q.ziad((-.10, 0, 0), .55)
    warm(.9, (0, .3, 1.5))

    def anim(t, lt, u):
        x = lerp(-.55, .25, ease(u))
        z.location.x = x
        hands(z, ((.34, -.18, 1.48, .2, .9), (-.20, -.20, .95, .1, .3)))
        z.pose.bones["FK-Head"].rotation_euler.z = lerp(-.16, .12, u)
        K.face(z, brows=.1, lids=-.30, jaw=T.amp(t, "Z"), yaw=.25, pitch=.05, blink=lt - .6)
        cam((x + lerp(1.5, .9, ease(u)), lerp(-1.35, -1.75, u), lerp(1.62, 1.50, u)), (x + .12, .10, 1.53), 30, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_layers(S, T):
    """Down here a party of bones. Then the line. Then not even a tail."""
    h, P, E, bd = rockplace(63, 8, w=8, top=7.2, line=3.0, depth=.35)
    r = random.Random(3)
    for k, x, z, s, a in (("ribs", -.9, .95, .95, -.1), ("skull", 1.15, .75, .85, .2), ("ribs", 1.3, 2.05, .7, .15), ("shell", -.2, 1.75, 1.0, 0), ("fish", -1.55, 2.0, .7, .2), ("shell", .35, .40, .8, 1.), ("fish", .25, 2.5, .6, -.12), ("skull", -1.0, 2.25, .55, -.2), ("shell", 2.2, 1.35, .9, 2.)):
        fossil(k, (x, -.02 if k != "skull" else .10, z), s, rot=(0, a, 0 if k != "skull" else .6))
    # above: one lonely beetle hole and a cobweb of cracks
    b = Q.burghi(True)
    K.light("AREA", (-3.5, -4, 5.5), 620, (1, .74, .45), 1.4, (0, 0, 3))
    K.light("AREA", (3.5, -4, 1.5), 260, (.6, .45, 1), 2.4, (0, 0, 2))
    k1 = T.w(2, 3) - T.w(2) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, k1 - .35, k1 + .75))
        z = lerp(1.25, 4.35, k) + .15 * u
        place(b, lerp(1.0, .85, u), -.75, lerp(.15, 3.35, k), -.55)
        C.act(t, T.amp(t, "B"), look=(-.5, lerp(-.3, .3, k)), wide=.5 * k, brow=lerp(.5, 1, k), yaw=.1, arms=(lerp(1.5, 2.3, k), .4), blink=lt - .7)
        bpy.data.objects["wheel"].rotation_euler.x = z * 6
        cam((lerp(-.9, .3, u), -3.3, z + .15), (.05, 0, z), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_where(S, T):
    """The prosecution is getting interested. The accused too."""
    h, P, E, bd = rockplace(64, 16, w=9, top=3.6, line=2.05)
    E.location.y = 2.2
    V = Q.Volcano(.85)
    V.R.location, V.R.rotation_euler.z = (1.35, 1.15, 0), -.15
    z = Q.ziad((-.10, 0, 0), .10)
    warm(1., (0, .3, 1.4))

    def anim(t, lt, u):
        hands(z, HANG, ((.20, -.32, 1.38, .1, .6), (-.14, -.34, 1.10, .1, .9)), ease(seg(lt, 0, .35)))
        K.face(z, brows=.35, lids=.02, jaw=T.amp(t, "Z"), yaw=lerp(.20, -.12, ease(seg(u, .3, .6))), pitch=.02, blink=lt - .5)
        V.pose(t, smile=.1, brow=.4, look=(-.8, .2), yaw=-.1, blink=lt - .8)
        cam((lerp(.9, .1, ease(u)), lerp(-1.9, -2.2, u), lerp(1.7, 1.45, u)), (.25, .2, 1.42), 29, roll=lerp(.08, -.05, u))
        return {}
    return anim


def tower(loc, s=1.):
    """The leaning one."""
    E = K.empty("pis", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, .16, 0)
    m, d = K.pbr("psm", (.95, .92, .84), .5, bump=.2, bscale=20), K.pbr("psd", (.30, .22, .20), .9)
    for i in range(6):
        z = .10 + .17 * i
        K.prim("cylinder", "p0", d, E, loc=(0, 0, z), radius=.125, depth=.17, vertices=40)
        K.prim("cylinder", "p1", m, E, loc=(0, 0, z + .08), radius=.185, depth=.030, vertices=48, bevel=.006)
        for k in range(14):
            a = 2 * PI * k / 14
            K.prim("cylinder", "p2", m, E, loc=(.165 * math.cos(a), .165 * math.sin(a), z), radius=.013, depth=.15, vertices=10)
    K.prim("cylinder", "p3", m, E, loc=(0, 0, 1.14), radius=.12, depth=.14, vertices=36, bevel=.01)
    return E


def houses(loc, s=1.):
    """A row of narrow, colourful harbour houses."""
    E = K.empty("dan", loc)
    E.scale = (s,) * 3
    rf, wh = K.pbr("dnr", (.50, .10, .05), .7, bump=.5, bscale=20), K.pbr("dnw", (.98, .97, .92), .4, emit=(1, .75, .3), es=.5)
    for i, (c, h) in enumerate((((.90, .12, .08), .62), ((.98, .70, .06), .76), ((.05, .42, .70), .56), ((.95, .42, .10), .70), ((.10, .55, .40), .60))):
        x = -.60 + .30 * i
        K.prim("cube", "h0", K.pbr("dn%d" % i, c, .6), E, loc=(x, 0, h / 2), scale=(.142, .16, h / 2), bevel=.008, size=2)
        K.mesh("h1", [(x - .155, -.18, h), (x + .155, -.18, h), (x, -.18, h + .20), (x - .155, .18, h), (x + .155, .18, h), (x, .18, h + .20)], [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], rf, E, smooth=False)
        for a in (-.06, .06):
            for z in np.arange(.14, h - .05, .17):
                K.prim("cube", "h2", wh, E, loc=(x + a, -.162, z), scale=(.030, .004, .048), size=2)
    return E


def s_slices(S, T):
    """Pieces of the world, cut like cake. The black line fits from one to the next."""
    Q.dusk(top=(.02, .02, .14), mid=(.18, .06, .34), low=(.85, .32, .30), sun=None)
    X = [0, 3.0, 6.0, 8.6, 11.2, 13.8]
    for i, x in enumerate(X):
        A = K.empty("sl", (x, 0, 0))
        cliff(w=2.1, top=1.9, line=.95, seed=3 + i, parent=A, depth=.12, back=1.1, th=.07)
        K.prim("cube", "gr", K.pbr("gs%d" % (i % 3), ((.10, .42, .06), (.06, .34, .20), (.70, .50, .20))[i % 3], .9, bump=.8, bscale=20), A, loc=(0, .56, 2.13), scale=(1.06, .60, .08), bevel=.05, size=2)
    g = 2.18
    tower((-.30, .45, g), .95)
    for x, y, s in ((.45, .5, .9), (.72, .75, 1.1), (-.85, .7, .8)):                 # cypresses
        K.prim("uv_sphere", "cy", K.pbr("cyp", (.01, .16, .06), .8, bump=1., bscale=14), None, loc=(x, y, g + .38 * s), scale=(.10 * s, .10 * s, .42 * s), segments=24, ring_count=18)
    houses((3.0, .45, g), 1.05)
    Q.plants([(6.0, .6, g, .32, "t"), (6.6, .5, g, .22, "f")], 2)
    for k in range(3):                                                                # dunes, pines, mountains: everywhere
        K.prim("cone", "mt", K.pbr("mtn", (.70, .78, .90), .7, bump=1., bscale=4), None, loc=(8.1 + .5 * k, .7, g + .3), radius1=.42, radius2=.01, depth=.6 + .15 * (k % 2), vertices=7)
        K.prim("cone", "pn", K.pbr("pin", (.02, .30, .14), .8), None, loc=(10.8 + .4 * k, .55, g + .32), radius1=.17, radius2=.005, depth=.64, vertices=16)
    K.light("AREA", (2, -5.5, 5), 900, (1, .78, .50), 4., (3, 0, 1.2))
    K.light("AREA", (9, -5, 4), 800, (1, .70, .55), 4., (9, 0, 1.2))
    K.light("AREA", (4, 5, 5), 800, (.4, .6, 1), 5., (4, 0, 1.5))
    b = Q.burghi(True)
    w1, w2 = T.w(4, 1) - T.w(4) + .3, T.w(4, 3) - T.w(4) + .3 if len(T.lines[4]["words"]) > 3 else 1.6

    def anim(t, lt, u):
        x = lerp(lerp(0, 3.0, ease(seg(lt, w1 - .1, w1 + .5))), 10.2, ease(seg(lt, w2 + .1, u and (lt / max(u, 1e-3)) + .2 or 9)))
        place(b, x + 1.15, -1.0, .06 * abs(math.sin(lt * 9)), -.45)
        bpy.data.objects["wheel"].rotation_euler.x = x * 6
        C.act(t, T.amp(t, "B"), look=(-.6, .3), wide=.4, brow=.9, yaw=-.1, arms=(2.3, .4), tilt=.08 * math.sin(lt * 5), blink=lt - .8)
        cam((x - .55 + .5 * u, -4.5, lerp(1.4, 1.75, u)), (x + .25, 0, 1.62), 27, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_shell(S, T):
    """The planet opened like an onion. The line goes all the way round."""
    Q.dusk(top=(.004, .006, .03), mid=(.01, .02, .09), low=(.05, .04, .20), sun=None, k=.9)
    G = globe(None, 1.5)
    cut = lambda c: not (c.x > -.02 * 1.5 and c.y < 0 and c.z > -.20)
    for o in G.children:
        K.keep(o, cut)
    IN = K.empty("in", (0, 0, 0), G)
    L = [(1.535, (.62, .34, .16)), (1.36, (.82, .66, .44)), (1.25, (.010, .008, .012)), (1.17, (.55, .20, .12)), (1.02, (.95, .45, .08)), (.62, (1, .78, .2))]
    for i, (r_, c) in enumerate(L):
        m = K.pbr("in%d" % i, c, .8 if i < 4 else .5, bump=.6, bscale=9, emit=(1, .30, .03) if i > 3 else None, es=(.5 if i == 4 else 1.4) if i > 3 else 0, col2=tuple(.7 * x for x in c), cscale=4)
        r1 = L[i + 1][0] if i + 1 < len(L) else 0.
        o = K.prim("uv_sphere", "i0", m, IN, scale=(r_,) * 3, segments=96, ring_count=64)
        # the three cut walls of this shell: flat rings
        n = 40
        for wall in range(3):
            v, f = [], []
            for k in range(n + 1):
                a = PI / 2 * k / n
                for q in (r_, r1):
                    p = ((0, -q * math.cos(a), q * math.sin(a)), (q * math.cos(a), 0, q * math.sin(a)), (q * math.sin(a), -q * math.cos(a), 0))[wall]
                    v.append((p[0] - .02 * (wall != 0) * 0, p[1], p[2]))
            f = [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n)]
            K.mesh("iw", v, f, m, IN, smooth=False)
        K.keep(o, lambda c_: not (c_.x > 0 and c_.y < 0 and c_.z > 0))
    ring = K.pbr("rgk", (.02, .015, .03), .5, emit=(1, .25, .05), es=0.)
    z = Q.ziad((0, 0, 0), 0)
    z.parent = None
    K.light("AREA", (4.5, -5, 4), 760, (1, .86, .70), 2.2, (.3, -.3, .3))
    K.light("AREA", (-5, -2, 1), 380, (.3, .5, 1), 3., (0, 0, 0))
    K.light("AREA", (0, 5, 4), 500, (1, .4, .6), 3., (0, 0, 0))
    z.location, z.scale = (-.55, -.35, 1.36), (.62,) * 3

    def anim(t, lt, u):
        G.rotation_euler = (.10, 0, lerp(-.55, .02, ease(u)))
        z.location = (-.62, -.30, 1.36)
        z.rotation_euler.z = .35
        hands(z, HANG, ((.50, -.22, 1.20, .3, .3), (-.50, -.22, 1.20, .3, .3)), ease(seg(lt, .8, 1.1)))
        K.face(z, brows=.8, lids=.10, jaw=T.amp(t, "Z"), yaw=.05, pitch=.22, blink=lt - .6)
        cam((lerp(1.9, .9, ease(u)), lerp(-4.9, -5.3, u), lerp(2.3, 1.7, u)), (.02, 0, lerp(.62, .72, u)), 29, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_taste(S, T):
    """He holds a spoon. The line behind him has a bite missing."""
    h, P, E, bd = rockplace(66, 8, w=7, top=3.4, line=1.42, th=.09)
    E.location.y = .75
    hole = K.prim("ico_sphere", "bt", K.pbr("btm", (.016, .010, .012), .95, bump=1., bscale=14), None, loc=(-.62, .72, 1.47), scale=(.24, .035, .13), subdivisions=5)
    b = Q.burghi(True)
    sv = K.pbr("spn", (.86, .88, .92), .12, 1.)
    U = K.empty("spo")
    K.tube("u0", [(0, 0, -.30), (0, .01, -.12), (0, 0, 0)], .013, sv, U)
    K.prim("uv_sphere", "u1", sv, U, loc=(0, 0, .06), scale=(.052, .018, .072), segments=32, ring_count=20)
    dk = K.pbr("pwd", (.012, .010, .014), .9, bump=1., bscale=40)
    pw = K.prim("ico_sphere", "u2", dk, U, loc=(0, -.012, .065), scale=(.045, .030, .058), subdivisions=4)
    warm(.95, (0, .2, 1.3))
    k1 = T.we(6, 1) - T.w(6) + .35

    def anim(t, lt, u):
        go = ease(seg(lt, .0, .22)) * (1 - ease(seg(lt, .40, .65)))
        place(b, .15, -.10, 0, .08)
        q = seg(lt, k1, k1 + .3)
        C.act(t, T.amp(t, "B"), look=(.35 * math.sin(lt * 2.2), .5), wide=.0, brow=lerp(.5, -.5, q), yaw=lerp(-.10, .15, u), tilt=.14 * q, nod=-.05, arms=(lerp(1.2, 1.85, go), .3), blink=lt - 1.0)
        U.location, U.rotation_euler = (lerp(-.42, -.40, go), -.42, lerp(1.10, 1.22, go)), (.1, lerp(.35, .8, go), 0)
        pw.scale = (.045 * lerp(1, .35, q),) * 3
        cam((lerp(-.9, .3, ease(u)), lerp(-2.0, -1.75, u), lerp(1.2, 1.4, u)), (.02, 0, 1.24), 30, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_shock(S, T):
    """Ziad pulls his own dreads. The accused faints a little."""
    h, P = Q.jungle(67, n=30, **SKY)
    V = Q.Volcano(.9)
    V.R.location, V.R.rotation_euler.z = (1.25, 1.0, 0), -.15
    z = Q.ziad((-.15, 0, 0), .10)
    warm(.9, (0, .3, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, .05, .30))
        hands(z, HANG, ((.24, -.10, 1.80, .5, .6), (-.24, -.10, 1.80, .5, .6)), k)
        z.pose.bones["FK-Head"].rotation_euler.z = .05 * math.sin(lt * 20) * (lt < .9)
        K.face(z, brows=1., lids=.25, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .1, u), pitch=-.05, blink=9)
        V.pose(t, smile=-.6, brow=.7, wide=.8, look=(-.8, .1), sq=-.05 * k, blink=9)
        cam((lerp(-.8, .3, ease(u)), lerp(-1.6, -1.35, u), lerp(1.3, 1.6, u)), (.10, 0, 1.58), 27, roll=lerp(-.13, .08, u))
        return {}
    return anim


def s_grains(S, T):
    """Inside the dark clay: a night full of silver."""
    K.world((.02, .015, .06), .5)
    r = random.Random(9)
    ck = [K.pbr("cl%d" % i, c, .8, bump=1., bscale=6, col2=tuple(1.8 * x for x in c), cscale=3) for i, c in enumerate(((.020, .016, .035), (.045, .025, .05), (.07, .035, .03)))]
    CK = []
    for i in range(240):
        a = r.uniform(0, 2 * PI)
        d = r.uniform(1.0, 3.0)
        y = r.uniform(-1.5, 11)
        o = K.prim("ico_sphere", "ck", ck[i % 3], None, loc=(d * math.cos(a), y, d * math.sin(a) * .75), subdivisions=3, radius=1.)
        o.scale = (r.uniform(.25, .6), r.uniform(.25, .6), r.uniform(.2, .5))
        for w in o.data.vertices:
            w.co *= 1 + .5 * K.fbm(w.co.x * 1.6 + i, w.co.y * 1.6, w.co.z * 1.6, 3)
    sv = K.pbr("irm", (.90, .93, 1.), .10, 1., emit=(.55, .70, 1), es=.35)
    IR = []
    for i in range(64):
        a = r.uniform(0, 2 * PI)
        d = r.uniform(.45, 1.3)
        o = K.prim("ico_sphere", "ir", sv, None, loc=(d * math.cos(a), r.uniform(-.2, 10), d * math.sin(a) * .75), subdivisions=1, radius=r.uniform(.03, .11))
        IR.append((o, r.uniform(-3, 3), o.location.copy()))
    for y, c in ((0, (.4, .6, 1)), (3, (1, .4, .7)), (6, (.4, .7, 1)), (9, (1, .6, .3))):
        K.light("POINT", (.3, y, .5), 90, c, .25)
    hero = K.prim("ico_sphere", "hr", sv, None, subdivisions=2, radius=.42)
    for w in hero.data.vertices:
        w.co *= 1 + .35 * K.fbm(w.co.x * 3, w.co.y * 3, w.co.z * 3, 2)
    hero.data.polygons.foreach_set("use_smooth", [False] * len(hero.data.polygons))
    K.light("AREA", (-2, 4.2, 1.8), 160, (1, .85, .7), 1., (0, 6.4, 0))

    def anim(t, lt, u):
        for o, s, p in IR:
            o.rotation_euler = (lt * s, lt * .7 * s, s)
            o.location = p + Vector((.05 * math.sin(lt + s), 0, .05 * math.cos(lt * 1.2 + s)))
        y = lerp(-2.2, 3.6, 1 - (1 - u) ** 2.2)
        hero.location, hero.rotation_euler = (.05, 6.0, .0), (lt * .9, lt * 1.1, 0)
        cam((lerp(-.35, .15, u), y, lerp(.25, -.05, u)), (.05, y + 3, 0), 24, roll=lerp(-.25, .20, u))
        return {}
    return anim


def s_heap(S, T):
    """All the stones of the Earth, and one speck."""
    h, P = Q.jungle(68, n=30, r0=8., **SKY)
    r = random.Random(4)
    ms = [K.pbr("hp%d" % i, a, .85, bump=.7, bscale=9, col2=b, cscale=3) for i, (a, b) in enumerate(ROCK + PALE)]
    base = []
    for k in range(8):
        o = K.prim("ico_sphere", "sb", ms[k], None, subdivisions=3, radius=1.)
        for w in o.data.vertices:
            w.co *= 1 + .5 * K.fbm(w.co.x * 1.3 + k * 3, w.co.y * 1.3, w.co.z * 1.3, 3)
        o.hide_render = True
        base.append(o)
    hh = lambda d: 1.05 * math.sqrt(max(0, 1 - (d / 2.2) ** 2)) + .02
    for i in range(1500):
        a, d = r.uniform(0, 2 * PI), 2.2 * math.sqrt(r.uniform(0, 1))
        if math.sin(a) > .75 and d > 1.2:
            continue
        o = bpy.data.objects.new("st", base[i % 8].data)
        bpy.context.scene.collection.objects.link(o)
        s = r.uniform(.06, .16)
        o.location = (d * math.cos(a), d * math.sin(a), hh(d) + r.uniform(-.06, .03))
        o.scale = (s, s * r.uniform(.7, 1.), s * r.uniform(.6, .9))
        o.rotation_euler = (r.uniform(0, 6), r.uniform(0, 6), r.uniform(0, 6))
    K.prim("uv_sphere", "hc", ms[0], None, loc=(0, 0, 0), scale=(2.2, 2.2, 1.05), segments=40, ring_count=24)
    z = Q.ziad((0, .05, 1.10), .05)
    sp = K.prim("ico_sphere", "sk", K.pbr("skm", (.9, .95, 1), .1, 1., emit=(.6, .8, 1), es=4.), None, subdivisions=2, radius=.022)
    st = K.pbr("sts", (.8, .9, 1), .4, emit=(.6, .8, 1), es=5.)
    RY = [K.prim("cone", "ry", st, sp, rot=(0, k * PI / 2, 0), loc=(.07 * math.sin(k * PI / 2), 0, .07 * math.cos(k * PI / 2)), radius1=.006, radius2=.0003, depth=.10, vertices=8) for k in range(4)]
    warm(1.1, (0, 0, 1.6))
    k1 = T.w(9, 1) - T.w(9) + .3

    def anim(t, lt, u):
        Q.sway(P, t)
        k = ease(seg(lt, k1 - .2, k1 + .3))
        hands(z, ((.20, -.30, 1.10, .1, .8), (-.20, -.30, 1.10, .1, .8)), ((.17, -.42, 1.40, .1, 1.0), (-.36, -.28, 1.05, .2, .4)), k)
        K.face(z, brows=lerp(.6, .2, k), lids=lerp(.1, -.35, k), jaw=T.amp(t, "Z"), yaw=lerp(-.1, .12, k), pitch=lerp(0, .10, k), blink=lt - .5)
        sp.location = (.135, -.52, 2.53)
        q = k * (.8 + .3 * math.sin(lt * 9))
        sp.scale = (q + 1e-3,) * 3
        sp.rotation_euler.y = lt * .8
        d = ease(seg(u, .25, .95))
        cam((lerp(-1.6, .35, d), lerp(-5.0, -2.1, d), lerp(1.1, 2.45, d)), (.04, 0, lerp(1.35, 2.50, d)), 29, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_ask(S, T):
    """Lawyer and client, the same thinking face."""
    h, P, E, bd = rockplace(69, 14, w=9, top=3.4, line=1.9)
    E.location.y = 2.4
    V = Q.Volcano(.85)
    V.R.location, V.R.rotation_euler.z = (.80, .65, 0), -.10
    b = Q.burghi(True)
    warm(1., (0, .3, 1.3))

    def anim(t, lt, u):
        s = .13 * math.sin(lt * 2.6)
        place(b, -.55, -.1, 0, .18)
        C.act(t, T.amp(t, "B"), look=(.1, .7), wide=.1, brow=.2, yaw=.1, tilt=.16 + s, arms=(.3, 1.9), blink=lt - .7)
        V.pose(t, smile=0, brow=.2, look=(-.1, .8), arms=(.2, 1.5), yaw=0, blink=lt - .72)
        V.B.rotation_euler.y = -.10 + s * .7
        cam((lerp(.7, -.2, ease(u)), lerp(-2.7, -3.0, u), lerp(1.2, 1.4, u)), (.12, 0, 1.22), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_fall(S, T):
    """A small one comes down by itself: tok. It is cut open like a fruit, and it is all metal inside."""
    h, P = Q.jungle(70, n=34, r0=6., **SKY)
    r = random.Random(6)
    cr = K.pbr("mtc", (.05, .03, .03), .7, bump=1., bscale=7, col2=(.12, .07, .05), cscale=3)
    ir = K.pbr("mti", (.80, .84, .92), .16, 1., bump=.5, bscale=16, col2=(.45, .50, .62), cscale=9)
    M = K.empty("mt")
    H = []
    for q in (-1, 1):
        E = K.empty("mh", (0, 0, 0), M)
        o = K.prim("ico_sphere", "m0", cr, E, subdivisions=6, radius=.50)
        for w in o.data.vertices:
            w.co *= 1 + .30 * K.fbm(w.co.x * 2.4, w.co.y * 2.4, w.co.z * 2.4, 4)
        K.keep(o, (lambda c: c.x < 0) if q < 0 else (lambda c: c.x > 0))
        f_ = K.prim("cylinder", "m1", ir, E, rot=(0, PI / 2, 0), radius=.475, depth=.03, vertices=72)
        for i in range(9):                                                           # the crossing metal bands
            x = -.36 + .09 * i
            for a in (.55, -.55):
                L_ = .9 * math.sqrt(max(.02, .45 ** 2 - x * x))
                K.prim("cube", "m2", K.pbr("mtb", (.97, .98, 1.), .08, 1.), E, loc=(q * -.018, x * math.cos(a), x * math.sin(a)), rot=(a, 0, 0), scale=(.004, .011, L_), size=2)
        H.append((E, q))
    fr = [K.pbr("fr%d" % i, (1, .4, .1), .5, emit=c, es=e) for i, (c, e) in enumerate((((1, .10, .01), 1.6), ((1, .35, .04), 2.6)))]
    TL = [K.prim("cone", "tl", fr[i], M, radius1=.44 - .14 * i, radius2=.01, depth=2.6 - .7 * i, vertices=40) for i in (0, 1)]
    du = K.pbr("dst", (.40, .24, .16), .95, bump=.5, bscale=5)
    D = [(K.prim("ico_sphere", "du", du, None, subdivisions=3, radius=1.), r.uniform(0, 2 * PI), r.uniform(.6, 1.3)) for _ in range(26)]
    lg = K.light("POINT", (0, 0, 3), 0, (1, .4, .1), .4)
    K.light("AREA", (-3, -4, 3), 420, (1, .80, .6), 1.6, (0, 0, .5))
    K.light("AREA", (3, -3, 2), 240, (.5, .5, 1), 2., (0, 0, .5))
    hit = T.w(11, 3) - T.w(11) + .3

    def anim(t, lt, u):
        Q.sway(P, t, 1 + 3 * math.exp(-3 * max(0, lt - hit)) * (lt > hit))
        k = min(1, lt / hit)
        d = Vector((-.55, .35, .76)).normalized()
        a = max(0, lt - hit)
        M.location = Vector((0, 0, .46)) + d * 7.5 * (1 - k)
        M.rotation_euler = (0, 0, 0)
        o = ease(seg(a, .30, .65))
        for E, q in H:
            E.location = (q * .52 * o, -.05 * o, 0)
            E.rotation_euler = (0, 0, q * 1.15 * o)
        for x in TL:
            x.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            x.location = d * (1.15 if x is TL[0] else .85)
            s = (1 - seg(a, 0, .06)) * (1 + .12 * math.sin(lt * 40))
            x.scale = (s + 1e-4,) * 3
        lg.location, lg.data.energy = M.location + Vector((0, -.6, .3)), 260 * (1 - seg(a, 0, .3)) * (lt < hit + .3)
        for x, b_, s in D:
            q = 1 - math.exp(-3.2 * a)
            x.location = (1.5 * s * q * math.cos(b_), 1.5 * s * q * math.sin(b_) - .1, .10 + .30 * s * q)
            x.scale = (.20 * s * q * (1 - seg(a, .35, 1.1)) + 1e-4,) * 3
        sh = .05 * math.exp(-6 * a) * math.sin(50 * a) * (lt > hit)
        p = ease(seg(lt, hit + .1, hit + 1.0))
        cam((lerp(1.0, .1, p), lerp(-4.4, -2.5, p), lerp(.75, 1.15, p) + sh), (0, 0, lerp(1.35, .50, ease(seg(lt, hit - .5, hit + .2))) + sh), 27, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_heads(S, T):
    """One by one, every head in the court goes up. The popcorn stops."""
    h, P = Q.jungle(71, n=44, r0=6.5, **SKY)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    A = [Q.trike((-2.35, -.2, 0), .35, .75), Q.trike((2.45, -.1, 0), -.35, .78), Q.baby((-1.15, -1.0, 0), .15, 1.1), Q.baby((1.25, -1.05, 0), -.15, 1.15), Q.baby((.05, -1.25, 0), 0, 1.0)]
    warm(1.15, (0, .2, 1.7))
    TM = (.35, .75, .10, .55, .22)

    def anim(t, lt, u):
        Q.sway(P, t, .5)
        for (R, e), a in zip(A, TM):
            q = ease(seg(lt, a, a + .4))
            R.rotation_euler.x = (-.42 if R.scale.x > .9 else -.30) * q
            for x, p in e:
                p.location.z = .04 * q
        q = ease(seg(lt, .6, 1.15))
        J.pose(t, look=(0, lerp(-.2, .9, q)), lids=lerp(.4, .0, q), pitch=lerp(.18, -.34, q), jaw=.10 * q, arms=(.4, .4), blink=lt - .3)
        cam((lerp(1.3, .5, u), lerp(-4.6, -5.2, u), lerp(1.0, 1.35, u)), (0, .2, lerp(1.6, 1.8, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_above(S, T):
    """The sky's own view: small faces, all turned to us."""
    h, P = Q.jungle(72, n=54, r0=4.6, sky=False)
    K.world((.30, .10, .30), .5)
    z, b = Q.ziad((.42, -.35, 0), 0), Q.burghi(True)
    V = Q.Volcano(.75)
    V.R.location = (-2.1, .9, 0)
    A = [Q.trike((2.2, 1.0, 0), 0, .72), Q.baby((-.9, .9, 0), 0, 1.1), Q.baby((.9, 1.25, 0), 0, 1.0), Q.baby((-1.4, -.6, 0), .2, 1.1), Q.baby((1.55, -.6, 0), -.2, 1.05)]
    K.light("AREA", (-3, -3, 8), 1100, (1, .70, .45), 1.6, (0, 0, .8))
    K.light("AREA", (3, 2, 7), 420, (.6, .4, 1), 3, (0, 0, .8))
    gl = K.light("POINT", (.2, -2.2, 6.5), 0, (1, .55, .2), .5)

    def anim(t, lt, u):
        Q.sway(P, t)
        for i, (R, e) in enumerate(A):
            R.rotation_euler.x = -.62 + .02 * math.sin(lt * 3 + i)
        hands(z, HANG, ((.30, -.30, .95, .2, .4), (-.30, -.30, .95, .2, .4)), 1)
        z.rotation_euler.x = -.10
        K.face(z, brows=.9, lids=.22, jaw=0, yaw=-.05, pitch=-.50, blink=lt - 1.2)
        place(b, -.42, -.40, 0, 0)
        C.act(t, T.amp(t, "B"), look=(0, .8), wide=.8, brow=1, nod=-.40, tilt=.05 * math.sin(lt * 3), arms=(.7, .7), blink=lt - .8)
        V.pose(t, look=(.4, 1), wide=.8, brow=.7, smile=-.4, blink=lt - 1.)
        gl.data.energy = 500 * u * u
        cam((lerp(.9, .1, ease(u)), lerp(-2.6, -3.1, u), lerp(6.4, 4.3, ease(u))), (0, .12, .95), 27, roll=lerp(.16, -.06, u))
        return {}
    return anim
