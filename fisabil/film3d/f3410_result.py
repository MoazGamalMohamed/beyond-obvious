"""FILM 34, scene 10: who won?

Lines: 0 B it is time for the result! who won? | 1 Z an American scholar said: the claw hit a deadly place in the neck | 2 B so Velo won! congratulations! | 3 Z but Proto fell on top, and the hand is still in the mouth | 4 B so Proto won! give me the medal! | 5 Z but Proto died | 6 B wait, I need a calculator! | 7 Z in this story Velo won, and could not get out | 8 B like me when I won a bucket and it stuck on my head | 9 Z and others said: neither killed the other | 10 B then who killed both of them?!"""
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
SOURCES = [(1, 1, "Wikipedia"), (9, 9, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ringside)), dict(t0=w(1) - .3, f=live(s_scholar)), dict(t0=w(2) - .3, f=live(s_velowon)), dict(t0=w(3) - .3, f=live(s_fell)),
            dict(t0=w(4) - .3, f=live(s_protowon)), dict(t0=w(5) - .3, f=live(s_died)), dict(t0=w(6) - .3, f=live(s_machine)), dict(t0=w(7) - .3, f=live(s_stuck)),
            dict(t0=w(8) - .3, f=live(s_bucket)), dict(t0=w(9) - .3, f=live(s_zero)), dict(t0=w(10) - .3, f=live(s_who))]


def confetti(n=260, seed=1, box_=((-1.8, 1.8), (.8, 3.4), (0, 2.6))):
    """Paper leaves in honey, emerald, rust that turn as they fall. set(t, k)."""
    q = np.random.default_rng(seed).random((n, 6))
    FS = []
    for j, m in enumerate((U.SAFF(), Y.ORANGE(), K.pbr("w_cgr", (.018, .17, .095), .5))):
        idx = [i for i in range(n) if i % 3 == j]
        o = K.mesh("cfe", np.zeros((4 * len(idx), 3)), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(len(idx))], m)
        FS.append((o, q[idx]))
    (x0, x1), (y0, y1), (z0, z1) = box_

    def f(t, k=1.):
        for o, r in FS:
            z = z1 - ((r[:, 2] + t * (.16 + .12 * r[:, 3])) % 1) * (z1 - z0)
            c = np.stack([x0 + (x1 - x0) * r[:, 0] + .12 * np.sin(3 * t + 9 * r[:, 4]), y0 + (y1 - y0) * r[:, 1], z], -1)
            a, b = 5 * t * (.5 + r[:, 4]) + 9 * r[:, 5], 4 * t * (.5 + r[:, 5]) + 9 * r[:, 4]
            s = .024 * k
            ux = np.stack([np.cos(a), np.sin(a) * np.sin(b), np.sin(a) * np.cos(b)], -1) * s
            uy = np.stack([0 * a, np.cos(b), -np.sin(b)], -1) * s * 1.6
            A.put(o, np.stack([c - ux - uy, c + ux - uy, c + ux + uy, c - ux + uy], 1).reshape(-1, 3))
    return f


def pair(kind="live", c=(0, 2.45, 0), a=1.35, s=1.):
    R, Q = Y.Raptor(kind=kind, s=s), Y.Proto(c, a, s, kind)
    Y.locked(R, Q, 0., 1.)
    return R, Q


def s_ringside(S, T):
    """It is time for the result! A boxing ring in the desert: ropes, corner posts, the two still locked in the middle; a brass microphone comes down from the sky, Burghi grabs it; over them the board: من فاز؟"""
    Y.dunes("noon34", .7, 5)
    Y.key(1.2, (0, 2.4, .9))
    box(O.WOOD(0), None, (0, 3.0, .10), (4.6, 3.2, .20))
    box(K.pbr("w_mat", (.020, .16, .10), .85, bump=.3, bscale=60), None, (0, 3.0, .205), (4.4, 3.0, .02), bevel=0)
    for x in (-2.15, 2.15):
        for y in (1.6, 4.4):
            cyl(Y.ORANGE(), None, (x, y, .75), .055, 1.2)
            ball(U.GOLD(), None, (x, y, 1.38), .075)
    RP = [K.tube("rop", [(x0, y0, z), ((x0 + x1) / 2, (y0 + y1) / 2, z), (x1, y1, z)], .022, U.SAFF()) for z in (.62, .92, 1.22) for (x0, y0, x1, y1) in ((-2.15, 4.4, 2.15, 4.4), (-2.15, 1.6, -2.15, 4.4), (2.15, 1.6, 2.15, 4.4))]       # noqa: F841
    R, Q = pair(c=(.55, 3.35, .215), s=.9)
    OK.sign("s34_who.png", 1.35, .54, None, (.35, 4.5, 1.95), O.WOOD(1))
    b = Y.burghi()
    mc = K.empty("mic", (0, 0, 0))
    V.lathe("mic", [(0, -.14), (.03, -.135), (.045, -.09), (.045, .0), (.028, .02), (.02, .05), (0, .05)], U.GOLD(), mc, n=40)
    K.tube("mic", [(0, 0, .04), (0, 0, 3.)], .008, O.INK(), mc)
    CF = confetti()

    def anim(t, lt, u):
        Y.locked(R, Q, t, 1., .3)
        k = ease(seg(u, .10, .42))
        CF(t)
        mc.location, mc.rotation_euler = (-.72 + .02 * math.sin(3 * t), 1.98, lerp(2.9, 1.30, k)), (.12 * math.sin(5 * t) * (1 - .7 * k), .1 * math.sin(4 * t) * (1 - k), 0)
        bu(T, t, lt, b, -.98, 2.35, .22, z=.23, look=(.25, .4 - .45 * k), wide=1.1, brow=.8, tilt=.08 * math.sin(4 * t), arms=(2.5 * (u > .5) + 1.4 * (u <= .5), 1.7), blink=lt - 1.2)
        dolly(u, (.9, -2.0, 1.75), (-.15, -1.45, 1.30), (.05, 3.0, 1.0), (-.10, 3.0, 1.12), 21, (-.06, .05))
        return {}
    return anim


def s_scholar(S, T):
    """The claw hit a deadly place: the bones on a turning brass table in a dark hall; a scholar with a small lantern walks round them, lights the claw: it shines like a hot hook at the neck."""
    P.air("nit34", .28)
    box(O.WOOD(1), None, (0, 3, -.03), (14, 12, .06), bevel=0)
    tb = K.empty("tbt", (0, 2.5, 0))
    cyl(U.GOLD(), tb, (0, 0, .17), 1.35, .06, n=120)
    cyl(K.pbr("w_grn", (.018, .17, .095), .7, bump=.3, bscale=50), tb, (0, 0, .08), 1.22, .16, n=120)
    R, Q = pair("bone", (0, 2.5, .20))
    m = folk("mason", (0, 0, 0), 0, .62)
    ln, on = Y.lantern((0, 0, 0), .55, 9)
    hot = mat("w_hot", (1, .30, .03), .4, emit=(1, .26, .02), es=1.6)
    todo = [R.CW[0]]
    while todo:
        o = todo.pop()
        todo += list(o.children)
        if o.type in ("MESH", "CURVE"):
            for sl in o.material_slots:
                sl.material = hot
    K.light("AREA", (-1.6, .6, 2.8), 46, (1, .76, .44), .8, (0, 2.4, .4)).visible_glossy = False
    K.light("AREA", (2.4, 4.2, 2.0), 50, (.42, 1, .72), .8, (0, 2.4, .4)).visible_glossy = False

    def anim(t, lt, u):
        a = 1.05 + .55 * u
        Q.E.rotation_euler.z = a
        Y.locked(R, Q, t, 1., 0.)
        tb.rotation_euler.z = a
        p = R.CW[0].matrix_world.translation
        x = lerp(-1.65, -1.15, ease(seg(u, .0, .6)))
        m.R.location, m.R.rotation_euler = (x, 1.35, 0), (0, 0, .85)
        m.pose(t, look=(.4, .1), wide=.3, brow=.5, nod=.05, a=(.34, -.42, 1.25), b=(-.30, -.25, .95), blink=lt - 1.2)
        c, s = math.cos(.85), math.sin(.85)
        ln.location = (x + .62 * (.40 * c + .46 * s), 1.35 + .62 * (.40 * s - .46 * c), .62 * 1.02)
        on(1., t)
        hot.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.0 * seg(u, .45, .6) * (.8 + .3 * math.sin(6 * t))
        dolly(u, (-1.1, -1.3, 1.25), (p.x * .5, -.35, .95), (-.15, 2.3, .55), (p.x * .7, 2.3, .50), 21, (.06, -.05), f2=25)
        return {}
    return anim


def s_velowon(S, T):
    """Velo won! Burghi hangs the medal on Velo's foot that sticks up; shakes the foot like a hand; paper leaves rain."""
    Y.dunes("eve34", 1., 5)
    Y.key(1.2, (0, 2.1, .7))
    R, Q = pair(c=(-.45, 2.6, 0))
    b = Y.burghi()
    md = Y.medal(None, 1.)
    CF = confetti(220, 4)

    def anim(t, lt, u):
        Y.locked(R, Q, t, 1., .3)
        CF(t)
        bpy.context.view_layer.update()
        p = R.H.matrix_world.translation
        k = ease(seg(u, .10, .35))
        md.location = (lerp(.62, p.x + .02, k), lerp(1.6, p.y - .16, k), lerp(1.05, p.z + .16, k) + .25 * math.sin(PI * k))
        md.rotation_euler = (.1, .2 * math.sin(6 * t) * math.exp(-3 * u), 0)
        bu(T, t, lt, b, 1.02, 1.95, -.65, z=.03 + .06 * abs(math.sin(8 * t)) * (u > .35), look=(-.5, -.3), wide=1.1, brow=.8, tilt=-.1 + .06 * math.sin(8 * t), arms=(1.5 + .3 * math.sin(8 * t), 2.6), blink=lt - .8)
        dolly(u, (-.75, -1.0, .85), (.25, -.85, .95), (.30, 2.2, .68), (.45, 2.2, .72), 22, (-.05, .05))
        return {}
    return anim


def s_fell(S, T):
    """But Proto fell on top: bones: Proto's skeleton hangs for a breath in the air over Velo's, falls: crash: the board of the floor jumps, dust; the hand is in the mouth still; Ziad looks from behind."""
    P.air("nit34", .55)
    Y.dunes("nit34", .55, 4, m=2)
    R, Q = pair("bone", (-.15, 2.4, 0))
    K.light("AREA", (-1.8, .2, 2.6), 95, (1, .74, .42), .8, (0, 2.2, .3)).visible_glossy = False
    K.light("AREA", (2.2, 3.4, 1.8), 60, (.42, 1, .72), .8, (0, 2.4, .4)).visible_glossy = False
    z = Y.ziad((1.25, 3.1, 0), -.55)
    D = W.Dots(500, (.66, .30, .10), .06, "dfl")
    r = np.random.default_rng(3).random((500, 4))

    def anim(t, lt, u):
        Q.E.location.z = 0
        Y.locked(R, Q, t, 1., 0.)
        k = seg(u, .30, .42)
        h = .62 * (1 - k ** 2) + .05 * math.sin(PI * seg(u, .42, .50))
        Q.E.location.z = h
        Q.set(t, crouch=.09, look=(.10, .16), jaw=lerp(.5, .17, k), pitch=.06 - .25 * (1 - k), breathe=0)
        q = np.clip((u - .41) / .55 * (.6 + .6 * r[:, 3]), 0, 1)
        a = 2 * PI * r[:, 0]
        D.set(np.stack([-.1 + (.7 + 1.0 * q) * np.cos(a), 2.35 + (.35 + .8 * q) * np.sin(a), .02 + .9 * q * (1 - q) * r[:, 2]], -1), (.008 + .030 * r[:, 1]) * (q > 0) * (1 - q))
        zi(T, t, z, RL, (-.30, -.42, 1.02, .2, .9), 1, yaw=-.35, pitch=.30, lean=.10, brows=.4, blink=lt - 1.6)
        s = .025 * math.sin(40 * t) * math.exp(-14 * max(0, u - .42)) * (u > .42)
        dolly(u, (-.95, -.9, .55 + s), (.35, -.75, .62 + s), (.05, 2.4, .60), (.25, 2.4, .50), 22, (-.05, .05))
        return {}
    return anim


def s_protowon(S, T):
    """So Proto won! The medal goes over: Burghi plucks it from Velo like a cherry and hangs it on Proto's beak; salutes."""
    Y.dunes("eve34", 1., 7)
    Y.key(1.3, (0, 2.1, .8))
    R, Q = pair(c=(-.55, 2.5, 0))
    b = Y.burghi()
    md = Y.medal(None, 1.05)
    CF = confetti(220, 9)

    def anim(t, lt, u):
        Y.locked(R, Q, t, 1., .3)
        CF(t)
        bpy.context.view_layer.update()
        p, q_ = R.H.matrix_world.translation, Q.H.matrix_world.translation
        k = ease(seg(u, .22, .52))
        a_, b_ = np.array((p.x + .02, p.y - .16, p.z + .16)), np.array((q_.x + .02, q_.y - .24, q_.z + .16))
        c = a_ + (b_ - a_) * k + np.array((.30, -.25, .55)) * math.sin(PI * k)
        md.location, md.rotation_euler = tuple(c), (.05, .5 * math.sin(9 * t) * math.sin(PI * k), 0)
        bu(T, t, lt, b, .92, 1.85, -.62, z=.03, look=(-.5, -.25 + .3 * k), wide=1.15, brow=-.5 + 1.2 * k, tilt=-.08, arms=(1.5 + .7 * math.sin(PI * k), 2.85 * (u > .6) + 1.2 * (u <= .6)), blink=lt - 1.5)
        dolly(u, (.75, -1.1, .62), (.05, -.85, .85), (.25, 2.2, .72), (.30, 2.2, .75), 23, (.06, -.05))
        return {}
    return anim


def s_died(S, T):
    """But Proto died. Quiet: blue green evening, only bones: the medal lies in the sand; the wind lays grains over it, one line after the other."""
    P.air("nit34", .7)
    Y.dunes("nit34", .7, 4)
    K.light("AREA", (-1.6, -.2, 1.6), 44, (1, .74, .40), .6, (0, 1.4, .1)).visible_glossy = False
    R, Q = pair("bone", (.35, 3.2, 0))
    md = Y.medal(None, 1.5)
    md.location, md.rotation_euler = (-.22, 1.62, .05), (-PI / 2 + .10, 0, .3)
    G1 = Y.grains(420, 5, es=.25)
    n = 40
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, n))
    o = K.mesh("cov", np.zeros((60 * n, 3)), OK.grid(60, n), Y.SANDM(1))

    def anim(t, lt, u):
        G1(t, .8, 3.5, ((-3, 3), (.9, 2.6), (.01, .22)))
        k = ease(u)
        A.put(o, np.stack([-.42 + .24 * k + .45 * q * np.cos(a), 1.32 + .34 * q * np.sin(a), .065 * k * (1 - q ** 2) ** 1.2 - .03 * q], -1).reshape(-1, 3))
        dolly(u, (-.55, -.35, .85), (-.25, .10, .62), (-.12, 1.7, .10), (-.05, 1.9, .16), 26, (.05, -.03))
        return {}
    return anim


def s_machine(S, T):
    """I need a calculator! A huge brass adding machine: Burghi turns the crank like mad, wheels with numbers spin, a paper strip shoots out of the top and lies down over the whole hat."""
    d = Y.inside()
    b = Y.burghi()
    M = K.empty("adm", (.42, 1.72, 0))
    box(O.WOOD(1), M, (0, 0, .30), (.95, .50, .60))
    box(K.pbr("w_grn", (.018, .17, .095), .7, bump=.3, bscale=50), M, (0, 0, .82), (.88, .46, .46), bevel=.05)
    box(U.GOLD(), M, (0, -.235, .90), (.72, .02, .20))
    WH = []
    for i in range(5):
        e = K.empty("wnm", (-.28 + .14 * i, -.17, .90), M)
        cyl(Y.CREAM(), e, (0, 0, 0), .095, .115, (0, PI / 2, 0), n=60)
        for j in range(6):
            a = 2 * PI * j / 6
            U.number(str((3 * i + 2 * j) % 10), .10, mat("w_num", (.30, .060, .010), .5), e, (0, -.096 * math.cos(a), .096 * math.sin(a)), (PI / 2 - a, 0, 0), .003)
        WH.append(e)
    for i in range(3):
        for j in range(5):
            cyl(U.SAFF() if (i + j) % 2 else Y.ORANGE(), M, (-.28 + .14 * j, -.25, .70 - .07 * i), .026, .05, (PI / 2, 0, 0))
    cr = K.empty("crk", (.46, 0, .82), M)
    K.tube("crk", [(0, 0, 0), (.08, 0, 0), (.08, 0, .24), (.18, 0, .24)], .020, U.GOLD(), cr)
    ball(Y.ORANGE(), cr, (.19, 0, .24), .04)
    n = 90
    st = K.mesh("pst", np.zeros((2 * n, 3)), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], mat("w_pps", (.80, .66, .42), .8))
    st.modifiers.new("t", "SOLIDIFY").thickness = .003

    def anim(t, lt, u):
        d["st"].data.energy = 30 * (1 + .3 * math.sin(9 * t))
        cr.rotation_euler.x = 14 * t
        for i, e in enumerate(WH):
            e.rotation_euler.x = 9 * t * (1 + .3 * i)
        M.rotation_euler = (0, .012 * math.sin(40 * t), 0)
        bu(T, t, lt, b, -.42, 2.0, .35, z=.03, look=(.6, -.1), wide=1.3, brow=-.5, tilt=.05 * math.sin(14 * t), arms=(1.4, 1.9 + .4 * math.sin(14 * t)), blink=lt - 1.)
        s = np.linspace(0, 1, n) * (.05 + 2.4 * u)
        x = .30 - .62 * np.clip(s, 0, 1.3) - .10 * np.sin(7 * s - 9 * t) * np.minimum(s, 1) * .5
        z = 1.05 + .85 * np.sin(np.clip(s, 0, 1.6) * 1.9) * (s < 1.65) - .55 * np.clip(s - 1.2, 0, 2)
        z = np.maximum(z, .05)
        P_ = np.stack([x, 1.74 + 0 * x, z], -1)
        A.put(st, np.concatenate([P_ + (0, -.06, 0), P_ + (0, .06, 0)]))
        dolly(u, (.75, -.75, 1.25), (.15, -1.05, 1.15), (.05, 1.9, .95), (.05, 1.9, 1.02), 22, (.05, -.05))
        return {}
    return anim


def s_stuck(S, T):
    """Velo won... and could not get out: Velo with the medal on, lies under the big one, pulls the arm: tug, tug: nothing; pushes with the feet; looks at us for help."""
    Y.dunes("eve34", 1., 8)
    Y.key(1.2, (.4, 2.1, .4))
    R, Q = pair(c=(-.35, 2.4, 0))
    md = Y.medal(None, .8)

    def anim(t, lt, u):
        tg = max(0, math.sin(7 * t)) ** 3 * (u < .66)
        Y.locked(R, Q, t, 1., .3)
        k = ease(seg(u, .68, .78))
        R.set(t, look=(.25 + .9 * k + .25 * tg, -.45 + .15 * k), jaw=.20 + .25 * tg, lid=0, arms=((-.95 - .25 * tg, -.55 + .3 * tg, .10), (-1.25 - .3 * tg, .15, .35)), legs=((-1.25 + .30 * tg, 1.5 - .5 * tg), (-.95 + .35 * tg, .85 - .4 * tg)), claw=(-.5, -.7), breathe=1.5)
        R.B.location.z = 0
        Q.set(t, crouch=.09, look=(.10 + .06 * tg, .16 + .05 * tg), jaw=.17, lid=.4, pitch=.06, breathe=1.)
        bpy.context.view_layer.update()
        p = R.H.matrix_world.translation
        md.location, md.rotation_euler = (p.x - .10, p.y - .17, p.z + .06), (.2, .3 * tg, 0)
        dolly(u, (1.15, .05, .42), (.65, .25, .55), (.42, 2.2, .36), (.48, 2.2, .36), 24, (-.05, .05))
        return {}
    return anim


def s_bucket(S, T):
    """Like me when I won a bucket and it stuck on my head: Burghi with a big bucket down to the neck and a medal, rolls blind, arms out, into a tent pole: bong; the bucket rings, turns once round."""
    d = Y.inside()
    b = Y.burghi(hat=False)
    bk = K.empty("bkt", (0, 0, 0))
    V.lathe("bkt", [(.0, .32), (.255, .32), (.262, .30), (.345, -.24), (.362, -.25), (.352, -.262), (.335, -.24), (.25, .29), (0, .30)], Y.ORANGE(), bk, n=90)
    bk.scale = (1.12, 1.12, 1.12)
    for z in (-.12, .14):
        ring(U.GOLD(), bk, (0, 0, z), .325 - .16 * (z + .12), .008)
    K.tube("bkh", [(-.33, 0, -.18), (-.36, -.20, -.32), (0, -.33, -.42), (.36, -.20, -.32), (.33, 0, -.18)], .010, U.GOLD(), bk)
    po = cyl(O.WOOD(0), None, (.62, 1.72, 1.6), .055, 3.2)                   # noqa: F841
    md = Y.medal(None, .8)

    def anim(t, lt, u):
        d["st"].data.energy = 30 * (1 + .3 * math.sin(9 * t))
        k = seg(u, .0, .55)
        x = lerp(-1.0, .18, k ** 1.3) - .22 * ease(seg(u, .55, .75))
        v = math.exp(-9 * max(0, u - .55)) * (u > .55)
        bu(T, t, lt, b, x, 1.85, .35, z=.03, look=(0, 0), wide=.3, tilt=.10 * math.sin(5 * t) - .25 * v, arms=(1.7 + .15 * math.sin(6 * t), 1.7 - .15 * math.sin(6 * t)), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world.translation
        bk.location = (h.x, h.y - .02, h.z + .24)
        bk.rotation_euler = (.05 + .12 * v * math.sin(50 * t), .10 * math.sin(5 * t) + .15 * v * math.sin(44 * t), 7 * ease(seg(u, .56, .92)))
        md.location, md.rotation_euler = (x - .02, 1.52, .82), (.1, .2 * math.sin(6 * t), 0)
        dolly(u, (-.55, -1.05, 1.05), (.10, -.95, 1.05), (-.15, 1.9, .95), (.12, 1.9, 1.0), 22, (.05, -.05))
        return {}
    return anim


def s_zero(S, T):
    """And others said: neither killed the other: Ziad at the score board turns both leaves back: zero, zero."""
    Y.dunes("dwn34", 1., 6)
    Y.key(1.2, (0, 2.2, 1.2))
    E, st = Y.board((.35, 2.5, 0), 1.0, -.10)
    z = Y.ziad((-1.05, 2.0, 0), .75)

    def anim(t, lt, u):
        st(1 - ease(seg(u, .22, .45)), 1 - ease(seg(u, .50, .72)))
        k = ease(seg(u, .10, .25))
        zi(T, t, z, (.30 + .10 * math.sin(PI * seg(u, .2, .7)), -.56, 1.10 + .28 * k + .12 * math.sin(PI * seg(u, .22, .45)), .0, .2), RR, 1, yaw=.65 - .5 * seg(u, .75, .9), pitch=-.05, brows=.3, blink=lt - 1.2)
        dolly(u, (.95, -1.3, 1.15), (.25, -1.15, 1.35), (-.05, 2.3, 1.15), (.10, 2.3, 1.25), 22, (.05, -.04))
        return {}
    return anim


def s_who(S, T):
    """Then who killed both of them?! Burghi with the big glass looks left, right, up: behind stands the high dune like a wave; grains trickle on the hat; the eyes stay up."""
    P.air("strm34", 1.)
    F = Y.Fall(H_=7.5, y1=11)
    F.set(.0, 0)
    b = Y.burghi()
    gl = K.empty("mgl", (0, 0, 0))
    ring(U.GOLD(), gl, (0, 0, 0), .16, .018, (PI / 2, 0, 0))
    cyl(mat("w_lns", (.8, 1, .9), .02, coat=1., alpha=.12), gl, (0, 0, 0), .155, .008, (PI / 2, 0, 0), n=60)
    cyl(O.WOOD(0), gl, (0, 0, -.28), .018, .26)
    Y.key(1.1, (0, 2, 1))
    D = W.Dots(120, (1, .62, .24), .6, "hts")
    r = np.random.default_rng(3).random((120, 4))

    def anim(t, lt, u):
        k = seg(u, .55, .7)
        bu(T, t, lt, b, .02, 2.0, .15 * math.sin(5 * t) * (1 - k), z=.02, look=(.8 * math.sin(5 * t) * (1 - k), .75 * k), wide=1.35, brow=lerp(-.5, .95, k), nod=-.10 * k, arms=(1.5, 2.3 - .9 * k), blink=9)
        gl.location, gl.rotation_euler = (.40, 1.62, 1.02 - .30 * k), (.1, .3, 0)
        f = (r[:, 0] + 1.1 * t) % 1
        D.set(np.stack([.02 + .16 * (r[:, 1] - .5) * (1 + 2 * f), 1.92 + .2 * (r[:, 2] - .5), 2.6 - 1.05 * f], -1), .008 * (.4 + r[:, 3]) * (u > .3))
        dolly(u, (.35, -.55, 1.05), (-.10, -1.2, .75), (.02, 2.2, 1.05), (.02, 3.0, 1.55), 21, (-.05, .05))
        return {}
    return anim
