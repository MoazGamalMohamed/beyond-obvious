"""FS-M001 «من على الباب؟», scene 1: something knocks on the door of a submarine 1,000 m under the sea.

Lines: 0 B, 1 Z, 2 B, 3 Z | knock | 4 Z, 5 B, 6 Z, 7 B, 8 Z, 9 B, 10 Z, 11 B, 12 Z, 13 B, 14 Z | knock | 15 B | title.
Fact on screen: female anglerfish lure prey with a glowing bulb (Smithsonian Ocean); no sunlight below 1,000 m (NOAA).
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import grip as GR
    import kit as K
    from mathutils import Vector
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
INK = (.0010, .004, .016)
HANG = (K.HANG["L"], K.HANG["R"]) if "K" in globals() else None
UP = ((.42, -.22, 1.80, -1.3, 0), (-.42, -.22, 1.80, -1.3, 0))
GUARD = ((.20, -.36, 1.42, -1.0, .6), (-.20, -.36, 1.42, -1.0, .6))
MOUTH = ((.10, -.26, 1.52, -.9, 1.2), (-.10, -.26, 1.52, -.9, 1.2))
GLASS = ((.30, -.46, 1.56, -1.3, 0), (-.30, -.46, 1.56, -1.3, 0))
NOW = [0.]
AMP = [None]                                             # Ziad's voice, for his gestures


CURL = dict(Index=.20, Middle=.32, Ring=.42, Pinky=.50)


def talk(d=0.):
    """How loudly Ziad has been speaking in the last third of a second, 0..1: gestures swell and fade, they never jump."""
    f = AMP[0]
    return sum(f(max(0., NOW[0] - d - k * .06)) for k in range(6)) / 6 if f else 0.


def fingers(z, sd, d, turn, ph):
    """Soft fingers: a resting hand is never flat. A hand on the wheel closes; a raised palm opens; all of them drift a little."""
    t, P = NOW[0], z.pose.bones
    k = 2.3 if turn > 1. and d < .6 else (.55 if d < -.9 else 1.)
    for i, (n, c) in enumerate(CURL.items()):
        for q, g in ((1, 1.), (2, 1.1), (3, .7)):
            b = P["FK-Finger_%s%d.%s" % (n, q, sd)]
            b.rotation_euler.x = g * (c * k + (.05 + .10 * talk()) * math.sin(t * 1.1 + ph - i * .55 - q * .3) * (k < 2))
    for q, g in ((2, .22), (3, .30)):
        P["FK-Finger_Thumb%d.%s" % (q, sd)].rotation_euler.x = g + .04 * math.sin(t * .9 + ph)


def hands(z, a, b=None, u=1., wob=0.):
    """Blend two poses of both hands, then make them live: breath, a slow drift, a beat with the words, wrists that follow late, soft fingers.
    wob adds a tremble."""
    b = b or a
    t = NOW[0]
    q = wob * .012 * math.sin(t * 31)
    out = []
    for (x, y), s, ph in zip(zip(a, b), (1, -1), (0., 2.1)):
        h = K.mixp(x, y, u)
        up = K.seg(h[2], 1.0, 1.3)                         # a raised hand talks more than a hanging one
        w = talk() * (.25 if h[4] > 1. else 1.)            # hands on a wheel stay on the wheel
        v = talk(.10) * (.25 if h[4] > 1. else 1.)
        beat = math.sin(t * 5.3 + ph) * .7 + math.sin(t * 3.1 + 2 * ph) * .5
        late = math.sin(t * 5.3 + ph - .8) * .7 + math.sin(t * 3.1 + 2 * ph - .5) * .5
        out.append((h[0] + s * (.006 * math.sin(t * .9 + ph) + .022 * w * (.4 + up)), h[1] + .006 * math.sin(t * .7 + ph) - .020 * w * (.4 + up),
                    h[2] + s * q + .006 * math.sin(t * 1.6) + .020 * beat * w * (.3 + up), h[3] + .05 * math.sin(t * 1.0 + ph) + .20 * late * v * (.3 + up),
                    h[4] + .05 * math.sin(t * .8 + ph) + .10 * late * v * up))
    P = z.pose.bones
    P["FK-RibCage"].rotation_euler = (.014 * math.sin(t * 1.6) + .030 * talk(.05) * math.sin(t * 3.1), .022 * math.sin(t * .8), .016 * math.sin(t * .6 + 1))
    P["FK-Chest"].rotation_euler = (.012 * math.sin(t * 1.6 - .5), .018 * math.sin(t * .8 - .6), .020 * math.sin(t * .6))
    for sd, h, ph in zip("LR", out, (0., 2.1)):
        fingers(z, sd, h[3], h[4], ph)
    K.arms(z, *out)


def live(f):
    def make(S, T):
        a = f(S, T)
        if K.FAST:
            bpy.context.view_layer.update()               # so that matrix_world is right in the first picture

        def anim(t, lt, u):
            NOW[0], AMP[0] = t, lambda q: T.amp(q, "Z")
            GR.reset()
            d = a(t, lt, u)
            GR.run(f.__module__ if f.__module__ != "sc" else os.path.basename(f.__code__.co_filename)[:-3], f.__name__, lt)
            return d
        return anim
    make.shot = f.__name__
    return make


FULL = ("s_lunge", "s_mouth", "s_dinner")                 # fast action: no made-up in-between frames


def cam(loc, tgt, lens=35, focus=None, fstop=2.8, roll=0.):
    """Deep focus: both heroes and the set stay sharp (moaz: no fuzzy pictures)."""
    t = NOW[0]                                            # a hand-held camera: it breathes, it is never frozen
    loc = (loc[0] + .014 * math.sin(t * 1.3), loc[1] + .012 * math.sin(t * 1.7 + 1), loc[2] + .010 * math.sin(t * 2.1 + 2))
    K.cam(loc, tgt, lens, focus, fstop * 4.5, roll + .007 * math.sin(t * .9))


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_door)), dict(t0=w(0) - .25, f=live(s_two)), dict(t0=w(2) - .12, f=live(s_sea)), dict(t0=w(3) - .35, f=live(s_gulp)),
            dict(t0=T.k[1][0] - .25, f=live(s_brave)), dict(t0=w(6) - .45, f=live(s_window)), dict(t0=w(7) - .1, f=live(s_behind)),
            dict(t0=w(9) - .05, f=live(s_lunge)), dict(t0=w(10) - .12, f=live(s_mouth)), dict(t0=w(11) - .1, f=live(s_dinner)),
            dict(t0=w(12) - .15, f=live(s_who)), dict(t0=w(14) - .3, f=live(s_relief)), dict(t0=T.k[2][0] - .3, f=live(s_freeze)), dict(t0=w(15, 3) - .1, f=live(s_turn))]


def s_door(S, T):
    c = C.cabin()
    c["alarm"].data.energy = 30

    def anim(t, lt, u):
        C.knock(c, t, T.k[0])
        c["alarm"].data.energy = 14 + 12 * math.sin(t * 5)
        cam((.55 - .10 * u, .55 + .35 * ease(u), 1.18), (.0, 2.1, 1.47), 32, (0, 1.95, 1.45), 2.4)
    return anim


def pair(c, zx=.40, bx=-.50, zr=0., br=0., zy=0., by=.10):
    z = C.ziad((zx, zy, 0), zr)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (bx, by, .02), (0, 0, br), (.88,) * 3
    return z, b


def s_two(S, T):
    c = C.cabin()
    z, b = pair(c)
    b0 = T.w(1) - T.w(0) + .25

    def anim(t, lt, u):
        C.knock(c, t, T.k[0])
        a = ease(seg(lt, .0, .35))
        k = ease(seg(lt, b0 - .1, b0 + .3))
        C.act(t, T.amp(t, "B"), look=(lerp(.9, .8, k), .3), wide=1 - .3 * k, brow=-1, yaw=lerp(-.7 * (1 - a), .55, k), nod=.05, arms=(.9 * a, .9 * a), shake=1)
        g = ease(seg(lt, b0 + .7, b0 + 1.1)) * (1 - ease(seg(lt, b0 + 2.3, b0 + 2.8)))
        hands(z, HANG, (K.HANG["L"], (-.42, -.40, 1.34 + .05 * math.sin(lt * 9), -.2, .9)), g)
        K.face(z, brows=.2, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(-.05, -.42, ease(seg(lt, b0 + .9, b0 + 1.3))), pitch=.18 - .16 * k, blink=lt - .7)
        cam((-.75 + 1.15 * ease(u), -1.95 + .30 * ease(u), 1.30 + .22 * u), (-.02, .2, 1.36), 27, (0, -.2, 1.4), 3.2)
    return anim


COLS = [(1, .10, .45), (.05, .75, 1), (1, .42, .05), (.45, .2, 1), (.1, 1, .55)]


def s_sea(S, T):
    K.world((.004, .012, .05), 1)
    K.Fog(9, 34, (.004, .016, .06), .55)
    sub = K.submarine()
    K.head_beams(sub, 1400, .4, 9)
    K.light("AREA", (-5, -3, 6), 420, (.35, .5, 1), 6, (0, 0, 0))
    K.light("POINT", (0, -.9, .4), 60, (1, .7, .4), .2, None, sub)
    rnd = random.Random(21)
    js = []
    for i, (p, s) in enumerate((((-5.6, -4.6, -1.0), 1.15), ((4.9, -3.2, 2.4), .85), ((-3.6, 4.5, 3.6), .8), ((6.2, 5.0, -2.2), 1.2), ((-8.5, 6.5, -2.6), 1.1), ((1.6, 8.5, 5.4), .9), ((9.5, 9, 3.0), 1.0), ((-1.6, 5.5, -4.6), .8))):
        js.append((C.jelly("j%d" % i, COLS[i % 5], s, i), Vector(p), rnd.uniform(0, 6)))

    def anim(t, lt, u):
        sub.location = (0, 0, -.35 * lt)
        sub.rotation_euler = (.12, .05 * math.sin(t * 1.2), -.75 + .06 * lt)
        for s_ in "LR":
            bpy.data.objects["prop." + s_].rotation_euler = (0, t * 9, 0)
        for j, p, ph in js:
            C.pulse(j, t, ph)
            j[0].location = p + Vector((.1 * math.sin(t + ph), 0, .28 * lt))
            j[0].rotation_euler = (.18 * math.sin(t * .6 + ph), .22 * math.cos(t * .5 + ph), 0)
        r = 9.5 + 5.5 * ease(u)                                 # pull back: the sub is tiny in a sea of light
        cam((.8, -r, .4 + .6 * u), (0, 0, -.2 - .3 * lt), 27)
        return {"depth": 1000}
    return anim


def s_gulp(S, T):
    c = C.cabin()
    z, b = pair(c, .12, -.62, by=.35)
    on = T.w(3, 1) - T.w(3) + .35

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, on - .45, on - .1))
        C.act(t, 0, look=(.8, .3), wide=.8, brow=-1, yaw=.5, shake=1)
        hands(z, HANG, MOUTH, ease(seg(lt, on - .2, on + .5)), 1)
        K.face(z, brows=.1 + .9 * k, lids=.05 + .95 * k, jaw=T.amp(t, "Z"), yaw=lerp(-.40, 0, k), pitch=.02, blink=lt - .35)
        cam((.10, -1.55 + .75 * ease(u), 1.64), (.08, 0, 1.63), 40, (.12, -.13, 1.66), 2.2)
    return anim


def s_brave(S, T):
    """Seen from the door: Ziad in front, Burghi hiding behind him; the window is black behind them."""
    c = C.cabin()
    c["sea"].data.energy = 90
    K.light("AREA", (1.5, 1.7, 2.3), 70, (1, .86, .7), .8, (0, .1, 1.5))
    z, b = pair(c, .16, -.52, PI_ + 0, PI_ - .25, zy=.15, by=-.30)
    b0 = T.w(5) - T.k[1][0] + .25

    def anim(t, lt, u):
        C.knock(c, t, T.k[1])
        c["alarm"].data.energy = 10 + 8 * math.sin(t * 6)
        k = ease(seg(lt, b0 - .1, b0 + .2))
        h = max([math.exp(-8 * (t - q)) for q in T.k[1] if t >= q] or [0])
        C.act(t, T.amp(t, "B"), look=(-.3, .2), wide=1, brow=-1, yaw=-.15, tilt=-.12, arms=(1.2 + .5 * k * math.sin(t * 14), 1.2 + .5 * k * math.sin(t * 14 + 1)), shake=1)
        b.location.x = -.52 - .10 * k
        hands(z, GUARD, UP, .55 * h, 1)
        K.face(z, brows=.8 * h + .35, lids=.3 + .7 * h, jaw=T.amp(t, "Z"), yaw=.0 + .35 * k, pitch=-.03, lean=-.06 * h, blink=lt - 1.6)
        cam((.65 - .8 * ease(u), 1.80 - .25 * ease(u), .62 + .1 * u), (-.08, 0, 1.42), 21, (0, .2, 1.5), 3.2, .10 - .2 * u)
    return anim


PI_ = math.pi


def s_window(S, T):
    """Outside: both faces pressed to the window, a little lamp swings in front of them."""
    c = C.cabin()
    K.world(INK, 1)
    c["sea"].data.energy = 0
    c["key"].data.energy = 60
    hull = K.pbr("hull", (1., .27, .004), .28, coat=.6)
    K.prim("torus", "hl", hull, None, loc=(0, -2.18, 1.66), rot=(math.pi / 2, 0, 0), major_radius=2.35, minor_radius=1.28, major_segments=128, minor_segments=48).scale = (1, 1, .12)
    z, b = pair(c, .30, -.34, zy=-1.35, by=-1.42)
    b.location.z = .42
    L = K.empty("lp", (0, -3.4, 1.7))
    lu = K.asset("lure", K.lure_mat(1.6), L)
    lu.scale = (.17,) * 3
    lt_ = K.light("POINT", (0, .15, 0), 26, (.2, .92, 1), .08, None, L)
    lu.visible_shadow = False

    def anim(t, lt, u):
        L.location = (.62 * math.sin(lt * 1.5 - .9), -3.05, 1.66 + .10 * math.sin(lt * 2.7))
        lt_.data.energy = 26 * (1 + .15 * math.sin(t * 7))
        x = L.location.x
        k = ease(seg(lt, .2, .7))
        C.act(t, 0, look=(x * 1.2, 0), wide=.7, brow=-.6, yaw=x * .35, nod=.02)
        hands(z, HANG, GLASS, k)
        K.face(z, brows=.3 + .7 * k, lids=.3 + .5 * k, jaw=max(T.amp(t, "Z"), .12), yaw=x * .5, pitch=.02, blink=lt - 1.3)
        cam((.42 - .3 * u, -5.1 + .7 * ease(u), 1.60), (0, -1.5, 1.66), 38, (0, -1.6, 1.7), 2.4)
    return anim


def fish_out(face=math.pi / 2, scale=1.):
    """The anglerfish outside the window (turned to look into the cabin)."""
    a = K.anglerfish()
    H = K.empty("fishpos")
    a["root"].parent = H
    H.rotation_euler = (0, 0, face)            # model looks to -x; +90 deg around z -> looks to -y, so use -90 for +y
    H.scale = (scale,) * 3
    return a, H


def flap(a, t, jaw):
    a["root"].location = (0, 0, .05 * math.sin(t * 1.5))
    a["tail"].rotation_euler = (0, 0, .35 * math.sin(t * 2.4))
    a["lure"].rotation_euler = (.18 * math.sin(t * 2.1), .22 * math.sin(t * 1.7), 0)
    a["jaw"].rotation_euler = (0, -jaw, 0)


def s_behind(S, T):
    """From behind their heads: the little light outside... and two dim eyes above it."""
    c = C.cabin()
    K.world(INK, 1)
    c["key"].data.energy, c["sea"].data.energy, c["amb"].data.energy = 26, 12, 8
    z, b = pair(c, .42, -.46, zy=-.75, by=-.85)
    a, H = fish_out(-math.pi / 2, .95)
    H.location = (0, -5.2, 1.45)
    glow = K.light("AREA", (0, -3.2, 3.2), 0, (.2, .75, 1), 1.2, (0, -5.0, 1.6))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 26
        flap(a, t, .06)
        a["light"].data.energy = 3
        H.location.y = -5.3 + .5 * u
        glow.data.energy = 5 * ease(seg(u, .45, 1))
        k = ease(seg(lt, .1, .5)) * (1 - ease(seg(u, .62, .75)))
        C.act(t, T.amp(t, "B"), look=(.7, .1), wide=.8, brow=-1, yaw=1.15 * k)
        hands(z, HANG, (K.HANG["L"], (-.22, -.60, 1.52, 0, 1.5)), ease(seg(lt, .0, .5)) * (1 - ease(seg(u, .6, .8))))
        K.face(z, brows=.5, lids=.4, jaw=T.amp(t, "Z"), yaw=-1.0 * ease(seg(u, .45, .6)), pitch=0, blink=lt - 1)
        cam((.02, 1.05 - .35 * ease(u), 1.62), (0, -3, 1.62), 30, 4.6, 2.6)
    return anim


def s_lunge(S, T):
    """Lights! The mouth fills the window."""
    c = C.cabin()
    K.world(INK, 1)
    c["key"].data.energy, c["sea"].data.energy = 20, 0
    z, b = pair(c, .62, -.66, zy=-.55, by=-.62)
    a, H = fish_out(-math.pi / 2, 1.25)
    K.light("AREA", (0, -2.6, 3.0), 130, (.25, .8, 1), 1.0, (0, -4.2, 1.6))
    K.light("AREA", (-1.6, -2.6, .3), 70, (1, .12, .45), .8, (0, -4.0, 1.4))

    def anim(t, lt, u):
        C.knock(c, t, [.0])
        c["key"].data.energy = 20
        k = ease(seg(lt, .12, .62))
        flap(a, t, lerp(.15, .62, k))
        a["light"].data.energy = 110
        H.location = (0, lerp(-5.6, -3.55, k), 1.55)
        s = .045 * math.exp(-5 * max(0, lt - .6)) * (lt > .6)
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=1, brow=-1, arms=(2.4 * k, 2.4 * k), shake=2)
        hands(z, HANG, UP, k, 1)
        K.face(z, brows=1, lids=1, jaw=.3, yaw=0, pitch=-.1 * k, lean=-.1 * k)
        cam((s * math.sin(lt * 90), .75 - .5 * k, 1.60 + s * math.cos(lt * 77)), (0, -3, 1.62), 27, 4.0, 3.2)
    return anim


def s_mouth(S, T):
    """Camera inside the fish's mouth: its teeth frame two screaming faces in the window."""
    c = C.cabin()
    K.world(INK, 1)
    c["sea"].data.energy, c["key"].data.energy = 0, 60
    z, b = pair(c, .30, -.34, zy=-1.35, by=-1.42)
    b.location.z = .42
    hull = K.pbr("hull", (1., .27, .004), .28, coat=.6)
    K.prim("torus", "hl", hull, None, loc=(0, -2.18, 1.66), rot=(math.pi / 2, 0, 0), major_radius=2.35, minor_radius=1.28, major_segments=128, minor_segments=48).scale = (1, 1, .12)
    tooth = K.pbr("tooth", (.92, .88, .70), .15, coat=1., sss=.2)
    gum = K.pbr("gum", (.42, .03, .06), .25, coat=.9, bump=.25, bscale=7)
    rnd = random.Random(6)
    M = K.empty("maw", (0, -4.35, 1.66))
    jaws = []
    for s in (1, -1):
        J = K.empty("jw%d" % s, (0, 0, 0), M)
        pts = [(1.25 * math.cos(q), .0, s * (.62 + .22 * math.sin(q))) for q in [PI_ * i / 16 for i in range(17)]]
        K.tube("gum", pts, .13, gum, J)
        for i in range(11):
            q = PI_ * (i + .5) / 11
            ln = rnd.uniform(.32, .62) * (1.1 if i % 2 else .7)
            o = K.prim("cone", "tt", tooth, J, loc=(1.22 * math.cos(q), .02, s * (.60 + .22 * math.sin(q) - ln * .45)), rot=((math.pi if s > 0 else 0) + rnd.uniform(-.12, .12), rnd.uniform(-.15, .15), 0),
                       radius1=.05 + ln * .09, radius2=.004, depth=ln, vertices=20)
            o.modifiers.clear()
            for p in o.data.polygons:
                p.use_smooth = True
        jaws.append(J)
    M.scale = (.62, .62, .62)
    K.light("AREA", (0, -4.0, 3.1), 85, (.2, .9, 1), .7, (0, -2, 1.6))
    K.light("AREA", (-1.0, -5.0, 1.0), 26, (1, .15, .4), .6, (0, -4.35, 1.6))

    def anim(t, lt, u):
        for J, s in zip(jaws, (1, -1)):
            J.location.z = s * (.16 + .05 * math.sin(lt * 5) - .10 * ease(u))
        C.act(t, .8 + .2 * math.sin(t * 40), look=(0, 0), wide=1, brow=-1, arms=(2.6, 2.6), shake=3)
        hands(z, UP, UP, 1, 3)
        K.face(z, brows=1, lids=1, jaw=max(.55, T.amp(t, "Z")), yaw=.05 * math.sin(t * 30), pitch=-.05, lean=-.03)
        cam((.06 * math.sin(lt * 1.3), -5.55 + .25 * u, 1.62), (0, -1.5, 1.66), 36, (0, -1.6, 1.7), 4)
    return anim


def s_dinner(S, T):
    """What the lamp is for: a silver fish comes to the light... snap."""
    K.world((.02, .004, .05), 1)
    K.Fog(9, 26, (.03, .004, .07), .5)
    a = K.anglerfish()
    K.light("AREA", (-3.4, -3.6, 2.6), 170, (.25, .85, 1), 2.2, (-.3, 0, 0))
    K.light("AREA", (2.6, 2.4, 2.8), 420, (1, .10, .55), 2.5, (0, 0, .2))
    K.light("AREA", (-1.5, -3, -2.6), 60, (.55, .2, 1), 2, (-.4, 0, 0))
    f = K.fuse(K.small_fish())
    F = f[0].parent
    F.scale = (.30,) * 3
    snap = T.w(11, -1) - T.w(11) + .28

    def anim(t, lt, u):
        k = ease(seg(lt, .3, snap - .2))
        op, cl = ease(seg(lt, snap - .8, snap - .15)), seg(lt, snap, snap + .1)
        flap(a, t, lerp(.08 + .5 * op, .0, cl))
        a["light"].data.energy = 70
        a["root"].location.x = -1.05 * ease(seg(lt, snap - .12, snap + .12))
        F.location = (lerp(-5.4, -2.72, k), -.02, lerp(.9, .28, k) + .04 * math.sin(lt * 5))
        F.rotation_euler = (0, .16 * (1 - k), .06 * math.sin(lt * 4))
        f[0].hide_render = cl >= 1
        K.swim(f, -lt * 13, .2)
        sh = .05 * math.exp(-9 * max(0, lt - snap)) * (lt > snap)
        an = -.62 - .30 * ease(u)
        cam((-1.6 + 6.2 * math.sin(an) + sh * math.sin(lt * 90), -6.2 * math.cos(an), -.55 + .5 * u), (-1.55, 0, .30), 40, (-2.0, -.3, .4), 4)
    return anim


def s_who(S, T):
    c = C.cabin()
    z, b = pair(c, .40, -.44, -.25, .3)
    b0 = T.w(13) - T.w(12) + .15
    you = T.w(13, -1) - T.w(12) + .15

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, b0 - .1, b0 + .25))
        y = ease(seg(lt, you - .35, you))
        C.act(t, T.amp(t, "B"), look=(.95, .15 + .2 * y), wide=.2, brow=lerp(-.6, 1, k), yaw=lerp(.2, .75, y), nod=-.05 * y, arms=(.0, lerp(.9 * k, 1.75, y)), blink=lt - b0 - .7)
        hands(z, HANG, ((.06, -.24, 1.36, .2, 1.5), K.HANG["R"]), y)
        K.face(z, brows=.5 + .5 * y, lids=.35 + .65 * y, jaw=max(T.amp(t, "Z"), .35 * ease(seg(lt, you + .3, you + .6))), yaw=lerp(-.55, -.45, k), pitch=.10 - .1 * y, blink=lt - .5)
        cam((-1.55 + .9 * ease(u), -1.45 - .25 * u, .78 + .25 * u), (.05, 0, 1.36), 24, (0, -.2, 1.45), 2.8, -.06)
    return anim


def s_relief(S, T):
    """From the door side: the fish's lamp shrinks away in the window; Ziad turns to us, very pleased with himself."""
    c = C.cabin()
    K.world(INK, 1)
    c["sea"].data.energy = 22
    z, b = pair(c, .26, -.52, PI_, PI_, zy=.2, by=-.1)
    a, H = fish_out(math.pi / 2, .8)
    K.light("AREA", (.9, 1.7, 2.1), 22, (1, .75, .5), .6, (0, .1, 1.5))
    K.light("AREA", (2, -5.5, 4.5), 260, (1, .2, .6), 2, (0, -8, 1.6))

    def anim(t, lt, u):
        C.knock(c, t, [])
        flap(a, t * 1.8, .1)
        a["light"].data.energy = 130
        H.location = (-.55 - .8 * u, -5.2 - 6.5 * ease(u), 1.75 + .7 * u)
        k = ease(seg(lt, .15, .6))
        C.act(t, 0, look=(.5, .2), wide=.1, brow=-.2, yaw=-.3, blink=lt - 1.4)
        hands(z, HANG, (K.HANG["L"], (-.40, -.20, 1.82, -1.3, 0)), ease(seg(lt, .35, .7)))
        K.face(z, brows=.75, lids=.1, jaw=T.amp(t, "Z"), yaw=lerp(.9, .0, k), pitch=-.05 + .04 * math.sin(lt * 9) * (T.amp(t, "Z") > .1), blink=lt - .1)
        cam((-.75 + .9 * ease(u), 1.70 - .15 * u, 1.62 - .1 * u), (-.08, -.4, 1.52), 25, (.2, .3, 1.6), 3.4)
    return anim


def s_freeze(S, T):
    """Knock, knock, knock: two smiles die."""
    c = C.cabin()
    z, b = pair(c, -.36, .44, PI_, PI_, zy=-.15, by=-.2)

    def anim(t, lt, u):
        C.knock(c, t, T.k[2])
        c["alarm"].data.energy = 60 * ease(seg(t, T.k[2][0], T.k[2][0] + .3)) * (.6 + .4 * math.sin(t * 6))
        k = ease(seg(t, T.k[2][0] + .02, T.k[2][0] + .25))
        q = ease(seg(t, T.w(15) + .5, T.w(15) + 1.2))
        C.act(t, T.amp(t, "B"), look=(.5 * q, .1), wide=k, brow=lerp(.6, -1, k), yaw=.25 * q, arms=(.0, 1.5 * q), shake=k)
        hands(z, (K.HANG["L"], (-.40, -.20, 1.82, -1.3, 0)), HANG, k, k)
        K.face(z, brows=.5 + .5 * k, lids=-.1 + 1.1 * k, jaw=.28 * (1 - k) + .12, yaw=-.10 * q, pitch=-.22 * k)
        cam((.0 + .25 * u, 1.72, 2.62 - .5 * ease(u)), (0, -.25, 1.15), 20, (0, -.25, 1.45), 2.8)
    return anim


def s_turn(S, T):
    """The door wheel starts to turn, slowly, by itself."""
    c = C.cabin()
    end = T.dur
    t1 = T.w(15, 3) - .1

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 34
        c["alarm"].data.energy = 70 * (.65 + .35 * math.sin(t * 6))
        c["wheel"].rotation_euler = (0, 1.5 * ease(seg(lt, .9, T.k[3][0] - t1)), 0)
        cam((.0, .1 + .95 * ease(seg(lt, 0, T.k[3][0] - t1)), 1.45), (0, 2.1, 1.45), 30, (0, 1.95, 1.45), 2.2)
        return {"fade": float(t >= T.k[3][0]), "title": ease(seg(t, T.k[3][0], T.k[3][0] + .12)) * (t >= T.k[3][0])}
    return anim


TITLE = "من على الباب؟"
SOURCES = [(2, 2, "NOAA Ocean Service"), (11, 11, "Smithsonian Ocean")]


# ---------- sound: one track for the whole film (Kevin MacLeod, The Complex), shaped by the story ----------
def music_moves(T):
    k = T.k
    return [("cut", -.1, k[0][2] + .2), ("cut", T.w(3) - .4, T.w(3, 1)), ("cut", k[1][0] - .1, T.w(5)), ("muffle", T.w(6), T.w(9)), ("cut", T.w(9) - .3, T.we(10)),
            ("lift", T.w(11), T.we(13)), ("cut", T.we(14) + .1, T.dur)]


def sfx(T):
    out = []
    for g in T.k:
        for q in g:
            out += [("thud", q, 7), ("clang", q, -9)]
    out += [("bubble", T.w(2) - .1, -2), ("rumble", T.w(2), -4), ("ding", T.w(6) - .5, -6), ("boom", T.w(9) + .35, 2), ("sting", T.w(9) + .3, -3),
            ("clang", T.we(11) + .25, 3), ("boing", T.w(13, -1), -6), ("rumble", T.w(15, 3), 3), ("groan", T.w(15, 3) + .8, -3), ("riser", T.k[3][0] - 1.8, -3), ("boom", T.k[3][0], 4)]
    return out
