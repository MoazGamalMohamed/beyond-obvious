"""FILM 11, scene 6: night in the office. The machine that counts runs back from 47,000: one. And the one gets a name.

Lines: 0 B no. No. This cannot be! | 1 Z say it, Burghi | 2 B inhabitants... one?! | (the machine runs back from 47,000: 1. A bell) | 3 Z all these trunks are branches of one tree | 4 B I knocked at the door of the same person, 47,000 times?! |
5 Z and he was polite. He did not get angry | 6 B and what is the name of this... inhabitant? | 7 Z they call him Pando. It means: I spread | 8 B welcome, Mister Pando! How old are you?
"""
import math
import os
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
    from sea4 import tag_plane
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_back",)
SOURCES = [(7, 7, "Wikipedia: Pando")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_no)), dict(t0=w(1) - .3, f=live(s_say)), dict(t0=w(2) - .3, f=live(s_whisper)), dict(t0=T.we(2) + .15, f=live(s_back)), dict(t0=w(3) - .3, f=live(s_tree)), dict(t0=w(4) - .3, f=live(s_doors)),
            dict(t0=w(5) - .3, f=live(s_polite)), dict(t0=w(6) - .3, f=live(s_name)), dict(t0=w(7) - .3, f=live(s_pando)), dict(t0=w(8) - .3, f=live(s_hello))]


def nightoffice(seed=5, **k):
    P = G.office("night", seed, sign=False, **k)
    for x, y, z in ((-1.9, 1.35, 1.75), (1.9, 1.45, 2.0)):                                     # lanterns on cords
        K.prim("ico_sphere", "ln", K.pbr("lgl", (1, .8, .4), .2, emit=(1, .66, .22), es=4.), None, loc=(x, y, z), scale=(.12, .12, .15), subdivisions=4)
        K.tube("ln", [(x, y, z + .14), (x, y + .02, 5)], .006, G.BLACK(), None)
        K.light("POINT", (x, y - .2, z - .05), 60, (1, .70, .34), .12)
    K.light("AREA", (-1.2, -3.0, 2.4), 70, (1, .84, .58), 1.6, (0, .3, 1.1)).visible_glossy = False
    return P


def s_no(S, T):
    """No. No. This cannot be! Night, lanterns, glow-worms. He turns the crank of the counting machine again and again; it stands at 47,000; he shakes it, looks into it from above."""
    nightoffice(5)
    M = G.Machine((-.12, .42, .78), .95)
    ff = G.fireflies(40)
    b = G.burghi()

    def anim(t, lt, u):
        ff(t)
        s = T.amp(t, "B")
        a = lt * 9 * (lt < 1.7)
        M.set(47000, a, 9)
        M.E.rotation_euler = (0, .04 * math.sin(lt * 23) * (1.1 < lt < 1.9), 0)
        place(b, .86, .10, .02 * abs(math.sin(lt * 9)), -.55)
        C.act(t, s, look=(-.6, -.15), wide=.8, brow=-1., yaw=.30 * math.sin(lt * 6.5), nod=.05, arms=(1.4, 1.6 + .35 * math.sin(a)), blink=lt - 1.1, shake=.3)
        cam((lerp(-1.2, .8, ease(u)), lerp(-2.7, -2.4, u), lerp(1.9, 1.5, u)), (lerp(.15, .28, u), .2, lerp(1.22, 1.26, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_say(S, T):
    """Say it, Burghi. Out of the dark between two towers of forms comes the lamp first, then Ziad's face, warm from below, quite calm."""
    nightoffice(9, desk_at=(1.5, 1.9, 0))
    z = G.ziad((0, .4, 0), 0)
    LP = K.empty("lp", (0, 0, 0))
    V.lathe("lp", [(0, 0), (.085, 0), (.09, .03), (.075, .04), (.07, .22), (.09, .23), (.05, .29), (0, .30)], K.pbr("lgl", (1, .8, .4), .2, emit=(1, .66, .22), es=4.), LP, n=30)
    for h in (.02, .235):
        K.prim("torus", "lp", G.GOLD(), LP, loc=(0, 0, h), major_radius=.085, minor_radius=.013, major_segments=40)
    K.tube("lp", [(-.08, 0, .24), (-.05, 0, .38), (.05, 0, .38), (.08, 0, .24)], .008, G.GOLD(), LP)
    PL = K.light("POINT", (0, -.1, .15), 34, (1, .74, .40), .07)
    PL.parent = LP
    ff = G.fireflies(26, 7)

    def anim(t, lt, u):
        ff(t)
        k = ease(seg(lt, -.1, .7))
        z.location = (lerp(-.28, 0, k), lerp(.95, .30, k), 0)
        h = (.36, -.34, lerp(1.05, 1.22, k), .2, .3)
        hands(z, HANG, (h, (-.34, -.10, 1.0, .1, .6)), 1)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.12, pitch=.04, blink=lt - .9)
        S3.wear(z)
        bpy.context.view_layer.update()
        LP.location = z.matrix_world @ Vector((h[0], h[1] - .04, h[2] - .40))
        LP.rotation_euler = (.10 * math.sin(lt * 4), .12 * math.sin(lt * 3.4), 0)
        cam((lerp(-.8, .25, ease(u)), lerp(-2.0, -1.45, u), lerp(1.65, 1.48, u)), (lerp(.0, .06, u), .2, lerp(1.34, 1.42, u)), 24, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_whisper(S, T):
    """Inhabitants... one?! His face quite close, one single claw slowly comes up before it; in his eyes the lanterns; at the word the camera falls backwards."""
    nightoffice(13)
    b = G.burghi()
    K.light("AREA", (.8, -2.0, 1.9), 30, (1, .84, .58), .6, (0, -.6, 1.3)).visible_glossy = False
    ff = G.fireflies(30, 5)
    d = T.we(2) - T.w(2) + .45

    def anim(t, lt, u):
        ff(t)
        s = T.amp(t, "B")
        h = seg(lt, d * .62, d * .70)
        place(b, 0, -.65, 0, .05 * math.sin(lt * 2))
        C.act(t, s, look=(lerp(.45, 0, h), lerp(-.1, .0, h)), wide=lerp(.3, 1., h), brow=lerp(-.5, .9, h), nod=lerp(.08, -.04, h), tilt=.05 * math.sin(lt * 3), arms=(lerp(1.2, 2.5, ease(seg(lt, .3, d * .6))), 1.0), blink=lt - .55)
        k = ease(seg(lt, d * .62, d))
        cam((lerp(-.35, .30, ease(u)), lerp(-2.15, -2.95, k), lerp(1.45, 1.35, u)), (0, -.5, lerp(1.34, 1.22, k)), lerp(29, 21, k), roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_back(S, T):
    """The counting machine goes by itself: crank and drums run back from 47,000, faster, faster, sparks; behind it one lamp after another in the wood goes out; at the end the drums are empty but for a single stroke: one. The bell."""
    nightoffice(17, desk_at=(0, .35, 0))
    M = G.Machine((0, .22, .78), 1.25)
    q = random.Random(4)
    LM = [K.prim("ico_sphere", "lm", K.pbr("lgl", (1, .8, .4), .2, emit=(1, .66, .22), es=4.), None, loc=(q.uniform(-6, 6), q.uniform(2.6, 11), q.uniform(.8, 3.6)), radius=.075, subdivisions=3) for _ in range(60)]
    SP = W.Dots(50, (1, .62, .20), 7., "spk")
    PP = [(q.choice((-1, 1)), q.random(), q.uniform(.2, 1.), q.uniform(-.3, .3)) for _ in range(50)]
    d = T.w(3) - .3 - T.we(2) - .15

    def anim(t, lt, u):
        k = seg(lt, .15, d * .70)
        n = max(1, int(47000 * (1 - k) ** 1.6))
        ring = lt - d * .72
        M.set(n, -30 * k ** 1.6, ring if ring > 0 else 9, k < 1)
        M.E.location.z = .78 + .012 * abs(math.sin(lt * 47)) * (0 < k < 1)
        M.E.rotation_euler = (0, .018 * math.sin(lt * 39) * (0 < k < 1), 0)
        for i, o in enumerate(LM):
            o.scale = (1, 1, 1) if k < (i + 1) / 61 else (.001,) * 3
        SP.set([(s * (.85 + .5 * ((a + lt * 2) % 1)), .1 + y, 1.25 + h * .6 * math.sin(PI * ((a + lt * 2) % 1))) for s, a, h, y in PP], .011 * (.15 < k < 1) + .0001)
        z = ease(seg(lt, d * .45, d * .95))
        cam((lerp(-1.3, .10, ease(seg(u, 0, .8))), lerp(-2.6, -1.75, z), lerp(1.75, 1.42, z)), (0, .1, lerp(1.22, 1.34, z)), lerp(20, 24, z), roll=lerp(-.10, 0, z) + .02 * math.sin(lt * 31) * (0 < k < 1))
        return {}
    return anim


def s_tree(S, T):
    """All these trunks are branches of one tree. From above, night: the ground turns to glass; from the middle a net of glowing roots grows outward from trunk to trunk, forks like a crown: the wood is one tree lying under the grass."""
    G.light("night", -1, 60)
    G.ground("night", (90, 90), 10)
    q = random.Random(8)
    nodes = [(0., 0., 0.)]
    ED = []
    lvl = [(0, a, 0) for a in np.linspace(0, 2 * PI, 7)[:-1]]
    for g in range(4):
        nx = []
        for p, a, _ in lvl:
            L = q.uniform(2.0, 2.8) * (.92 ** g)
            x0, y0, d0 = nodes[p]
            a2 = a + q.uniform(-.25, .25)
            nodes.append((x0 + L * math.cos(a2), y0 + L * math.sin(a2), d0 + L))
            ED.append((p, len(nodes) - 1, .15 * .72 ** g, a, a2))
            for s in ((-1, 1) if g else (-.5, .5)):
                nx.append((len(nodes) - 1, a2 + s * q.uniform(.30, .55), 0))
        lvl = nx if len(nx) < 90 else q.sample(nx, 90)
    P = [(x, y + 6, 0, q.uniform(3.4, 4.6)) for x, y, _ in nodes if math.hypot(x, y) > 0 or True]
    G.aspens(P, True, 7, .55)
    dm = max(n[2] for n in nodes)
    RT = []
    for a, b_, r, a1, a2 in ED:
        A, B_ = nodes[a], nodes[b_]
        n = 9
        pts = []
        for j in range(n):
            g = j / (n - 1)
            pts.append((lerp(A[0], B_[0], g) + .12 * math.sin(g * PI * 2 + b_), lerp(A[1], B_[1], g) + 6 + .12 * math.cos(g * PI * 2 + b_) - .12, .03))
        o = K.tube("rn", pts, r, K.pbr("rtn", (.95, .52, .08), .5, emit=(1, .46, .04), es=1.6), None, [1.1] + [1.] * (n - 2) + [.8])
        RT.append((o, A[2] / dm))
    z = G.ziad((-.5, 3.4, 0), .2)
    K.light("AREA", (-2.0, 1.2, 2.2), 50, (1, .84, .58), 1., (-.5, 3.4, 1.2)).visible_glossy = False
    L = K.light("POINT", (0, 5.6, .5), 0, (1, .60, .20), .3)
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        k = seg(lt, d * .15, d * .85) * 1.05
        for o, a in RT:
            o.hide_render = k < a
        L.data.energy = 240 * seg(k, 0, .4)
        hands(z, HANG, ((.52, -.22, 1.05, .8, .5), (-.52, -.22, 1.05, .8, .5)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=-.1, blink=lt - 1.1)
        S3.wear(z)
        c = ease(seg(lt, .1, d * .95))
        cam((lerp(-1.2, 1.4, c), lerp(.6, -5.6, c), lerp(1.5, 13.0, c)), (lerp(-.4, 0, c), lerp(4, 5.6, c), lerp(1.2, .2, c)), lerp(22, 20, c), roll=lerp(-.08, .10, u))
        return {}
    return anim


def trunkface(x, y, z=1.55, s=1.):
    """Two patient eyes in the bark, with lids."""
    E = K.empty("tf", (x, y, z))
    E.scale = (s,) * 3
    return E, Z5.eyes(E, .078, .088, -.02, 0)


def s_doors(S, T):
    """I knocked at the door of the same person, 47,000 times?! Seven trunks in a row, and before each one a Burghi's shadow knocks? No: he himself races from trunk to trunk and knocks; out of each look the same two tired eyes, follow him, roll."""
    G.light("dusk", 1)
    G.ground("dusk")
    P = G.rows(23, xs=(-3.0, -2.0, -1.0, .0, 1.0, 2.0, 3.0), y=1.1)
    F = [trunkface(p[0], p[1] - .19, 1.62, .95) for p in P]
    for i, p in enumerate(P):
        G.number(("٤٦٩٩٤", "٤٦٩٩٥", "٤٦٩٩٦", "٤٦٩٩٧", "٤٦٩٩٨", "٤٦٩٩٩", "٤٧٠٠٠")[i], (p[0], p[1] - .30, 1.98), .72)
    b = G.burghi()
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = seg(lt, 0, d * .86) * 6
        i = min(5, int(g))
        f = g - i if g < 6 else 1
        x = lerp(P[i][0], P[i + 1][0], ease(seg(f, .45, 1)))
        end = seg(lt, d * .86, d * .92)
        kn = math.sin(lt * 34) * (f < .45) * (end == 0)
        place(b, x - .34, .10, .03 * abs(math.sin(lt * 20)), lerp(2.0, .0, end))
        C.act(t, s, look=(lerp(.6, 0, end), .2), wide=.9, brow=lerp(.2, .9, end), yaw=lerp(-.5, 0, end), arms=(lerp(1.6 + .3 * kn, 2.7, end), lerp(1.3, 2.7, end)), blink=lt - 1.2, shake=.5 * end)
        for k, (E, e) in enumerate(F):
            dx = x - P[k][0]
            Z5.look(e, max(-1, min(1, dx * .8)), -.35 if abs(dx) < .7 else -.1, .078, lt - .3 - .37 * k, -.45)
        cam((lerp(-1.9, 1.4, ease(u)), lerp(-3.0, -3.9, u), lerp(1.2, 1.7, u)), (lerp(-1.6, 1.3, ease(u)), .5, lerp(1.34, 1.42, u)), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_polite(S, T):
    """And he was polite. He did not get angry. A thick trunk with friendly half-shut eyes and a small bow tie of leaves; Ziad shakes a hand of root that has come up out of the ground."""
    G.light("dusk", -1)
    G.ground("dusk")
    G.rows(29, xs=(-3.3, -2.2, -1.3, 1.9, 3.0), y=1.6)
    G.aspens([(.52, .62, 0, 11.5)], False, 3, 1.2)
    E, e = trunkface(.52, .315, 1.60, 1.25)
    BT = K.empty("bt", (.52, .27, 1.31))
    for q in (-1, 1):
        L = G.leaf(BT, .085, (q * .09, 0, 0), veins=True)
        L.rotation_euler = (0, q * PI / 2, 0)
    K.prim("ico_sphere", "bt", K.pbr("prt", G.RED, .55), BT, loc=(0, -.02, 0), radius=.030, subdivisions=3)
    K.tube("sm", [(.42, .300, 1.45), (.47, .288, 1.425), (.52, .284, 1.418), (.57, .288, 1.425), (.62, .300, 1.45)], .008, G.INK(), None)
    bark = K.pbr("asb", (.86, .82, .68), .8, bump=.5, bscale=18, col2=(.66, .62, .46), cscale=6)
    RH = G.roothand(None, (0, 0, 0), .52, 1, bark)
    z = G.ziad((-.62, .15, 0), .55)

    def anim(t, lt, u):
        sh = .035 * math.sin(lt * 9) * seg(lt, .45, .7) * (1 - seg(lt, 1.6, 1.9))
        h = (.18, -.46, 1.06 + sh, .1, .1)
        hands(z, HANG, (h, (-.36, -.10, 1.0, .1, .6)), ease(seg(lt, .0, .4)))
        K.face(z, brows=.7, jaw=T.amp(t, "Z"), yaw=lerp(.35, -.25, ease(seg(lt, 1.4, 1.8))), blink=lt - 1.2)
        S3.wear(z)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((h[0], h[1], h[2]))
        RH.location, RH.rotation_euler = p + Vector((.11, -.01, -.04)), (0, -.15 + sh * 2, PI)
        nod = .05 * math.sin(PI * seg(lt, .7, 1.4))
        E.location.z = 1.60 - nod
        Z5.look(e, -.6, -.25, .078, lt - 1.5, -.35)
        cam((lerp(-1.1, .75, ease(u)), lerp(-2.6, -2.3, u), lerp(1.2, 1.45, u)), (lerp(-.05, .02, u), .2, lerp(1.30, 1.34, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_name(S, T):
    """And what is the name of this... inhabitant? On the desk: the form with one empty line, the pencil above it as long as a tree; behind it his face, tongue-tied, hopeful."""
    nightoffice(31, desk_at=(0, -.15, 0))
    SH = G.sheet(.62, .82, None, (0, -.28, .80), (-PI / 2 + .02, 0, 0), 5)
    PE = K.empty("pe", (0, 0, 0))
    K.prim("cylinder", "pe", K.pbr("pcy", (.92, .56, .05), .5, coat=.4), PE, loc=(0, 0, .33), radius=.028, depth=.52, vertices=6)
    K.prim("cone", "pe", K.pbr("pcw", (.86, .62, .36), .8), PE, loc=(0, 0, .035), rot=(PI, 0, 0), radius1=.028, radius2=.003, depth=.07, vertices=12)
    K.prim("cylinder", "pe", K.pbr("prt", G.RED, .55), PE, loc=(0, 0, .61), radius=.029, depth=.05, vertices=16)
    b = G.burghi()
    K.light("AREA", (1.0, -1.6, 2.4), 36, (1, .84, .58), .8, (0, .2, 1.1)).visible_glossy = False
    ff = G.fireflies(26, 11)

    def anim(t, lt, u):
        ff(t)
        s = T.amp(t, "B")
        place(b, .0, .72, .10, .04 * math.sin(lt * 2))
        C.act(t, s, look=(.15 * math.sin(lt * 3), lerp(-.7, .0, seg(lt, .9, 1.1))), wide=.6, brow=.7, nod=lerp(.20, .02, seg(lt, .9, 1.1)), tilt=.07 * math.sin(lt * 2.4), arms=(1.5, 1.2), blink=lt - .8)
        PE.location = (-.12 + .02 * math.sin(lt * 5), -.20, .84 + .03 * abs(math.sin(lt * 6)))
        PE.rotation_euler = (-.45, .30 + .08 * math.sin(lt * 5), 0)
        cam((lerp(.9, -.4, ease(u)), lerp(-1.75, -1.95, u), lerp(1.25, 1.55, u)), (lerp(.05, 0, u), .25, lerp(1.02, 1.12, u)), 22, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_pando(S, T):
    """They call him Pando. It means: I spread. Two hands of root lift a golden name plate out of the leaves; from it roots shoot out over the ground to all sides, and where they pass, trunks shoot up into the night."""
    G.light("night", -1)
    G.ground("night")
    G.wood(37, 60, 16, 9, 30, (5, 8), None, .7)
    PL = K.empty("npl", (0, .55, .3))
    K.prim("cube", "np", G.GOLD(), PL, loc=(0, .035, 0), scale=(.86, .03, .36), size=2, bevel=.03)
    tag_plane("npp", os.path.join(G.IMG, "s11_pando.png"), .80, .305, PL)
    K.light("AREA", (0, -2.4, 1.9), 60, (1, .84, .58), 1.2, (0, .5, 1.3)).visible_glossy = False
    H = []
    for q in (-1, 1):
        E = G.roothand(None, (q * .98, .50, .2), .80, q)
        E.rotation_euler = (0, -PI / 2, 0) if q < 0 else (0, -PI / 2, PI)
        H.append(E)
    q = random.Random(5)
    R, TR = [], []
    for i in range(18):
        a = i * 2 * PI / 18 + q.uniform(-.1, .1)
        L, pts = q.uniform(3.5, 8), []
        for g in np.linspace(0, 1, 14):
            pts.append((L * g * math.cos(a + .25 * math.sin(g * 4 + i)), .6 + L * g * math.sin(a + .25 * math.sin(g * 4 + i)) * .9, .05))
        for j in range(13):
            o = K.tube("rs", [pts[j], pts[j + 1]], .075 * (1 - .05 * j), K.pbr("rtn", (.95, .52, .08), .5, emit=(1, .46, .04), es=1.1), None)
            R.append((o, j / 13))
        if math.sin(a) > -.35:
            for j in (5, 9, 13):
                p = pts[j]
                if abs(p[0]) > 1.35 or p[1] > 1.4:
                    a0 = set(bpy.data.objects)
                    G.aspens([(0, 0, 0, q.uniform(4.6, 6.2))], True, i * 20 + j, 1.)
                    E = K.empty("tr", p)
                    for o in set(bpy.data.objects) - a0:
                        if o != E:
                            o.parent = E
                    TR.append((E, j / 13))
    z = G.ziad((-1.55, -.35, 0), .55)
    K.light("AREA", (-2.6, -2.2, 2.0), 44, (1, .84, .58), .8, (-1.5, -.3, 1.3)).visible_glossy = False
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .75))
        PL.location.z = lerp(-.45, 1.42, k)
        PL.rotation_euler = (0, .05 * math.sin(lt * 5) * (1 - seg(lt, .8, 1.6)), 0)
        for E in H:
            E.location.z = PL.location.z - .10
        g = seg(lt, d * .50, d * .92)
        for o, a in R:
            o.hide_render = g <= a
        for E, a in TR:
            f = ease(seg(g, a - .02, a + .16))
            E.scale = (.3 + .7 * f, .3 + .7 * f, f + .001) if f > 0 else (.001,) * 3
        hands(z, HANG, ((.50, -.30, 1.10, .6, .5), (-.30, -.16, 1.02, .1, .6)), ease(seg(lt, .2, .6)))
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=lerp(.35, .0, seg(u, .4, .6)), blink=lt - 1.1)
        S3.wear(z)
        c = ease(seg(lt, d * .4, d))
        cam((lerp(-1.0, .9, ease(u)), lerp(-3.0, -5.0, c), lerp(1.1, 2.6, c)), (lerp(-.35, -.1, u), .5, lerp(1.30, 1.45, c)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_hello(S, T):
    """Welcome, Mister Pando! How old are you? He takes the visor off his brow, bows to the trunk, climbs on the stump, holds his ear to the bark; the eyes in the bark look down at him, then up, for a very long time, as if they were counting."""
    nightoffice(41, desk_at=(2.2, 2.2, 0))
    G.aspens([(.55, .55, 0, 11.5)], False, 3, 1.2)
    E, e = trunkface(.55, .245, 1.78, 1.3)
    b = G.burghi()
    ff = G.fireflies(40, 15)
    K.light("AREA", (.9, -2.4, 2.4), 60, (1, .84, .58), 1., (.4, .3, 1.5)).visible_glossy = False
    d = T.we(8) - T.w(8) + .9

    def anim(t, lt, u):
        ff(t)
        s = T.amp(t, "B")
        bow = math.sin(PI * seg(lt, .1, .9))
        k = ease(seg(lt, d * .48, d * .62))
        place(b, lerp(-.62, -.12, k), lerp(-.25, .02, k), 0, lerp(.65, .85, k))
        b.rotation_euler.x = .22 * bow
        C.act(t, s, look=(.5, .45), wide=.7, brow=.9, yaw=.20, nod=-.05 + .25 * bow, tilt=.20 * k, arms=(lerp(1.3, 2.6, bow), 1.2), blink=lt - 1.0)
        up = ease(seg(lt, d * .66, d * .80))
        Z5.look(e, lerp(-.5, .15 * math.sin(lt * 4), up), lerp(-.7, .9, up), .078, lt - d * .60, lerp(-.2, .5, up))
        cam((lerp(-1.4, .5, ease(u)), lerp(-2.7, -2.5, u), lerp(1.0, 1.6, u)), (lerp(.0, .22, u), .1, lerp(1.30, 1.52, u)), 22, roll=lerp(.08, -.05, u))
        return {}
    return anim
