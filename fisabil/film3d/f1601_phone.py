"""FILM 16, scene 1: the red telephone.

Lines: 0 B who is calling us in the middle of the night? | (he lifts the receiver; one low call out of the deep) 1 B Ziad! this is not a human being! | 2 Z no; and it has been calling like this for a long time | 3 B since when? | 4 Z scientists heard it for the first time in 1989 | 5 B and who answered it? |
6 Z we know nobody who answered it | 7 B and what does it look like? | 8 Z nobody has ever seen it! | 9 B all these years, and not one picture?! | 10 Z we have only its voice | 11 B then this is its night; turn the radio on!
"""
import math
import random

try:
    import bpy
    import cast as C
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "Woods Hole 2005"), (8, 8, "Smithsonian 2015")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ring)), dict(t0=T.we(0) + .15, f=live(s_lift)), dict(t0=w(1) - .3, f=live(s_human)), dict(t0=w(2) - .3, f=live(s_thread)), dict(t0=w(3) - .3, f=live(s_since)), dict(t0=w(4) - .3, f=live(s_dial)), dict(t0=w(5) - .3, f=live(s_who)),
            dict(t0=w(6) - .3, f=live(s_field)), dict(t0=w(7) - .3, f=live(s_shape)), dict(t0=w(8) - .3, f=live(s_below)), dict(t0=w(9) - .3, f=live(s_photo)), dict(t0=w(10) - .3, f=live(s_only)), dict(t0=w(11) - .3, f=live(s_on))]


def night(amp=1., moon=(9, 15), k=1.):
    """The sea at night with moonlight. Returns the Sea."""
    K.world((.010, .030, .026), 1)
    D.nightsky(1.25, moon)
    K.light("SUN", (moon[0] if moon else 4, 30, 14), 1.3 * k, (1, .84, .52), .03, (0, 0, 0))
    K.light("AREA", (0, 9, 12), 900 * k, (.42, 1, .74), 6, (0, 2, 0)).visible_glossy = False
    return D.Sea(amp)


def ride(SE, o, x, y, t, dz=0., k=1.):
    """Put o on the water at (x, y) and tilt it with the waves."""
    h = SE.h(x, y, t)
    a, b = SE.h(x + .5, y, t) - SE.h(x - .5, y, t), SE.h(x, y + .5, t) - SE.h(x, y - .5, t)
    o.location = (x, y, h + dz)
    o.rotation_euler = (math.atan(b) * k, -math.atan(a) * k, o.rotation_euler.z)
    return h


def lamp_(par, loc=(0, 0, .5), p=26):
    """An oil lamp."""
    e = K.empty("olp", loc, par)
    V.lathe("ol", [(0, 0), (.07, 0), (.08, .02), (.05, .05), (.05, .06)], D.BRASS(), e, n=30)
    K.prim("uv_sphere", "ol", D.AMBER(5.), e, loc=(0, 0, .11), scale=(.036, .036, .055), segments=20, ring_count=14)
    V.lathe("ol", [(.055, .17), (.03, .20), (0, .21)], D.BRASS(), e, n=30)
    for i in range(4):
        a = i * PI / 2 + .7
        K.tube("ol", [(.058 * math.cos(a), .058 * math.sin(a), .05), (.066 * math.cos(a), .066 * math.sin(a), .11), (.056 * math.cos(a), .056 * math.sin(a), .175)], .004, D.BRASS(), e)
    l = K.light("POINT", (0, -.10, .16), p, (1, .62, .22), .08, None, e)
    l.visible_glossy = False
    return e


def crew(SE, x=-1.65, y=.2, rot=0., s=1.):
    """Burghi and Ziad in their rowing boat. Returns (E, b, z, move(t))."""
    E = L.rowboat((x, y, 0), rot, s, (.07, .26, .15))
    b = D.burghi()
    z = D.ziad((0, 0, 0), 0)
    lamp_(E, (1.02, 0, .30), 22)

    def move(t):
        ride(SE, E, x, y, t, -.10, .7)
        bpy.context.view_layer.update()
        return E.matrix_world
    return E, b, z, move


def sit(M, o, p, rot):
    """Stand o at p in the boat's space, turned by rot, without the tilt."""
    v = M @ Vector(p)
    o.location, o.rotation_euler = v, (0, 0, rot)
    return v


def ear_phone(P, b, side=1):
    """The handset at Burghi's ear (side 1 = his +x side); call after bu() and the buoy's move."""
    bpy.context.view_layer.update()
    H = bpy.data.objects["b_head"]
    M = P.E.matrix_world.inverted() @ (H.matrix_world @ Matrix.Translation((side * .43, -.10, .20)) @ Matrix.Rotation(PI / 2, 4, "Z") @ Matrix.Rotation(side * PI / 2 - .2, 4, "Y"))
    P.H.location, P.H.rotation_euler = M.to_translation(), M.to_euler()
    P.cord()


def s_ring(S, T):
    """A black-green sea, a huge moon, and in the middle of nothing a fat buoy with a red telephone that rings and rings. Out of the dark a small boat with an oil lamp comes: Burghi rows with both hands, late for the call."""
    SE = night(1., (4.5, 12))
    BU, P, lamp = D.buoy((.55, 1.1, 0), 1.)
    E, b, z, mv = crew(SE, -1.7, .7)
    D.key(.75, (-1.0, .2, 1.1))

    def anim(t, lt, u):
        SE.tick(t)
        ride(SE, BU, .55, 1.1, t, 0, .8)
        P.ring(t)
        lamp(.5 + .5 * (math.sin(t * 6.9) > -.35))
        k = ease(seg(u, .0, .75))
        x = lerp(-7.2, -1.55, k)
        ride(SE, E, x, .35, t, -.10, .7)
        bpy.context.view_layer.update()
        M = E.matrix_world
        r = math.sin(lt * 4.2)
        v = sit(M, z, (-.62, 0, .16), .8)
        zi(T, t, z, (.26, -.40, 1.0, -1., .3), (-.10, -.44, 1.35, -1.5, .3), 1., brows=.6, yaw=.2, blink=lt - 1.2)
        v = M @ Vector((.42, -.02, .10))
        bu(T, t, lt, b, v.x, v.y, .9, z=v.z, look=(.7, .1), wide=.8, brow=.5, nod=.10 * r, tilt=.06 * r, arms=(1.3 + .5 * r, 1.3 - .5 * r), blink=lt - 2.1)
        cam((lerp(3.0, .9, ease(u)), lerp(-5.6, -4.5, ease(u)), lerp(1.0, 1.55, u)), (lerp(.5, -.35, ease(u)), 1.0, lerp(1.35, 1.25, u)), lerp(24, 28, u), roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_lift(S, T):
    """He lifts the receiver. Silence. Then, out of the depth under the buoy, a thin ribbon of gold light comes up through the black water, climbs up the cord into the receiver, and trembles there: one low, long call."""
    SE = night(.8, (-7, 15))
    BU, P, lamp = D.buoy((0, 0, 0), 1.)
    b = D.burghi()
    VO = D.Voice()
    D.key(.85, (.4, -.1, 1.4))
    GL = K.light("POINT", (0, -.8, .1), 0, (1, .58, .10), .3)
    GL.visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        h = ride(SE, BU, 0, .35, t, 0, .5)
        lamp(.9)
        bu(T, t, lt, b, 1.02, .10, -.95, z=h + .20, look=(-.6, -.2), wide=lerp(.3, 1.3, seg(u, .35, .5)), brow=lerp(.4, -.9, seg(u, .35, .5)), arms=(1.2, 2.45), nod=.10, blink=lt - .8)
        k = ease(seg(u, .05, .25))
        if k > 0:
            ear_phone(P, b, -1)
            q = P.H.location.copy()
            P.H.location = Vector((0, 0, .232)).lerp(q, k)
            P.cord()
        bpy.context.view_layer.update()
        e = P.H.matrix_world.translation
        c = Vector((-.05, -.62, h + .42))
        path = [(-3.4 + 1.6 * a, -1.2 + .3 * a, h - .05 + SE.a * .02) for a in np.linspace(0, 1, 60)] + [tuple(Vector((-1.8, -.9, h - .02)).lerp(c, a) + Vector((0, 0, .15 * math.sin(PI * a)))) for a in np.linspace(0, 1, 50)] + [tuple(c.lerp(e, a) + Vector((0, -.25 * math.sin(PI * a), 0))) for a in np.linspace(0, 1, 60)]
        g = seg(u, .28, .60) * 1.3
        VO.set(path, t, .075, .016, lambda a: ease(seg(g - a, 0, .15)) * (1 - ease(seg(u, .86, 1.))), 12, 7)
        GL.data.energy = 40 * ease(seg(u, .35, .5)) * (.7 + .3 * math.sin(t * 9))
        cam((lerp(-1.6, .2, ease(u)), lerp(-3.4, -2.9, u), lerp(.75, 1.5, ease(u))), (lerp(.1, .55, u), 0, lerp(1.0, 1.42, ease(u))), 27, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_human(S, T):
    """Ziad! This is not a human being! He holds the receiver far away from himself with a stretched arm; the gold thread sways in front of his eyes like a snake; the springs of his neck shiver."""
    SE = night(.8, (-5, 13))
    b = D.burghi()
    P = D.Phone((0, 0, 0), 1.35)
    P.E.location = (0, 0, -30)
    VO = D.Voice()
    H2 = K.empty("hh", (0, 0, 0))
    for o in list(P.H.children):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        c.parent = H2
    H2.scale = (1.35,) * 3
    D.key(1.0, (0, 0, 1.2))
    E = L.rowboat((0, .3, 0), 0, 1., (.07, .26, .15))
    lamp_(E, (1.02, 0, .30), 22)

    def anim(t, lt, u):
        SE.tick(t)
        ride(SE, E, -.3, .25, t, -.10, .6)
        h = SE.h(0, 0, t)
        s = .018 * math.sin(lt * 40)
        bu(T, t, lt, b, -.20 + s, .1, .35, z=h, look=(.9, -.1), wide=1.3, brow=-1., tilt=-.16, arms=(1.4, 1.62), blink=9)
        bpy.context.view_layer.update()
        R.hold(b, H2, 1, (0, -.04, .02), (0, 1.35 + .05 * math.sin(lt * 31), .5))
        bpy.context.view_layer.update()
        hd = H2.matrix_world.translation.copy()
        e = hd + Vector((.05, -.05, .16))
        path = [tuple(e + Vector((-.05 - .62 * a + .10 * math.sin(a * 7 + lt * 2), -.20 * a, .10 + .55 * math.sin(a * 2.4) + .06 * math.sin(lt * 3 + a * 5)))) for a in np.linspace(0, 1, 60)]
        VO.set(path, t, .040, .011, lambda a: 1 - .8 * a, 7, 8)
        cam((lerp(.9, .1, ease(u)), lerp(-2.5, -2.1, u), h + lerp(1.1, 1.3, u)), (.10, 0, h + 1.12), 30, roll=lerp(.09, -.02, u))
        return {}
    return anim


def s_thread(S, T):
    """No. And it has been calling like this for a long time. Ziad stands in the bow, lifts the lamp; the gold thread leaves the boat, runs over the back of every wave, and out to the edge of the world."""
    SE = night(1.2, (-10, 17))
    E, b, z, mv = crew(SE, .0, .4, .35)
    VO = D.Voice(420, name="vfar", side=(.2, 0, 1))
    D.key(.8, (-.2, 0, 1.4))

    def anim(t, lt, u):
        SE.tick(t)
        M = mv(t)
        E.rotation_euler.z = .35
        sit(M, z, (-.35, -.02, .16), .35)
        zi(T, t, z, (.30, -.40, 1.36, -1.6, .3), (-.24, -.30, .98, -1., .3), 1., brows=.3, yaw=.5, blink=lt - 1.3)
        v = M @ Vector((.62, 0, .10))
        bu(T, t, lt, b, v.x, v.y, .75, z=v.z, look=(.9, .3), wide=.7, brow=-.3, arms=(.9, 1.1), blink=lt - 2.)
        P = []
        for a in np.linspace(0, 1, 200):
            y = .6 + 46 * a ** 1.5
            x = 1.3 + 2.2 * math.sin(a * 5) + 5 * a
            P.append((x, y, SE.h(x, y, t) + .10 + .5 * a))
        VO.set(P, t, .10, .020, lambda a: ease(seg(u * 1.6 - a, 0, .2)) * (1 + 3.2 * a), 26, 6)
        cam((lerp(-2.4, -1.2, ease(u)), lerp(-4.2, -3.7, u), lerp(1.3, 2.3, ease(u))), (lerp(.2, 1.2, u), 3, 1.2), lerp(27, 24, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_since(S, T):
    """Since when? Burghi leans over the edge of the boat, nose to nose with his own mirror picture in the black water, and asks the sea."""
    SE = night(.35, (3, 10))
    b = D.burghi()
    E = L.rowboat((.3, .55, 0), 0, 1., (.07, .26, .15))
    lamp_(E, (.86, 0, .30), 30)
    D.key(.9, (0, 0, .9))
    q = L.foam(None, 10, .02) if False else None

    def anim(t, lt, u):
        SE.tick(t)
        h = ride(SE, E, .3, .55, t, -.08, .5)
        bu(T, t, lt, b, -.05, .32, .15 + .1 * math.sin(lt * 1.4), z=h + .06, look=(-.1, -.9), wide=.9, brow=.3, nod=.42, arms=(1.2, 1.2), blink=lt - 1.)
        b.rotation_euler.x = .30
        cam((lerp(-1.1, .5, ease(u)), lerp(-2.7, -2.3, u), lerp(.55, .85, u)), (0, 0, .82), 29, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_dial(S, T):
    """Scientists heard it for the first time in 1989. The dial of the telephone fills the picture and turns back by itself, clack, clack; and behind it, over the sea, more than thirty years of moons race backwards across the sky."""
    SE = night(.7, None)
    BU, P, lamp = D.buoy((0, 0, 0), 1.)
    m = K.pbr("moo2", (.9, .62, .22), .8, emit=(1, .66, .20), es=.85)
    MO = [K.prim("uv_sphere", "moo", m, None, radius=1.0, segments=40, ring_count=24) for _ in range(9)]
    D.key(1.0, (0, -.3, 1.1))

    def anim(t, lt, u):
        SE.tick(t)
        ride(SE, BU, 0, .4, t, 0, .3)
        lamp(.7)
        P.lift()
        g = lt * 2.3
        P.R.rotation_euler.z = -.50 * (math.floor(g) + ease(seg(g % 1, 0, .5))) * 1.
        for i, o in enumerate(MO):
            f = (i / 9 - lt * .42) % 1
            a = PI * f
            o.location = (22 * math.cos(a), 44, 1.5 + 15 * math.sin(a))
            ph = (i % 5) / 4
            o.scale = (max(.12, abs(1 - ph)), 1, 1)
        cam((lerp(.9, -.25, ease(u)), lerp(-1.9, -1.35, ease(u)), lerp(1.15, 1.35, u)), (lerp(0, .05, u), .3, lerp(1.05, 1.0, u)), lerp(27, 30, u), roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_who(S, T):
    """And who answered it? Burghi puts the receiver on the water like a boat and pushes it gently: hello? It floats away on its cord, alone."""
    SE = night(.55, (-6, 11))
    b = D.burghi()
    E = L.rowboat((-.6, .5, 0), .2, 1., (.07, .26, .15))
    lamp_(E, (1.0, 0, .30), 26)
    H2 = K.empty("hh", (0, 0, 0))
    P = D.Phone((0, 0, -30), 1.)
    for o in list(P.H.children):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        c.parent = H2
    H2.scale = (1.5,) * 3
    VO = D.Voice()
    D.key(.9, (-.4, 0, 1.0))

    def anim(t, lt, u):
        SE.tick(t)
        h = ride(SE, E, -.6, .5, t, -.08, .5)
        bu(T, t, lt, b, -.75, .30, .55, z=h + .06, look=(.8, -.5), wide=.6, brow=-.4, nod=.16, arms=(1.0, 1.5 - .5 * u), blink=lt - 1.4)
        x, y = lerp(-.05, .62, ease(u)), lerp(-.30, -.70, ease(u))
        ride(SE, H2, x, y, t, .05, 1.)
        H2.rotation_euler = (H2.rotation_euler.x + PI, H2.rotation_euler.y, .4 + .7 * u)
        c = H2.location
        VO.set([tuple(Vector(c) + Vector((.9 * a, -.1 * a, .06 + .45 * a))) for a in np.linspace(0, 1, 30)], t, .05, .010, lambda a: math.sin(PI * a), 5, 6)
        cam((lerp(-.6, .7, ease(u)), lerp(-3.1, -2.8, u), lerp(.8, 1.1, u)), (lerp(-.3, .25, u), 0, lerp(.95, .72, u)), 29, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_field(S, T):
    """We know nobody who answered it. The camera rises: the sea is full of buoys, hundreds, each with its red telephone, all silent, all receivers down; only one of them is lit and rings."""
    SE = night(.9, (12, 19))
    BU, P, lamp = D.buoy((0, 0, 0), 1.)
    bpy.context.view_layer.update()
    q = random.Random(2)
    me = [o for o in bpy.context.scene.objects if o.parent == BU or (o.parent and o.parent.parent == BU) or (o.parent and o.parent.parent and o.parent.parent.parent == BU)]
    OT = []
    for i in range(46):
        x, y = q.uniform(-26, 26), q.uniform(3.5, 40)
        if abs(x) < 2.2 and y < 7:
            continue
        E = K.empty("bcp", (x, y, 0))
        E.rotation_euler.z = q.uniform(0, 6)
        E.rotation_euler.z = q.uniform(-.8, .8)
        for o in me:
            if o.type in ("MESH", "CURVE"):
                c = o.copy()
                bpy.context.scene.collection.objects.link(c)
                c.parent = E
                c.matrix_parent_inverse = Matrix()
                c.matrix_local = BU.matrix_world.inverted() @ o.matrix_world
        OT.append((E, x, y))
    dk = K.pbr("dkl", (.25, .10, .02), .4)
    for E, _, _ in OT:
        for c in E.children:
            if c.data.materials and c.data.materials[0].name.startswith("bylm"):
                c.material_slots[0].link = "OBJECT"
                c.material_slots[0].material = dk
    K.light("AREA", (-3, -5, 6), 500, (1, .80, .50), 3, (0, 1, .5)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        ride(SE, BU, 0, 1.0, t, 0, .8)
        P.ring(t)
        lamp(.5 + .5 * (math.sin(t * 6.9) > -.35))
        for E, x, y in OT:
            ride(SE, E, x, y, t, 0, .8)
        k = ease(u)
        cam((lerp(.8, -1.2, k), lerp(-3.0, -8.5, k), lerp(1.5, 6.2, k)), (0, lerp(1, 7, k), lerp(1.2, .4, k)), lerp(30, 25, k), roll=lerp(-.04, .06, u))
        return {}
    return anim


FIGS = {                                                                         # outlines the thread draws: closed curves, about 2 wide
    "octo": [(-.10, .95), (.42, .80), (.55, .40), (.40, .10), (.80, -.10), (1.0, -.55), (.80, -.50), (.55, -.25), (.45, -.80), (.28, -.35), (.10, -.95), (-.05, -.35), (-.30, -.90), (-.35, -.30), (-.75, -.70), (-.65, -.15), (-1.0, -.10), (-.50, .15), (-.62, .55), (-.40, .85)],
    "pot": [(-.25, .55), (0, .75), (.25, .55), (.60, .35), (.95, .45), (1.05, .10), (.70, -.10), (.55, -.45), (.25, -.60), (-.25, -.60), (-.55, -.45), (-.65, -.15), (-1.0, .10), (-1.15, .45), (-.95, .40), (-.62, .18), (-.52, .35), (-.40, .50), (-.33, .53), (-.28, .55)],
    "snake": [(-1.2, .10), (-1.0, .45), (-.65, .42), (-.35, .05), (-.05, -.25), (.30, -.10), (.55, .30), (.95, .45), (1.25, .15), (1.35, .0), (1.20, .05), (.95, .25), (.65, .10), (.40, -.35), (0, -.55), (-.40, -.30), (-.65, .10), (-.85, .15), (-1.0, .0), (-1.15, -.02)],
}


def s_shape(S, T):
    """And what does it look like? Over the water in front of Burghi the gold thread draws one answer after the other: an octopus, a snake of the sea, a teapot; he shakes his head three times."""
    SE = night(.6, (-11, 18))
    b = D.burghi()
    E = L.rowboat((-1.2, .3, 0), .1, 1., (.07, .26, .15))
    lamp_(E, (.9, 0, .30), 20)
    VO = D.Voice(420, side=(0, 0, 1), es=1.3)
    D.key(.9, (-.9, 0, 1.0))

    def curve(P):
        P = np.array(P + P[:1])
        s = np.linspace(0, len(P) - 1, 160)
        return np.column_stack([np.interp(s, range(len(P)), P[:, i]) for i in (0, 1)])
    F = [curve(FIGS[k]) for k in ("octo", "snake", "pot")]
    F = [np.column_stack([np.convolve(np.r_[f[-7:-1, i], f[:, i], f[1:7, i]], np.ones(13) / 13, "valid") for i in (0, 1)]) for f in F]

    def anim(t, lt, u):
        SE.tick(t)
        h = ride(SE, E, -1.2, .3, t, -.08, .5)
        bu(T, t, lt, b, -1.15, .15, .75, z=h + .06, look=(.8, .4), wide=.8, brow=.3 * math.sin(lt * 5), yaw=.25 * math.sin(lt * 9) * (seg(u % .333, .2, .22)), arms=(1.1, 1.9), blink=lt - 1.5)
        g = min(2.999, u * 3)
        i = int(g)
        k = ease(seg(g % 1, .72, 1.)) if i < 2 else 0
        f = F[i] * (1 - k) + F[min(2, i + 1)] * k
        VO.set(np.column_stack([.95 + 1.15 * f[:, 0], np.full(len(f), 1.2), 1.62 + .1 * math.sin(lt * 1.7) + 1.15 * f[:, 1]]), t, .010, .026, 1., 24, 6)
        cam((lerp(-.9, .6, ease(u)), lerp(-4.3, -3.9, u), lerp(1.1, 1.4, u)), (.15, .3, 1.35), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_below(S, T):
    """Nobody has ever seen it! Under water: far above, as small as a nutshell, the boat with its lamp on a silver ceiling; and between it and us, without a sound, something passes that does not end."""
    tk = D.deep(1.15, "green", 380, ((-12, 12), (-6, 24), (-8, 9)))
    WH = D.Whale(1.9, ((.010, .040, .036), (.016, .055, .048), (.030, .080, .062)), face=False)
    E = L.rowboat((1.0, 9, 7.6), .3, 1.25, (.20, .09, .02))
    l = K.light("POINT", (1.0, 8, 7.0), 520, (1, .62, .18), .3)
    l.visible_glossy = False
    K.prim("uv_sphere", "gl", D.AMBER(6.), None, loc=(1.8, 8.4, 7.75), radius=.16, segments=24, ring_count=14)
    n = 90
    X, Y = np.meshgrid(np.linspace(-40, 40, n), np.linspace(-10, 50, n))
    CE = K.mesh("cei", np.column_stack([X.ravel(), Y.ravel(), 0 * X.ravel()]).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("ceil", (.02, .16, .11), .08, emit=(.10, .62, .40), es=.10, coat=1., bump=.6, bscale=.7), None)

    def anim(t, lt, u):
        tk(t)
        z = 7.9 + .22 * np.sin(.6 * X + .8 * t) + .16 * np.sin(.9 * Y - .7 * X + 1.1 * t)
        CE.data.vertices.foreach_set("co", np.column_stack([X.ravel(), Y.ravel(), z.ravel()]).astype(np.float32).ravel())
        CE.data.update()
        E.location.z, E.rotation_euler.x = 7.75 + .10 * math.sin(lt * 1.3), .06 * math.sin(lt * 1.1)
        WH.E.location, WH.E.rotation_euler = (lerp(15, -11, u), 8.5, 1.5 + .3 * math.sin(lt * .7)), (.10, .04 * math.sin(lt * .7), .10)
        WH.bend(lt * 1.7, .45)
        cam((lerp(-1.6, 1.0, ease(u)), -4.5, lerp(-3.6, -2.4, u)), (lerp(.6, .2, u), 9, lerp(3.4, 2.6, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_photo(S, T):
    """All these years, and not one picture?! Burghi with an old camera on a strap; flash after flash over empty water; the pictures that fall out of it are all black; they float round the boat like dark leaves."""
    SE = night(.6, (7, 12))
    b = D.burghi()
    E = L.rowboat((0, .5, 0), 0, 1., (.07, .26, .15))
    lamp_(E, (-1.0, 0, .30), 22)
    CM = K.empty("cmr", (0, 0, 0))
    K.prim("cube", "cm", D.LEATH(), CM, scale=(.13, .055, .085), size=2, bevel=.014)
    V.lathe("cm", [(0, 0), (.062, 0), (.066, .05), (.050, .07), (.046, .05), (0, .045)], D.BRASS(), CM, n=40).rotation_euler = (PI / 2, 0, 0)
    K.prim("uv_sphere", "cm", K.pbr("cml", (.01, .05, .04), .03, coat=1.), CM, loc=(0, -.055, 0), scale=(.045, .02, .045), segments=30, ring_count=18)
    V.lathe("cm", [(.010, 0), (.030, .02), (.085, .055), (.090, .055), (.035, .012), (.010, -.01)], D.STEEL(), CM, n=40).location = (.10, .02, .10)
    fm = K.pbr("fls", (1, 1, .9), .3, emit=(1, .95, .75), es=0)
    K.prim("uv_sphere", "cm", fm, CM, loc=(.10, .01, .145), radius=.030, segments=24, ring_count=14)
    FL = K.light("POINT", (.3, -1.0, 1.4), 0, (1, .95, .78), .06)
    PH = []
    pm, pb = K.pbr("ppr", (.80, .74, .58), .6), K.pbr("pbl", (.004, .008, .007), .15, coat=1.)
    q = random.Random(4)
    for i in range(16):
        e = K.empty("pho", (0, 0, 0))
        K.prim("cube", "ph", pm, e, scale=(.105, .125, .003), size=2)
        K.prim("cube", "ph", pb, e, loc=(0, .018, .004), scale=(.088, .088, .001), size=2)
        PH.append((e, q.uniform(-1.9, 1.9), q.uniform(-1.5, -.45), q.uniform(0, 6), q.random()))
    D.key(.85, (0, 0, 1.1))
    HT = (.18, .42, .62, .80)

    def anim(t, lt, u):
        SE.tick(t)
        h = ride(SE, E, 0, .5, t, -.08, .5)
        f = sum(math.exp(-((u - a) * T.dur if False else (u - a) * 22) ** 2 * (1 if u > a else 9)) for a in HT)
        i = sum(u > a for a in HT)
        r = lerp((-.6, .5, -.3, .7, .1)[max(0, i - 1)], (-.6, .5, -.3, .7, .1)[min(4, i)], ease(min(1, max(0, (u - ((0,) + HT)[i]) * 9))))
        bu(T, t, lt, b, 0, .30, r, z=h + .06, look=(0, 0), wide=.9, brow=-.8, nod=.05, arms=(1.75, 1.75), blink=9)
        d = Vector((math.sin(r) * .56, .30 - math.cos(r) * .56, h + 1.06))
        CM.location, CM.rotation_euler = d, (0, 0, r)
        FL.location = d + Vector((math.sin(r) * .3, -math.cos(r) * .3, .2))
        FL.data.energy = 420 * f
        fm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 30 * f
        for j, (e, x, y, a, s) in enumerate(PH):
            k = seg(u * 1.25, j / 16 * .8, j / 16 * .8 + .16)
            ride(SE, e, x, y, t, .012, 1.)
            w = Vector(e.location)
            c = d + Vector((0, 0, -.1))
            p = c.lerp(w, k)
            p.z += .9 * math.sin(PI * k)
            e.location = p
            e.rotation_euler = (e.rotation_euler.x + 5 * (1 - k), e.rotation_euler.y + 4 * (1 - k), a)
            e.scale = (min(1, k * 8) + 1e-3,) * 3
        cam((lerp(1.2, -.6, ease(u)), lerp(-3.5, -3.1, u), lerp(1.3, 1.9, u)), (0, -.1, lerp(.95, .75, u)), 29, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_only(S, T):
    """We have only its voice. The gold thread lies in Ziad's open hands, wound like wool, warm on his face; it trembles once more."""
    SE = night(.5, (-4, 11))
    z = D.ziad((0, .25, 0), .05)
    VO = D.Voice(420, es=1.3)
    D.key(.55, (0, 0, 1.45))
    GL = K.light("POINT", (0, -.42, 1.36), 16, (1, .60, .14), .12)
    GL.visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        k = .015 * math.sin(lt * 1.6)
        zi(T, t, z, (.13, -.44, 1.13 + k, -1.25, 1.2), (-.13, -.44, 1.13 + k, -1.25, 1.2), 1., brows=.5, yaw=.05 * math.sin(lt), pitch=.16, blink=lt - 1.5)
        a = np.linspace(0, 1, 260)
        r = .10 + .035 * np.sin(a * 23)
        g = a * 2 * PI * 7 + lt * .9
        VO.set(np.column_stack([r * np.cos(g), -.24 + r * .7 * np.sin(g), 1.25 + k + .055 * np.sin(a * 2 * PI * 3 + 1) + .02 * a]), t, .010, .0065, 1., 40, 7)
        GL.data.energy = 15 + 5 * math.sin(t * 9)
        cam((lerp(.55, -.35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.55, 1.48, u)), (0, 0, lerp(1.40, 1.46, u)), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_on(S, T):
    """Then this is its night: turn the radio on! The rock with the old lighthouse, dark; one window after another lights up in amber; then the beam goes out over the sea like an arm, over the little boat, over us."""
    SE = night(1.2, (15, 20), .9)
    LH, beam = D.lighthouse((2.2, 13, .6), .95, 1.)
    D.rocks((2.2, 13), 4.6, 26, 3, -.1, (.8, 2.0))
    E = L.rowboat((-2.4, 2.2, 0), .5, 1., (.07, .26, .15))
    lamp_(E, (1.0, 0, .30), 60)
    b, z = D.burghi(), D.ziad((0, 0, 0), .4)
    GM = next(o.data.materials[0] for o in LH.children if o.data and o.type == "MESH" and o.data.materials[0].name.startswith("lhg")).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    PL = next(o for o in LH.children if o.type == "LIGHT")
    K.light("AREA", (-4, -3, 5), 260, (1, .80, .50), 2, (-2.4, 2.2, 1)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        k = seg(u, .18, .34)
        fl = k * (.3 + .7 * (math.sin(lt * 23) > -.2)) if k < 1 else 1
        GM.default_value, PL.data.energy = .03 + 1.5 * fl, 760 * fl
        beam(-2.9 + 2.3 * ease(seg(u, .30, 1.)), 1.3 * ease(seg(u, .32, .45)))
        ride(SE, E, -2.4, 2.2, t, -.10, .7)
        bpy.context.view_layer.update()
        M = E.matrix_world
        sit(M, z, (-.55, 0, .16), PI - .9)
        zi(T, t, z, None, None, 0, yaw=-.2, blink=9)
        v = M @ Vector((.45, 0, .10))
        bu(T, t, lt, b, v.x, v.y, .4, z=v.z, look=(.3, .3), wide=.7, brow=.8, arms=(2.0, 2.7 + .2 * math.sin(lt * 7)), blink=lt - 1.2)
        cam((lerp(-3.6, -2.6, ease(u)), lerp(-3.6, -4.6, u), lerp(1.6, 2.6, ease(u))), (lerp(-1.6, .3, ease(u)), 8, lerp(2.2, 5.0, ease(u))), lerp(27, 22, ease(u)), roll=lerp(.06, -.05, u))
        return {}
    return anim
