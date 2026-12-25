"""FILM 23, scene 15: the question that stayed.

Lines: (birds; one drop; a very small heart) 0 B Ziad... I thought that everything was over, when his heart fell silent | 1 Z and he was only waiting for the spring | 2 B and who beat the first beat? I shall not sleep before I know! | 3 Z perhaps the one who watches us now... will know the answer one day | 4 B you! Yes, you! Write to us: who woke the heart? |
5 Z and follow us, for in the next film... a cave closed for five million years! | 6 B an empty cave? What is exciting about that? | 7 Z it is not empty. In the dark... there is somebody who lives there! | (darkness; many small feet) 8 B turn off the camera!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    m2 = w(2) + (e(2) - w(2)) * .56
    m4 = w(4) + (e(4) - w(4)) * .46
    m5 = w(5) + (e(5) - w(5)) * .42
    return [dict(t0=0, f=live(s_dawn)), dict(t0=w(0) - .3, f=live(s_silent)), dict(t0=w(1) - .3, f=live(s_waited)), dict(t0=w(2) - .3, f=live(s_own)), dict(t0=m2, f=live(s_awake)), dict(t0=w(3) - .3, f=live(s_you)), dict(t0=w(4) - .25, f=live(s_point)), dict(t0=m4, f=live(s_write)),
            dict(t0=w(5) - .3, f=live(s_follow)), dict(t0=m5, f=live(s_seal)), dict(t0=w(6) - .3, f=live(s_empty)), dict(t0=w(7) - .3, f=live(s_dark)), dict(t0=e(7) + .05, f=live(s_feet)), dict(t0=w(8) - .3, f=live(s_off))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


ZW = .10


def dawn(seed=1, k=1., c=(0, 3.0), rx=3.0, ry=1.9, reeds=80, near=None):
    """The pond at dawn, after the feast."""
    h = X.wood("green", "dawn2", k, seed, trees=12, clear=c[1] + 1.2, near=near or c[1] + 2.6)
    X.pond(c, rx, ry, z=ZW, col=(.06, .10, .06), reeds=reeds, seed=seed)
    ms = X.PUFF(.10, (.86, .74, .46))
    q = random.Random(seed)
    F = [(K.prim("uv_sphere", "fg", ms, None, scale=(q.uniform(.9, 1.6), q.uniform(.4, .7), .07), segments=30, ring_count=16), q.uniform(-2.2, 2.2), c[1] + q.uniform(-1.2, 1.3), q.uniform(0, 6)) for _ in range(9)]
    for o, *_ in F:
        X.thin(o)

    def fog(t):
        for o, x, y, p in F:
            o.location = (x + .5 * math.sin(t * .15 + p), y, ZW + .14 + .04 * math.sin(t * .3 + p))
    return h, fog


def s_dawn(S, T):
    """Birds. The pond at dawn, smooth as glass; one lantern still burns on a leaf and turns slowly; a drop falls from a reed: one ring, that runs through the whole sky in the water."""
    h, fog = dawn(1, 1.1, c=(0, 2.4), rx=3.4, ry=2.3)
    LF = X.leaf(None, (0, 0, 0), .26, 4, seed=2, curl=.25)
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=16, s=.75)
    RG = [K.prim("torus", "rg", K.pbr("rgm4", (.52, .42, .20), .05, coat=1.), None, major_radius=1., minor_radius=.012, major_segments=110, minor_segments=8) for _ in range(3)]
    DP = K.prim("uv_sphere", "dp", K.pbr("dpw", (.75, .88, .66), .02, coat=1., emit=(.9, .8, .5), es=.12), None, segments=18, ring_count=12)
    A.key(.8, (0, 1.6, .3), warm=(1, .74, .40))
    n = 3
    BD = []
    for i in range(7):
        e = K.empty("bi", (0, 0, 0))
        m = mat("bim", (.05, .045, .03), .9)
        W_ = [K.mesh("bi", [(0, -.05, 0), (s * .22, .03, .0), (0, .06, 0)], [(0, 1, 2)], m, e, smooth=False) for s in (-1, 1)]
        BD.append((e, W_, i))

    def anim(t, lt, u):
        fog(t)
        LF.location = (.30 + .10 * u, 1.55, ZW + .012)
        LF.rotation_euler = (.02 * math.sin(lt), .02 * math.cos(lt), .4 * u)
        CL.location, CL.rotation_euler = (.30 + .10 * u, 1.55, ZW + .03), (.02 * math.sin(lt), .02 * math.cos(lt), .4 * u)
        f = seg(u, .10, .28)
        DP.location = (-.55, 1.2, lerp(1.25, ZW, f * f))
        s = .020 * (0 < f < 1) + 1e-4
        DP.scale = (s, s, s * 1.3)
        for i, o in enumerate(RG):
            g = max(0, u - .28 - .07 * i) * 2.2
            o.location = (-.55, 1.2, ZW + .004)
            o.scale = (g + .001, g * .85 + .001, .6 * max(.01, 1 - g))
        for e, W_, i in BD:
            e.location = (lerp(-9, 7, u) + 1.1 * i, 22 + i, 7.5 + .7 * math.sin(i * 2.))
            for s, o in zip((-1, 1), W_):
                o.rotation_euler.y = -s * (.35 + .5 * math.sin(lt * 11 + i))
            e.scale = (2.2,) * 3
        cam((lerp(-.95, .15, ease(u)), lerp(-.9, -.5, u), lerp(.95, .55, u)), (lerp(-.15, .10, u), 2.2, lerp(.25, .42, u)), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_silent(S, T):
    """I thought that everything was over, when his heart fell silent. Burghi and Ziad sit side by side on a trunk over the water, feet in the mist; Burghi looks into the mirror; under his picture the frog heart of light glides past, that is a drifting leaf with a glow of the sun."""
    h, fog = dawn(2, 1.1, c=(0, 3.0))
    K.prim("cylinder", "tr", K.pbr("trk", (.62, .56, .40), .8, bump=1.2, bscale=6, col2=(.16, .11, .06), cscale=3), None, loc=(0, .55, h(0, .5) + .30), rot=(0, PI / 2, .05), radius=.24, depth=3.4, vertices=60)
    b = X.burghi()
    z = X.ziad((-.48, .62, h(-.4, .6) - .28), .18, cap=False)
    A.key(1.05, (0, .4, 1.), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        g = math.sin(lt * 1.4)
        zi(T, t, z, (.28, -.30, .86, .2, .4), (-.26, -.30, .86, .2, .4), 1, yaw=lerp(.1, .42, ease(seg(u, .35, .55))), pitch=.05, brows=.5, blink=lt - 1.4)
        bu(T, t, lt, b, .42, .60, lerp(-.25, -.05, u), z=h(.4, .6) + .22, look=(lerp(-.1, .1, u), lerp(-.55, -.2, u)), wide=.5, brow=1, tilt=.08 + .02 * g, arms=(.8, .8), blink=lt - 1.8)
        cam((lerp(.75, -.35, ease(u)), lerp(-1.85, -1.65, u), lerp(1.05, 1.22, u)), (0, .5, lerp(1.02, 1.05, u)), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_waited(S, T):
    """And he was only waiting for the spring. In one turn of the camera round him: the groom on his stone, white in snow... wet... green round him and gold; the bride hops up beside him, both look at us."""
    h, fog = dawn(3, 1.05, c=(0, 3.2))
    K.prim("uv_sphere", "ms", mat("ms_0", (.13, .19, .035), .95, bump=1.6, bscale=26, col2=(.26, .24, .05), cscale=4), None, loc=(0, .10, h(0, .1) + .10), scale=(.72, .40, .26), segments=70, ring_count=40)
    F = X.Frog((-.18, .06, h(0, .1) + .335), .15, 1.05)
    G = X.Frog((0, 0, 0), -.2, 1.0, bow=False, veil=True)
    SN = [X.patch(segments=40, ring_count=20) for _ in range(9)]
    q = random.Random(3)
    SP = [(q.uniform(-1.4, 1.4), q.uniform(-.3, 1.0), q.uniform(.25, .5)) for _ in SN]
    FL = X.Fall(170, ((-2.4, 2.4), (-1.2, 3), 2.8), seed=4)
    A.key(1.1, (0, .1, .5), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        k = ease(seg(u, .15, .50))
        FL(t, 1 - k, .2)
        F.set(ice=1 - k, look=(.25 * seg(u, .7, .8), .1), breathe=lt * 4 * k)
        for o, (x, y, s) in zip(SN, SP):
            o.location = (x, y, h(x, y) + .02)
            o.scale = (s * (1 - k) + .001, .7 * s * (1 - k) + .001, .07 * (1 - k) + .001)
        j = seg(u, .52, .72)
        a, c = Vector((1.5, .3, h(1.4, .3))), Vector((.26, .06, h(0, .1) + .33))
        G.E.location = a.lerp(c, ease(j)) + Vector((0, 0, 1.2 * j * (1 - j)))
        G.E.rotation_euler.z = lerp(-1.4, -.18, j)
        G.set(ice=0, leap=math.sin(PI * j) ** .7, breathe=lt * 4, look=(-.2 * seg(u, .8, .9), .1))
        an = lerp(-1.0, .22, ease(u))
        cam((1.5 * math.sin(an), .10 - 1.5 * math.cos(an), lerp(.55, .62, u)), (.03, .08, lerp(.46, .45, u)), 25, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_own(S, T):
    """And who beat the first beat? Burghi puts a claw on his own round belly, opens the small door there: a tin heart on a spring, tick, tick; he bends down to it and asks it with his eyes."""
    h, fog = dawn(4, 1.1, c=(0, 3.2))
    b = X.burghi()
    B = bpy.data.objects["b_body"]
    DO = K.empty("dor", (.10, -.255, .22), B)
    K.prim("cylinder", "dor", K.pbr("dorm", (.045, .33, .32), .25, coat=.8), DO, loc=(-.10, -.015, 0), rot=(PI / 2, 0, 0), radius=.125, depth=.025, vertices=60, bevel=.006)
    K.prim("torus", "dor", X.BRASS(), DO, loc=(-.10, -.028, 0), rot=(PI / 2, 0, 0), major_radius=.125, minor_radius=.010, major_segments=60)
    K.prim("cylinder", "dor", X.INK(), B, loc=(0, -.262, .22), rot=(PI / 2, 0, 0), radius=.118, depth=.012, vertices=60)
    HT = K.empty("tinh", (0, -.285, .22), B)
    cu = X.COPPER()
    for s in (-1, 1):
        K.prim("uv_sphere", "ht", cu, HT, loc=(s * .026, 0, .020), rot=(0, s * .6, 0), scale=(.040, .022, .050), segments=34, ring_count=22)
    K.prim("cone", "ht", cu, HT, loc=(0, 0, -.030), rot=(PI, 0, 0), scale=(1, .42, 1), radius1=.050, radius2=.004, depth=.070, vertices=34)
    LG = K.light("POINT", (0, -.10, .0), 0, (1, .52, .18), .04, None, HT)
    A.key(1.05, (0, .3, 1.), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        k = ease(seg(u, .12, .34))
        DO.rotation_euler.z = 2.1 * k
        p = (lt * 1.1) % 1
        q = math.exp(-7 * p) * min(1, p * 14) * 2 * k
        HT.scale = (1 + .16 * q,) * 3
        LG.data.energy = .6 * k + 2.2 * q
        bu(T, t, lt, b, .0, .42, .05, z=h(0, .4), look=(.0, lerp(.0, -.85, k)), wide=lerp(.7, 1.0, k), brow=lerp(.4, 1, k), tilt=.12 * k, arms=(lerp(1.4, 1.75, k), 1.2), blink=lt - 1.4)
        cam((lerp(.55, -.25, ease(u)), lerp(-1.65, -1.25, u), lerp(1.15, .95, u)), (0, .3, lerp(1.0, .92, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_awake(S, T):
    """I shall not sleep before I know! Burghi props his lids open with two matches, sets three alarm clocks on the moss, sits down before the pond with a magnifier: his eyes as big as plates."""
    h, fog = dawn(5, 1.1, c=(0, 3.4))
    b = X.burghi()
    HD = bpy.data.objects["b_head"]
    for s in (-1, 1):
        K.tube("mt", [(s * .125, -.300, .165), (s * .13, -.325, .27), (s * .125, -.300, .385)], .011, mat("mt_w", (.62, .42, .18), .8), HD)
        K.prim("uv_sphere", "mt", X.RUST(), HD, loc=(s * .125, -.300, .39), radius=.018, segments=16, ring_count=10)
    CK = []
    for i, (x, y) in enumerate(((-.66, .02), (.60, -.02), (.92, .40))):
        e = K.empty("ck", (x, y, h(x, y) + .15))
        c = (X.RUST(), X.BRASS(), K.pbr("ckg", (.03, .22, .14), .3, coat=.8))[i]
        K.prim("cylinder", "ck", c, e, rot=(PI / 2, 0, 0), radius=.135, depth=.08, vertices=60, bevel=.015)
        K.prim("cylinder", "ck", X.CREAM(), e, loc=(0, -.043, 0), rot=(PI / 2, 0, 0), radius=.112, depth=.006, vertices=60)
        for a, l in ((.6 + i, .075), (2.2 + 2 * i, .050)):
            K.tube("ck", [(0, -.05, 0), (l * math.sin(a), -.05, l * math.cos(a))], .006, X.INK(), e)
        for s in (-1, 1):
            K.prim("uv_sphere", "ck", X.STEEL(), e, loc=(s * .075, 0, .145), rot=(0, s * .5, 0), scale=(.055, .055, .035), segments=26, ring_count=16)
            K.tube("ck", [(s * .06, 0, -.10), (s * .09, 0, -.155)], .012, X.STEEL(), e)
        CK.append(e)
    A.key(1.1, (0, .3, .9), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        for i, e in enumerate(CK):
            r = seg(u, .25 + .15 * i, .30 + .15 * i)
            e.rotation_euler = (0, .16 * r * math.sin(lt * 45 + i), .05 * r * math.sin(lt * 38))
            e.location.z = h(e.location.x, e.location.y) + .15 + .03 * r * abs(math.sin(lt * 21 + i))
        g = math.sin(lt * 8)
        bu(T, t, lt, b, .02, .45, .05 + .03 * g, z=h(0, .4) - .10, look=(.5 * math.sin(lt * 4), .0), wide=1.2, brow=1, tilt=.04 * g, arms=(1.6 + .2 * g, 1.6 - .2 * g), blink=9)
        cam((lerp(-.7, .45, ease(u)), lerp(-1.65, -1.45, u), lerp(.75, .95, u)), (.05, .3, lerp(.82, .88, u)), 22, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_you(S, T):
    """Perhaps the one who watches us now will know the answer one day. Ziad stands up, comes to the lens, looks straight in, half a smile; one palm open towards you; behind him the sun reaches the water."""
    h, fog = dawn(6, 1.15, c=(0, 3.4))
    z = X.ziad((0, 0, 0), 0, cap=False)
    A.key(1.15, (0, .1, 1.3), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        k = ease(seg(u, .05, .55))
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (.03 * g, lerp(1.1, .25, k), h(0, lerp(1.1, .25, k)) + .010 * abs(math.sin(lt * 5)) * (u < .55)), (0, 0, .04 * g)
        q = ease(seg(u, .55, .75))
        zi(T, t, z, (lerp(.26, .24, q), lerp(-.20, -.46, q), lerp(.98, 1.20, q), .0, .05), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(-.25, .0, k), pitch=lerp(.05, -.02, k), brows=.8, blink=lt - 1.5)
        cam((lerp(-.45, .10, ease(u)), lerp(-1.65, -1.50, u), lerp(1.30, 1.42, u)), (0, .3, lerp(1.24, 1.38, u)), 25, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_point(S, T):
    """You! Yes, you! Burghi pushes up from below into the picture, much too near, one claw pointed directly at your nose; taps on the glass: tock, tock; the picture shakes."""
    h, fog = dawn(7, 1.15, c=(0, 3.4))
    b = X.burghi()
    A.key(1.15, (0, .1, 1.2), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        k = ease(seg(u, .0, .18))
        tk = [math.exp(-9 * max(0, u - a)) * (u > a) for a in (.30, .62)]
        bu(T, t, lt, b, .0, .22, .0, z=h(0, .2) + lerp(-.8, .05, k), look=(0, .05), wide=1.15, brow=1, tilt=.06 * math.sin(lt * 6), arms=(1.62, 1.1), blink=9)
        b.rotation_euler.x = .12
        s = .02 * (tk[0] + tk[1])
        cam((lerp(-.28, .16, u) + s * math.sin(lt * 60), -1.02, lerp(1.24, 1.30, u) + s * math.cos(lt * 53)), (.02, .1, 1.24), 23, roll=lerp(-.08, .05, u) + s)
        return {}
    return anim


def s_write(S, T):
    """Write to us: who woke the heart? On the water, leaves with a small light each come floating from all sides, with a pencil as mast; they gather round the stone on which the frog sits; on it the bell with the long cord: still no hand on it."""
    h, fog = dawn(8, 1.1, c=(0, 1.8), rx=3.2, ry=2.1)
    K.prim("uv_sphere", "ms", mat("ms_0", (.13, .19, .035), .95, bump=1.6, bscale=26, col2=(.26, .24, .05), cscale=4), None, loc=(0, 1.25, .04), scale=(.46, .34, .22), segments=60, ring_count=34)
    F = X.Frog((0, 1.18, .245), .05, 1.0)
    G = []
    q = random.Random(6)
    for i in range(18):
        e = K.empty("bo", (0, 0, 0))
        X.leaf(e, (0, 0, .012), .15, (0, 4, 1, 2)[i % 4], rot=(0, 0, q.uniform(0, 6)), seed=i, curl=.3)
        K.prim("cylinder", "bo", (X.AMB(), X.CREAM(), X.RUST())[i % 3], e, loc=(0, 0, .13), radius=.011, depth=.20, vertices=14)
        K.prim("cone", "bo", X.CREAM(), e, loc=(0, 0, .245), radius1=.011, radius2=.001, depth=.03, vertices=14)
        K.prim("uv_sphere", "bo", K.pbr("flm", (1, .5, .08), .4, emit=(1, .46, .06), es=4.), e, loc=(.05, -.02, .05), scale=(.010, .010, .020), segments=14, ring_count=10)
        a = 2 * PI * i / 18 + q.uniform(-.1, .1)
        G.append((e, a, q.uniform(.62, 1.05), q.uniform(0, 6)))
    A.key(1.1, (0, 1.2, .4), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        k = ease(seg(u, .0, .9))
        F.set(ice=0, look=(.3 * math.sin(lt * 1.3), .1), breathe=lt * 4)
        for e, a, r, p in G:
            rr = lerp(r + 1.5, r, k)
            aa = a + .7 * (1 - k)
            e.location = (1.35 * rr * math.cos(aa), 1.3 + .85 * rr * math.sin(aa), ZW + .004)
            e.rotation_euler = (.06 * math.sin(lt * 2 + p), .06 * math.cos(lt * 1.7 + p), .5 * math.sin(.4 * lt + p))
        cam((lerp(.85, -.35, ease(u)), lerp(-.95, -1.05, u), lerp(1.45, 1.05, u)), (0, 1.25, lerp(.22, .30, u)), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def cave(k=1., seed=1):
    """A narrow cave of ochre stone: floor, roof and walls in one bent skin; dark. Axis along y."""
    K.world((.010, .016, .012), .6 * k)
    m = K.pbr("cvs", (.20, .13, .055), .75, bump=1.6, bscale=2.6, col2=(.075, .062, .038), cscale=1.1, coat=.25)
    n, l = 90, 90
    v = []
    for i in range(n):
        a = 2 * PI * i / n
        for j in range(l):
            y = -2.6 + 13. * j / (l - 1)
            r = 1.55 + .35 * math.sin(y * .8 + seed) + .55 * K.fbm(1.6 * math.cos(a), 1.6 * math.sin(a), y * .55 + seed, 4) + .10 * K.ridge(3 * math.cos(a) + y, 3 * math.sin(a), seed, 3)
            z = 1.15 + r * math.sin(a) * .92
            v.append((r * math.cos(a) * 1.12 + .5 * math.sin(y * .35), y, max(z, .02 * math.sin(3 * a) + .05 * K.fbm(r * math.cos(a), y, seed, 3))))
    K.mesh("cv", v, [(i * l + j, i * l + j + 1, ((i + 1) % n) * l + j + 1, ((i + 1) % n) * l + j) for i in range(n) for j in range(l - 1)], m, None)


def s_follow(S, T):
    """And follow us, for in the next film... Ziad on the pond's edge; he turns a stone at his feet with the shoe: below it no earth, but a black hole out of which warm breath rises; his face lights up from below, he lowers the lantern on a rope."""
    h, fog = dawn(9, 1.05, c=(0, 3.6))
    K.prim("cylinder", "ho", mat("hol", (.004, .005, .004), 1.), None, loc=(.42, -.10, h(.4, -.1) + .012), scale=(1.2, .8, 1), radius=.34, depth=.012, vertices=60)
    q = random.Random(3)
    for i in range(16):
        a = i * PI / 8
        I.stone((.42 + .44 * math.cos(a), -.10 + .30 * math.sin(a), h(.4, -.1) + .03), q.uniform(.07, .12), i, None, K.pbr("hst", (.30, .22, .11), .8, bump=.8, bscale=6), sub=3)
    z = X.ziad((0, 0, 0), 0, cap=False)
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=30, s=.85)
    RP = K.tube("rp", [(0, 0, 0)] * 3, .010, mat("rpm", (.42, .30, .13), .9), None)
    BR = [K.prim("uv_sphere", "brh", X.PUFF(.26), None, segments=24, ring_count=14) for _ in range(6)]
    X.thin(*BR)
    A.key(1.05, (0, .2, 1.1), warm=(1, .74, .40))

    def anim(t, lt, u):
        fog(t)
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-.22, .42, h(-.2, .4)), (0, 0, .28)
        k = ease(seg(u, .20, 1.))
        zi(T, t, z, (.44, -.46, 1.18 + .02 * g, .2, .7), (-.24, -.26, 1.04, .2, .4), 1, yaw=lerp(-.10, .15, seg(u, .4, .6)), pitch=lerp(.0, .16, seg(u, .4, .6)), brows=.9, blink=lt - 1.2)
        bpy.context.view_layer.update()
        H = z.matrix_world @ Vector((.45, -.50, 1.19 + .02 * g))
        zl = lerp(.72, .02, k)
        CL.location = (H.x + .02 * g, H.y, zl)
        A.pts(RP, [tuple(H), (H.x + .01 * g, H.y, (H.z + zl + .33) / 2), (H.x + .02 * g, H.y, zl + .31)])
        for i, o in enumerate(BR):
            f = (lt * .45 + i / 6) % 1
            o.location = (.42 + .08 * math.sin(i * 2. + 3 * f), -.10, h(.4, -.1) + .05 + .8 * f)
            s = (.05 + .14 * f) * (1 - f) ** .5
            o.scale = (s, s, s)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.95, -1.65, u), lerp(1.25, 1.35, u)), (.05, .2, lerp(1.10, .82, ease(u))), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_seal(S, T):
    """A cave closed for five million years! Down the shaft with the lantern: layers of stone run past upwards, shells, a layer of ash, of red clay, one after another, deeper, until the light falls into a hall and finds no floor."""
    K.world((.008, .012, .010), .5)
    c = [K.pbr("ly%d" % i, a, .85, bump=1.5, bscale=3.2, col2=b, cscale=1.4) for i, (a, b) in enumerate((((.30, .22, .11), (.20, .14, .06)), ((.13, .095, .05), (.09, .065, .035)), ((.38, .30, .16), (.30, .22, .10)), ((.27, .10, .035), (.20, .08, .03)), ((.10, .11, .075), (.07, .08, .05))))]
    n, zz = 80, 0.
    q = random.Random(4)
    for s in range(16):
        hh = q.uniform(.5, 1.2)
        v = []
        for j in range(9):
            for i in range(n):
                a = 2 * PI * i / n
                r = 1.0 + .16 * K.fbm(2 * math.cos(a), 2 * math.sin(a), (zz - hh * j / 8) * 1.4, 4) + .05 * (s % 2)
                v.append((r * math.cos(a), r * math.sin(a), zz - hh * j / 8 + .05 * math.sin(3 * a + s) * (j in (0, 8))))
        K.mesh("ly", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(8) for i in range(n)], c[s % 5], None)
        for _ in range(5):
            a = q.uniform(0, PI)
            K.prim("uv_sphere", "sh", X.CREAM(), None, loc=(.98 * math.cos(a), .98 * math.sin(a), zz - q.uniform(.1, hh)), scale=(.05, .03, .035), rot=(a, 0, a), segments=18, ring_count=12)
        zz -= hh - .03
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=40, s=.8)
    RP = K.tube("rp", [(0, .15, 6), (0, .15, -20)], .010, mat("rpm", (.42, .30, .13), .9), None)

    def anim(t, lt, u):
        z_ = lerp(-1.0, zz - 1.0, u ** 1.25)
        g = .12 * math.sin(lt * 2.4)
        CL.location, CL.rotation_euler = (g, .15, z_), (0, .3 * g, lt * .6)
        RP.location.x = g * .9
        cam((.35 * math.sin(lt * .9), -.72, z_ + lerp(.95, .55, u)), (g * .5, .25, z_ + .05), 20, roll=lt * .16)
        return {}
    return anim


def s_empty(S, T):
    """An empty cave? What is exciting about that? In the hall below: Burghi, upside down on the rope, lantern in the claw, bored; behind him in the black, for the time of a blink, two rows of small wet lights: are they drops?"""
    cave(1.2, 2)
    b = X.burghi(hat=False)
    K.tube("rp", [(0, .55, 4.), (.0, .55, 2.05)], .014, mat("rpm", (.42, .30, .13), .9), None)
    CL, LL, fl = X.candlelamp((0, 0, 0), watt=46, s=.9)
    q = random.Random(5)
    EY = []
    for i in range(14):
        for s in (-1, 1):
            m = K.pbr("eyl%d" % i, (.9, .6, .2), .1, coat=1., emit=(1, .62, .16), es=0)
            x, y, z_ = q.uniform(-1.2, 1.2), q.uniform(3.2, 6.), q.uniform(.3, 1.9)
            EY.append((K.prim("uv_sphere", "ey", m, None, loc=(x + s * .035, y, z_), radius=.016, segments=12, ring_count=8), m, i))
    A.key(.35, (0, .3, 1.1), warm=(1, .74, .40))

    def anim(t, lt, u):
        g = math.sin(lt * 1.5)
        bu(T, t, lt, b, .0, .55, .15 * g, z=2.30, look=(.1, lerp(.2, -.2, u)), wide=.4, brow=-.3, tilt=.05 * g, arms=(1.2, 2.2), blink=lt - 1.)
        b.location = (.10 * g, .55, 2.28)
        b.rotation_euler = (0, PI + .10 * g, .25 * math.sin(lt * .8))
        bpy.context.view_layer.update()
        CL.location = claw(1) + Vector((.0, -.05, -.35))
        k = math.sin(PI * seg(u, .62, .90))
        for o, m, i in EY:
            next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = 2.2 * k * (math.sin(lt * 7 + i * 2.) > -.6)
        cam((lerp(-.55, .45, ease(u)), lerp(-1.45, -1.25, u), lerp(1.05, 1.2, u)), (.0, .6, lerp(1.30, 1.28, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_dark(S, T):
    """It is not empty. In the dark there is somebody who lives there. Ziad's face, half in the lantern light; he turns the wick down, down; the wall behind him, that we took for stone, takes a step to the side."""
    cave(1.0, 5)
    z = X.ziad((0, 0, 0), 0, cap=False)
    CL, LL, fl = X.candlelamp((.40, -.25, .62), watt=40, s=1.)
    K.prim("uv_sphere", "rk", K.pbr("cvs", (.20, .13, .055), .75, bump=1.6, bscale=2.6, col2=(.075, .062, .038), cscale=1.1), None, loc=(.42, -.18, .28), scale=(.42, .32, .34), segments=50, ring_count=30)
    m = K.pbr("bug", (.34, .20, .075), .35, coat=.8, bump=.5, bscale=14, sss=.15)
    BG = K.empty("bg", (0, 0, 0))
    K.prim("uv_sphere", "bg", m, BG, loc=(0, 0, 0), scale=(.42, .20, .30), segments=50, ring_count=30)
    K.prim("uv_sphere", "bg", m, BG, loc=(-.48, -.02, .02), scale=(.20, .15, .17), segments=40, ring_count=26)
    LG = [(K.tube("bg", [(0, 0, 0)] * 4, .030, m, BG, [1.2, 1, .7, .3]), s, i) for s in (-1, 1) for i in range(4)]
    AN = [K.tube("bg", [(0, 0, 0)] * 4, .014, m, BG, [1, .8, .5, .2]) for _ in range(2)]
    A.key(.45, (0, .2, 1.3), warm=(1, .72, .36))

    def anim(t, lt, u):
        k = 1 - .86 * ease(seg(u, .35, .85))
        LL.data.energy = 40 * k * (1 + .06 * math.sin(lt * 21))
        fl.scale = (.011 * k, .011 * k, .028 * k)
        s_ = seg(u, .50, .95)
        BG.location = (lerp(-.85, -1.05, ease(s_)), 1.75, 1.45)
        BG.rotation_euler = (1.2, .15, .2)
        for o, s, i in LG:
            w_ = .06 * math.sin(lt * 13 + i * 1.7 + (s > 0) * PI) * (0 < s_ < 1)
            x = -.26 + .19 * i + w_
            A.pts(o, [(x * .8, -.08, s * .14), (x, -.05, s * .34), (x * 1.2 + w_, .10, s * .52), (x * 1.3 + w_, .22, s * .60)])
        for j, o in enumerate(AN):
            a = .3 * math.sin(lt * 3 + j * 2)
            A.pts(o, [(-.62, -.04, (j - .5) * .12), (-.85, -.10, (j - .5) * .3), (-1.05, -.06 + .1 * a, (j - .5) * .5), (-1.25, .02 + .2 * a, (j - .5) * .6)])
        g = math.sin(lt * 1.5)
        z.location, z.rotation_euler = (.02, .42, 0), (0, 0, .10)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.25, -.28, 1.08 + .02 * g, .2, .4), 1, yaw=lerp(.05, -.25, seg(u, .72, .85)), pitch=.02, brows=lerp(.4, 1, u), blink=lt - 1.1)
        cam((lerp(.45, -.15, ease(u)), lerp(-1.40, -1.20, u), lerp(1.30, 1.38, u)), (lerp(.02, -.06, u), .3, lerp(1.30, 1.36, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_feet(S, T):
    """Darkness; many small feet. Only a rim of green on a hundred legs that run over the floor towards the lens, past it, over it; between them two pairs of long feelers; no eyes anywhere."""
    cave(.8, 7)
    m = K.pbr("bug2", (.30, .17, .06), .3, coat=1., bump=.4, bscale=16, sss=.1)
    q = random.Random(8)
    G = []
    for i in range(13):
        E = K.empty("ct", (0, 0, 0))
        s = q.uniform(.6, 1.25)
        E.scale = (s,) * 3
        n = 7
        SG = [K.prim("uv_sphere", "ct", m, E, scale=(.070 - .004 * abs(j - 2), .060, .038), segments=24, ring_count=14) for j in range(n)]
        LG = [(K.tube("ct", [(0, 0, 0)] * 3, .010, m, E, [1.2, 1, .4]), j, sd) for j in range(n) for sd in (-1, 1)]
        AN = [K.tube("ct", [(0, 0, 0)] * 3, .008, m, E, [1, .7, .2]) for _ in range(2)]
        G.append((E, SG, LG, AN, q.uniform(-1.0, 1.0), q.random(), q.uniform(.8, 1.3)))
    K.light("AREA", (.4, 3.6, 1.9), 60, (.45, 1, .62), .6, (0, .4, 0)).visible_glossy = True
    K.light("AREA", (-1.2, -1.4, 1.3), 7, (1, .60, .26), .5, (0, .6, 0)).visible_glossy = False

    def anim(t, lt, u):
        for E, SG, LG, AN, x, p, v in G:
            y = lerp(3.6, -1.7, (p + u * v * .9) % 1)
            E.location = (x * (.6 + .15 * y) + .10 * math.sin(3 * y + 9 * p), y, .075)
            E.rotation_euler.z = .3 * math.cos(3 * y + 9 * p)
            for j, o in enumerate(SG):
                o.location = (.018 * math.sin(lt * 9 - j * .9 + 9 * p), .085 * j, .010 * math.sin(lt * 11 - j))
            for o, j, sd in LG:
                a = lt * 26 - j * 1.1 + (sd > 0) * PI + 9 * p
                c = SG[j].location
                A.pts(o, [(c.x + sd * .05, .085 * j, 0), (c.x + sd * .13, .085 * j + .03 * math.sin(a), .055), (c.x + sd * .19, .085 * j + .06 * math.sin(a), -.065 + .04 * max(0, math.cos(a)))])
            for j, o in enumerate(AN):
                sd = 2 * j - 1
                w_ = .06 * math.sin(lt * 7 + j * 2 + 9 * p)
                A.pts(o, [(sd * .03, -.05, .01), (sd * .10 + w_, -.20, .09), (sd * .16 + 2 * w_, -.36, .03)])
        cam((lerp(-.35, .25, u), lerp(-1.05, -.80, u), lerp(.30, .20, u)), (.0, .9, .10), 22, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_off(S, T):
    """Turn off the camera! Burghi's face, giant, crooked, lit from below by the lantern; on his head sits a pale, many-legged somebody and feels his eye; the claw comes at the lens: black."""
    cave(1., 9)
    b = X.burghi(hat=False)
    HD = bpy.data.objects["b_head"]
    m = K.pbr("bug3", (.62, .48, .24), .35, coat=.9, bump=.4, bscale=16, sss=.25)
    E = K.empty("wh", (.02, -.02, .50), HD)
    for j in range(6):
        K.prim("uv_sphere", "wh", m, E, loc=(-.20 + .08 * j, 0, .03 + .035 * math.sin(PI * j / 5)), scale=(.058, .070, .045), segments=26, ring_count=16)
    LG = [(K.tube("wh", [(0, 0, 0)] * 3, .010, m, E, [1.2, 1, .4]), j, s) for j in range(6) for s in (-1, 1)]
    AN = [K.tube("wh", [(0, 0, 0)] * 4, .008, m, E, [1.1, .9, .6, .2]) for _ in range(2)]
    CL, LL, fl = X.candlelamp((.05, -.62, .42), watt=20, s=.8)
    HN = K.prim("uv_sphere", "hn", mat("blk", (.004, .004, .004), 1.), None, scale=(.30, .06, .26), segments=30, ring_count=18)
    A.key(.35, (0, .1, 1.3), warm=(1, .72, .36))

    def anim(t, lt, u):
        g = math.sin(lt * 31)
        bu(T, t, lt, b, .02 * g, .22, .05 + .04 * g, z=.05 + .02 * abs(g), look=(.15, .55 * (1 - seg(u, .45, .6))), wide=1.2, brow=1, tilt=.10 + .04 * g, arms=(1.4, lerp(1.4, 1.62, seg(u, .55, .75))), blink=9)
        for o, j, s in LG:
            a = lt * 12 + j + (s > 0) * PI
            x = -.20 + .08 * j
            A.pts(o, [(x, s * .05, .03), (x + .02 * math.sin(a), s * .13, .07), (x + .04 * math.sin(a), s * .19, -.03)])
        for j, o in enumerate(AN):
            w_ = .05 * math.sin(lt * 6 + 2 * j)
            A.pts(o, [(.22, (j - .5) * .05, .04), (.30, -.12 + (j - .5) * .10, .10 + w_), (.26, -.28 + (j - .5) * .12, .02 + w_), (.16 + w_, -.36 + (j - .5) * .10, -.16)])
        k = ease(seg(u, .72, .93))
        HN.location = (lerp(.7, .0, k), lerp(-.55, -.78, k), lerp(.75, 1.22, k))
        HN.scale = (lerp(.10, .55, k), .06, lerp(.09, .45, k))
        HN.hide_render = k <= 0
        cam((.02 + .01 * g, -1.00, 1.24 + .008 * g), (.0, .1, 1.25), 23, roll=.14 - .06 * u + .01 * g)
        return {}
    return anim
