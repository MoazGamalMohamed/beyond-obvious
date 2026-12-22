"""FILM 4, scene 13: the verdict. Then he understands.

Lines: 0 B so my client is innocent! | 1 Z innocent. I withdraw the charge | (lava confetti) 2 B calm down! you will burn the court! | (silence: the line in the rock, the moving star) 3 B Ziad... he has understood | 4 Z yes |
5 B the victim is the judge | (one soft coo) 6 B do we say something to him | 7 Z no. just stay with him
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
    from f403_accused import Smoke
    from f406_line import cliff, fossil, warm
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_confetti",)
SOURCES = []
PARTY = dict(top=(.10, .02, .22), mid=(.80, .12, .30), low=(1., .56, .14), sun=(-.5, 1, .12))
NIGHT = dict(top=(.004, .008, .035), mid=(.012, .04, .11), low=(.05, .13, .20), sun=None, k=.9)


def shots(T):
    w = T.w
    e2 = T.we(2)
    return [dict(t0=0, f=live(s_free)), dict(t0=w(1) - .3, f=live(s_withdraw)), dict(t0=T.we(1) + .1, f=live(s_confetti)), dict(t0=w(2) - .3, f=live(s_calm)), dict(t0=e2 + .25, f=live(s_line)),
            dict(t0=e2 + 1.45, f=live(s_star)), dict(t0=w(3) - .3, f=live(s_understood)), dict(t0=w(4) - .3, f=live(s_yes)), dict(t0=w(5) - .3, f=live(s_victim)), dict(t0=T.we(5) + .2, f=live(s_coo)),
            dict(t0=w(6) - .3, f=live(s_tell)), dict(t0=w(7) - .3, f=live(s_stay))]


def stars(n=500, seed=2, lo=.02):
    r = random.Random(seed)
    m = K.pbr("sta", (1, 1, 1), .5, emit=(.85, .92, 1), es=5.)
    p = K.prim("ico_sphere", "sp", m, None, subdivisions=1, radius=1.)
    p.hide_render = True
    for i in range(n):
        a, z = r.uniform(-.2, PI + .2), r.uniform(lo, .95)
        q = math.sqrt(1 - z * z)
        o = bpy.data.objects.new("st", p.data)
        bpy.context.scene.collection.objects.link(o)
        o.location = Vector((q * math.cos(a), q * math.sin(a), z)) * 58
        o.scale = (r.uniform(.03, .10),) * 3


def quiet(seed, n=26, r0=6.):
    h, P = Q.jungle(seed, n=n, r0=r0, **NIGHT)
    stars()
    return h, P


def moon(k=1., tgt=(0, 0, 1.4)):
    return [K.light("AREA", (4, 3, 6), 620 * k, (.45, .62, 1), 2.5, tgt), K.light("AREA", (-3, -4.5, 3), 170 * k, (1, .72, .50), 2., tgt), K.light("AREA", (3, -4, 3), 110 * k, (.5, .65, 1), 2., tgt)]


def star(size=.10, col=(1, .80, .45)):
    """The new star: a small hot point with a thin tail."""
    E = K.empty("nst")
    K.prim("ico_sphere", "n0", K.pbr("ns0", col, .5, emit=(1, .72, .35), es=14.), E, subdivisions=3, radius=size)
    K.prim("cone", "n1", K.pbr("ns1", col, .5, emit=(1, .50, .18), es=3.), E, loc=(0, 0, size * 7), radius1=size * .55, radius2=size * .02, depth=size * 14, vertices=16)
    return E


def aim(o, d):
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()


def s_free(S, T):
    """The champion's arm goes up, with the champion's lawyer on it."""
    h, P = Q.jungle(131, n=36, r0=6., **PARTY)
    V = Q.Volcano(1.05)
    V.R.location = (.35, .4, 0)
    b = Q.burghi(True)
    B = [Q.baby((x, .3, 0), a, 1.) for x, a in ((-1.75, .4), (2.0, -.4))]
    warm(1.1, (0, 0, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t)
        q = abs(math.sin(lt * 6))
        k = ease(seg(lt, .4, .8))
        V.pose(t, smile=lerp(-.2, 1, k), brow=lerp(-.6, .4, k), look=(-.5, 0), arms=(lerp(.3, 2.5, k), .5), hop=.07 * q * k, blink=lt - .5)
        place(b, -.78, -.42, lerp(0, .30, k) + .10 * q * k, .25)
        C.act(t, 1.1 * T.amp(t, "B"), look=(.1, .2), wide=.4, brow=1, tilt=.08 * math.sin(lt * 6), arms=(2.5, 2.6 * k + .3), blink=lt - .9)
        for i, (R, e) in enumerate(B):
            R.location.z = .14 * abs(math.sin(lt * 7 + i))
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.2, -3.7, u), lerp(.9, 1.4, u)), (-.05, 0, 1.32), 27, roll=lerp(-.11, .07, u))
        return {}
    return anim


def s_withdraw(S, T):
    """The chains come off. They were his size the whole time, he only had to be told."""
    h, P = Q.jungle(132, n=28, r0=6., **PARTY)
    V = Q.Volcano(.95, chains=False)
    V.R.location, V.R.rotation_euler.z = (1.0, .75, 0), -.2
    z = Q.ziad((-.45, 0, 0), .15)
    v, f = Q.leaf("ch", L=.56, W=.20, n=14, bend=.1, fold=.06)
    gm = K.pbr("chl", (.10, .50, .12), .4, coat=.4)
    A = K.empty("lf")
    HF = []
    for q in (-1, 1):                                                                 # the charge sheet, torn in two
        o = K.mesh("lh", v, f, gm, A)
        K.keep(o, (lambda c: c.x < .004) if q < 0 else (lambda c: c.x > -.004))
        HF.append((o, q))
    r = random.Random(3)
    ch = K.pbr("chn", (.62, .64, .70), .25, 1.)
    LK = [(K.prim("torus", "lk", ch, None, major_radius=.055, minor_radius=.016, major_segments=24, minor_segments=10), r.uniform(-.5, .5), r.uniform(0, 3), r.uniform(.7, 1.2), i) for i in range(16)]
    warm(1.05, (0, 0, 1.4))
    k1 = T.w(1, 1) - T.w(1) + .4

    def anim(t, lt, u):
        Q.sway(P, t)
        q = ease(seg(lt, k1, k1 + .25))
        hands(z, ((.10, -.42, 1.32, .1, .9), (-.10, -.42, 1.32, .1, .9)), ((.40, -.38, 1.42, .3, .5), (-.40, -.38, 1.42, .3, .5)), q)
        K.face(z, brows=.25, lids=0, jaw=T.amp(t, "Z"), yaw=.12, pitch=0, blink=lt - .6)
        for o, s in HF:
            o.location = (-.45 + s * .33 * q, -.44, 1.08 + .06 * q)
            o.rotation_euler = (-PI / 2 + PI, s * .55 * q, 0)
        a = max(0, lt - k1 - .1)
        for o, x, p, s, i in LK:
            o.location = (1.0 + x * 1.2 + .5 * x * min(a, .5), -.15 - .3 * min(a, .6), max(.03, .62 + .22 * math.sin(i) - 3.6 * a * a * s))
            o.rotation_euler = (p + a * 4 * (a < .55), p, i)
        V.pose(t, smile=lerp(-.3, 1, q), brow=.4, look=(-.7, -.1 * q), arms=(.5 + .8 * q, .5 + .8 * q), blink=lt - .4)
        cam((lerp(.9, .1, ease(u)), lerp(-2.7, -2.9, u), lerp(1.2, 1.45, u)), (.15, 0, 1.30), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_confetti(S, T):
    """The happiest eruption in history."""
    h, P = Q.jungle(133, n=42, r0=6.5, **PARTY)
    V = Q.Volcano(1.1, chains=False)
    V.R.location = (0, .6, 0)
    B = [Q.baby((x, y, 0), a, 1.) for x, y, a in ((-1.9, .1, .4), (1.95, .1, -.4), (-1.3, -.7, .2), (1.4, -.75, -.2))]
    r = random.Random(4)
    ms = [K.pbr("lc%d" % i, (.35, .05, .01), .5, emit=c, es=e) for i, (c, e) in enumerate((((1, .10, .01), 1.4), ((1, .30, .02), 1.8), ((1, .60, .10), 2.2)))] + [K.pbr("cf%d" % i, c, .5) for i, c in enumerate(((.10, .65, .85), (.95, .15, .45), (.98, .85, .15)))]
    O = []
    for i in range(260):
        g = i % 6
        o = K.prim("ico_sphere", "gl", ms[g], None, subdivisions=2, radius=r.uniform(.03, .065)) if g < 3 else K.prim("cube", "cn", ms[g], None, scale=(.035, .003, .055), size=2)
        O.append((o, r.uniform(0, 2 * PI), r.uniform(.25, 1.35), r.uniform(4.6, 7.0), r.uniform(0, .9), r.uniform(-6, 6)))
    Lp = K.light("POINT", (0, .3, 3.2), 0, (1, .45, .12), .4)
    warm(1., (0, 0, 1.6))

    def anim(t, lt, u):
        Q.sway(P, t, 2)
        c = seg(lt, 0, .22)
        up = ease(seg(lt, .22, .36))
        V.pose(t, smile=1, brow=.6, look=(0, .6 * up), sq=.16 * c * (1 - up) - .10 * up * math.exp(-4 * max(0, lt - .36)), arms=(2.6 * up, 2.6 * up), hop=.10 * abs(math.sin(lt * 9)) * up, blink=9)
        for o, a, vr, vz, d, s in O:
            x = lt - .26 - d
            if x <= 0:
                o.location = (0, .6, -3)
                continue
            z = 2.5 + vz * x - 4.9 * x * x
            o.location = (vr * x * 1.6 * math.cos(a), .6 + vr * x * 1.6 * math.sin(a) - .6 * x, max(.04, z))
            o.rotation_euler = (s * x, s * 1.4 * x, s)
        Lp.data.energy = 420 * up * (.8 + .2 * math.sin(lt * 25))
        for i, (R, e) in enumerate(B):
            R.rotation_euler.x = -.35 * up
            R.location.z = .12 * abs(math.sin(lt * 8 + i)) * up
        cam((lerp(-1.4, .6, ease(u)), lerp(-4.2, -5.0, u), lerp(.8, 1.2, u)), (0, .2, lerp(1.4, 2.25, up)), 24, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_calm(S, T):
    """Burghi puts out his own wig."""
    h, P = Q.jungle(134, n=32, r0=6., **PARTY)
    b = Q.burghi(True)
    V = Q.Volcano(1., chains=False)
    V.R.location, V.R.rotation_euler.z = (1.35, 1.2, 0), -.2
    r = random.Random(5)
    fm = [K.pbr("wf%d" % i, (.4, .06, .01), .5, emit=c, es=e) for i, (c, e) in enumerate((((1, .10, .01), 1.6), ((1, .34, .03), 2.4), ((1, .70, .20), 3.)))]
    H = bpy.data.objects["b_head"]
    FL = [(K.prim("cone", "fl", fm[i % 3], H, radius1=.05, radius2=.002, depth=.20, vertices=16), r.uniform(-.16, .16), r.uniform(-.05, .2), r.uniform(0, 6)) for i in range(12)]
    X = K.empty("ext")
    rd = K.pbr("exr", (.90, .03, .02), .2, coat=1.)
    K.prim("cylinder", "x0", rd, X, radius=.10, depth=.36, vertices=44, bevel=.03)
    K.prim("cylinder", "x1", K.pbr("exk", (.03, .03, .03), .4), X, loc=(0, 0, .21), radius=.035, depth=.08, vertices=24)
    K.tube("x2", [(0, 0, .22), (-.14, 0, .28), (-.22, 0, .20)], .018, K.pbr("exk", (.03, .03, .03), .4), X)
    wm = K.pbr("fmw", (.95, .97, 1), .9, sss=.3)
    FO = [(K.prim("ico_sphere", "fo", wm, None, subdivisions=3, radius=1.), r.uniform(0, 1), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.7, 1.3)) for _ in range(46)]
    warm(1.05, (0, 0, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t, 1.6)
        place(b, -.30, -.10, 0, .12 * math.sin(lt * 5))
        C.act(t, 1.1 * T.amp(t, "B"), look=(.3, .7), wide=.8, brow=1, tilt=.10 * math.sin(lt * 9), arms=(.9, 1.7 + .2 * math.sin(lt * 9)), blink=9)
        k = 1 - ease(seg(lt, .9, 1.5))
        for o, x, y, p in FL:
            s = k * (.75 + .35 * math.sin(lt * 15 + p))
            o.location = (x, y, .50 + .08 * s)
            o.rotation_euler = (.15 * math.sin(lt * 11 + p), .2 * math.sin(lt * 9 + p), 0)
            o.scale = (s + 1e-3, s + 1e-3, 1.2 * s + 1e-3)
        X.location, X.rotation_euler = (.14, -.42, 1.02), (0, -.35, .1)
        for o, a, x, y, s in FO:
            q = (lt * 1.7 + a) % 1
            on = lt - q / 1.7 > .55
            p0, p1 = Vector((-.08, -.42, 1.26)), Vector((-.32, -.05, 1.92))
            o.location = p0.lerp(p1, q) + Vector((x * .16 * q, y * .14 * q, .12 * math.sin(PI * q)))
            o.scale = ((.02 + .075 * q) * s * on * min(1, 5 * (1 - q)) + 1e-4,) * 3
        V.pose(t, smile=.6, brow=.6, look=(-.7, 0), wide=.3, arms=(1.8, 1.8), blink=lt - .7)
        cam((lerp(1.0, -.2, ease(u)), lerp(-2.6, -2.9, u), lerp(1.2, 1.5, u)), (.05, 0, 1.40), 28, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_line(S, T):
    """The party is a long way off. His small hand does not quite reach the black line."""
    Q.dusk(**NIGHT)
    stars(220)
    g, h = Q.ground(135)
    E, bd = cliff(w=13, top=8.5, line=3.35, seed=3, th=.075, depth=.5)
    E.location, E.rotation_euler.z = (-2.35, 1.2, 0), .62
    fossil("ribs", (-1.4, .35, 2.2), .9, rot=(0, .1, .62))
    J = Q.Rex()
    J.R.location, J.R.scale, J.R.rotation_euler.z = (.85, .5, 3.45), (1.,) * 3, -.95
    moon(1.05, (-.4, .4, 3.2))
    K.light("AREA", (-1.0, -3.2, 4.5), 130, (1, .80, .58), 1.2, (-1.2, .8, 3.3))

    def anim(t, lt, u):
        J.pose(t, look=(0, -.1), lids=lerp(.30, .18, u), pitch=.10, jaw=0, yaw=lerp(-.25, .05, ease(u)), arms=(lerp(.3, 1.25, ease(seg(u, .1, .7))), .3), blink=9)
        cam((lerp(1.9, 1.2, u), lerp(-4.3, -3.8, u), lerp(3.5, 3.3, u)), (-.20, .4, 3.35), 30, roll=lerp(.02, -.015, u))
        return {}
    return anim


def s_star(S, T):
    """In the great yellow eye, one light is moving."""
    K.world((.01, .02, .05), .6)
    J = Q.Rex(body=False)
    J.R.location = (0, 0, 1.6)
    moon(.75, (0, 0, 1.7))
    N = star(.10)
    J.pose(0)
    bpy.context.view_layer.update()
    gl = K.prim("uv_sphere", "gst", K.pbr("ns0", (1, .8, .45), .5, emit=(1, .72, .35), es=14.), None, scale=(.008,) * 3, segments=16, ring_count=10)
    gt = K.prim("cone", "gtl", K.pbr("ns1", (1, .8, .45), .5, emit=(1, .50, .18), es=3.), gl, radius1=.55, radius2=.02, depth=9, vertices=12)

    def anim(t, lt, u):
        J.pose(t, look=(lerp(-.25, .30, ease(u)), .35), lids=.10, pitch=-.05, blink=9)
        bpy.context.view_layer.update()
        p = J.eyes[1][0].matrix_world.translation.copy()
        d = Vector((lerp(-.42, .42, u), -.90, lerp(.52, .20, u))).normalized()
        gl.location = p + d * .150
        v = Vector((1.1, 0, -.35)).normalized()
        gt.location = -v * 0
        gl.rotation_euler = (-v).to_track_quat("Z", "Y").to_euler()
        gt.location = (0, 0, 4.5)
        cam((p.x + lerp(.50, .30, u), p.y - lerp(1.55, 1.25, u), p.z + .12), tuple(p + Vector((-.02, 0, 0))), 34, roll=lerp(-.03, .02, u))
        return {}
    return anim


def s_understood(S, T):
    """They see his back."""
    h, P = quiet(136, 24)
    J = Q.Rex()
    J.R.location, J.R.rotation_euler.z = (.4, 3.4, 3.1), PI - .35
    b = Q.burghi(True)
    z = Q.ziad((.35, .15, 0), -.45)
    N = star(.16)
    moon(1., (0, .6, 1.4))

    def anim(t, lt, u):
        Q.sway(P, t, .4)
        J.pose(t, look=(0, .3), lids=.1, pitch=-.24, lean=0, blink=9)
        N.location = (lerp(-6, -2.5, u), 26, lerp(13.5, 12.3, u))
        aim(N, Vector((-1, 0, .34)))
        place(b, -.55, -.10, 0, lerp(PI - .5, .65, ease(seg(lt, .05, .5))))
        C.act(t, .7 * T.amp(t, "B"), look=(.6, .3), wide=.3, brow=.9, tilt=.06, arms=(.2, .5), blink=lt - .7)
        hands(z, HANG)
        K.face(z, brows=.3, lids=-.05, jaw=0, yaw=-.35, pitch=0, blink=lt - .9)
        cam((lerp(-.7, .2, ease(u)), lerp(-3.4, -3.0, u), lerp(1.1, 1.3, u)), (.0, .4, lerp(1.55, 1.50, u)), 26, roll=lerp(-.04, .02, u))
        return {}
    return anim


def s_yes(S, T):
    h, P = quiet(137, 20)
    z = Q.ziad((0, 0, 0), .20)
    moon(.9, (0, 0, 1.6))

    def anim(t, lt, u):
        Q.sway(P, t, .4)
        hands(z, HANG)
        K.face(z, brows=.35, lids=-.20, jaw=.8 * T.amp(t, "Z"), yaw=lerp(.05, .18, u), pitch=lerp(.0, .10, ease(u)), blink=lt - .35)
        cam((lerp(-.35, -.18, u), lerp(-1.35, -1.20, u), 1.58), (.02, 0, 1.63), 34, roll=lerp(.02, -.01, u))
        return {}
    return anim


def s_victim(S, T):
    """The king of the dinosaurs, from below, for the last time."""
    h, P = quiet(138, 26, 7.)
    J = Q.Rex()
    J.R.location = (0, 1.0, 3.05)
    b = Q.burghi(True)
    N = star(.14)
    tr = K.prim("uv_sphere", "tear", K.pbr("ter", (.75, .9, 1), .02, coat=1., emit=(.3, .5, .8), es=.25), None, scale=(.035, .030, .048), segments=28, ring_count=20)
    moon(1.1, (0, .8, 2.8))
    K.light("AREA", (-1.6, -2.2, 1.0), 60, (1, .75, .5), 1., (0, .6, 3.0))

    def anim(t, lt, u):
        Q.sway(P, t, .4)
        J.pose(t, look=(lerp(-.3, .3, u), .5), lids=lerp(.25, .32, u), pitch=-.10, yaw=lerp(-.15, .10, u), arms=(.2, .2), blink=9)
        N.location = (lerp(-7, 4, u), 30, lerp(17.5, 14.5, u))
        aim(N, Vector((-1, 0, .28)))
        place(b, -.80, -.55, 0, 2.6)
        C.act(t, .7 * T.amp(t, "B"), look=(0, .8), wide=.2, brow=.7, nod=-.35, arms=(.2, .2), blink=9)
        tr.location = (0, 0, -5)
        cam((lerp(-1.5, -.7, ease(u)), lerp(-4.0, -4.3, u), lerp(.75, .95, u)), (-.10, .5, lerp(2.35, 2.45, u)), 25, roll=lerp(.04, -.02, u))
        return {}
    return anim


def s_coo(S, T):
    """One coo. The whole valley listens."""
    h, P = quiet(139, 46, 6.)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    A = [Q.trike((-2.5, -.3, 0), .35, .75), Q.baby((-1.2, -1.1, 0), .15, 1.05), Q.baby((1.3, -1.1, 0), -.15, 1.1)]
    V = Q.Volcano(.8, chains=False)
    V.R.location, V.R.rotation_euler.z = (2.6, -.2, 0), -.35
    N = star(.16)
    moon(.95, (0, .2, 1.9))


    def anim(t, lt, u):
        Q.sway(P, t, .4)
        k = math.sin(PI * seg(lt, .15, 1.45))
        J.pose(t, coo=.85 * k, look=(0, .2), lids=lerp(.35, .75, k), pitch=-.05 - .06 * k, arms=(.2, .2), blink=9)
        V.pose(t, smile=-.1, brow=-.3, look=(-.8, .3), blink=lt - .8)
        for i, (R, e) in enumerate(A):
            R.rotation_euler.x = -.10 * k
        N.location = (lerp(-6, 8, u), 34, lerp(17, 14, u))
        aim(N, Vector((-1, 0, .22)))
        cam((lerp(.8, .3, u), lerp(-5.6, -6.6, ease(u)), lerp(1.5, 2.0, u)), (0, .3, lerp(1.95, 2.15, u)), 26, roll=0)
        return {}
    return anim


def s_tell(S, T):
    """Small voices."""
    h, P = quiet(140, 22)
    b = C.robot()
    z = Q.ziad((.40, .0, 0), -.30)
    moon(.95, (0, 0, 1.3))

    def anim(t, lt, u):
        Q.sway(P, t, .4)
        place(b, -.42, -.05, 0, .55)
        C.act(t, .6 * T.amp(t, "B"), look=(.55, .45), wide=.15, brow=.8, tilt=.08, arms=(.2, .3), blink=lt - .7)
        hands(z, HANG)
        K.face(z, brows=.3, lids=-.15, jaw=0, yaw=-.25, pitch=.10, blink=lt - .4)
        cam((lerp(.7, .1, ease(u)), lerp(-2.7, -2.4, u), lerp(1.25, 1.35, u)), (.02, 0, 1.30), 29, roll=lerp(-.03, .02, u))
        return {}
    return anim


def s_stay(S, T):
    """Three of them on the edge of the valley, looking at one star."""
    Q.dusk(**NIGHT)
    stars(620, 5)
    K.terrain("gr", K.pbr("ghl", (.03, .055, .05), .95, bump=.9, bscale=10, col2=(.05, .08, .06), cscale=1.5), (30, 9), 130, lambda x, y: .08 * K.fbm(x * .6, y * .6, 3, 4) - .55 * max(0, y - 1.6) ** 1.4)
    L_ = K.terrain("lk", K.pbr("lak", (.01, .035, .06), .04, coat=1., bump=.12, bscale=2.), (120, 60), 60, lambda x, y: 0)
    L_.location = (0, 40, -5.)
    hl = K.pbr("hil", (.008, .018, .035), 1.)
    for i, (y, h_) in enumerate(((52, 5.), (60, 8.5))):
        n = 120
        v = []
        for k in range(n + 1):
            x = -70 + 140 * k / n
            v += [(x, y, -6), (x, y, -5 + h_ * (.35 + .8 * abs(K.fbm(x * .05 + i * 7, 0, 1, 5)) * 1.8))]
        K.mesh("hl", v, [(2 * k, 2 * k + 2, 2 * k + 3, 2 * k + 1) for k in range(n)], hl, None, smooth=False)
    J = Q.Rex()
    J.R.location, J.R.rotation_euler.z = (.95, .55, 2.55), PI
    b = Q.burghi(True)
    z = Q.ziad((-.62, .1, 0), PI)
    N = star(.24)
    K.light("AREA", (-3, 6, 4), 480, (.5, .68, 1), 2.5, (0, 0, 1.4))
    K.light("AREA", (3.5, -3.5, 3), 120, (1, .70, .48), 2., (0, 0, 1.4))
    K.light("AREA", (-3, -3.5, 2.6), 90, (.6, .75, 1), 1.5, (-1, 0, 1.2))
    P = Q.plants([(-3.6, .7, 0, .9, "t"), (3.9, .4, 0, 1.0, "t"), (-2.4, .5, 0, .8, "f")], 4)

    def anim(t, lt, u):
        Q.sway(P, t, .5)
        J.pose(t, look=(0, .3), lids=.2, pitch=-.10, yaw=.10, blink=9)
        place(b, -1.42, .05, 0, PI + lerp(-.1, .25, u))
        C.act(t, 0, look=(0, .3), nod=-.10, tilt=lerp(0, -.14, ease(u)), arms=(.2, .2), blink=9)
        hands(z, HANG)
        K.face(z, brows=0, lids=0, jaw=T.amp(t, "Z"), yaw=lerp(-.35, 0, ease(seg(u, .4, .8))), pitch=-.08, blink=9)
        N.location = (lerp(-10, 4, u), 50, lerp(17.5, 13.5, u))
        aim(N, Vector((-1, 0, .30)))
        cam((lerp(-.5, -.1, u), lerp(-3.6, -5.6, ease(u)), lerp(1.5, 2.2, u)), (-.1, 3, lerp(1.9, 2.5, u)), 26, roll=0)
        return {}
    return anim
