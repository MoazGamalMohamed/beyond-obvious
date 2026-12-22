"""FILM 2, scene 9: the witness that sees with its back. Atlantic: black and violet, the only colours are the ones that glow.

Lines: 0 Z who turned off the lamp | 1 B me, my head fell off | 2 Z I see nothing | 3 B but this one sees, it is a shrimp | 4 Z where are its eyes | 5 B I searched, no eye in its face | 6 Z because it sees... with its back |
7 B what does it see in the dark | 8 Z the water! the hot water glows, and we do not see it | 9 B then we have a witness, O shrimp who is the thief | 10 Z it points to... the water? | 11 B this witness is useless, water has no hand |
12 Z everybody here is without a hand, and the screws vanish | 13 B fix my head first, then we think | 14 Z done | 15 B this is my back
"""
import math
import random

try:
    import bpy
    import cast as C
    import f201_melt as M1
    import f205_snail as M5
    import f208_roses as M8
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
SOURCES = [(6, 6, "WHOI (Oceanus)"), (8, 8, "WHOI (Oceanus)")]
MAG, INK = (1, .16, .62), (.16, .10, .95)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dark)), dict(t0=w(1) - .25, f=live(s_headless)), dict(t0=w(2) - .25, f=live(s_blind)), dict(t0=w(3) - .25, f=live(s_lands)), dict(t0=w(4) - .15, f=live(s_where)),
            dict(t0=w(5) - .25, f=live(s_noeye)), dict(t0=w(6) - .25, f=live(s_back)), dict(t0=w(7) - .3, f=live(s_swarm)), dict(t0=w(8) - .25, f=live(s_vision)), dict(t0=w(8, 4) - .25, f=live(s_human)),
            dict(t0=w(9) - .3, f=live(s_court)), dict(t0=w(10) - .3, f=live(s_points)), dict(t0=w(11) - .25, f=live(s_fail)), dict(t0=w(11, 3) - .25, f=live(s_gloves)), dict(t0=w(12) - .3, f=live(s_lineup)),
            dict(t0=w(13) - .3, f=live(s_grope)), dict(t0=w(14) - .3, f=live(s_fixed)), dict(t0=w(15) - .25, f=live(s_wrong))]


def night(seed=23., amp=.5, k=1., towers=3, near=5, far=24):
    """Almost nothing: a violet breath at the back, black in front."""
    K.world((.003, .002, .008), 1)
    K.Fog(near, far, (.016, .008, .045), .85)
    V.glow("n1", INK, .17 * k, (-7, 22, 5), (22, 1, 15))
    V.glow("n2", MAG, .09 * k, (9, 21, 1), (18, 1, 10))
    V.ground(seed, (60, 60), 200, (.030, .026, .045), (.10, .035, .09), 0, amp, 3.)
    for i in range(towers):
        V.tower("nt%d" % i, 5 + 2 * i, 1., 80 + i, V.rock("ntm", .0), None, ((-6, 5, 0)[i], 11 + 2 * i, -.6), 4, 48, 80)
    K.light("AREA", (4.0, 3.2, 2.8), 150 * k, INK, 1.5, (0, 0, .9))
    K.light("AREA", (-4.0, 2.6, 1.6), 90 * k, MAG, 1.5, (0, 0, .9))
    return V.embers(60, ((-4, 4), (-2.5, 5), (0, 4)), 5, (.55, .75, 1), (.004, .010), 3.)


def drift(E, t):
    V.ember_move(E, t, ((-4, 4), (-2.5, 5), (0, 4)), -.12)


def torch(loc, tgt, e=500, col=(1, .90, .70), ang=34):
    l = K.light("SPOT", loc, e, col, .05, tgt, None, ang, .35)
    l.visible_camera = False
    return l


def aim(l, tgt):
    l.rotation_euler = (Vector(tgt) - l.location).to_track_quat("-Z", "Y").to_euler()


def offhead(loc, rot=(0, 0, 0)):
    """Burghi's head on the ground, away from his body."""
    E = K.empty("offh", loc)
    E.rotation_euler = rot
    bpy.data.objects["b_head"].parent = E
    return E


def pose(t, **k):
    C.act(t, **k)
    bpy.data.objects["b_head"].location = (0, 0, .03)


def shr(loc, rot=0., s=.5, name="shr", org=1.0):
    Q = Z5.shrimp(name)
    Q["root"].location, Q["root"].rotation_euler, Q["root"].scale = loc, (0, 0, rot), (s,) * 3
    for m in {sl.material for sl in Q["organ"].material_slots} if hasattr(Q["organ"], "material_slots") else {Q["organ"]}:
        Q["glow"] = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    Q["glow"].default_value = org
    return Q


def s_dark(S, T):
    """Black. Two white eyes blink, look left, look right; then a small lamp finds his chin."""
    E = night(k=.55)
    W, z = M8.machine((0, 0, 0))
    l = torch((.55, -1.55, 1.35), (0, -.1, 2.15), 0, (.62, .72, 1), 50)

    def anim(t, lt, u):
        drift(E, t)
        V.walk(W, t, 0)
        l.data.energy = 230 * ease(seg(lt, .35, .55)) * (1 if lt > .8 else .4 + .6 * (math.sin(lt * 50) > 0))
        hands(z, HANG, ((.30, -.50, 1.36, -1.4, .3), (-.24, -.46, 1.48, -1.4, .3)), ease(seg(lt, .4, .9)))
        K.face(z, brows=.8, lids=.9, jaw=T.amp(t, "Z"), yaw=.55 * math.sin(lt * 3.2), pitch=-.05, blink=lt - .25)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.9, -2.2, u), lerp(2.35, 2.0, u)), (0, -.1, 2.10), 33, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_headless(S, T):
    """The beam slides over the ground: a head, quite calm. Then up: the rest of him, waving."""
    E = night()
    b = M5.footless()
    b.location, b.rotation_euler = (.55, .55, 0), (0, 0, -.30)
    H = offhead((-.50, -.55, 0), (.0, .22, .25))
    l = torch((-1.6, -3.6, 2.7), (-.5, -.5, .2), 620)
    p = T.w(1, 1) - T.w(1) + .2

    def anim(t, lt, u):
        drift(E, t)
        k = ease(seg(lt, p + .2, p + .8))
        pose(t, amp=T.amp(t, "B"), look=(.2, .3), wide=.2, brow=.2, yaw=.3 + .1 * math.sin(t * 2), tilt=.22, arms=(.3, 2.3 + .35 * math.sin(t * 10)), blink=lt - .6)
        aim(l, (lerp(-.5, .35, k), lerp(-.5, .3, k), lerp(.25, .75, k)))
        l.data.spot_size = math.radians(lerp(20, 34, k))
        cam((lerp(-1.6, .3, ease(u)), lerp(-3.0, -3.5, u), lerp(.45, 1.0, u)), (lerp(-.45, .05, k), -.1, lerp(.35, .62, k)), 28, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_blind(S, T):
    """Ziad gropes over the glass, nose flat on the dome."""
    E = night(k=.8)
    W, z = M8.machine((0, 0, 0))
    torch((-1.0, -2.6, 1.3), (0, -.3, 2.1), 190, (.60, .70, 1), 44)

    def anim(t, lt, u):
        drift(E, t)
        V.walk(W, t, 0)
        a, q = .12 * math.sin(t * 5), .10 * math.sin(t * 6.3)
        hands(z, ((.34 + a, -.50, 1.50 + q, -1.4, .2), (-.34 + a, -.50, 1.52 - q, -1.4, .2)))
        K.face(z, brows=1, lids=.95, jaw=T.amp(t, "Z"), yaw=.4 * math.sin(t * 2.6), pitch=.05, lean=.12, blink=lt - .6)
        cam((lerp(.8, -.6, ease(u)), lerp(-2.2, -1.9, u), lerp(1.8, 2.2, u)), (0, -.15, 2.12), 32, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_lands(S, T):
    """A pale shrimp glides out of the dark and sits down on the screw of the loose head."""
    E = night()
    b = M5.footless()
    b.location = (1.2, 1.2, 0)
    H = offhead((-.05, -.35, 0), (0, .10, .10))
    Q = shr((0, 0, 0), 0, .42)
    l = torch((-1.4, -3.2, 2.2), (0, -.35, .4), 380, ang=30)
    p = T.w(3, 2) - T.w(3) + .15

    def anim(t, lt, u):
        drift(E, t)
        k = ease(seg(lt, -.2, p + .1))
        up = (1 - k)
        Q["root"].location = (lerp(1.9, .03, k), lerp(.9, -.38, k), .665 + 1.1 * up + .02 * math.sin(t * 4))
        Q["root"].rotation_euler = (-.10 * up, .15 * math.sin(t * 3) * up, lerp(-1.5, .45, k))
        Z5.shrimp_move(Q, t, 0, lerp(.35, 1.5, up))
        pose(t, amp=T.amp(t, "B"), look=(lerp(.9, .05, k), .9), wide=.4, brow=.3, yaw=.10, tilt=.10, nod=0, blink=lt - 1.4)
        cam((lerp(1.1, -.55, ease(u)), lerp(-2.7, -2.2, u), lerp(.55, .85, u)), (.0, -.35, lerp(.58, .50, u)), 30, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_where(S, T):
    """Through the glass: his face, very large, and the shrimp on the other side, with no face to speak of."""
    E = night(k=.8)
    W, z = M8.machine((0, 0, 0))
    Q = shr((.12, -1.32, 1.90), PI * .80, .46)
    torch((1.3, -2.4, 2.7), (.05, -.7, 1.95), 120, (.80, .85, 1), 50)
    torch((-1.2, -2.2, 1.2), (0, -.3, 2.1), 150, (1, .75, .85), 44)

    def anim(t, lt, u):
        drift(E, t)
        V.walk(W, t, 0)
        Q["root"].location = (.34 + .03 * math.sin(t * 2), -1.20, 1.93 + .02 * math.sin(t * 3))
        Z5.shrimp_move(Q, t, 0, .8)
        hands(z, GLASS)
        K.face(z, brows=.5, lids=.8, jaw=T.amp(t, "Z"), yaw=.20 * math.sin(t * 3) + .12, pitch=.08, lean=.14, blink=lt - .8)
        cam((lerp(-1.0, .2, ease(u)), lerp(-2.6, -2.35, u), lerp(2.2, 1.95, u)), (.10, -.6, 2.02), 33, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_noeye(S, T):
    """Round and round the shrimp's empty face; Burghi's head rolls after it."""
    E = night()
    b = M5.footless()
    b.location = (3, 3, 0)
    H = offhead((-.75, -.10, 0), (0, 0, 1.0))
    Q = shr((.42, -.25, .38), 0, .80)
    torch((-.4, -3.0, 2.1), (.3, -.4, .4), 330, ang=38)

    def anim(t, lt, u):
        drift(E, t)
        Q["root"].rotation_euler = (.05 * math.sin(t * 2), 0, lerp(-1.0, .35, ease(u)))
        Q["root"].location.z = .38 + .015 * math.sin(t * 3)
        Z5.shrimp_move(Q, t, 0, .6)
        H.location.x = -.75 + .10 * math.sin(t * 2.2)
        H.rotation_euler = (0, .28 * math.sin(t * 2.2), .95)
        pose(t, amp=T.amp(t, "B"), look=(.3 * math.sin(t * 4), .2 + .4 * math.sin(t * 2.7)), wide=.5, brow=-.3, blink=lt - 1.3)
        cam((lerp(1.5, -.1, ease(u)), lerp(-2.0, -2.4, u), lerp(.45, .85, u)), (lerp(.25, .0, u), -.3, .38), 28, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_back(S, T):
    """It turns its back on us, and the back looks at us: two ribbons of light."""
    E = night(k=.9)
    Q = shr((0, 0, .8), .3, 1.35, org=.0)
    K.light("AREA", (-1.6, -2.4, 2.8), 60, (.7, .8, 1), .8, (0, 0, .8))
    L = K.light("POINT", (0, -.15, 1.45), 0, MAG, .15)
    p = T.w(6, 2) - T.w(6) + .2

    def anim(t, lt, u):
        drift(E, t)
        k = ease(seg(lt, p - .15, p + .25))
        Q["root"].rotation_euler = (.42 * k, .06 * math.sin(t * 2), lerp(-.7, .35, ease(u)))
        Q["root"].location = (0, 0, .80 + .03 * math.sin(t * 2.4))
        Q["glow"].default_value = .15 + 1.7 * k * (1 + .18 * math.sin(t * 9))
        L.data.energy = 16 * k * (1 + .2 * math.sin(t * 9))
        Z5.shrimp_move(Q, t, 0, .6)
        q = ease(seg(lt, p - .5, p + .4))
        cam((lerp(1.1, -.25, q), lerp(-2.3, -1.55, q), lerp(.75, 2.35, q)), (0, lerp(-.15, -.05, q), .86), 31, roll=lerp(.12, -.06, u))
        return {}
    return anim


def flock(n, seed, at, r0, s=(.16, .30)):
    """Many shrimps swarming around a chimney. Objects share one body."""
    r = random.Random(seed)
    out = []
    for i in range(n):
        Q = shr((0, 0, 0), 0, r.uniform(*s), "sw%d" % i, 2.6)
        out.append((Q, r.uniform(0, 2 * PI), r.uniform(0, 1), r.uniform(.6, 1.5), r.uniform(0, 7)))
    return out


def s_swarm(S, T):
    """The dark is full of them: a slow whirl of small pink lights round a tower."""
    E = night(towers=2)
    m = V.rock("sw", 3.)
    o, mo = V.tower("sw", 3.2, .85, 7, m, None, (0, 1.2, -.2), 4, 90, 130)
    P = V.smoke(30, 5)
    at = Vector((0, 1.2, -.2)) + mo[0][0]
    F = flock(34, 6, at, 1.)
    torch((-2.4, -3.6, 1.2), (0, 1, 1.5), 260, (.75, .82, 1), 42)

    def anim(t, lt, u):
        drift(E, t)
        V.smoke_move(P, at, t, mo[0][1], 5, .3, 1.3)
        for Q, a, h, v, ph in F:
            an = a + t * .55 * v
            rr = 1.05 + .55 * abs(math.sin(ph)) - .18 * h + .1 * math.sin(t * 2 + ph)
            Q["root"].location = (rr * math.cos(an), 1.2 + rr * math.sin(an), .35 + 2.9 * h + .12 * math.sin(t * 2.2 + ph))
            Q["root"].rotation_euler = (.25 * math.sin(t * 2 + ph), 0, an + PI)
            Z5.shrimp_move(Q, t, ph, 1.2)
        a = lerp(-2.15, -1.25, ease(u))
        cam((3.9 * math.cos(a), 1.2 + 3.9 * math.sin(a), lerp(.7, 2.3, u)), (0, 1.2, lerp(1.5, 1.9, u)), 27, roll=lerp(-.10, .07, u))
        return {}
    return anim


def vent(glow=1.):
    """One smoker; glow = how strongly the hot water itself shines (what the shrimp's back sees)."""
    m = V.rock("vv", .0 if not glow else 1.)
    o, mo = V.tower("vv", 1.7, .8, 9, m, None, (0, .8, -.2), 3, 90, 110)
    return Vector((0, .8, -.2)) + mo[0][0], mo[0][1]


def s_vision(S, T):
    """Shrimp's view: no light anywhere, and yet the hot water burns magenta, violet, gold."""
    E = night(k=.35, towers=2)
    at, r = vent()
    P = [V.smoke(46, 31, (.60, .02, .22), (1, .2, .6), .55), V.smoke(26, 32, (.9, .30, .03), (1, .7, .1), .55)]
    for q, (c, s) in enumerate(((MAG, .42), ((1, .42, .06), .9))):
        for o in P[q]:
            pass
        nt = P[q][0][0].data.materials[0].node_tree
        b = nt.nodes["Principled BSDF"].inputs
        b["Emission Color"].default_value, b["Emission Strength"].default_value = (*c, 1), s
    V.glow("vg", MAG, .35, (at.x, at.y + 1.6, at.z + 1.6), (3.0, 1, 3.6))
    L = K.light("POINT", (0, -.4, 2.6), 90, MAG, .5)
    K.light("POINT", (0, .5, 1.75), 22, (1, .45, .08), .2)
    F = flock(9, 9, at, 1., (.20, .30))

    def anim(t, lt, u):
        drift(E, t)
        V.smoke_move(P[0], at, t, r * 1.2, 4.6, .34, 1.35, (.04, 0))
        V.smoke_move(P[1], at + Vector((0, -.05, 0)), t * 1.1, r * .62, 2.3, .55, .8, (.02, 0), 2.)
        L.data.energy = 42 * (1 + .2 * math.sin(t * 7))
        for Q, a, h, v, ph in F:
            an = a + t * .5 * v
            Q["root"].location = (1.5 * math.cos(an), .8 + 1.4 * math.sin(an), .7 + 1.8 * h)
            Q["root"].rotation_euler = (.3, 0, an + PI)
            Z5.shrimp_move(Q, t, ph, 1.2)
        cam((lerp(-2.2, .7, ease(u)), lerp(-3.6, -3.9, u), lerp(.7, 1.5, u)), (0, .8, lerp(1.9, 2.4, u)), 25, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_human(S, T):
    """The same place through our eyes: ink. Only Burghi's head, and even that is guessing."""
    E = night(k=.55, towers=2)
    at, r = vent(0)
    P = V.smoke(40, 33, (.008, .008, .012), (.05, .04, .12), .9)
    b = M5.footless()
    b.location = (-4, 4, 0)
    H = offhead((.55, -1.25, 0), (0, -.15, -.35))
    torch((1.6, -3.0, .7), (.5, -1.2, .3), 36, (.55, .62, 1), 36)

    def anim(t, lt, u):
        drift(E, t)
        V.smoke_move(P, at, t, r, 4.6, .32, 1.4)
        pose(t, amp=0, look=(.8 * math.sin(t * 2.4), .6), wide=.9, brow=-.5, yaw=.3 * math.sin(t * 2.4), blink=lt - .35)
        cam((lerp(.7, 1.5, ease(u)), lerp(-3.9, -3.5, u), lerp(1.5, .9, u)), (lerp(.1, .3, u), -.2, lerp(1.05, .75, u)), 25, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_court(S, T):
    """A trial on the sea floor: the head is judge on a rock, the shrimp in the witness box, one beam from above."""
    E = night(k=.9)
    rk = V.rock("ct", .5)
    for x, y, hh, r in ((-.85, 0, .75, .52), (.85, -.15, .50, .42)):
        o = K.prim("cylinder", "cr", rk, None, loc=(x, y, hh / 2 - .15), radius=r, depth=hh + .3, vertices=7, bevel=.05)
    wd, brs = K.pbr("wd", (.42, .16, .05), .4, coat=.6, bump=.2, bscale=8), K.pbr("cb", (.95, .58, .17), .2, 1.)
    for i in range(9):                                          # the rail of the witness box
        a = PI + PI * i / 8
        K.prim("cylinder", "rl", brs, None, loc=(.85 + .50 * math.cos(a), -.15 + .50 * math.sin(a), .60), radius=.022, depth=.42, vertices=20)
    K.tube("rt", [(.85 + .50 * math.cos(PI + PI * i / 16), -.15 + .50 * math.sin(PI + PI * i / 16), .82) for i in range(17)], .035, wd)
    b = M5.footless()
    b.location, b.rotation_euler = (-1.65, .55, 0), (0, 0, .6)
    H = offhead((-.85, 0, .74), (0, 0, .85))
    wig = K.pbr("wg", (.93, .90, .84), .8, bump=.6, bscale=20)
    HD = bpy.data.objects["b_head"]
    for k in range(24):                                         # a judge's wig, of curls
        a = -.2 + (PI + .4) * (k % 8) / 7
        rr = .335 - .06 * (k // 8)
        K.prim("torus", "wc", wig, HD, loc=(rr * math.cos(a), .05 + .07 * (k // 8) * 0 + .10, .27 + rr * .86 * math.sin(a)), rot=(PI / 2, 0, a), major_radius=.050, minor_radius=.030, major_segments=20, minor_segments=12)
    Q = shr((.85, -.10, .86), -.75, .85)
    sp = torch((.85, -.6, 4.2), (.85, -.1, .8), 700, (1, .95, .85), 20)
    torch((-1.8, -3.2, 2.8), (-.85, 0, .95), 260, (1, .88, .72), 26)

    def anim(t, lt, u):
        drift(E, t)
        pose(t, amp=T.amp(t, "B"), look=(.6, .1), wide=.1, brow=.9, nod=.06 * math.sin(t * 5), arms=(.2, .9), blink=lt - 1.1)
        Q["root"].location.z = .86 + .015 * math.sin(t * 3)
        Q["root"].rotation_euler = (.14, 0, -.75 + .15 * math.sin(t * 1.5))
        Z5.shrimp_move(Q, t, 0, .5)
        q = ease(u)
        cam((lerp(2.0, -.3, q), lerp(-3.5, -4.0, u), lerp(1.3, 1.55, u)), (lerp(.5, -.05, q), 0, lerp(.88, .95, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_points(S, T):
    """All its left legs go up together, and the camera follows them to a pillar of black water."""
    E = night()
    Q = shr((-.80, -.6, 1.30), 2.2, 1.0)
    at, r = vent(0)
    P = V.smoke(44, 35, (.012, .010, .016), (.35, .20, .85), .9)
    torch((-2.2, -3.4, 2.4), (-.3, -.3, 1.0), 300, (.92, .92, 1), 34)
    l = torch((2.4, -2.4, .6), (0, .8, 2.4), 420, (.60, .50, 1), 40)
    p = T.w(10, 2) - T.w(10)

    def anim(t, lt, u):
        drift(E, t)
        V.smoke_move(P, at, t, r * 1.1, 4.6, .32, 1.4)
        k = ease(seg(lt, .15, .5))
        Z5.shrimp_move(Q, t, 0, .5)
        for L, s, i in Q["legs"]:
            if s > 0 and i < 3:
                L.rotation_euler = (-1.0 * k, -1.9 * k + .10 * math.sin(t * 14), 0)
        Q["root"].location.z = 1.30 + .02 * math.sin(t * 3)
        Q["root"].rotation_euler = (-.55 * k, 0, 2.2)
        q = ease(seg(lt, p - .4, p + .4))
        cam((lerp(-.9, .3, u), lerp(-2.6, -3.9, q), lerp(1.05, 1.2, q)), (lerp(-.7, -.05, q), lerp(-.6, .8, q), lerp(1.25, 1.95, q)), lerp(30, 26, q), roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_fail(S, T):
    """The judge drops his wig on the case: eyes roll right round."""
    E = night()
    b = M5.footless()
    b.location, b.rotation_euler = (.48, .35, 0), (0, 0, -.2)
    H = offhead((-.28, -.50, 0), (0, 0, .1))
    torch((-1.4, -3.4, 2.4), (0, -.2, .6), 460, ang=34)

    def anim(t, lt, u):
        drift(E, t)
        a = lt * 5.5
        pose(t, amp=T.amp(t, "B"), look=(.8 * math.cos(a), .8 * math.sin(a)), wide=.2, brow=-.2, tilt=.10 * math.sin(t * 3), arms=(1.0, 2.5 + .12 * math.sin(t * 7)), blink=9)
        cam((lerp(-1.1, .5, ease(u)), lerp(-3.0, -2.6, u), lerp(.4, .8, u)), (.05, -.2, .50), 29, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_gloves(S, T):
    """Water with hands, for the sake of argument: black smoke in two white cartoon gloves, dropping a screw."""
    E = night(k=1.2)
    at, r = vent(0)
    at = Vector((0, .2, -.1))
    bpy.data.objects["vv"].hide_render = True
    P = V.smoke(60, 36, (.020, .016, .030), (.40, .25, 1), 1.)
    gl = K.pbr("gl", (.96, .95, .92), .5, coat=.3, sss=.2)
    G = []
    for s in (-1, 1):
        e = K.empty("glv", (s * .62, -.35, 1.35))
        K.prim("uv_sphere", "gp", gl, e, scale=(.155, .10, .16), segments=40, ring_count=28)
        K.prim("torus", "gc", gl, e, loc=(0, 0, -.16), major_radius=.105, minor_radius=.042, major_segments=40)
        for i in range(3):
            x = (i - 1) * .098
            K.tube("gf", [(x * .8, 0, .08), (x * 1.25, -.02, .22), (x * 1.3, -.08, .31)], .050, gl, e, (1, 1, .85))
            K.prim("uv_sphere", "gt", gl, e, loc=(x * 1.3, -.08, .31), scale=(.045,) * 3, segments=24, ring_count=16)
        K.tube("gh", [(-s * .10, 0, -.03), (-s * .23, -.06, .06), (-s * .25, -.11, .14)], .048, gl, e, (1, 1, .85))
        K.prim("uv_sphere", "gt", gl, e, loc=(-s * .25, -.11, .14), scale=(.044,) * 3, segments=24, ring_count=16)
        G.append((e, s))
    sc = K.empty("scr", (0, 0, 0))
    b_ = K.pbr("sb", (.95, .60, .18), .18, 1.)
    K.prim("cylinder", "s1", b_, sc, loc=(0, 0, .13), radius=.10, depth=.06, vertices=48, bevel=.015)
    K.prim("cone", "s2", b_, sc, loc=(0, 0, -.05), rot=(PI, 0, 0), radius1=.05, radius2=.012, depth=.30, vertices=32)
    for i in range(7):
        K.prim("torus", "s3", b_, sc, loc=(0, 0, .07 - .035 * i), rot=(.12, 0, 0), major_radius=.050 - .005 * i, minor_radius=.010, major_segments=32)
    torch((-2.0, -3.6, 2.6), (0, -.2, 1.3), 420, (1, .94, .86), 36)
    ex, ey, ez = 0, -.62, 1.95
    face = K.empty("fce", (0, -.80, 2.02))
    eyes = [K.prim("uv_sphere", "ew", K.pbr("ew", (.95, .96, 1), .1, coat=1., emit=(.8, .85, 1), es=.35), face, loc=(s * .15, 0, 0), scale=(.115, .06, .14), segments=40, ring_count=28) for s in (-1, 1)]
    pup = [K.prim("uv_sphere", "ep", K.pbr("ep", (.003, .003, .006), .05, coat=1.), face, loc=(s * .15, -.055, 0), scale=(.045, .02, .055), segments=28, ring_count=18) for s in (-1, 1)]

    def anim(t, lt, u):
        drift(E, t)
        V.smoke_move(P, at, t, .30, 3.3, .20, .85)
        a = t * 7
        y = abs(math.sin(a))
        for e, s in G:
            e.location = (s * (.55 + .06 * math.sin(a * .5)), -.95, 1.18 + .22 * math.sin(a + s * .8))
            e.rotation_euler = (.35, -s * .35 + .25 * math.sin(a + s), 0)
        sc.location = (.24 * math.sin(a * .5), -1.05, 1.42 + .42 * y)
        sc.rotation_euler = (t * 6, t * 4, 0)
        face.location.x = .05 * math.sin(a * .5)
        for s, p in zip((-1, 1), pup):
            p.location = (s * .15 + .035 * math.sin(a * .5), -.055, -.07 + .10 * y)
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.3, -3.0, u), lerp(1.0, 1.7, u)), (0, -.2, 1.55), 28, roll=lerp(.10, -.07, u))
        return {}
    return anim


def s_lineup(S, T):
    """Identity parade: snail, worm, shrimp, dancing crab against the height chart, and a flash."""
    K.world((.02, .015, .035), 1)
    wall, ln, fl = K.pbr("lw", (.88, .84, .74), .9), K.pbr("ll", (.05, .04, .08), .7), K.pbr("lf", (.12, .09, .22), .4, coat=.4)
    K.prim("cube", "w", wall, None, loc=(0, 1.0, 1.6), scale=(6, .05, 2.4), size=2)
    K.prim("cube", "f", fl, None, loc=(0, 0, -.05), scale=(6, 4, .05), size=2)
    for i in range(9):
        K.prim("cube", "ln", ln, None, loc=(0, .945, .25 + .25 * i), scale=(6, .004, .012 if i % 2 else .004), size=2)
    A = Z5.snail()
    A["root"].location, A["root"].rotation_euler, A["root"].scale = (-1.75, .15, 0), (0, 0, .35), (.95,) * 3
    P = Z5.pompeii("pl")
    P["root"].rotation_euler, P["root"].scale = (-1.15, 0, 0), (1.05,) * 3
    tb = K.prim("cone", "tu", K.pbr("pt", (.62, .56, .50), .7, bump=.5, bscale=9), None, loc=(-.62, .25, .28), radius1=.30, radius2=.22, depth=.56, vertices=48, end_fill_type="NOTHING")
    Q = shr((.55, .10, .55), .15, .85)
    Y = Z5.yeti()
    Y["root"].location, Y["root"].scale = (1.75, .15, 0), (.95,) * 3
    k1 = K.light("AREA", (-1.0, -3.8, 3.4), 210, (1, .95, .88), 1.0, (0, .3, .8))
    K.light("AREA", (3.2, -2.2, 1.6), 70, MAG, 1.2, (0, .3, .8))
    p = T.w(12, 4) - T.w(12) + .1

    def anim(t, lt, u):
        fz = 1 if .55 < lt < .63 or p < lt < p + .08 else 0
        k1.data.energy = 210 + 900 * fz
        Z5.snail_move(A, t, 0, (.5 * math.sin(t * 1.7), .3), .4, lt - .7)
        P["root"].location = (-.62, .18, .92 + .05 * math.sin(t * 2))
        Z5.pomp_move(P, t, (.4 * math.sin(t * 2 + 1), .2), .3, lt - 1.2, open_=1)
        Q["root"].location.z = .55 + .03 * math.sin(t * 2.6)
        Q["root"].rotation_euler = (-.45, 0, .15 + .2 * math.sin(t * 1.4))
        Z5.shrimp_move(Q, t, 0, .7)
        Z5.yeti_dance(Y, t, 2.2, 1., 0, (0, .2), .2, lt - .4, up=.4)
        q = ease(u)
        cam((lerp(-2.4, 1.5, q), lerp(-3.4, -3.9, u), lerp(1.2, 1.35, u)), (lerp(-1.0, .35, q), .2, .82), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_grope(S, T):
    """The body crawls after its own voice, arms out, and grabs a rock instead of the head."""
    E = night()
    b = M5.footless()
    b.rotation_euler = (0, 0, .5)
    H = offhead((.72, -.62, 0), (0, 0, -.45))
    rk = K.prim("ico_sphere", "rk", V.rock("grk", .3), None, loc=(.05, -.25, .25), scale=(.26, .23, .25), subdivisions=5)
    for v in rk.data.vertices:
        v.co *= 1 + .25 * K.fbm(v.co.x * 1.6, v.co.y * 1.6, v.co.z * 1.6, 5)
    torch((-1.2, -3.6, 2.6), (.1, -.3, .6), 480, ang=36)

    def anim(t, lt, u):
        drift(E, t)
        k = ease(seg(lt, .1, 1.2))
        b.location = (lerp(-1.3, -.28, k), lerp(.5, .22, k), .03 * abs(math.sin(t * 9)) * (1 - k))
        lift = ease(seg(lt, 1.3, 1.9))
        rk.location = (lerp(.05, -.20, lift), -.28, .22 + .98 * lift)
        rk.rotation_euler = (0, .3 * lift, lift)
        pose(t, amp=T.amp(t, "B"), look=(-.9, .4 + .4 * lift), wide=.2, brow=lerp(.6, -.6, lift), tilt=-.05, arms=(1.25 + .7 * lift + .15 * math.sin(t * 9) * (1 - lift), 1.25 + .7 * lift - .15 * math.sin(t * 9) * (1 - lift)), blink=lt - 1.1)
        cam((lerp(1.6, -.1, ease(u)), lerp(-3.3, -3.6, u), lerp(.6, 1.15, u)), (.12, -.2, .62), 27, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_fixed(S, T):
    """A brass claw lowers the head on, gives it a last turn, and it squeaks into place."""
    E = night()
    b = M5.footless()
    b.rotation_euler = (0, 0, .25)
    HD = bpy.data.objects["b_head"]
    brs, red = K.pbr("clb", (.95, .58, .17), .2, 1.), K.pbr("clr", (.85, .05, .02), .3, coat=.6)
    J = K.empty("jaw", (0, 0, 0), HD)
    K.tube("j0", [(0, 0, .66), (.05, .2, 1.4), (.6, .8, 2.8)], .07, brs, J)
    K.prim("uv_sphere", "j1", red, J, loc=(0, 0, .66), scale=(.12,) * 3, segments=32, ring_count=20)
    A = [K.empty("j2", (0, 0, .66), J) for _ in range(3)]
    for i, e in enumerate(A):
        e.rotation_euler = (0, 0, 2 * PI * i / 3 + .5)
        K.tube("j3", [(0, 0, 0), (.32, 0, -.04), (.43, 0, -.30), (.36, 0, -.52)], .035, brs, e, (1, 1, .9, .6))
    torch((-1.6, -3.4, 2.6), (0, -.1, 1.0), 460, ang=36)

    def anim(t, lt, u):
        drift(E, t)
        k = ease(seg(lt, .0, .45))
        C.act(t, 0, look=(0, 0), wide=.3, brow=-.2, arms=(.5 + .4 * k, .5 + .4 * k), blink=9)
        HD.location.z = .60 + .55 * (1 - k)
        HD.rotation_euler = (0, 0, lerp(PI * .2, PI, ease(seg(lt, .15, .6))))
        cam((lerp(1.0, -.5, ease(u)), lerp(-3.0, -2.7, u), lerp(1.4, 1.1, u)), (0, 0, 1.02), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_wrong(S, T):
    """He looks down at himself and finds his own back."""
    E = night()
    b = M5.footless()
    b.rotation_euler = (0, 0, PI + .15)
    torch((-1.6, -3.2, 2.4), (0, -.1, 1.0), 460, ang=36)
    K.prim("cube", "pt", K.pbr("pt", (.70, .40, .10), .3, 1.), bpy.data.objects["b_body"], loc=(0, .232, .24), rot=(0, 0, 0), scale=(.09, .012, .07), bevel=.01, size=2)      # the service hatch on his back

    def anim(t, lt, u):
        drift(E, t)
        k = ease(seg(lt, .05, .35))
        C.act(t, T.amp(t, "B"), look=(.0, -.9 * k), wide=.5 * k, brow=-.7 * k, yaw=0, nod=.0, arms=(.4, .4), blink=lt - .55)
        H = bpy.data.objects["b_head"]
        H.rotation_euler = (lerp(0, .28, k), .06 * math.sin(t * 5), PI)
        cam((lerp(-.8, .4, ease(u)), lerp(-2.6, -2.2, u), lerp(1.4, 1.1, u)), (0, 0, 1.00), 30, roll=lerp(.09, -.06, u))
        return {}
    return anim
