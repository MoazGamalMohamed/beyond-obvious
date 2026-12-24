"""FILM 34, scene 5: a weapon in the foot; a leg of steel tries it on a melon.

Lines: 0 B no weapons in my office! put yours here, Velo! | 1 Z he cannot; his weapon is in his foot! | 2 Z a claw like a sickle; he lifts it off the ground when he walks | 3 B so that he does not spoil the rug! thank you! | 4 Z so that it stays sharp; people thought it rips a belly open like a knife | 5 B my poor belly! | 6 Z so they built the leg of a robot and tried the claw | 7 B that is my cousin! what happened? | 8 Z the claw pierced... and did not rip! | 9 Z it is no knife; it is a hook that holds the prey, as a hawk does | 10 B so he does not strike... he hugs! | 11 Z a hug that nobody survives"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import gobi as Y
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Natural History Museum"), (6, 6, "Natural History Museum"), (9, 9, "Natural History Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_tray)), dict(t0=w(1) - .3, f=live(s_foot)), dict(t0=w(2) - .3, f=live(s_sickle)), dict(t0=g(2, .52), f=live(s_step)),
            dict(t0=w(3) - .3, f=live(s_rug)), dict(t0=w(4) - .3, f=live(s_knife)), dict(t0=w(5) - .3, f=live(s_belly)), dict(t0=w(6) - .3, f=live(s_leg)),
            dict(t0=w(7) - .3, f=live(s_cousin)), dict(t0=e(7) + .1, f=live(s_stab)), dict(t0=w(8) - .3, f=live(s_hole)), dict(t0=w(9) - .3, f=live(s_hawk)),
            dict(t0=w(10) - .3, f=live(s_hug)), dict(t0=w(11) - .3, f=live(s_noone))]


def office(k=1., look="nit34", desk=True):
    """The tent with the desk."""
    d = Y.inside(k, look=look)
    if desk:
        d["e"] = L.desk(None, (0, 1.75, 0))
        d["b"] = [Y.bowl(d["e"], (-.46, .08, .742), 1.1)]
    return d


def live_(d, t):
    """The fire flickers, the lamp swings."""
    d["st"].data.energy = 30 * (1 + .25 * math.sin(9 * t) + .15 * math.sin(23 * t))
    d["lan"].rotation_euler = (.05 * math.sin(1.7 * t), .06 * math.sin(1.3 * t), 0)


def s_tray(S, T):
    """No weapons in my office! A brass tray on the desk: Burghi's own things already lie on it: a spoon, a slingshot, a cactus; he holds the tray under Velo's nose; Velo puts a feather on it."""
    d = office()
    b, R = Y.burghi(), Y.Raptor((-1.0, 1.35, 0), 1.10, .95)
    tr = K.empty("try", (0, 0, 0))
    V.lathe("try", [(0, 0), (.24, 0), (.27, .025), (.262, .025), (.235, .008), (0, .008)], U.GOLD(), tr, n=70)
    P.spoon((-.08, .06, .02), (0, 0, .6), tr, .9)
    K.tube("slg", [(.10, -.10, .02), (.10, .0, .025), (.06, .09, .03)], .012, O.WOOD(1), tr)
    K.tube("slg", [(.10, .0, .025), (.15, .08, .03)], .012, O.WOOD(1), tr)
    ball(K.pbr("w_cac", (.045, .18, .06), .7, bump=.8, bscale=60), tr, (-.03, -.10, .075), (.045, .045, .065))
    ball(U.SAFF(), tr, (-.03, -.10, .145), (.018, .018, .012))
    fe, _ = P.feather(.20, .028, "mid")

    def anim(t, lt, u):
        live_(d, t)
        k = ease(seg(u, .0, .22))
        tr.location, tr.rotation_euler = (lerp(.25, -.28, k), 1.52, .90 + .03 * math.sin(6 * t)), (.18, -.12, 0)
        q = seg(u, .55, .75)
        R.set(t, look=(-.10, .15 - .20 * (.3 < u < .5)), lid=.2, jaw=.04, arms=((-.3, 0, .1), (-.9 - .35 * math.sin(PI * q), -.3, .1)))
        fe.location = (lerp(-.62, -.28, q), 1.45, .95 + .22 * math.sin(PI * q)) if u > .50 else (0, 0, -3)
        fe.rotation_euler = (.1, .2, 1.2 + 2 * q)
        bu(T, t, lt, b, lerp(.35, .05, k), 2.28, -.35, z=.04, look=(-.6, -.35), wide=1.0, brow=-.7 + 1.2 * (u > .78), tilt=.05, arms=(1.65, 1.8), blink=lt - 1.2)
        dolly(u, (.75, -.65, 1.45), (.20, -.55, 1.25), (-.25, 1.8, 1.0), (-.30, 1.8, .95), 21, (.04, -.04))
        return {}
    return anim


def s_foot(S, T):
    """He cannot: his weapon is in his foot! Velo lifts his foot onto the desk, very politely: between the toes, held up, dark and shining, the claw: click: it opens; Burghi's reflection in it."""
    d = office()
    b, R, z = Y.burghi(), Y.Raptor((-.52, 1.15, .12), .95, 1.1), Y.ziad((.95, 2.45, 0), -.35)

    def anim(t, lt, u):
        live_(d, t)
        k = ease(seg(u, .05, .35))
        c = ease(seg(u, .50, .56))
        R.set(t, look=(-.2 + .3 * (u > .6), .25), lid=.25, pitch=-.10 * k, legs=((.10 * k, 0), (-1.75 * k, 1.0 * k)), claw=(0, -.9 * (1 - c) + .75 * c), jaw=.03)
        zi(T, t, z, RL, (-.46, -.36, 1.12, .1, .8), 1, yaw=-.45, pitch=.15, brows=.35, blink=lt - .8)
        bu(T, t, lt, b, .30, 2.32, -.2, z=.04, look=(-.55, -.45), wide=1.0 + .4 * c, brow=lerp(-.4, 1, c), tilt=-.08 * c, arms=(1.5 + .9 * c, 1.5 + .9 * c), blink=lt - 1.3)
        dolly(u, (.65, -.75, 1.05), (.35, -.35, .98), (-.15, 1.6, .85), (.0, 1.6, .85), 22, (.05, -.04))
        return {}
    return anim


def s_sickle(S, T):
    """A claw like a sickle: it stands alone in the evening, as tall as a door; beside it a farmer's sickle, the same curve; the light runs along both edges."""
    Y.dunes("eve34", 1., 4)
    Y.key(1.4, (0, 2.6, .9))
    c = Y.sickle(None, 1.35)
    s_ = K.empty("sck", (0, 0, 0))
    a = np.linspace(.0, 2.35, 40)
    o = K.mesh("sck", [(.0, -.62 * math.sin(x) * (1 if j else .80 + .19 * (x / 2.35)), .62 * math.cos(x) * (1 if j else .80 + .19 * (x / 2.35))) for x in a for j in (0, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(39)], U.STEEL(), s_)
    o.modifiers.new("t", "SOLIDIFY").thickness = .018
    K.tube("sck", [(0, .0, .56), (0, .16, .56), (0, .52, .50)], .050, O.WOOD(1), s_, [.8, 1, 1.1])

    def anim(t, lt, u):
        c.location, c.rotation_euler = (-.75, 2.75, 1.15 + .03 * math.sin(2 * t)), (.45, 0, PI / 2 + .35 + .5 * u)
        s_.location, s_.rotation_euler = (.95, 2.75, 1.0 + .03 * math.sin(2 * t + 1)), (.25, 0, PI / 2 + .35 + .5 * u)
        s_.scale = (1.25,) * 3
        dolly(u, (-1.2, -.9, .55), (.7, -.95, 1.15), (-.35, 2.7, .95), (.2, 2.7, 1.0), 23, (-.07, .05))
        return {}
    return anim


def s_step(S, T):
    """When he walks he lifts it: at ground level: two scaly feet step over the sand, tip tap; each time a foot comes down, the dark claw stays up like a little finger over a tea cup; prints with only two toes remain."""
    Y.dunes("eve34", 1., 4)
    Y.key(1.4, (0, 1.6, .25))
    R = Y.Raptor(s=1.3, rot=PI / 2)
    PR = []
    m = mat("w_prt", (.30, .155, .045), 1.)
    for i in range(9):
        e = K.empty("prt", (-2.6 + .617 * i, 1.6 + (.10 if i % 2 else -.10), .022))
        for x in (.03, -.03):
            ball(m, e, (.06, x, 0), (.085, .020, .004))
        PR.append((e, -2.6 + .617 * i))

    def anim(t, lt, u):
        x = lerp(-1.1, 1.15, u)
        R.E.location = (x, 1.6, 0)
        R.set(t, walk=x / 1.3, look=(0, 0), claw=(-.35, -.35))
        for e, px in PR:
            e.scale = (1 if px < x - .15 else .0001,) * 3
        cam((lerp(-1.25, 1.05, u), -.05, .24), (lerp(-1.0, 1.10, u), 1.6, .28), 27, roll=.04 * math.sin(3 * u))
        return {}
    return anim


def s_rug(S, T):
    """So that he does not spoil the rug! Burghi, on his belly on the rug with a clothes brush, watches a clean foot go by and kisses the fringe: thank you."""
    d = office(desk=False)
    b, R = Y.burghi(), Y.Raptor(rot=PI / 2 + .15)
    br = K.empty("brs", (0, 0, 0))
    box(O.WOOD(0), br, (0, 0, .045), (.20, .08, .035))
    box(mat("w_bri", (.62, .44, .20), .95), br, (0, 0, .015), (.18, .065, .035), bevel=0)

    def anim(t, lt, u):
        live_(d, t)
        x = lerp(-.8, .55, u)
        R.E.location = (x, 1.75, .015)
        R.set(t, walk=x, look=(-.4, .5), claw=(-.35, -.35), lid=.3)
        bu(T, t, lt, b, .75, .82, 0, z=.33, look=(-.5, .2), wide=1.1, brow=.6, arms=(1.3 + .4 * math.sin(12 * t) * (u > .5), 1.2), blink=lt - 1.1)
        b.rotation_euler = (0, -1.25, .10)
        br.location, br.rotation_euler = (.22 + .10 * math.sin(12 * t) * (u > .5), .58, .02), (0, 0, .2)
        dolly(u, (-.95, -1.1, .62), (-.35, -1.15, .75), (.1, 1.3, .38), (.15, 1.3, .42), 21, (-.05, .04))
        return {}
    return anim


def s_knife(S, T):
    """So that it stays sharp; and people thought: like a knife: shadow play on the tent wall in the fire light: the shadow of the claw goes through a round shadow belly: zip; stuffing flies; the belly was Burghi's cushion."""
    P.air("nit34", .35)
    w = K.mesh("scr", [(-3.4, 4.0, -.2), (3.4, 4.0, -.2), (3.4, 4.0, 3.6), (-3.4, 4.0, 3.6)], [(0, 1, 2, 3)], glow("w_scn", (1, .52, .13), 1.0))                                        # noqa: F841
    for i in range(-3, 4):
        box(mat("w_ltb", (.035, .014, .005), .9), None, (i * 1.05, 3.9, 1.7), (.05, .03, 4), bevel=0)
    bk = mat("w_blk2", (.012, .006, .003), .9)
    R = Y.Raptor((-1.25, 3.2, 0), PI / 2, 1.5)
    todo = [R.E]
    while todo:
        o = todo.pop()
        todo += list(o.children)
        if o.type in ("MESH", "CURVE"):
            for sl in o.material_slots:
                sl.material = bk
    be = [ball(bk, None, (0, 0, 0), (.46, .1, .58)) for _ in (0, 1)]
    K.keep(be[0], lambda c: c.x < .01)
    K.keep(be[1], lambda c: c.x > -.01)
    D = W.Dots(240, (.012, .006, .003), .0, "stf")
    r = np.random.default_rng(4).random((240, 4))

    def anim(t, lt, u):
        k = seg(u, .55, .62)
        q = seg(u, .60, 1.)
        R.set(t, look=(0, .1), jaw=.25 * (u > .5), legs=((.1, 0), (lerp(-1.75, -.75, ease(k)), .55)), claw=(-.5, .5), arms=((-.8, -.3, 0),) * 2, tail=(0, 0), breathe=1.)
        for i, o in enumerate(be):
            s = -1 if i == 0 else 1
            o.location = (1.05 + s * .32 * q, 3.2, 1.05 - .25 * q * q)
            o.rotation_euler = (0, s * .35 * q, 0)
        D.set(np.stack([1.05 + 2.6 * (r[:, 0] - .5) * q, 0 * r[:, 0] + 3.1, 1.05 + 1.9 * (r[:, 1] - .2) * q - 2.0 * q * q], -1) + np.array((0, 0, 0)), .03 * r[:, 2] * (0 < q < 1))
        dolly(u, (.5, -2.4, 1.2), (.15, -1.7, 1.25), (0, 3.6, 1.25), (.1, 3.6, 1.2), 24, (.03, -.03))
        return {}
    return anim


def s_belly(S, T):
    """My poor belly! Burghi puts a copper lid before his belly, then the kettle, then a whole chest: he looks out behind it with one eye."""
    d = office(desk=False)
    b = Y.burghi()
    lid = K.empty("cld", (0, 0, 0))
    V.lathe("cld", [(0, .06), (.05, .058), (.22, .035), (.27, .0), (.265, -.008), (.0, .045)], H.COPPER(), lid, n=70)
    ball(U.GOLD(), lid, (0, 0, .085), .03)
    ch = K.empty("cht", (0, 0, 0))
    box(Y.ORANGE(), ch, (0, 0, .30), (.95, .42, .56))
    box(U.GOLD(), ch, (0, 0, .59), (.99, .46, .025))
    for q in (-.24, .24):
        ring(U.GOLD(), ch, (q, -.215, .31), .13, .010, (PI / 2, 0, 0))

    def anim(t, lt, u):
        live_(d, t)
        k, q = seg(u, .05, .22), ease(seg(u, .45, .75))
        lid.location, lid.rotation_euler = (.18, lerp(.7, 1.32, k), lerp(1.2, .42, k)), (PI / 2, 0, 0)
        ch.location, ch.rotation_euler = (lerp(1.9, .16, q), 1.02, .22 * math.sin(PI * q)), (0, .05 * math.sin(20 * t) * (0 < q < 1), .06)
        bu(T, t, lt, b, .18, 1.75, 0, z=.04, look=(-.5 + 1.0 * (u > .5), -.2), wide=1.35 - .4 * (u > .8), brow=1, tilt=.22 * (u > .8) + .02 * math.sin(30 * t), arms=(1.25, 1.25), blink=lt - 1.2)
        dolly(u, (-.65, -1.1, .85), (-.10, -1.25, .95), (.15, 1.6, .70), (.15, 1.6, .68), 22, (-.04, .04))
        return {}
    return anim


def lab():
    """The test under the open sky: the steel leg on its frame, the melon in a ring, noon light. Returns (Robleg, melon empty, holes)."""
    Y.dunes("noon34", 1., 6)
    Y.key(1.2, (0, 2.2, .9))
    Lg = Y.Robleg((-.10, 2.35, 0), 1.)
    box(O.WOOD(1), None, (-.17, 1.92, .16), (.62, .46, .32))
    ring(U.GOLD(), None, (-.17, 1.92, .335), .19, .022)
    M, hs = Y.melon(None, (-.17, 1.92, .60), .30, [(.02, .02, 1.)])
    hs[0].scale = (.0001,) * 3
    return Lg, M, hs


def s_leg(S, T):
    """They built the leg of a robot: a leg of steel and brass hangs in an orange frame in the noon sun, bends its knee: zzt, shows its claw; Ziad turns a wheel, very careful, goggles on his forehead."""
    Lg, M, hs = lab()
    z = Y.ziad((-1.25, 2.15, 0), .55)

    def anim(t, lt, u):
        k = .5 + .5 * math.sin(2.2 * t)
        Lg.set(-.25 + .35 * ease(k) * (u > .3), t)
        Lg.c.rotation_euler.x = lerp(-.9, .4, ease(seg(u, .55, .68)))
        zi(T, t, z, (.52, -.12, 1.15 + .06 * math.sin(5 * t), .1, .3), (-.20, -.36, 1.05, .1, .4), 1, yaw=.45, pitch=.0, brows=.4, blink=lt - 1.)
        dolly(u, (1.35, -1.55, .75), (.25, -1.35, 1.25), (-.3, 2.3, 1.0), (-.35, 2.3, 1.1), 21, (.06, -.04))
        return {}
    return anim


def s_cousin(S, T):
    """That is my cousin! Burghi shakes the steel foot like a hand, has tears of oil in his eyes, shows him a photo... of a tin opener: our aunt."""
    Lg, M, hs = lab()
    b = Y.burghi()
    ph = K.empty("pho", (0, 0, 0))
    box(U.CREAM(), ph, (0, 0, 0), (.22, .012, .26), bevel=.004)
    box(mat("w_ph", (.030, .16, .115), .5), ph, (0, -.008, .02), (.18, .006, .18), bevel=0)
    K.tube("pho", [(-.05, -.014, -.04), (.0, -.014, .03), (.05, -.014, .08)], .012, U.STEEL(), ph)
    ring(U.STEEL(), ph, (-.03, -.014, .045), .028, .008, (PI / 2, 0, 0))

    def anim(t, lt, u):
        s = .05 * math.sin(13 * t) * (u < .6)
        Lg.set(-.15, t)
        Lg.h.rotation_euler.x += s
        q = ease(seg(u, .58, .72))
        bu(T, t, lt, b, .72, 2.0, -.45 + .25 * q, look=(-.55 * (1 - q), .15), wide=1.15, brow=.8, tilt=.08 * math.sin(4 * t), arms=(lerp(2.05 + 2 * s, 1.3, q), lerp(1.2, 2.0, q)), blink=lt - .8)
        ph.location, ph.rotation_euler = (1.02, 1.62, lerp(.2, .92, q)), (-.08, .06 * math.sin(3 * t), .05)
        ph.scale = (max(.0001, q),) * 3
        dolly(u, (.15, -1.05, 1.15), (.75, -1.0, 1.05), (.35, 2.1, .98), (.60, 2.0, .92), 22, (-.05, .04))
        return {}
    return anim


def s_stab(S, T):
    """The test, very close and slow: the steel claw comes down out of the sun on the green skin: tock. It goes in up to the root. Everything holds its breath. The leg pulls: the melon comes along... whole."""
    Lg, M, hs = lab()
    D = W.Dots(90, (.62, .16, .05), .1, "juc")
    r = np.random.default_rng(1).random((90, 4))

    def anim(t, lt, u):
        k = ease(seg(u, .18, .30))
        q = ease(seg(u, .62, .92))
        Lg.set(k * 1.0 - .22 * q, t)
        M.location = (-.17, 1.92 - .05 * q, .60 - .02 * math.sin(PI * seg(u, .28, .36)) + .16 * q)
        M.rotation_euler.x = -.22 * q
        hs[0].scale = ((.026, .026, .012) if k > .8 else (.0001,) * 3)
        v = seg(u, .28, .55)
        D.set(np.stack([-.17 + .6 * (r[:, 0] - .5) * v, 1.90 + .6 * (r[:, 1] - .6) * v, .92 + .55 * r[:, 2] * v - .9 * v * v], -1), .010 * r[:, 3] * (0 < v < 1))
        dolly(u, (.85, .15, .85), (.55, .25, 1.02), (-.15, 1.95, .95), (-.15, 1.95, .92), 26, (.06, -.05))
        return {}
    return anim


def s_hole(S, T):
    """It pierced... and did not rip: Ziad and Burghi, cheek to cheek over the melon: one small round hole; Burghi puts his eye to it, then a straw, and drinks."""
    Lg, M, hs = lab()
    b, z = Y.burghi(), Y.ziad((-1.0, 2.05, 0), .55)
    hs[0].scale = (.026, .026, .012)
    sw = K.tube("swt", [(0, 0, 0), (0, 0, .16), (.10, -.03, .30)], .012, U.SAFF())

    def anim(t, lt, u):
        Lg.set(-.35, t)
        q = seg(u, .60, .68)
        M.scale = (1, 1, 1)
        M.rotation_euler.x = .35
        sw.location = (-.17, 1.80, lerp(1.5, .84, ease(q))) if u > .55 else (0, 0, -3)
        zi(T, t, z, (.52, -.20, .98, .1, .7), RR, 1, yaw=.50, pitch=.30, brows=.5, lean=.12, blink=lt - .9)
        bu(T, t, lt, b, .62, 1.95, -.70, look=(-.65, -.45), wide=lerp(1.3, .7, q), brow=.6, tilt=-.16, nod=.14 + .10 * q, arms=(1.55, 1.4), blink=lt - 1.4)
        dolly(u, (.10, -.75, 1.35), (.0, -.55, 1.25), (-.15, 2.0, .88), (.0, 2.0, .90), 23, (.05, -.05))
        return {}
    return anim


def s_hawk(S, T):
    """It is a hook that holds: like a hawk: a big bird dives out of the evening sun, feet forward, takes a rolled rug out of Burghi's arms as if it were a mouse and carries it off; its claws do not let go."""
    Y.dunes("eve34", 1., 4)
    Y.key(1.2, (0, 2.2, 1.))
    b = Y.burghi()
    E = K.empty("hwk", (0, 0, 0))
    bm = K.pbr("w_hwb", (.26, .115, .035), .8, bump=.8, bscale=60, col2=(.42, .22, .075), cscale=9)
    ball(bm, E, (0, 0, 0), (.15, .34, .14))
    ball(K.pbr("w_hwh", (.62, .46, .24), .8, bump=.6, bscale=60), E, (0, -.40, .07), (.095, .12, .095))
    K.tube("hwb", [(0, -.50, .08), (0, -.57, .06), (0, -.585, .015)], .030, Y.CLAW(0), E, [1.2, .8, .1])
    for q in (-1, 1):
        ball(K.pbr("w_ir52", (.95, .52, .03), .1, coat=1., emit=(.95, .52, .03), es=.3), E, (q * .070, -.455, .095), .020)
        ball(mat("w_pp", (.004, .003, .002), .05, coat=1.), E, (q * .080, -.468, .096), .011)
    WG = []
    for q in (-1, 1):
        w = K.empty("hww", (q * .10, -.12, .05), E)
        for i in range(12):
            f, _ = P.feather(.72 - .022 * abs(i - 9), .065, "mid" if i % 3 else "dark", w, (q * (.05 + .075 * i), .02 - .01 * i, 0), (0, 0, -q * (.10 + .10 * i)))
        K.tube("hwa", [(0, 0, 0), (q * .45, -.05, .02), (q * .92, .02, .0)], .050, bm, w, [1.3, 1, .4])
        WG.append((w, q))
    for i in range(7):
        P.feather(.46, .055, "mid" if i % 2 else "dark", E, (0, .26, .0), (0, 0, .13 * (i - 3)))
    FT = []
    for q in (-1, 1):
        g = K.empty("hwf", (q * .07, -.02, -.10), E)
        K.tube("hwl", [(0, 0, 0), (0, -.06, -.14), (0, -.10, -.26)], .030, U.SAFF(), g, [1.3, .8, .7])
        for a in (-.6, 0, .6, PI):
            K.tube("hwt", [(0, -.10, -.26), (.09 * math.sin(a), -.10 - .09 * math.cos(a), -.27), (.11 * math.sin(a), -.10 - .11 * math.cos(a), -.32)], .014, Y.CLAW(0), g, [1.2, 1, .1])
        FT.append(g)
    ru = K.empty("rrg", (0, 0, 0))
    cyl(K.pbr("w_rr", (.36, .080, .015), .95, bump=.6, bscale=60), ru, (0, 0, 0), .10, .85, (0, PI / 2, 0))
    for x in (-.3, 0, .3):
        ring(U.SAFF(), ru, (x, 0, 0), .101, .010, (0, PI / 2, 0))

    def anim(t, lt, u):
        k = seg(u, .12, .52)
        v = seg(u, .52, .98)
        gx, gy, gz = .30, 1.72, 1.10
        if u < .52:
            p = (lerp(-5.5, gx, k), lerp(9.5, gy, k), lerp(5.6, gz + .36, k ** .8))
            a = lerp(.9, .55, k)
        else:
            p = (lerp(gx, 3.6, v), lerp(gy, .2, v), gz + .36 + 1.9 * v)
            a = .9
        fl = math.sin(16 * t) if u > .5 else .15 * math.sin(30 * t)
        E.location, E.rotation_euler = p, (lerp(.35, -.25, k) if u < .52 else -.45, 0, a)
        E.scale = (1.15,) * 3
        for w, q in WG:
            w.rotation_euler = (0, -q * (lerp(-.35, .55, seg(k, .7, 1.)) + .55 * fl * (u > .45)), q * lerp(.55, .0, seg(k, .5, .9)) * -1)
        for g in FT:
            g.rotation_euler.x = lerp(1.0, -.75, seg(k, .6, .95)) if u < .52 else -.1
        ru.location = (gx, gy, gz - .05) if u < .52 else (p[0], p[1] - .05, p[2] - .42)
        ru.rotation_euler = (0, .05 * math.sin(8 * t), .1 + .5 * v)
        bu(T, t, lt, b, .30, 2.12, -.05, look=(lerp(-.1, .7, v), lerp(-.1, .8, v)), wide=1.0 + .4 * (u > .48), brow=lerp(.1, 1, k), nod=-.15 * v, arms=(1.75 + .5 * v, 1.75 + .5 * v), blink=9)
        dolly(u, (-1.1, -1.55, .95), (-.55, -2.0, 1.25), (-.1, 2.6, 1.35), (.55, 2.0, 1.45), 20, (-.06, .06))
        return {}
    return anim


def s_hug(S, T):
    """So he does not strike... he hugs! Burghi with a dreamy eye clasps Velo to his breast; Velo stands stiff as a plank with his arms out; only his claw goes click, click."""
    d = office()
    b, R = Y.burghi(), Y.Raptor((-.45, 1.05, 0), .45, 1.05)
    d["e"].location.y = 2.7

    def anim(t, lt, u):
        live_(d, t)
        k = ease(seg(u, .25, .45))
        w = .05 * math.sin(3 * t) * k
        R.E.rotation_euler.z = .45 + w
        R.set(t, look=(-.15 - .5 * (u > .6), -.15), lid=.02, jaw=.06, arms=((-.5 * k, 0, 1.1 * k),) * 2, claw=(0, .5 * (math.sin(9 * t) > .3) * (u > .55)), breathe=.2)
        bu(T, t, lt, b, lerp(.75, .22, k), 1.30, -.70, z=.02, look=(-.3, .2), wide=lerp(1.1, .45, k), brow=.8, tilt=-.20 * k + w, arms=(lerp(2.2, 1.7, k), lerp(2.2, 1.9, k)), blink=lt - 1.)
        dolly(u, (.70, -1.0, 1.05), (.10, -1.10, .95), (-.05, 1.2, .85), (-.12, 1.2, .82), 22, (.05, -.04))
        return {}
    return anim


def s_noone(S, T):
    """A hug that nobody survives: Ziad's earnest face; Burghi's smile freezes, very slowly he takes his arms away, one, two, and rolls backwards out of the picture; Velo looks after him, hurt."""
    d = office()
    d["e"].location.y = 2.7
    z, b, R = Y.ziad((-1.05, 1.35, 0), .45), Y.burghi(), Y.Raptor((-.10, 1.45, 0), .55, 1.0)

    def anim(t, lt, u):
        live_(d, t)
        zi(T, t, z, (.34, -.34, 1.20, .1, .5), RR, 1, yaw=.25, pitch=.05, brows=-.35, blink=lt - .8)
        k = ease(seg(u, .42, .60))
        q = ease(seg(u, .62, .98))
        R.set(t, look=(lerp(-.1, .75, q), .0), lid=.25 + .15 * q, jaw=.02, crouch=.03 * q)
        bu(T, t, lt, b, .52 + 1.7 * q, 1.75 + .5 * q, -.75 + .3 * q, z=.02, look=(-.6 + .3 * k, -.1), wide=lerp(.5, 1.4, k), brow=lerp(.6, 1, k), tilt=-.15 * (1 - k), arms=(lerp(1.7, 2.3, k), lerp(1.9, 2.3, k)), blink=9)
        dolly(u, (.25, -1.2, 1.25), (.05, -1.15, 1.20), (-.45, 1.4, 1.15), (.0, 1.5, 1.0), 21, (-.04, .04))
        return {}
    return anim
