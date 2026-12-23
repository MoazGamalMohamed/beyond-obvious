"""FILM 8, scene 6: a concert for three hearts. Blue blood, an organ of glass pipes, and a heart that lies down whenever its owner swims.

Lines: 0 B what is this sound? | 1 Z his heart | 2 B and this? and this?! | 3 Z three hearts! one for the body, two for the gills | 4 B a whole band! | 5 Z and his blood is blue, because there is copper in it | 6 B blue blood? then he is a prince! |
7 Z and when he swims, the biggest of his hearts stops | 8 B it stops?! | 9 Z that is why he likes to walk. swimming tires him | 10 B even his heart gets a rest! and my boss does not give me one minute! | 11 Z I am your boss | 12 B I know
The arm of Inky: takes a drumstick in the middle of the concert, and the heart's juice.
"""
import math
import random

try:
    import aqua as A
    import bpy
    import cast as C
    import kit as K
    import nerves as W
    import numpy as np
    import octo as Q
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Matrix, Vector
    from f805_arms import glass
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_first",)
SOURCES = [(3, 3, "Shedd Aquarium"), (5, 5, "Shedd Aquarium"), (7, 7, "Smithsonian"), (9, 9, "Smithsonian")]
BLUE = (.02, .16, .85)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sound)), dict(t0=w(1) - .3, f=live(s_first)), dict(t0=w(2) - .3, f=live(s_two)), dict(t0=w(3) - .3, f=live(s_three)), dict(t0=w(4) - .3, f=live(s_band)), dict(t0=w(5) - .3, f=live(s_copper)),
            dict(t0=w(6) - .3, f=live(s_prince)), dict(t0=w(7) - .3, f=live(s_stops)), dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_walk)), dict(t0=w(10) - .3, f=live(s_rest)), dict(t0=w(11) - .3, f=live(s_boss)),
            dict(t0=w(12) - .3, f=live(s_know))]


def pulse(t, per=1.15, off=0.):
    """lub-dub: 0 .. 1"""
    x = ((t - off) % per) / per
    return math.exp(-((x - .08) / .045) ** 2) + .6 * math.exp(-((x - .30) / .05) ** 2)


def outline(n=72):
    P = []
    for i in range(n):
        a = 2 * PI * i / n
        P.append((16 * math.sin(a) ** 3 / 17, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a) + 2.4) / 17))
    return P


def heart(par=None, s=.3, col=(.90, .07, .03), pipes=True, es=0.):
    """A fat shiny heart, faces -y, with three stumps of blood vessels. E.scale beats."""
    E = K.empty("hrt", (0, 0, 0), par)
    n, k, V_, F = 72, 14, [], []
    P = outline(n)
    for sd in (-1, 1):
        for j in range(k + 1):
            g = math.sin(PI / 2 * j / k)
            y = sd * .50 * math.cos(PI / 2 * j / k) ** .9
            V_ += [(s * g * x, s * y, s * g * z) for x, z in P]
    m = k + 1
    for b in (0, m):
        for j in range(k):
            for i in range(n):
                q = (b + j) * n + i, (b + j) * n + (i + 1) % n, (b + j + 1) * n + (i + 1) % n, (b + j + 1) * n + i
                F.append(q if b else q[::-1])
    hm = K.pbr("hrm%.2f%.1f" % (col[0], es), col, .22, coat=1., sss=.15, emit=col if es else None, es=es)
    K.mesh("ht", V_, F, hm, E)
    if pipes:
        bl = K.pbr("hbl", (.04, .22, .80), .25, coat=.8)
        for L, r in ((((.0, .02, .35), (.02, .02, .80), (.35, .02, 1.05), (.55, .02, .98)), .17), (((-.32, .02, .55), (-.36, .02, .92), (-.58, .02, 1.05)), .12), (((.42, .02, .50), (.62, .02, .72)), .11)):
            K.tube("hp", [tuple(s * c for c in p) for p in L], s * r, bl, E)
    return E


def drum(par=None, s=.5, h=.34, col=(.82, .07, .03)):
    """A heart-shaped drum lying on its back, the skin looks up. Returns (E, hit(k))."""
    E = K.empty("drm", (0, 0, 0), par)
    P = [(s * x, s * (z)) for x, z in outline()]
    n = len(P)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    K.mesh("dr", [(x * (.90 + .10 * math.sin(PI * j / 6) + .06), y * (.90 + .10 * math.sin(PI * j / 6) + .06), h * j / 6) for j in range(7) for x, y in P], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(6) for i in range(n)], K.pbr("drc%.2f" % col[1], col, .22, coat=1.), E)
    for z in (0, h):
        K.tube("dr", [(x * .97, y * .97, z) for x, y in P] + [(P[0][0] * .97, P[0][1] * .97, z)], .035 * s / .5, go, E)
    for i in range(0, n, 6):                                                              # tension rods
        x, y = P[i]
        K.tube("dr", [(x * 1.04, y * 1.04, .02), (x * 1.04, y * 1.04, h - .02)], .009, go, E)
    r = 12
    V0 = [(x * .96 * j / r, y * .96 * j / r, h + .012) for j in range(1, r + 1) for x, y in P] + [(0, 0, h + .012)]
    F = [((j - 1) * n + i, (j - 1) * n + (i + 1) % n, j * n + (i + 1) % n, j * n + i) for j in range(1, r) for i in range(n)] + [(r * n, (i + 1) % n, i) for i in range(n)]
    F = [f[::-1] for f in F]
    sk = K.mesh("drs", V0, F, K.pbr("drk", (1, .84, .55), .55, sss=.3), E)
    Vn = np.array(V0)
    rr = np.concatenate([np.repeat(np.arange(1, r + 1) / r, n), [0]])

    def hit(k, t=0.):
        W_ = Vn.copy()
        W_[:, 2] -= s * .14 * k * np.cos(rr * PI / 2)
        W_[:, 2] += s * .012 * np.sin(rr * 18 - t * 40) * k * (1 - rr)
        sk.data.vertices.foreach_set("co", W_.astype(np.float32).ravel())
        sk.data.update()
        E.scale = (1 + .06 * k, 1 + .06 * k, 1 - .06 * k)
    hit(0)
    return E, hit


def stick(s=1.):
    E = K.empty("stk", (0, 0, 0))
    K.tube("st", [(0, 0, 0), (0, 0, .42 * s)], .013 * s, K.pbr("stw", (.75, .42, .16), .5), E, [1.1, .8])
    K.prim("ico_sphere", "st", K.pbr("stb", (1, .86, .60), .85, bump=.6, bscale=30), E, loc=(0, 0, .44 * s), subdivisions=4, radius=.052 * s)
    return E


def aim(E, a, b):
    """Put a stick between two points: the grip at a, the head towards b."""
    E.location = a
    E.rotation_euler = (Vector(b) - Vector(a)).to_track_quat("Z", "Y").to_euler()


def concert(k=1., n=19, y=3.2, r=4.6, floor=True, per=1.15):
    """A round stage under water. Behind it an organ of glass pipes: the blue blood in them jumps with the heart. Returns move(t, amp)."""
    K.world((.003, .016, .055), 1)
    K.Fog(7, 24, (.005, .04, .14), .85)
    if floor:
        K.prim("cylinder", "cs", K.pbr("csf", (.010, .035, .12), .08, coat=1.), None, loc=(0, .6, -.05), radius=6.5, depth=.10, vertices=128)
        for R in (2.6, 4.2):
            K.prim("torus", "cs", K.pbr("gol", (1, .66, .22), .22, 1.), None, loc=(0, .6, .0), major_radius=R, minor_radius=.018, major_segments=160)
    gl, go = K.pbr("ogl", (.55, .80, 1), .03, coat=.8, alpha=.20), K.pbr("gol", (1, .66, .22), .22, 1.)
    bl = K.pbr("obl", (.01, .10, .75), .15, coat=.8, emit=(.01, .16, 1), es=1.3 * k)
    L = []
    for i in range(n):
        a = lerp(-1.15, 1.15, i / (n - 1))
        x, yy = r * math.sin(a), y + 1.4 - r * .55 * (1 - math.cos(a))
        H = 1.7 + 1.2 * abs(math.sin(i * .75 + .4))
        o = K.prim("cylinder", "op", gl, None, loc=(x, yy, H / 2 + .2), radius=.17, depth=H, vertices=36)
        o.visible_shadow = False
        for z in (.2, H + .2):
            K.prim("torus", "op", go, None, loc=(x, yy, z), major_radius=.175, minor_radius=.032, major_segments=36)
        f = K.prim("cylinder", "of", bl, None, loc=(x, yy, .2), radius=.13, depth=1, vertices=30)
        L.append((f, H, i))
    K.light("AREA", (-2.6, -4.2, 3.4), 150 * k, (1, .84, .62), 1.7, (0, 0, 1))
    K.light("AREA", (3.2, -2.4, 2.4), 90 * k, (.35, .65, 1), 1.6, (0, 0, 1))
    K.light("AREA", (.0, 2.2, 4.6), 260 * k, (.20, .50, 1), 2.0, (0, 0, .8))
    K.light("AREA", (-3.4, 1.4, 1.6), 70 * k, (1, .45, .10), 1.0, (0, 0, .8)).visible_glossy = False
    bb = A.bubbles(46, ((-4, 4), (-.6, 3), (0, 4.2)), seed=8)

    def move(t, amp=1.):
        for f, H, i in L:
            h = H * (.22 + .10 * math.sin(i * 1.3 + t * .8) + amp * .58 * pulse(t, per, .028 * abs(i - n // 2)) * (.6 + .4 * math.sin(i * 2.1)))
            h = min(H * .96, max(.10, h))
            f.scale.z, f.location.z = h, .2 + h / 2
        bb(t)
    return move


def s_sound(S, T):
    """Darkness, one blue lamp, a deep thump. Every thump lifts Burghi off the floor, and he looks for it with an ear trumpet as big as he is."""
    mv = concert(.55)
    b = A.burghi(hat=False)
    HN = K.empty("hn", (0, 0, 0))
    V.lathe("hn", [(.025, 0), (.03, .10), (.05, .26), (.11, .44), (.24, .58), (.30, .62), (.29, .625), (.22, .575), (.09, .43), (.03, .26)], K.pbr("gol", (1, .66, .22), .22, 1.), HN, n=60)
    RG = [K.prim("torus", "rg", K.pbr("rgm%d" % i, (.1, .4, 1), .3, emit=(.05, .35, 1), es=1.4, alpha=.55), None, loc=(0, 0, .02), major_radius=1, minor_radius=.012, major_segments=120) for i in range(3)]

    def anim(t, lt, u):
        mv(t, .5)
        p = pulse(t)
        place(b, 0, -.1, .10 * p, lerp(-.5, .5, ease(seg(lt, .5, 1.6))))
        C.act(t, T.amp(t, "B"), look=(lerp(-.8, .8, ease(seg(lt, .4, 1.5))), .2), wide=.4 + .5 * p, brow=-.3, tilt=.08 * math.sin(lt * 3), arms=(1.4, 2.4), blink=lt - 1.0)
        bpy.context.view_layer.update()
        HN.location = bpy.data.objects["b_head"].matrix_world @ Vector((.36, -.02, .23))
        HN.rotation_euler = (0, 1.05, b.rotation_euler.z)
        for i, o in enumerate(RG):
            k = ((t / 1.15) + i / 3) % 1
            o.scale = (.3 + 3.2 * k, .3 + 3.2 * k, 1 - k + .01)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.4, -2.9, u), lerp(.5, 1.2, u)), (.06, 0, lerp(.96, 1.02, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_first(S, T):
    """One lamp opens. On a pedestal: a heart. Not a drawing, a big wet red one, with blue pipes, that beats like a bass drum."""
    mv = concert(1.)
    H = heart(None, .62)
    V.lathe("pd", [(0, 0), (.52, 0), (.52, .06), (.36, .14), (.32, .46), (.44, .54), (0, .54)], K.pbr("gol", (1, .66, .22), .22, 1.), None, n=80).location = (.25, .1, 0)
    z = A.ziad((-1.25, -.35, 0), .35)

    def anim(t, lt, u):
        p = pulse(t)
        mv(t, 1)
        k = 1 + .13 * p
        H.location, H.scale = (.25, .1, 1.20 + .01 * p), (k * .98, 1 + .20 * p, k)
        H.rotation_euler.z = .25 * math.sin(lt * .9)
        hands(z, HANG, ((.48, -.40, 1.30, .1, .8), (-.30, -.34, 1.12, .1, .6)), ease(seg(lt, .0, .3)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.35, .05, seg(lt, .2, .5)), blink=lt - .7)
        S3.wear(z)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.4, -3.5, ease(u)), lerp(1.0, 1.3, u)), (lerp(.2, -.30, u), 0, lerp(1.26, 1.18, u)), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_two(S, T):
    """Two smaller ones jump out of the wings, left and right, much faster, much higher, with bow ties."""
    mv = concert(1.)
    H = [heart(None, .46), heart(None, .27, (.98, .36, .03)), heart(None, .27, (.98, .36, .03))]
    bk = K.pbr("bow", (.02, .10, .50), .5, coat=.4)
    for h in H[1:]:
        for q in (-1, 1):
            K.prim("cone", "bw", bk, h, loc=(q * .055, -.135, -.09), rot=(0, -q * PI / 2, 0), scale=(1, .5, 1), radius1=.045, radius2=.010, depth=.085, vertices=20)
        K.prim("uv_sphere", "bw", bk, h, loc=(0, -.145, -.09), radius=.018, segments=16, ring_count=10)
    b = A.burghi(hat=False)
    nw = len(T.lines[2]["words"])
    a2 = T.w(2, nw - 1) - T.w(2) + .2

    def anim(t, lt, u):
        mv(t, 1)
        p = pulse(t)
        H[0].location, H[0].scale = (0, .9, 2.12), (1 + .1 * p, 1 + .15 * p, 1 + .1 * p)
        for h, q, a in ((H[1], -1, .1), (H[2], 1, a2)):
            k = ease(seg(lt, a, a + .35))
            f = pulse(t, .42, .1 * q)
            h.location = (q * lerp(2.6, .98, k), -.1, 1.10 + .55 * math.sin(PI * k) + .05 * f)
            h.scale = (1 + .16 * f, 1 + .2 * f, 1 + .16 * f)
            h.rotation_euler = (0, q * 1.2 * (1 - k) + .1 * math.sin(lt * 9), 0)
        place(b, 0, -.35, .03 * p, .0)
        x = lerp(-.8, .8, ease(seg(lt, a2 - .1, a2 + .15)))
        C.act(t, T.amp(t, "B"), look=(x, .1), wide=1, brow=.2, yaw=.4 * x, arms=(1.5, 1.5), blink=lt - .6)
        cam((lerp(1.2, -.3, ease(u)), lerp(-3.1, -3.7, u), lerp(.7, 1.3, u)), (0, 0, lerp(1.12, 1.16, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_three(S, T):
    """The glass octopus floats over the stage, and one can see them all in place: a big one in the middle, one on each side at the gills."""
    mv = concert(.8)
    O = Q.Octo(1.45, name="jl", eye=(1, .78, .25))
    glass(O, .34, (.04, .20, .50), .25)
    O.R.location = (.45, .3, .70)
    HB, HL, HR = heart(O.B, .150, es=.5), heart(O.B, .085, (.98, .36, .03), es=.5), heart(O.B, .085, (.98, .36, .03), es=.5)
    bl = K.pbr("obl2", (.01, .12, .8), .2, emit=(.01, .2, 1), es=2.)
    PP = [K.tube("vs", [(0, .02, .98), (q * .10, .0, 1.02), (q * .19, -.02, .93)], .012, bl, O.B) for q in (-1, 1)] + [K.tube("vs", [(0, .0, .90), (0, -.06, .70), (0, -.04, .50)], .014, bl, O.B)]
    z = A.ziad((-1.45, -.45, 0), .40)
    nw = len(T.lines[3]["words"])
    a, c_ = T.w(3, min(2, nw - 1)) - T.w(3) + .25, T.w(3, min(4, nw - 1)) - T.w(3) + .25

    def anim(t, lt, u):
        mv(t, .8)
        O.pose(t, look=(-.3, .2), lid=.15, low=.15, tilt=0, blink=lt - 1.6, arms={i: dict(up=.35, first=-.5, curl=.22, wave=.8, floor=False) for i in range(8)})
        O.R.location.z = .74 + .04 * math.sin(lt * 1.5)
        k1, k2 = ease(seg(lt, a - .2, a + .1)), ease(seg(lt, c_ - .2, c_ + .1))
        p, f = pulse(t), pulse(t, .42)
        HB.location, HB.scale = (0, -.02, .93), ((.75 + .45 * k1) * (1 + .14 * p),) * 3
        for h, q in ((HL, -1), (HR, 1)):
            h.location, h.scale = (q * .195, -.05, .92), ((.75 + .50 * k2) * (1 + .18 * f),) * 3
        hands(z, HANG, ((.50, -.36, lerp(1.45, 1.30, k2), .1, .8), (-.34, -.34, 1.12, .1, .6)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.35, .10, k1), blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(1.5, -.3, ease(u)), lerp(-3.2, -4.0, u), lerp(1.7, 1.6, u)), (lerp(.40, -.10, ease(u)), .1, lerp(1.70, 1.42, ease(u))), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_band(S, T):
    """The band: three heart drums, a robot with two sticks and no sense of rhythm, and fish who dance anyway. One of the sticks leaves."""
    mv = concert(1.15)
    D = [drum(None, .55, .42), drum(None, .34, .30, (.95, .34, .03)), drum(None, .34, .30, (.95, .34, .03))]
    D[0][0].location, D[1][0].location, D[2][0].location = (0, -.62, .10), (-.92, -.45, .32), (.92, -.45, .32)
    for (E, _), r in zip(D, (.55, .45, .45)):
        E.rotation_euler.x = r
    cp = K.pbr("hcp", (1, .50, .16), .25, 1.)
    for x in (-.92, .92):
        for q in (-1, 0, 1):
            K.tube("lg", [(x, -.40, .36), (x + q * .22, -.35 + .12 * abs(q), 0)], .016, cp)
    CY = []
    for q in (-1, 1):                                                                     # two cymbals
        K.tube("lg", [(q * 1.45, .1, 0), (q * 1.45, .1, 1.30)], .016, cp)
        e = K.empty("cy", (q * 1.45, .1, 1.31))
        V.lathe("cy", [(0, .04), (.06, .03), (.09, .005), (.33, -.03), (.33, -.034), (0, .0)], K.pbr("gol", (1, .66, .22), .22, 1.), e, n=70)
        CY.append(e)
    b = A.burghi(hat=False, cuffs=False)
    SK = [stick(), stick()]
    sh = A.shoal(12, (0, 1.6, 2.35), (2.6, .5, .35), .9, 5, 1.1)
    L = Q.loose(None, r=.075, length=1.6)
    d = T.w(5) - T.w(4)

    def anim(t, lt, u):
        mv(t, 1.2)
        sh(t)
        f1, f2 = pulse(t, .50), pulse(t, .50, .25)
        D[0][1](pulse(t), t)
        D[1][1](f1, t)
        D[2][1](f2, t)
        place(b, 0, .05, .34 + .04 * f1, 0)
        g = ease(seg(lt, d * .45, d * .62))
        o_ = ease(seg(lt, d * .70, d * .95))
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 6), .1), wide=.7, brow=.6, tilt=.14 * math.sin(lt * 12.5), nod=.12 * f1, arms=(1.35 + .75 * (1 - f1), 1.35 + .75 * (1 - f2)), blink=lt - .8)
        bpy.context.view_layer.update()
        for i, (s, e, x) in enumerate(((-1, SK[0], -.80), (1, SK[1], .80))):
            h = bpy.data.objects["b_hand.%d" % s].matrix_world.translation
            f = (f1, f2)[i]
            aim(e, h, (x, -.55, .78 + .5 * (1 - f)))
        tip = Vector((2.6, .2, 2.0)).lerp(Vector((.62, -.35, 1.25)), g).lerp(Vector((2.7, .2, 2.2)), o_)
        L.set(*Q.reach((3.0, .6, 1.2), (-1, 0, .6), tip, via=(tip.x + .55, 0, tip.z + .45), hook=.6, under=(0, -.2, -1)))
        if o_ > 0:
            aim(SK[1], tip + Vector((-.02, -.03, -.2)), tip + Vector((-.3, 0, .3)))
        for e, q in zip(CY, (1, -1)):
            e.rotation_euler = (.25 * math.sin(t * 13) * (f1 if q > 0 else f2) + .12, q * .15, 0)
        cam((lerp(-1.5, .7, ease(u)), lerp(-3.1, -3.7, u), lerp(1.0, 1.9, u)), (0, 0, lerp(.98, 1.04, u)), 26, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_copper(S, T):
    """A flask of clear blood. Ziad drops one copper coin into it. It spins, it fizzes, and the blood turns the blue of the deep sea."""
    mv = concert(.6)
    z = A.ziad((-.42, .15, 0), .10)
    V.lathe("tb", [(0, 0), (.42, 0), (.38, .05), (.12, .12), (.12, .70), (.45, .78), (.45, .82), (0, .82)], K.pbr("tbk", (.02, .10, .30), .25, coat=.8), None, n=80).location = (.30, -.35, 0)
    FL = K.empty("fk", (.30, -.35, .82))
    V.lathe("fg", [(0, 0), (.20, 0), (.235, .04), (.22, .16), (.075, .40), (.07, .62), (.10, .65)], K.pbr("fgl", (.75, .90, 1), .02, coat=.8, alpha=.12), FL, n=70)
    lq = K.pbr("lqd", (.90, .80, .62), .05, coat=.6, emit=(.8, .7, .5), es=.12)
    V.lathe("fq", [(0, .012), (.19, .012), (.222, .045), (.208, .16), (.12, .30), (0, .302)], lq, FL, n=70)
    I = lq.node_tree.nodes["Principled BSDF"].inputs
    CO = K.empty("coi", (0, 0, 0))
    K.prim("cylinder", "co", K.pbr("cop", (.95, .36, .14), .22, 1.), CO, radius=.062, depth=.014, vertices=50, bevel=.003)
    K.prim("torus", "co", K.pbr("cop", (.95, .36, .14), .22, 1.), CO, major_radius=.054, minor_radius=.006, major_segments=50)
    q = random.Random(4)
    B = W.Dots(40, (.55, .85, 1), .9, "fz", FL)
    ph = np.array([q.random() for _ in range(40)])
    xy = np.array([(q.uniform(-.13, .13), q.uniform(-.13, .13)) for _ in range(40)])
    nw = len(T.lines[5]["words"])
    a = T.w(5, nw - 1) - T.w(5) + .1

    def anim(t, lt, u):
        mv(t, .5)
        a0 = max(.5, a - .75)
        k = seg(lt, a0, a0 + .75)
        dn = seg(k, .55, 1)
        p = z.matrix_world @ Vector((.62, -.40, 1.52))
        z0 = lerp(1.72, .90, min(1, (k / .8) ** 2))
        CO.location = (.30, -.35, z0 if k > 0 else 1.74)
        CO.rotation_euler = (PI / 2 + lt * 9 * (k > 0), 0, lt * 6)
        c = ease(seg(lt, a0 + .45, a0 + 1.1))
        col = tuple(lerp(x, y, c) for x, y in zip((.90, .80, .62), (.005, .10, .80)))
        I["Base Color"].default_value = (*col, 1)
        I["Emission Color"].default_value = (*tuple(lerp(x, y, c) for x, y in zip((.8, .7, .5), (.01, .18, 1))), 1)
        I["Emission Strength"].default_value = .04 + .45 * c
        kk = (ph + lt * 1.3) % 1
        B.set(np.stack([xy[:, 0] * (1 - .6 * kk), xy[:, 1] * (1 - .6 * kk), .03 + .28 * kk], 1), np.where(c > .05, .008 * (1 + np.sin(ph * 40)), .0004))
        hands(z, HANG, ((.62, -.46, 1.62, .1, 1.0), (-.32, -.34, 1.10, .1, .6)), ease(seg(lt, .0, .35)))
        K.face(z, brows=.4, lids=.10, jaw=T.amp(t, "Z"), yaw=.35, pitch=.12, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.3, -.1, ease(u)), lerp(-2.7, -2.3, u), lerp(1.7, 1.35, u)), (lerp(-.05, .08, u), -.1, lerp(1.24, 1.22, u)), 29, roll=lerp(.07, -.04, u))
        return {}
    return anim


def cushion(par, loc, size, mat, p=5.):
    """A block with soft edges."""
    o = K.prim("uv_sphere", "csh", mat, par, loc=loc, scale=size, segments=64, ring_count=40)
    for v in o.data.vertices:
        m = max(abs(c) for c in v.co) + 1e-6
        q = sum((abs(c) / m) ** p for c in v.co) ** (1 / p)
        v.co *= 1 / (m * q)
    return o


def crown(par=None, s=1.):
    E = K.empty("crw", (0, 0, 0), par)
    E.scale = (s,) * 3
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    n = 60
    P = []
    for j in range(2):
        for i in range(n):
            a = 2 * PI * i / n
            h = .0 if j == 0 else .12 + .10 * (1 - abs(((i / n * 6) % 1) * 2 - 1))
            r = .20 + .03 * j
            P.append((r * math.cos(a), r * math.sin(a), h))
    K.mesh("cw", P, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], go, E).modifiers.new("s", "SOLIDIFY").thickness = .014
    K.prim("torus", "cw", go, E, loc=(0, 0, .01), major_radius=.20, minor_radius=.018, major_segments=60)
    for i in range(6):
        a = 2 * PI * (i + .5) / 6
        K.prim("uv_sphere", "cw", K.pbr("cwj%d" % (i % 2), ((.90, .05, .03), (.03, .25, .85))[i % 2], .06, coat=1.), E, loc=(.232 * math.cos(a), .232 * math.sin(a), .235), radius=.024, segments=20, ring_count=14)
    return E


def s_prince(S, T):
    """Blue blood? Then the throne, the ermine and the crown. The prince looks down on a kneeling robot and yawns."""
    mv = concert(1.)
    O = Q.Octo(.92, name="i5")
    O.R.location, O.R.rotation_euler = (.55, .5, .62), (0, 0, -.15)
    rd, go = K.pbr("trd", (.62, .03, .02), .7, bump=.3, bscale=20), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "th", go, None, loc=(.55, .55, .30), scale=(.66, .50, .30), size=2, bevel=.05)
    K.prim("cube", "th", rd, None, loc=(.55, .50, .585), scale=(.58, .46, .04), size=2, bevel=.03)
    K.prim("cube", "th", go, None, loc=(.55, 1.02, 1.35), scale=(.66, .06, .85), size=2, bevel=.05)
    K.prim("cube", "th", rd, None, loc=(.55, .95, 1.35), scale=(.54, .03, .72), size=2, bevel=.02)
    for q in (-1, 1):
        K.prim("uv_sphere", "th", go, None, loc=(.55 + q * .62, 1.0, 2.28), radius=.12, segments=30, ring_count=20)
        K.tube("th", [(.55 + q * .66, .95, .95), (.55 + q * .68, .5, 1.0), (.55 + q * .68, .12, .92), (.55 + q * .66, .08, .62)], .055, go)
    CR = crown(O.B, 1.05)
    CP = V.lathe("cap", [(.22, .47), (.31, .44), (.40, .36), (.52, .20), (.62, .08)], K.pbr("cpr", (.02, .07, .42), .75, sss=.1, bump=.2, bscale=12), O.R, n=80, wave=.06, k=9)
    er = K.pbr("ncw", (.97, .93, .84), .9, bump=.6, bscale=40)
    K.prim("torus", "cap", er, O.R, loc=(0, 0, .47), scale=(1, 1, .8), major_radius=.265, minor_radius=.055, major_segments=70)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("uv_sphere", "cap", K.pbr("5k", (.01, .01, .02), .04, coat=1.), O.R, loc=(.315 * math.cos(a), .315 * math.sin(a), .47), scale=(.012, .012, .026), segments=12, ring_count=8)
    CP.scale = (1, .9, 1)
    b = A.burghi(hat=False)

    def anim(t, lt, u):
        mv(t, .8)
        O.B.location.z = .16
        O.pose(t, look=(-.6, -.6), lid=.48, low=.1, tilt=.12, height=.12, blink=lt - 1.3, arms={6: dict(to=(-.72, -.45, .42), via=(-.62, -.35, .20), hook=.6), 1: dict(to=(.78, -.10, .42), via=(.75, -.3, .2), hook=.5)})
        CR.location, CR.rotation_euler = (0, .12, 1.21), (-.10, .10 + .02 * math.sin(lt * 3), 0)
        k = ease(seg(lt, .5, 1.0))
        place(b, -.92, -.35, -.02, .85)
        b.rotation_euler.x = .30 * k
        C.act(t, T.amp(t, "B"), look=(.6, .8), wide=.7, brow=-.2, nod=.25 * k, arms=(1.5, 1.2 + .5 * k), blink=lt - .7)
        cam((lerp(-1.9, .3, ease(u)), lerp(-3.3, -4.0, u), lerp(.6, 1.4, u)), (lerp(.05, -.02, u), .1, lerp(1.18, 1.14, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


def trail(t, open_=.1, L=1.15):
    """The arms of a swimmer: one bundle behind him (towards -z of his root)."""
    D = {}
    s = np.linspace(0, 1, Q.N)
    for i, a in enumerate(Q.Octo.AZ):
        c = np.array((math.cos(a), math.sin(a), 0))
        r = .135 + open_ * np.sin(PI * np.clip(s * 1.15, 0, 1)) - .06 * s
        w = .05 * s * np.sin(t * 5 + i * 1.7 - s * 7)
        P = c * r[:, None] + np.stack([w, w[::-1] * s, .10 - L * s * (1 - .25 * open_)], 1)
        D[i] = dict(P=P, U=np.tile(-c, (Q.N, 1)))
    return D


def s_stops(S, T):
    """He swims: a rocket with a trail of bubbles. And inside him the big heart turns grey, folds its hands, and stops."""
    hh = A.sea((.004, .05, .17), 1., far=26, sand=(.35, .42, .50))
    O = Q.Octo(1.15, name="jl", eye=(1, .78, .25))
    glass(O, .40, (.80, .20, .05), .15)
    HB, HL, HR = heart(O.B, .165, es=.5), heart(O.B, .08, (.98, .36, .03), es=.5), heart(O.B, .08, (.98, .36, .03), es=.5)
    hm = HB.children[0].data.materials[0]
    I = hm.node_tree.nodes["Principled BSDF"].inputs
    bb = A.bubbles(90, ((-5, 5), (-1, 3), (0, 4)), seed=3, r=(.01, .05))
    q = random.Random(8)
    TR = W.Dots(50, (.75, .95, 1), .4, "tr")
    ph = np.array([q.random() for _ in range(50)])
    of = np.array([(q.uniform(-1, 1), q.uniform(-1, 1)) for _ in range(50)])
    nw = len(T.lines[7]["words"])
    a = T.w(7, min(2, nw - 1)) - T.w(7) + .3

    def anim(t, lt, u):
        bb(t)
        st = max(0, math.sin(lt * 4.2))
        x = lerp(.7, -.45, u) - .10 * math.sin(lt * 4.2)
        O.R.location, O.R.rotation_euler = (x, .2, 1.25 + .06 * math.sin(lt * 2)), (0, -PI / 2 + .12, 0)
        O.pose(t, look=(.2, .6), lid=.1, wide=.2, tilt=0, breath=.10 - .16 * st, arms=trail(t, .05 + .30 * (1 - st)))
        g = ease(seg(lt, a, a + .5))
        p = pulse(t, .8) * (1 - g)
        HB.location, HB.scale = (0, -.06, .93), (1 + .15 * p,) * 3
        HB.rotation_euler = (0, PI / 2 - .3 * g, 0)
        I["Base Color"].default_value = (lerp(.90, .20, g), lerp(.07, .20, g), lerp(.03, .24, g), 1)
        I["Emission Strength"].default_value = .5 * (1 - g)
        f = pulse(t, .42)
        for h, s in ((HL, -1), (HR, 1)):
            h.location, h.scale, h.rotation_euler = (s * .20, -.06, .90), (1 + .2 * f,) * 3, (0, PI / 2, 0)
        k = (ph + lt * 1.4) % 1
        TR.set(np.stack([x + .55 + 2.6 * k, .2 + of[:, 0] * (.05 + .4 * k), 1.25 + of[:, 1] * (.05 + .4 * k) + .5 * k * k], 1), .010 + .03 * np.sin(PI * k))
        cam((lerp(1.2, -.9, ease(u)), lerp(-3.4, -2.6, u), lerp(1.0, 1.4, u)), (lerp(.35, -.55, u), .1, 1.25), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_what(S, T):
    """The grey heart lies on a cushion. Burghi listens with a stethoscope, shakes it, and offers it a biscuit."""
    mv = concert(.7)
    H = heart(None, .50, (.24, .23, .27))
    V.lathe("pd", [(0, 0), (.44, 0), (.44, .06), (.32, .12), (.32, .62), (.46, .68), (.46, .76), (0, .76)], K.pbr("tbk", (.02, .10, .30), .25, coat=.8), None, n=80).location = (.45, 0, 0)
    K.prim("torus", "cu", K.pbr("trd", (.62, .03, .02), .7, bump=.3, bscale=20), None, loc=(.45, 0, .80), scale=(1, .8, 1), major_radius=.30, minor_radius=.09, major_segments=60)
    b = A.burghi(hat=False)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    CS = K.empty("cs", (0, 0, 0))
    K.prim("cylinder", "cs", K.pbr("b_st", (.5, .53, .56), .28, 1.), CS, rot=(0, PI / 2, 0), radius=.05, depth=.025, vertices=36)
    TU = K.tube("ts", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3), (0, 0, .4)], .010, bk)
    lid = K.pbr("hdl", (.10, .10, .12), .5)
    for q in (-1, 1):                                                                     # two shut eyes and a small smile
        K.tube("he", [(q * .17 - .07, -.262, .16), (q * .17, -.268, .125), (q * .17 + .07, -.262, .16)], .011, lid, H)
    K.tube("he", [(-.05, -.262, -.02), (0, -.262, -.045), (.05, -.262, -.02)], .009, lid, H)

    def anim(t, lt, u):
        mv(t, .0)
        sh = .06 * math.sin(lt * 32) * (.7 < lt < 1.1)
        H.location, H.rotation_euler = (.45 + sh, -.05, 1.20), (-.10, .06 + sh, -.15)
        H.scale = (1, 1, 1 + .015 * math.sin(lt * 2))
        place(b, -.45, -.15, 0, .85)
        C.act(t, T.amp(t, "B"), look=(.8, .1), wide=1, brow=-.9, arms=(1.2, 1.62 + sh), blink=lt - .9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        CS.location = h + Vector((.10, .02, -.02))
        e = bpy.data.objects["b_head"].matrix_world @ Vector((.30, -.12, .10))
        for i, p in enumerate(TU.data.splines[0].points if TU.type == "CURVE" else []):
            k = i / 4
            v = Vector(CS.location).lerp(e, k) + Vector((0, -.10 * math.sin(PI * k), -.25 * math.sin(PI * k)))
            p.co = (*v, 1)
        cam((lerp(1.4, -.2, ease(u)), lerp(-2.6, -2.9, u), lerp(1.0, 1.35, u)), (.06, 0, lerp(1.08, 1.10, u)), 29, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_walk(S, T):
    """So he walks. With a straw hat, a cane, and seven other legs, past a fish that is completely out of breath."""
    h = A.sea((.03, .34, .42), .8, sand=(.92, .70, .38))
    A.reef(16, h, 9, ((-6, 6), (2.0, 8)))
    O = Q.Octo(1.0, name="i5")
    HT = K.empty("sht", (0, 0, 0), O.B)
    st = K.pbr("strw", (.95, .72, .28), .8, bump=.6, bscale=40, sss=.1)
    V.lathe("sh", [(.46, .0), (.45, .012), (.25, .03), (.23, .15), (.19, .185), (0, .19)], st, HT, n=70, wave=.02)
    K.prim("torus", "sh", K.pbr("shb", (.05, .42, .36), .6), HT, loc=(0, 0, .05), major_radius=.245, minor_radius=.02, scale=(1, 1, 1.6), major_segments=60)
    CN = K.tube("cne", [(0, 0, 0), (0, 0, .62), (.05, 0, .74), (.13, 0, .74), (.16, 0, .66)], .022, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), K.empty("cn", (0, 0, 0))).parent
    F, fm = A.fish(None, (1, .52, .05), (.02, .18, .34), 2.0, 2)
    SW = W.Dots(6, (.7, .95, 1), .5, "sw")

    def anim(t, lt, u):
        x = lerp(.75, -.45, u)
        O.R.location, O.R.rotation_euler = (x, 0, .10 + .025 * abs(math.sin(lt * 7))), (0, .05 * math.sin(lt * 7), -.45)
        w = lt * 7
        O.pose(t, look=(-.5, .2), lid=.35, low=.25, tilt=.25, side=.05 * math.sin(w), spread=.72, blink=lt - 1.2, arms={
            **{i: dict(first=-.75 + .25 * math.sin(w + i * 2.4), up=.15, curl=.10, side=.25 * math.sin(w + i * 2.4), floor=True) for i in (0, 1, 2, 3, 4, 5)},
            7: dict(to=(-.55, -.42, .60), via=(-.45, -.30, .25), hook=.5), 6: dict(first=.4, up=.4, curl=.4, floor=False)})
        HT.location, HT.rotation_euler = (0, .20, 1.16), (-.18, .10 * math.sin(w), 0)
        g = O.R.matrix_world if False else Matrix.LocRotScale(O.R.location, O.R.rotation_euler.to_quaternion(), Vector((1, 1, 1)))
        p = g @ Vector((-.55, -.42, .60))
        CN.location, CN.rotation_euler = (p.x - .05, p.y, .02 + .10 * max(0, math.sin(w))), (.0, .18 * math.sin(w), 2.6)
        F.location, F.rotation_euler = (1.35, .1, .42 + .02 * math.sin(lt * 9)), (.25, -.15, .5)
        k = .06 * math.sin(lt * 13)
        F.scale = (2 * (1 + k), 2 * (1 + k), 2 * (1 - k))
        fm(t, .4)
        q = (np.arange(6) / 6 + lt * .9) % 1
        SW.set(np.stack([1.05 - .25 * q + .1 * np.sin(np.arange(6) * 3), np.full(6, -.10), .62 + .45 * q], 1), .018 * np.sin(PI * q) + .002)
        cam((lerp(1.3, -.6, ease(u)), lerp(-3.5, -3.8, u), lerp(.5, 1.1, u)), (lerp(.45, .20, u), 0, lerp(.72, .74, u)), 28, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_rest(S, T):
    """The heart lies in a deck chair with sunglasses and a juice. Beside it a robot sweeps the ocean floor, and has questions."""
    h = A.sea((.03, .36, .46), .8, sand=(.95, .74, .42), seed=5)
    A.reef(12, h, 21, ((-6, 6), (2.6, 8)), gap=1.8)
    H = heart(None, .34)
    wd, cl = K.pbr("dwd", (.42, .17, .05), .45, coat=.4), [K.pbr("dc%d" % i, c, .8) for i, c in enumerate(((.98, .90, .70), (.95, .38, .04)))]
    for q in (-1, 1):
        K.tube("ch", [(-.05, q * .34, .10), (.95, q * .34, .95)], .024, wd)
        K.tube("ch", [(.20, q * .34, .62), (.90, q * .34, .02)], .024, wd)
        K.tube("ch", [(-.35, q * .34, .42), (.0, q * .34, .14)], .024, wd)
    n = 10
    for i in range(n):
        y0, y1 = lerp(-.32, .32, i / n), lerp(-.32, .32, (i + 1) / n)
        L = [(-.38, .44), (-.12, .22), (.10, .22), (.45, .46), (.92, .92)]
        K.mesh("cl", [(x, y, z) for x, z in L for y in (y0, y1)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(4)], cl[i % 2], None, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    PR = K.empty("prs", (1.05, .55, 0))
    K.tube("ps", [(0, 0, 0), (0, 0, 2.1)], .022, wd, PR)
    k_ = 8
    for i in range(k_):
        a0, a1 = 2 * PI * i / k_, 2 * PI * (i + 1) / k_
        K.mesh("ps", [(0, 0, 2.15), (.95 * math.cos(a0), .95 * math.sin(a0), 1.75), (.95 * math.cos(a1), .95 * math.sin(a1), 1.75)], [(0, 1, 2)], cl[i % 2], PR, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    PR.rotation_euler = (.0, -.16, 0)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for q in (-1, 1):
        K.prim("uv_sphere", "gl", bk, H, loc=(q * .105, -.165, .13), scale=(.088, .022, .060), segments=30, ring_count=20)
    K.tube("gl", [(-.05, -.18, .14), (.05, -.18, .14)], .010, bk, H)
    K.tube("gl", [(-.06, -.172, -.03), (0, -.175, -.06), (.06, -.172, -.03)], .008, bk, H)
    JU = K.empty("ju", (0, 0, 0))
    V.lathe("ju", [(0, 0), (.055, 0), (.075, .16), (.07, .16), (.05, .01), (0, .01)], K.pbr("fgl", (.75, .90, 1), .02, coat=.8, alpha=.2), JU, n=40)
    V.lathe("ju", [(0, .01), (.05, .01), (.064, .12), (0, .121)], K.pbr("juc", (1, .55, .03), .1, coat=.8, sss=.3), JU, n=40)
    K.tube("ju", [(0, 0, .02), (.05, 0, .24), (.10, 0, .26)], .008, cl[1], JU)
    b = A.burghi(hat=False)
    BR = K.empty("brm", (0, 0, 0))
    K.tube("bm", [(0, 0, 0), (0, 0, 1.15)], .018, wd, BR)
    V.lathe("bm", [(.03, .16), (.06, .12), (.13, -.06), (.0, -.05)], K.pbr("strw", (.95, .72, .28), .8, bump=.6, bscale=40), BR, n=40, sy=.6)
    L_ = Q.loose(None, r=.070, length=1.6)
    d = T.w(11) - T.w(10)

    def anim(t, lt, u):
        H.location, H.rotation_euler = (.38, -.02, .74), (-.15, .50, -.25)
        p = .3 + .7 * math.sin(lt * 1.6) ** 2
        H.scale = (1 + .02 * p,) * 3
        g, o_ = ease(seg(lt, d * .45, d * .66)), ease(seg(lt, d * .72, d * .95))
        base = Vector((-.12, -.48, .42))
        tip = Vector((2.4, -.6, .5)).lerp(base + Vector((.10, .0, .12)), g).lerp(Vector((2.6, -.4, 1.2)), o_)
        JU.location = base if o_ <= 0 else tip + Vector((-.08, 0, -.12))
        L_.set(*Q.reach((2.8, .1, .35), (-1, -.3, .3), tip, via=(tip.x + .5, -.62, tip.z + .30), hook=.6, under=(0, -.2, -1)))
        sw = math.sin(lt * 7)
        place(b, -.95, -.15, 0, .30 + .15 * sw)
        C.act(t, T.amp(t, "B"), look=(.7, .0), wide=.4, brow=-.9, tilt=.06 * sw, arms=(1.35, 1.35), blink=lt - 1.1)
        bpy.context.view_layer.update()
        a1, a2 = (bpy.data.objects["b_hand.%d" % s].matrix_world.translation for s in (-1, 1))
        m = (a1 + a2) / 2 + Vector((0, -.05, -.05))
        f = Vector((-.95 + .32 * sw, -.80, .07))
        dr = (m - f).normalized()
        BR.location, BR.rotation_euler = f, dr.to_track_quat("Z", "Y").to_euler()
        cam((lerp(-1.8, .4, ease(u)), lerp(-3.6, -4.1, u), lerp(.8, 1.4, u)), (lerp(.0, .06, u), 0, lerp(.92, .96, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_boss(S, T):
    """A very large armchair turns round, slowly. In it: Ziad, with a cup, one eyebrow, and all the time in the world."""
    mv = concert(.8)
    z = A.ziad((0, 0, 0), 0)
    PV = K.empty("pvt", (0, 0, 0))
    z.parent = PV
    lt_, go = K.pbr("chl", (.10, .035, .012), .35, coat=.6, bump=.2, bscale=14), K.pbr("gol", (1, .66, .22), .22, 1.)
    cushion(PV, (0, .32, 1.15), (.52, .16, .92), lt_)
    for q in (-1, 1):
        cushion(PV, (q * .56, .16, 1.50), (.12, .28, .46), lt_, 4)
        cushion(PV, (q * .58, .02, .84), (.11, .40, .12), lt_, 4)
    for i in range(3):
        for j in range(4):
            K.prim("uv_sphere", "ac", go, PV, loc=((i - 1) * .28, .155, 1.05 + j * .24), radius=.022, segments=16, ring_count=10)

    def anim(t, lt, u):
        mv(t, .3)
        k = ease(seg(lt, .0, .55))
        PV.rotation_euler.z = lerp(PI * .95, .0, k)
        PV.location = (0, .1, 0)
        hands(z, HANG, ((.20, -.33, 1.18, .1, 1.5), (-.20, -.33, 1.16, .1, 1.5)), 1)
        K.face(z, brows=.75, lids=.30, jaw=T.amp(t, "Z"), yaw=.06, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(.7, -.15, ease(u)), lerp(-2.7, -1.75, ease(u)), lerp(1.2, 1.50, u)), (0, 0, lerp(1.35, 1.50, u)), 30, roll=lerp(-.05, .02, u))
        return {}
    return anim


def s_know(S, T):
    """A very small robot with a very large broom, alone in a spotlight."""
    mv = concert(.35)
    b = A.burghi(hat=False)
    K.light("SPOT", (0, -1.4, 4.6), 800, (1, .92, .74), .12, (0, 0, .5), angle=26, blend=.25)
    BR = K.empty("brm", (.36, -.12, .08))
    K.tube("bm", [(0, 0, 0), (0, 0, 1.75)], .024, K.pbr("dwd", (.42, .17, .05), .45, coat=.4), BR)
    V.lathe("bm", [(.04, .30), (.09, .22), (.22, -.06), (.0, -.05)], K.pbr("strw", (.95, .72, .28), .8, bump=.6, bscale=40), BR, n=50, sy=.6)

    def anim(t, lt, u):
        mv(t, .2)
        k = ease(seg(lt, .4, 1.4))
        place(b, 0, 0, -.05 * k, .08)
        C.act(t, T.amp(t, "B"), look=(lerp(.3, .0, k), lerp(.1, -.7, k)), wide=.3 * (1 - k), brow=-1, nod=.16 * k, tilt=-.06 * k, arms=(.15, 1.45), blink=lt - .5)
        BR.rotation_euler = (0, -.03 + .05 * k, 0)
        cam((lerp(-.5, .9, ease(u)), lerp(-3.2, -4.6, ease(u)), lerp(1.1, 1.9, u)), (.05, 0, lerp(.95, .92, u)), 28, roll=lerp(.04, -.03, u))
        return {}
    return anim
