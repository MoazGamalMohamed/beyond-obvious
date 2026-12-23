"""FILM 11, scene 11: the ear under the ground. A sound artist lowers an electric ear between the roots, and the wood hums.

Lines: 0 Z a sound artist came and put his electric ear between the roots | 1 B and what did he hear? | 2 Z put your ear here | (silence) 3 B he is... humming! | 4 Z the storm came, and the sound rose | 5 B is this the sound of millions of leaves? |
6 Z perhaps it came down with the trunks to the roots. We are not sure | 7 B and if I knock on that branch? | 8 Z they knocked on one of the branches, twenty-seven metres away. And they heard it here! | 9 B so... he heard all my knocks!
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(0, 4, "Acoustical Society of America"), (6, 8, "Friends of Pando")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_artist)), dict(t0=w(1) - .3, f=live(s_what)), dict(t0=w(2) - .3, f=live(s_here)), dict(t0=T.we(2) + .7, f=live(s_down)), dict(t0=w(3) - .3, f=live(s_hum)), dict(t0=w(4) - .3, f=live(s_storm)),
            dict(t0=w(5) - .3, f=live(s_flag)), dict(t0=w(6) - .3, f=live(s_perhaps)), dict(t0=w(7) - .3, f=live(s_branch)), dict(t0=w(8) - .3, f=live(s_tap)), dict(t0=w(9) - .3, f=live(s_all))]


def wood_(seed=1, look="dusk", sunx=1, xs=(-3.4, -2.3, -1.2, 1.3, 2.4, 3.5), y=1.2, far=150):
    G.light(look, sunx)
    G.ground("dusk")
    P = G.rows(seed, xs, y, far)
    G.tint()
    return P


def hollow(x=.0, y=.75, h=11., r=.24):
    """A thick trunk with a black hollow at its foot and roots that go into the ground."""
    G.aspens([(x, y, 0, h)], False, 3, 1.4)
    R = .055 * h ** .7
    K.prim("ico_sphere", "hol", K.pbr("holb", (.02, .012, .008), 1.), None, loc=(x, y - R * .86, .24), scale=(r * .8, .10, r * 1.15), subdivisions=5)
    K.prim("torus", "hol", K.pbr("asb2", (.70, .64, .48), .85, bump=.6, bscale=16), None, loc=(x, y - R * .98, .25), rot=(PI / 2, 0, 0), major_radius=r * .95, minor_radius=.05, major_segments=50).scale = (.88, 1.2, 1)
    m = K.pbr("asb2", (.70, .64, .48), .85, bump=.6, bscale=16)
    for i in range(7):
        a = lerp(-PI - .3, .3, i / 6)
        if abs(a + PI / 2) < .35:
            continue
        K.tube("hr", [(x + R * .8 * math.cos(a), y + R * .8 * math.sin(a), .35), (x + R * 1.7 * math.cos(a), y + R * 1.7 * math.sin(a), .08), (x + R * 3.2 * math.cos(a + .15), y + R * 3.2 * math.sin(a + .15), -.05)], .10, m, None, [1.2, .9, .3])


def s_artist(S, T):
    """A sound artist came and put his electric ear between the roots. By lamplight a leather suitcase with turning reels; a brass capsule on a cable, let down by Ziad hand over hand, swings before the hollow at the foot of a trunk and slips in."""
    wood_(3, "dusk", 1, (-3.4, -2.3, 2.4, 3.5), 1.6)
    hollow(.35)
    RC = G.Recorder((-.95, -.15, 0), .35)
    z = G.ziad((-.30, -.02, 0), .75)
    M = G.mic(None, (0, 0, 0), .85)
    m = K.pbr("cab", (.08, .20, .16), .6)
    LK = [K.prim("ico_sphere", "cb", m, None, radius=.016, subdivisions=2) for _ in range(60)]
    K.light("POINT", (-.6, -.7, 1.0), 26, (1, .72, .36), .2)
    fl = G.fireflies(24, 4)
    d = T.we(0) - T.w(0) + .9

    def anim(t, lt, u):
        fl(t)
        RC.set(t, .15)
        k = ease(seg(lt, d * .10, d * .55))
        q = ease(seg(lt, d * .60, d * .92))
        h = Vector((lerp(.14, .20, k), -.33, 1.12 + .05 * math.sin(lt * 5) * (k < 1)))
        p = Vector((lerp(.22, .33, q) + .06 * math.sin(lt * 3) * (1 - q), lerp(-.32, .40, q), lerp(.80, .22, k) - .02 * q))
        M.location, M.rotation_euler = p, (lerp(0, -.9, q), 0, 0)
        M.scale = (.85 * (1 - .4 * q),) * 3
        top = p + Vector((0, -.18 * q, .22))
        c = Vector((-.62, -.30, .05))
        for i, o in enumerate(LK):
            g = i / 59
            if g < .45:
                o.location = top.lerp(h, g / .45)
            else:
                e = (g - .45) / .55
                o.location = h.lerp(c, e) + Vector((0, -.10 * math.sin(PI * e), -.35 * math.sin(PI * e)))
        hands(z, HANG, ((h.x - z.location.x, h.y, h.z, .3, .1), (h.x - z.location.x - .16, h.y + .02, h.z - .12 + .05 * math.cos(lt * 5), .3, .1)), 1)
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=lerp(.05, .35, k), pitch=lerp(.05, .22, k), blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.3, .85, ease(u)), lerp(-3.0, -2.5, u), lerp(1.6, .75, u)), (lerp(-.30, .12, u), 0, lerp(1.05, .72, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_what(S, T):
    """And what did he hear? From inside the hollow: a black ring, in it against the evening his face upside down, enormous, breathing on the capsule."""
    G.light("dusk", -1)
    G.ground("dusk")
    m = K.pbr("hlw", (.30, .14, .05), .95, bump=1.2, bscale=5, col2=(.12, .05, .02), cscale=3)
    n, r = 60, 14
    v = [((.70 + .75 * (j / (r - 1)) ** .7 + .06 * math.sin(i * .7 + j)) * math.cos(2 * PI * i / n), lerp(.15, -3.2, j / (r - 1)), 1.3 + (.62 + .75 * (j / (r - 1)) ** .7 + .06 * math.sin(i * .5 + j)) * math.sin(2 * PI * i / n)) for j in range(r) for i in range(n)]
    K.mesh("hlw", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(r - 1) for i in range(n)], m, None)
    b = G.burghi()
    M = G.mic(None, (.30, -.95, 1.02), .8)
    K.light("AREA", (-.9, -2.2, 1.9), 40, (1, .78, .46), .8, (0, .2, 1.4)).visible_glossy = False
    G.wood(12, 60, 14, 5, 26, (5, 8), None, .8)
    G.tint()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        b.location, b.rotation_euler = (.0 + .03 * math.sin(lt * 3), .62, 2.78 - .12 * math.sin(min(1, lt * 3) * PI / 2) + .02 * math.sin(lt * 6)), (0, PI, .12 * math.sin(lt * 2))
        C.act(t, s, look=(.2, .2), wide=1., brow=.6, tilt=.10 * math.sin(lt * 4), arms=(1.2, 1.2), blink=lt - .5)
        M.rotation_euler = (.1, .10 * math.sin(lt * 4), 0)
        cam((lerp(-.25, .22, ease(u)), lerp(-2.6, -2.1, u), lerp(1.15, 1.4, u)), (0, .3, 1.38), 21, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_here(S, T):
    """Put your ear here. Ziad claps large leather headphones on Burghi; the eyes jump wide."""
    wood_(9, "dusk", 1, (-3.4, -2.4, -1.4, 1.4, 2.5, 3.5), 1.3)
    b = G.burghi()
    z = G.ziad((-.72, .05, 0), .65)
    PH = G.phones(None, (0, 0, 0))
    RC = G.Recorder((.75, -.25, 0), -.4)
    K.light("POINT", (.2, -1.0, 1.5), 22, (1, .74, .40), .2)
    fl = G.fireflies(24, 6)
    d = T.we(2) - T.w(2) + 1.

    def anim(t, lt, u):
        fl(t)
        RC.set(t, .2)
        k = ease(seg(lt, .15, d * .55))
        f = seg(lt, d * .55, d * .62)
        place(b, .22, -.05, -.04 * math.sin(PI * f), lerp(-.5, 0, f))
        C.act(t, 0, look=(lerp(-.6, 0, f), lerp(.3, 0, f)), wide=lerp(.3, 1., f), brow=lerp(.2, .9, f), arms=(1.2 + .6 * f, 1.2 + .6 * f), blink=lt - .4)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        p = H @ Vector((0, 0, .20))
        PH.location = p + Vector((lerp(-.15, 0, k), lerp(-.25, 0, k), lerp(.45, 0, k)))
        PH.rotation_euler = (0, lerp(-.4, 0, k), H.to_euler().z * k)
        q = PH.location - Vector((-.72, .05, 0))
        hands(z, HANG, ((q.x - .30, q.y - .14, max(1.0, q.z + .02), .3, .1), (-.32, -.14, 1.0, .1, .6)), 1 - ease(seg(lt, d * .66, d * .9)) * .8)
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=.45, pitch=.10, blink=lt - 1.)
        S3.wear(z)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.7, -2.4, u), lerp(1.6, 1.4, u)), (lerp(-.1, .1, u), 0, lerp(1.32, 1.36, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_down(S, T):
    """Silence. The camera follows the cable down into the earth: a hall of dark roots; the capsule hangs in it like a little lamp; slow rings of light go through the roots, as if something very large were breathing."""
    G.light("night", 1)
    G.ground("dusk")
    G.cut(.15, 5.4, None, .32, -1.7, None, "dusk", 90)
    G.tint((.10, .24, .05), (.20, .36, .08), .05)
    M = G.mic(None, (0, 0, 0), .9)
    K.tube("cb", [(.35, -.30, .4), (.30, -.32, -.4), (.35, -.34, -1.05)], .014, K.pbr("cab", (.08, .20, .16), .6), None)
    M.location = (.35, -.34, -1.30)
    K.light("AREA", (0, -3.4, -.6), 60, (1, .72, .36), 1.4, (0, .1, -1.8)).visible_glossy = False
    PU = W.Dots(200, (1, .80, .34), 5., "dpu")
    q = random.Random(4)
    J = [(q.uniform(-7, 7), q.uniform(-.09, .09), q.random()) for _ in range(200)]
    RG = G.Rings(8, (1, .50, .06), .35)
    d = 10.1 - 6.7 if T.w(3) - T.we(2) < 1 else T.w(3) - T.we(2) - 1.

    def anim(t, lt, u):
        x = [((a + .9 * lt + 7) % 14 - 7) for a, *_ in J]
        PU.set([(X, -.10, -1.7 + .32 * math.sin(X * .9) + .12 * math.sin(X * 2.7) + b_) for X, (_, b_, _) in zip(x, J)], [.020 * (.35 + .65 * max(0, math.sin(X * 1.1 - lt * 2.2)) ** 3) for X in x])
        L = []
        for i in range(8):
            g = (lt * .32 + i / 8) % 1
            L.append(((.35, -.30, -1.72), .15 + 2.6 * g, .0035 * (1 - g) + .0004, PI / 2))
        RG.set(L)
        cam((lerp(.9, -.2, ease(u)), lerp(-3.4, -2.7, u), lerp(-.3, -1.55, ease(u))), (lerp(.3, .25, u), 0, lerp(.2, -1.5, ease(min(1, u * 1.4)))), 21, roll=lerp(-.05, .07, u))
        return {}
    return anim


def s_hum(S, T):
    """He is... humming! The great root in close: a sleepy happy face with shut eyes sways from side to side; from its mouth soft rings of light; Burghi's head hangs with headphones from the hole above, hand on his heart."""
    G.light("night", -1)
    G.ground("dusk")
    G.cut(.15, 5.4, None, .32, -1.75, None, "dusk", 90)
    G.tint((.10, .24, .05), (.20, .36, .08), .05)
    K.light("AREA", (.4, -3.2, -.9), 70, (1, .74, .40), 1.2, (0, .1, -1.8)).visible_glossy = False
    m = K.pbr("rtg", (.95, .52, .08), .5, emit=(1, .46, .04), es=.42)
    F = K.empty("fa", (0, -.02, -1.72))
    K.prim("ico_sphere", "fa", m, F, scale=(.42, .28, .33), subdivisions=5)
    for s in (-1, 1):
        K.tube("fa", [(s * .22, -.255, .06), (s * .15, -.285, .02), (s * .08, -.275, .06)], .014, G.INK(), F)
        K.prim("ico_sphere", "fa", K.pbr("chk", (.96, .30, .06), .7, emit=(1, .2, .02), es=.2), F, loc=(s * .25, -.215, -.05), scale=(.05, .03, .035), subdivisions=3)
    MO = K.prim("ico_sphere", "fa", K.pbr("gmo", (.10, .03, .01), .8), F, loc=(0, -.265, -.11), scale=(.045, .03, .05), subdivisions=4)
    b = G.burghi()
    G.phones(bpy.data.objects["b_head"], (0, 0, .22))
    K.prim("ico_sphere", "hl", K.pbr("holb", (.02, .012, .008), 1.), None, loc=(-.95, .02, -.22), scale=(.50, .16, .42), subdivisions=5)
    RG = G.Rings(7, (1, .66, .16), 1.3)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        w = math.sin(lt * 2.6)
        F.rotation_euler = (0, .12 * w, 0)
        F.scale = (1 + .02 * w, 1, 1 - .02 * w)
        MO.scale = (.045, .03, .045 + .015 * math.sin(lt * 5))
        L = []
        for i in range(7):
            g = (lt * .55 + i / 7) % 1
            L.append((F.location + Vector((.05 + 1.3 * g, -.32, .02 + .8 * g + .06 * math.sin(lt * 4 + g * 9))), .05 + .28 * g, .016 * (1 - g) + .002, PI / 2 + .5))
        RG.set(L)
        b.location, b.rotation_euler = (-.95, -.30, .35 + .02 * math.sin(lt * 3)), (0, PI, -.25)
        C.act(t, s, look=(-.4, .5), wide=.8, brow=.9, tilt=.12 * w, arms=(1.2, 2.2), blink=lt - 1.1)
        cam((lerp(.9, -.5, ease(u)), lerp(-3.2, -2.8, u), lerp(-1.2, -.9, u)), (-.32, 0, lerp(-1.22, -1.15, u)), 21, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_storm(S, T):
    """The storm came, and the sound rose. Dark teal sky; the wood bends; leaves tear past flat; Ziad with a flying scarf shields the recorder: its needle climbs into the red."""
    G.light("night", 1)
    G.ground("dusk")
    P = G.rows(15, (-3.4, -2.3, 2.3, 3.4), 1.6, 140)
    G.tint((.12, .28, .06), (.26, .42, .10), .06)
    TR = [o for o in bpy.data.objects if o.name.startswith(("asp", "ase", "asl"))]
    RC = G.Recorder((.42, -.50, 0), -.1, 1.5)
    z = G.ziad((-.50, .05, 0), .35)
    K.light("AREA", (-1.4, -3.0, 2.2), 55, (.70, 1., .88), 1., (-.2, 0, 1.)).visible_glossy = False
    K.light("POINT", (.4, -1.1, .7), 9, (1, .70, .32), .1)
    FL = K.light("SUN", (0, 0, 9), 0, (.80, 1., .92), .02, None)
    FL.rotation_euler = (-.8, -.6, 0)
    q = random.Random(3)
    F = G.Flutter([(0, 0, 0)] * 90, .06, 5, (.20, .40, .06), (.42, .58, .12))
    J = [(q.random(), q.uniform(-1.4, 2.6), q.uniform(.1, 3.2), q.uniform(.8, 1.4)) for _ in range(90)]
    RN = W.Dots(160, (.70, .92, .88), .5, "rai")
    JR = [(q.random(), q.uniform(-1.6, 3), q.random()) for _ in range(160)]
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        g = .06 + .05 * math.sin(lt * 5)
        for o in TR:
            o.rotation_euler.y = g * .55
        F.P = np.array([((a + lt * 1.1 * w) % 1 * 9 - 4.5, y, zz + .25 * math.sin(lt * 6 + a * 20)) for a, y, zz, w in J])
        F.set(t, 1.3)
        RN.set([((a + lt * 1.6) % 1 * 10 - 5, y, 4 - 4 * ((b_ + lt * 1.9) % 1)) for a, y, b_ in JR], .007)
        fl = max(math.exp(-max(0, lt - .5) * 7) * (lt > .5), math.exp(-max(0, lt - .72) * 5) * (lt > .72))
        FL.data.energy = 3.5 * fl
        k = ease(seg(lt, d * .3, d * .9))
        RC.set(t * (1 + k), lerp(.2, .98, k))
        hands(z, HANG, ((.52, -.32, .98, .5, .3), (-.10, -.38, 1.30, .5, .3)), ease(seg(lt, 0, .3)))
        K.face(z, brows=-.3, lids=.2, jaw=T.amp(t, "Z"), yaw=.35 - .3 * k, lean=.12, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.1, .55, ease(u)), lerp(-3.2, -2.5, u), lerp(1.5, .95, u)), (lerp(-.25, .10, u), 0, lerp(1.2, .80, u)), 22, roll=lerp(-.10, .08, u) + .008 * math.sin(lt * 31))
        return {}
    return anim


def s_flag(S, T):
    """Is this the sound of millions of leaves? Burghi clings to a trunk with both arms and streams out flat in the wind like a flag, the headphones on his ears."""
    G.light("night", -1)
    G.ground("dusk")
    G.rows(21, (-3.4, -2.4, 2.5, 3.5), 2.0, 140)
    G.aspens([(-.85, .0, 0, 6.5)], False, 3, 1.1)
    G.tint((.12, .28, .06), (.26, .42, .10), .06)
    TR = [o for o in bpy.data.objects if o.name.startswith(("asp", "ase", "asl"))]
    b = G.burghi()
    G.phones(bpy.data.objects["b_head"], (0, 0, .22))
    K.light("AREA", (1.0, -3.0, 2.4), 75, (.80, 1., .88), 1., (.1, 0, 1.4)).visible_glossy = False
    q = random.Random(8)
    F = G.Flutter([(0, 0, 0)] * 150, .06, 5, (.24, .46, .06), (.50, .64, .12), .25)
    J = [(q.random(), q.uniform(-1.2, 3.0), q.uniform(.1, 3.2), q.uniform(.8, 1.4)) for _ in range(150)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        for o in TR:
            o.rotation_euler.y = .03 + .012 * math.sin(lt * 5)
        F.P = np.array([((a + lt * 1.0 * w) % 1 * 9 - 4.5, y, zz + .25 * math.sin(lt * 6 + a * 20)) for a, y, zz, w in J])
        F.set(t, 1.3)
        w = math.sin(lt * 11)
        b.location = (.95, -.08, 1.46 + .05 * w)
        b.rotation_euler = (0, -PI / 2 + .16 + .08 * w, 0)
        C.act(t, s, look=(.1 * w, -.3), wide=1., brow=-.8, tilt=.05 * w, arms=(3.0, 3.0), blink=lt - 1.0, shake=.6)
        cam((lerp(.9, -.5, ease(u)), lerp(-3.2, -2.9, u), lerp(1.2, 1.6, u)), (lerp(.2, .1, u), 0, 1.45), 21, roll=lerp(.10, -.09, u))
        return {}
    return anim


def s_perhaps(S, T):
    """Perhaps it came down with the trunks to the roots. We are not sure. The cut through wood and earth: from the crowns rings of light slide down every trunk, pass the grass, run into the great root; before it Ziad, small; at "not sure" he shrugs and the rings dim."""
    G.light("dusk", 1)
    G.cut(.15, 5.4, None, .32, -1.45, None, "dusk", 110)
    G.tint()
    q = random.Random(7)
    P = [(x + q.uniform(-.2, .2), .15 + .65 + .5 * (i % 3), 0, q.uniform(4.6, 6.4)) for i, x in enumerate(np.linspace(-6.5, 6.5, 13))]
    m = K.pbr("rgs", (1, .66, .14), .5, emit=(1, .60, .10), es=2.)
    RG = [(K.prim("torus", "rgs", m, None, major_radius=1, minor_radius=.09, major_segments=50, minor_segments=8), i, k) for i in range(3, 10) for k in range(5)]
    PU = W.Dots(160, (1, .80, .34), 5., "dpu")
    J = [(q.uniform(-6, 6), q.uniform(-.08, .08), q.random()) for _ in range(160)]
    z = G.ziad((.12, -.10, 0), 0)
    K.light("AREA", (0, -3.6, -.4), 60, (1, .72, .36), 1.4, (0, .1, -1.6)).visible_glossy = False
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        k = 1 - .75 * ease(seg(lt, d * .66, d * .8))
        for o, i, j in RG:
            x, y, _, h = P[i]
            g = (lt * .5 + j / 5 + i * .13) % 1
            zz = lerp(4.6, .05, g)
            r = .055 * h ** .7 * (1.12 - .10 * zz)
            o.location = (x, y, zz)
            s = r * 1.06 * math.sin(PI * min(1, g * 6 + .02) / 2) * (.6 + .4 * k)
            o.scale = (s, s, .28 * k + .02)
        e = ease(seg(lt, d * .25, d * .5)) * k
        PU.set([((a + lt * (.8 if a > 0 else -.8) + 6) % 12 - 6, -.09, -1.45 + .32 * math.sin(((a + lt * (.8 if a > 0 else -.8) + 6) % 12 - 6) * .9) + .12 * math.sin(((a + lt * (.8 if a > 0 else -.8) + 6) % 12 - 6) * 2.7) + b_) for a, b_, _ in J], .020 * e + .0001)
        n = ease(seg(lt, d * .62, d * .74))
        hands(z, HANG, ((lerp(.36, .44, n), -.22, lerp(lerp(1.35, .95, seg(lt, 0, d * .5)), 1.22, n), .6, .7), (lerp(-.36, -.44, n), -.22, lerp(lerp(1.35, .95, seg(lt, 0, d * .5)), 1.22, n), .6, .7)), ease(seg(lt, 0, .35)))
        K.face(z, brows=lerp(.3, .8, n), jaw=T.amp(t, "Z"), yaw=.15 * math.sin(lt * 1.3), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.3, .9, ease(u)), lerp(-5.6, -4.6, u), lerp(1.4, .8, u)), (0, 0, lerp(.55, .45, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_branch(S, T):
    """And if I knock on that branch? He has a small wooden hammer and measures with one shut eye a branch very far away."""
    wood_(27, "dusk", 1, (-3.4, -2.4, -1.4, 1.9, 2.9, 3.8), 1.5)
    b = G.burghi()
    G.phones(bpy.data.objects["b_head"], (0, 0, .22))
    HM = K.empty("hm", (0, 0, 0))
    K.tube("hm", [(0, 0, -.06), (0, 0, .30)], .016, G.WOOD(), HM)
    K.prim("cylinder", "hm", K.pbr("prt", G.RED, .45), HM, loc=(0, 0, .32), rot=(0, PI / 2, 0), radius=.055, depth=.20, vertices=36, bevel=.012)
    F = G.bough(14, (.75, 2.2), (.0, .5), (1.9, 2.4), 3, 30)
    G.tint()
    K.light("AREA", (-1.6, -3.0, 2.0), 40, (1, .78, .48), 1., (0, 0, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        s = T.amp(t, "B")
        F.set(t, .6)
        place(b, -.35, -.05, 0, .55)
        C.act(t, s, look=(.7, .5), wide=.4, brow=.8, tilt=.18, nod=-.10, arms=(2.5 + .25 * math.sin(lt * 8), 1.3), blink=lt - 1.3)
        G.hold(b, HM, 1, (.02, -.03, .02), (0, .5 + .35 * math.sin(lt * 8), 0))
        cam((lerp(-1.2, .3, ease(u)), lerp(-2.7, -2.4, u), lerp(1.15, 1.5, u)), (lerp(-.15, .05, u), 0, lerp(1.36, 1.40, u)), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_tap(S, T):
    """They knocked on a branch twenty-seven metres away, and heard it here. A long run along the cut: at the far left a hammer taps a trunk; the knock dives as a knot of light into the root; the camera races with it past trunk after trunk; at the end it springs up into the capsule: the needle leaps, Ziad's hand at the headphones."""
    G.light("dusk", 1)
    q = random.Random(9)
    P = [(x + q.uniform(-.2, .2), .8 + .5 * (i % 3), 0, q.uniform(4.6, 6.4)) for i, x in enumerate(np.linspace(-11, 11, 20)) if abs(x - 7.2) > .8 and abs(x + 7.4) > .7] + [(-7.4, .55, 0, 5.4)]
    ZR = G.cut(.15, 5.4, P, .32, -1.35, None, "dusk", 130)
    G.tint()
    HM = K.empty("hm", (-7.10, .30, 1.35))
    K.tube("hm", [(0, 0, -.45), (0, 0, .02)], .024, G.WOOD(), HM)
    K.prim("cylinder", "hm", K.pbr("prt", G.RED, .45), HM, rot=(0, PI / 2, 0), radius=.075, depth=.26, vertices=36, bevel=.015)
    z = G.ziad((7.0, .02, 0), -.25)
    RC = G.Recorder((7.75, -.10, 0), -.25, 1.15)
    KN = K.prim("ico_sphere", "kn", K.pbr("kno", (1, .84, .40), .4, emit=(1, .72, .20), es=6.), None, radius=.10, subdivisions=4)
    TL = W.Dots(60, (1, .66, .16), 5., "ktl")
    LI = K.light("POINT", (0, -.6, 0), 30, (1, .70, .30), .2)
    RG = G.Rings(6, (1, .66, .16), 2.)
    PT = [(-7.28, .20, 1.35), (-7.36, .16, .2), (-7.30, -.10, -.7)] + [(x, -.16, ZR(x)) for x in np.linspace(-7.1, 7.0, 60)] + [(7.42, -.14, -.6), (7.62, -.18, .10)]
    A = np.array(PT)
    D_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))])
    at = lambda g: Vector([float(np.interp(g * D_[-1], D_, A[:, i])) for i in range(3)])
    d = T.we(8) - T.w(8) + .3
    t1, t2 = d * .20, d * .80

    def anim(t, lt, u):
        c = seg(lt, t1 - .28, t1)
        HM.rotation_euler.y = lerp(.9, -.05, c ** 2) if lt < t1 else lerp(-.05, .7, ease(seg(lt, t1, t1 + .5)))
        g = seg(lt, t1, t2)
        p = at(g)
        on = t1 <= lt <= t2 + .05
        KN.location = p
        KN.scale = (1 + .3 * math.sin(lt * 40),) * 3 if on else (.0001,) * 3
        TL.set([at(max(0, g - .0035 * i)) + Vector((0, .02 * math.sin(i * 3 + lt * 30), .03 * math.sin(i * 5 + lt * 20))) for i in range(60)], [.045 * (1 - i / 60) * on + .0001 for i in range(60)])
        LI.location = p + Vector((0, -.6, 0))
        LI.data.energy = 30 * on
        h = lt - t1
        RG.set([((-7.22, .18, 1.35), .1 + 1.2 * max(0, h - .1 * i), .02 * math.exp(-3 * max(0, h - .1 * i)), PI / 2) for i in range(3) if h > .1 * i and h < 1.2])
        e = seg(lt, t2, t2 + .12)
        RC.set(t, lerp(.08, 1., e * math.exp(-max(0, lt - t2 - .3) * 2)))
        hands(z, HANG, ((.24, -.24, lerp(1.0, 1.46, ease(seg(lt, t2 - .4, t2))), .3, .1), (-.34, -.12, 1.0, .1, .6)), 1)
        K.face(z, brows=lerp(.1, .9, e), jaw=T.amp(t, "Z"), yaw=lerp(-.35, .15, e), pitch=.08 * (1 - e), blink=lt - t2 - .4)
        S3.wear(z)
        x = lerp(-7.3, 7.15, ease(seg(lt, t1 + .02, t2 + .05)))
        m = math.sin(PI * seg(lt, t1, t2))
        cam((x + lerp(-.4, .1, u), lerp(-3.0, -4.3, m), lerp(1.45, .35, m)), (x + .15 * m, 0, lerp(lerp(1.20, .98, u), -.10, m)), 21, roll=.08 * m - .02)
        return {}
    return anim


def s_all(S, T):
    """So... he heard all my knocks! Night light; Burghi, headphones round his neck, turns slowly; behind him the thick trunk looks down on him with tired eyes, a cloth with ice on its brow, and nods."""
    G.light("dusk", -1)
    G.ground("dusk")
    G.rows(33, (-3.4, -2.4, 2.4, 3.4), 2.0, 140)
    G.aspens([(.42, .85, 0, 11.5)], False, 3, 1.2)
    G.tint()
    ey = Z5.eyes(K.empty("te", (.42, .50, 1.92)), .105, .115, 0, 0)
    li = K.pbr("asb2", (.70, .64, .48), .85, bump=.6, bscale=16)
    LD = [K.prim("uv_sphere", "ld", li, None, loc=(.42 + s * .115, .485, 1.965), scale=(.112, .085, .07), segments=30, ring_count=20) for s in (-1, 1)]
    K.tube("bn", [(.42 + .36 * math.cos(a), .85 + .36 * math.sin(a), 2.16 + .02 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 50)], .06, K.pbr("bnd", (.92, .86, .70), .95, bump=1., bscale=30), None)
    IB = K.empty("ib", (.42, .46, 2.32))
    K.prim("ico_sphere", "ib", K.pbr("prt", G.RED, .5, bump=.4, bscale=12), IB, scale=(.20, .15, .14), subdivisions=5)
    K.prim("cylinder", "ib", G.GOLD(), IB, loc=(0, -.02, .14), radius=.06, depth=.06, vertices=30, bevel=.012)
    b = G.burghi()
    G.phones(bpy.data.objects["b_body"], (0, -.02, .42), .24, .10)
    K.light("AREA", (-1.4, -3.0, 2.2), 50, (1, .80, .50), 1., (.1, .3, 1.5)).visible_glossy = False
    d = T.we(9) - T.w(9) + .6

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, d * .62, d * .82))
        place(b, -.35, -.15, 0, lerp(.05, .75, k))
        C.act(t, s, look=(lerp(0, .5, k), lerp(-.1, .9, k)), wide=lerp(.6, 1., seg(lt, .4, .8)), brow=-.7, nod=lerp(.05, -.20, k), arms=(lerp(1.2, 2.5, seg(lt, .5, .9)), lerp(1.2, 2.5, seg(lt, .5, .9))), blink=lt - .4, shake=.2)
        n = .06 * math.sin(max(0, lt - d * .5) * 5) * (lt > d * .5)
        Z5.look(ey, -.55, -.7 + n * 3, .105, lt - d * .55, -.2)
        IB.location.z = 2.32 + n * .3
        cam((lerp(-1.2, .1, ease(u)), lerp(-2.6, -3.1, u), lerp(1.55, 1.2, u)), (lerp(-.15, .05, u), .2, lerp(1.42, 1.62, u)), 21, roll=lerp(-.07, .05, u))
        return {}
    return anim
