"""FILM 13, scene 13: a passenger without a ticket.

Lines: 0 B Ziad, if she does not die, why does she not fill the sea? | 1 Z because she has enemies. Fish, and turtles | (a turtle comes and opens its mouth; Burghi throws the velvet rope) 2 B stop! Your card please! | 3 Z for she does not die of old age. But she may be eaten |
4 B and how did she get to all the seas? | 5 Z in the belly of ships, with the water they carry | 6 B she travelled round the world... and paid nothing! | 7 Z and if she got hungry on the way, she went back to being a child and waited
"""
import math
import random

try:
    import bpy
    import cast as C
    import aqua as A
    import club as Q
    import f1215_ponds as Pd
    import f204_map as Mp
    import grove as G
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import tambora as TB
    import sea5 as Z5
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Natural History Museum"), (5, 5, "Natural History Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_fill)), dict(t0=w(1) - .3, f=live(s_enemies)), dict(t0=T.we(1) + .3, f=live(s_turtle)), dict(t0=w(2) - .3, f=live(s_stop)), dict(t0=w(3) - .3, f=live(s_old)), dict(t0=w(3, 5) - .3, f=live(s_eaten)), dict(t0=w(4) - .3, f=live(s_how)),
            dict(t0=w(5) - .3, f=live(s_belly)), dict(t0=w(6) - .3, f=live(s_world)), dict(t0=w(7) - .3, f=live(s_hungry))]


class Turtle:
    """A sea turtle as an old gentleman: shell of plates, long flippers, a beak with a napkin under it. Faces -y. set(t, mouth 0..1, look)."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("ttl", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        sk = Q.mat("tsk", (.22, .30, .08), .6, bump=.6, bscale=14, col2=(.42, .36, .12), cscale=5)
        n, m = 100, 50
        v = []
        for j in range(m):
            p = PI / 2 * j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                x, y, z = .62 * math.sin(p) * math.cos(a), .80 * math.sin(p) * math.sin(a), .36 * math.cos(p)
                c = min(((x - q[0]) ** 2 + (y - q[1]) ** 2, k) for k, q in enumerate(CELL))
                d = sorted(((x - q[0]) ** 2 + (y - q[1]) ** 2) ** .5 for q in CELL)
                g = min(1, (d[1] - d[0]) / .05)
                k = 1 + .055 * g
                v.append((x * k, y * k, z * k + .0))
        sh = Q.mat("tsh", (.52, .20, .04), .35, coat=.7, bump=.25, bscale=9, col2=(.20, .09, .02), cscale=3.5)
        K.mesh("tt", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], sh, E)
        K.prim("uv_sphere", "tt", Q.mat("tbl", (.82, .62, .28), .6, bump=.3, bscale=8), E, scale=(.60, .78, .13), segments=60, ring_count=30)
        K.prim("torus", "tt", sh, E, scale=(.76, 1, .6), major_radius=.80, minor_radius=.05, major_segments=90)
        self.F = []
        for s_ in (-1, 1):
            for f, (y, l, w) in enumerate(((-.48, .95, .21), (.60, .42, .15))):
                P = K.empty("tf", (s_ * .46, y, -.02), E)
                nn = 26
                vv = []
                for i in range(nn):
                    q = i / (nn - 1)
                    ww = w * (1 - q ** 2.4) * (.75 + .5 * q)
                    for k in range(12):
                        a = 2 * PI * k / 12
                        vv.append((s_ * l * q, .45 * l * q * q + ww * math.cos(a), .045 * (1 - .7 * q) * math.sin(a)))
                K.mesh("tt", vv, [(i * 12 + k, i * 12 + (k + 1) % 12, (i + 1) * 12 + (k + 1) % 12, (i + 1) * 12 + k) for i in range(nn - 1) for k in range(12)], sk, P)
                self.F.append((P, s_, f))
        H = self.H = K.empty("th", (0, -.88, .06), E)
        K.tube("tt", [(0, .30, -.02), (0, .1, 0), (0, 0, .01)], .15, sk, H, [1.2, 1, .9])
        U = self.U = K.empty("tu", (0, 0, 0), H)
        K.prim("uv_sphere", "tt", sk, U, loc=(0, -.10, .07), scale=(.185, .235, .150), segments=50, ring_count=30)
        bk = Q.mat("tbk", (.80, .55, .20), .4, coat=.4)
        K.prim("uv_sphere", "tt", bk, U, loc=(0, -.285, .025), scale=(.105, .095, .075), segments=36, ring_count=24)
        self.J = K.empty("tj", (0, .05, -.02), H)
        K.prim("uv_sphere", "tt", bk, self.J, loc=(0, -.25, -.035), scale=(.13, .155, .045), segments=36, ring_count=20)
        K.prim("uv_sphere", "tt", Q.mat("tmo", (.36, .03, .015), .5), self.J, loc=(0, -.24, -.010), scale=(.105, .125, .032), segments=36, ring_count=20)
        self.eyes = []
        for s_ in (-1, 1):
            q = K.empty("te", (s_ * .125, -.22, .15), U)
            K.prim("uv_sphere", "tt", Q.mat("c_eyw2", (.95, .92, .80), .2, coat=1.), q, radius=.062, segments=30, ring_count=20)
            K.prim("uv_sphere", "tt", Q.BLACK(), q, loc=(0, -.040, 0), radius=.032, segments=24, ring_count=16)
            K.prim("uv_sphere", "tt", sk, q, loc=(0, .004, .026), scale=(.072, .072, .050), segments=30, ring_count=18)
            self.eyes.append(q)

    def set(self, t, mouth=0., look=(0, 0), stroke=1.):
        w = math.sin(t * 2.2)
        for P, s_, f in self.F:
            P.rotation_euler = (.15 * math.cos(t * 2.2), -s_ * (.10 + (.50 if f == 0 else -.2) * stroke * w), 0)
        self.U.rotation_euler.x = -.42 * mouth
        self.J.rotation_euler.x = .50 * mouth
        self.H.rotation_euler = (.05 * math.sin(t * 1.3), 0, .10 * look[0])
        for q in self.eyes:
            q.rotation_euler = (-look[1] * .5, 0, look[0] * .6)


CELL = [(0, .52), (0, .18), (0, -.18), (0, -.52), (.36, .36), (.42, 0), (.36, -.36), (-.36, .36), (-.42, 0), (-.36, -.36)]


def napkin(par, loc=(0, 0, 0), s=1.):
    """A chequered napkin tied round a neck."""
    E = K.empty("npk", loc, par)
    E.scale = (s,) * 3
    a, b = Q.IVORY(), Q.VELV()
    for i in range(5):
        for j in range(5):
            if abs(i - 2) > 2.6 - .5 * j:
                continue
            Q.box(((i - 2) * .055, -.012 * math.cos((i - 2) * .6), -.03 - .055 * j), (.0275, .004, .0275), a if (i + j) % 2 else b, E, bev=0)
    for s_ in (-1, 1):
        K.tube("npk", [(s_ * .10, .0, 0), (s_ * .20, .12, .05)], .016, b, E)
    return E


def fork(par=None, s=1.):
    E = K.empty("frk", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.tube("fk", [(0, 0, -.30), (0, 0, .02)], .013, Q.GOLD(), E)
    for x in (-.045, -.015, .015, .045):
        K.tube("fk", [(0, 0, .02), (x, 0, .06), (x, 0, .18)], .007, Q.GOLD(), E)
    return E


def s_fill(S, T):
    """Why does she not fill the sea? He imagines it: the hall full to the ceiling with bells, they press against the window, against his face; only his hat and two eyes look out."""
    bb = Q.hall(.95, 3.4, window=True, xs=(-3.4, -2.0, 2.0, 3.4))
    b = Q.burghi()
    q = random.Random(11)
    JL = []
    for i in range(24):
        for _ in range(30):
            x, y, z = q.uniform(-2.3, 2.3), q.uniform(-.7, 2.2), q.uniform(.45, 2.7)
            if not (abs(x) < .42 and y < .3 and .6 < z < 2.0):
                break
        J = Pd.Jelly(q.uniform(.34, .55))
        JL.append((J, x, y, z, q.uniform(0, 6), q.uniform(-.7, .7)))

    def anim(t, lt, u):
        bb(t)
        for i, (J, x, y, z, p, r) in enumerate(JL):
            k = ease(seg(u, .06 + .025 * i, .20 + .025 * i))
            J.set(t + p, None, 0)
            J.E.location = (x + .06 * math.sin(lt * 1.2 + p), y, lerp(-1.4, z, k) + .05 * math.sin(lt * 3.4 + p))
            J.E.rotation_euler = (r * .6, r, lt * .5 + p)
        s = seg(u, .55, .85)
        bu(T, t, lt, b, 0, -.05, .10 * math.sin(lt * 3), look=(.8 * math.sin(lt * 4), .2), wide=lerp(.3, 1, s), brow=.5, tilt=.12 * math.sin(lt * 5) * s, arms=(lerp(1.0, 2.8, s), lerp(1.0, 2.7, s)), blink=lt - 1.)
        cam((lerp(-.7, .6, u), lerp(-3.3, -4.2, u), lerp(1.4, 1.6, u)), (0, 0, 1.38), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_enemies(S, T):
    """She has enemies: fish, and turtles. In the dark sits a table; behind it four fat fish with napkins and forks, in the middle an old turtle; all beat time with their cutlery on the table."""
    bb = Q.seabed(.75, 4., rocks=3)
    Q.box((0, .15, .62), (1.9, .40, .035), Q.VELV(), bev=.01)
    for x in (-1.6, 1.6):
        V.lathe("lg", [(.05, .60), (.035, .30), (.10, 0)], Q.GOLD(), None, n=30).location = (x, .15, 0)
    FS = []
    for i, x in enumerate((-1.45, -.80, .80, 1.45)):
        E = K.empty("ffe", (x, .75, 1.05))
        E.rotation_euler.z = PI / 2 + (.25 if x < 0 else -.25)
        c = ((.95, .46, .04), (.72, .10, .02), (.10, .46, .34), (.95, .66, .10))[i]
        f = A.fish(E, c, (.95, .82, .5), 2.3, i)
        N = napkin(K.empty("nq", (x, .32, .95)), (0, 0, 0), .9)
        ey = Q.eyes(K.empty("fy", (x, .42, 1.12)), .060, .080, 0, 0)
        FS.append((E, f, N, ey, x))
    TT = Turtle((0, 1.55, 1.18), 1.05)
    TT.E.rotation_euler.x = -.28
    napkin(TT.H, (0, -.05, -.10), 1.5)
    FK = []
    for x in (-1.72, -1.08, -.42, .42, 1.08, 1.72):
        FK.append((fork(None, .95), x))

    def anim(t, lt, u):
        bb(t)
        for i, (E, f, N, ey, x) in enumerate(FS):
            E.location.z = 1.05 + .035 * math.sin(lt * 9 + i)
            for q, p in ey:
                q.rotation_euler = (0, 0, .5 * math.sin(lt * 2 + i))
        TT.set(t, .35 + .35 * math.sin(lt * 4.5), (.6 * math.sin(lt * 1.6), -.2), .35)
        for i, (F, x) in enumerate(FK):
            F.location, F.rotation_euler = (x, .02, .98 + .10 * abs(math.sin(lt * 4.5))), (.15, .10 * (-1) ** i, 0)
        cam((lerp(-1.3, .9, u), lerp(-3.4, -3.9, u), lerp(1.0, 1.45, u)), (0, .3, 1.08), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_turtle(S, T):
    """A turtle comes out of the blue, bigger and bigger, straight at us, opens its beak; between it and us hangs one small bell and suspects nothing."""
    bb = Pd.sea(1.)
    TT = Turtle((0, 8, 1.4), 1.6)
    J = Pd.Jelly(.36)

    def anim(t, lt, u):
        bb(t)
        k = seg(u, 0, 1) ** .8
        TT.E.location = (lerp(1.6, .12, k), lerp(9, 1.7, k), lerp(1.4, .30, k))
        TT.E.rotation_euler = (.06, .16 * math.sin(lt * 1.6), lerp(-.35, 0, k))
        TT.set(t * 1.2, ease(seg(u, .50, .92)), (0, -.2))
        J.set(t, None, 0)
        J.E.location = (-.05, -.55, .28 + .07 * math.sin(lt * 3.4))
        J.E.rotation_euler = (.1, .15 * math.sin(lt), lt * .8)
        cam((lerp(-.8, .3, u), lerp(-3.4, -3.0, u), lerp(-.05, .35, u)), (.05, 0, lerp(.42, .35, u)), 33, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_stop(S, T):
    """Stop! Your card please! He has jumped between them, the velvet rope stretched in both claws right across the open beak; the turtle, cross-eyed, looks for her pockets."""
    bb = Pd.sea(1.05)
    TT = Turtle((.35, 1.35, .72), 1.45)
    J = Pd.Jelly(.26)
    b = Q.burghi()
    n = 26
    RP = K.mesh("rpp", [(0, 0, 0)] * (n * 12), [(i * 12 + k, i * 12 + (k + 1) % 12, (i + 1) * 12 + (k + 1) % 12, (i + 1) * 12 + k) for i in range(n - 1) for k in range(12)], Q.VELV())
    PS = [K.empty("pst", (0, 0, 0)) for _ in range(2)]
    for P in PS:
        V.lathe("ps", [(0, 0), (.13, 0), (.13, .02), (.03, .05), (.022, .10), (.022, .92), (.05, .96), (.05, 1.02), (0, 1.05)], Q.GOLD(), P, n=40)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .0, .16))
        TT.set(t, lerp(.9, .12, seg(u, .25, .45)), (lerp(0, -.8, seg(u, .3, .4)), -.2), .25)
        TT.E.location.y = lerp(1.15, 1.45, seg(u, .16, .4)) + .06 * math.exp(-6 * seg(u, .16, 1)) * math.sin(lt * 30)
        J.set(t, None, 0)
        J.E.location = (-1.10, -.15, 1.20 + .06 * math.sin(lt * 3.4))
        bu(T, t, lt, b, lerp(-1.7, -.52, k), -.35, .80, z=.05 + .25 * math.sin(PI * k), look=(.8, .1), wide=.2, brow=-.9, tilt=-.05, arms=(.9, 1.9 + .25 * T.amp(t, "B")), blink=lt - 1.3)
        a, c = Vector((-.20, -.55, 1.0)), Vector((1.25, -.10, 1.0))
        PS[0].location, PS[1].location = (a.x, a.y, 0), (c.x, c.y, 0)
        co = []
        for i in range(n):
            q = i / (n - 1)
            p = a.lerp(c, q) + Vector((0, 0, -.22 * 4 * q * (1 - q) * (1 + .3 * math.sin(lt * 9) * math.exp(-4 * u))))
            for kk in range(12):
                w = 2 * PI * kk / 12
                co += (p.x, p.y + .030 * math.cos(w), p.z + .030 * math.sin(w))
        RP.data.vertices.foreach_set("co", co)
        RP.data.update()
        cam((lerp(-1.3, .5, u), lerp(-3.6, -3.2, u), lerp(1.0, 1.4, u)), (.08, 0, .98), 32, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_old(S, T):
    """She does not die of old age. Ziad beside an hourglass as tall as he is; the sand runs down, a hand seems to turn it by itself, and again, and again; in the glass swims the little bell."""
    bb = Q.hall(.85, 3.2, xs=(-3., 3.))
    H = K.empty("hgl", (.62, .0, 1.02))
    gl = K.pbr("dgl", (.80, 1, .92), .03, coat=1., alpha=.10)
    V.lathe("hg", [(.42, -.80), (.43, -.55), (.32, -.22), (.05, 0), (.32, .22), (.43, .55), (.42, .80)], gl, H, n=80)
    for z in (-.84, .84):
        K.prim("cylinder", "hg", Q.GOLD(), H, loc=(0, 0, z), radius=.50, depth=.07, vertices=70, bevel=.015)
    for i in range(4):
        a = PI / 4 + i * PI / 2
        K.tube("hg", [(.46 * math.cos(a), .46 * math.sin(a), -.82), (.46 * math.cos(a), .46 * math.sin(a), .82)], .022, Q.GOLD(), H)
    sd = Q.mat("hsd", (.95, .58, .14), .9, bump=.4, bscale=40)
    LO = K.prim("cone", "hs", sd, H, radius1=.38, radius2=.03, depth=1., vertices=60)
    ST = K.prim("cylinder", "hs", sd, H, radius=.010, depth=.75, vertices=10)
    J = Pd.Jelly(.30)
    z = Q.ziad((-.62, 0, 0), .4)

    def anim(t, lt, u):
        bb(t)
        p = lt * .62
        n, f = int(p), p - int(p)
        k = ease(seg(f, .72, 1.))
        H.rotation_euler.y = PI * k
        h = max(.02, .52 * seg(f, .04, .70)) if f < .72 else .52
        LO.scale.z = h
        LO.location.z = -.80 + h / 2
        ST.hide_render = f > .72
        ST.location.z = -.40
        ST.scale = (1, 1, 1)
        J.set(t, None, 0)
        J.E.location = (.62, 0, 1.42 + .04 * math.sin(lt * 3.4))
        J.E.scale = (.30 * (1 - .15 * math.sin(PI * k)),) * 3
        zi(T, t, z, (.42, -.32, 1.20, -.6, .5), None, ease(seg(lt, .1, .4)), brows=.3, yaw=.3, blink=lt - 1.)
        cam((lerp(-1.1, .5, u), lerp(-3.5, -3.1, u), 1.35), (.02, 0, 1.08), 30, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_eaten(S, T):
    """But she may be eaten. A silver dish cover lifts by itself; on the dish lies nothing but a tiny crown of arms, and behind the dish, very satisfied, a round fish picks its teeth."""
    bb = Q.seabed(.75, 4., rocks=2)
    Q.table((0, -.1, 0), .62, .70)
    V.lathe("dsh", [(0, .71), (.40, .71), (.46, .74), (.45, .75), (.38, .725), (0, .72)], Q.GOLD(), None, n=70).location = (0, -.1, 0)
    CV = K.empty("cvr", (0, -.1, .73))
    V.lathe("cv", [(.37, 0), (.38, .02), (.35, .16), (.24, .29), (.08, .345), (0, .35)], Q.GOLD(), CV, n=80)
    K.prim("uv_sphere", "cv", Q.VELV(), CV, loc=(0, 0, .385), radius=.045, segments=24, ring_count=16)
    P = Pd.Polyp((0, -.1, .725), .34)
    E = K.empty("ffe", (0, .95, 1.42))
    E.rotation_euler.z = PI / 2
    f = A.fish(E, (.95, .40, .03), (.95, .80, .45), 5.2, 3)
    ey = Q.eyes(K.empty("fy", (0, .22, 1.62)), .13, .20, 0, 0)
    napkin(K.empty("nq", (0, .10, 1.10)), (0, 0, 0), 1.7)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .18, .48))
        CV.location = (.75 * k, -.1, .73 + .62 * math.sin(k * PI * .62))
        CV.rotation_euler = (0, .9 * k, 0)
        P.set(t)
        P.E.rotation_euler = (0, .15 * math.sin(lt * 14) * seg(u, .4, .5), 0)
        s = 1 + .03 * math.sin(lt * 3)
        E.scale = (s, s, s)
        for q, p in ey:
            q.rotation_euler = (lerp(0, .45, k), 0, .15 * math.sin(lt * 2))
            q.scale = (1, 1, 1 if (lt % 2.2) > .12 else .1)
        cam((lerp(-.9, .5, u), lerp(-3.0, -2.6, u), lerp(1.6, 1.4, u)), (.03, 0, 1.12), 32, roll=lerp(.05, -.04, u))
        return {}
    return anim


def plain(R_, r):
    """The enamel Earth without the glowing ridge of film 2."""
    Mp.globe(R_, r)
    for o in R_.children_recursive:
        if o.type in ("MESH", "CURVE") and o.active_material and not o.active_material.name.startswith(("gs", "gd")):
            o.hide_render = True


def s_how(S, T):
    """And how did she get to all the seas? He runs on the globe like on a ball in the circus; wherever his wheel passes, a small red lamp goes on in the sea."""
    bb = Q.hall(1., 3.6, xs=(-3.6, 3.6))
    R_ = K.empty("glr", (0, .1, .98))
    R_.rotation_mode = "XYZ"
    plain(R_, .88)
    q = random.Random(4)
    LM = []
    for i, (lo, la) in enumerate(((-30, 30), (-40, -10), (-20, 45), (10, 40), (70, -10), (90, 0), (135, 25), (150, 40), (-140, 20), (-110, 0), (-75, 28), (110, -30), (60, 12), (-160, -20), (15, -5), (170, 5))):
        m = K.pbr("gl%d" % i, (1, .1, .01), .4, emit=(1, .03, .0), es=0)
        K.prim("uv_sphere", "gl", m, R_, loc=tuple(Mp.xyz(lo, la, .90)), radius=.030, segments=20, ring_count=14)
        LM.append(m)
    K.prim("torus", "gst", Q.GOLD(), None, loc=(0, .1, .10), major_radius=.42, minor_radius=.04, major_segments=80)
    b = Q.burghi()

    def anim(t, lt, u):
        bb(t)
        R_.rotation_euler = (.35, 0, -lt * 1.3)
        for i, m in enumerate(LM):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.6 * seg(u, .05 + .05 * i, .10 + .05 * i)
        w = math.sin(lt * 4.5)
        bu(T, t, lt, b, .05 * w, .05, .5 + .1 * w, z=1.86 + .02 * abs(w), look=(.3, -.6), wide=.6, brow=.5, tilt=.13 * w, arms=(1.75 + .5 * w, 1.75 - .5 * w), blink=lt - 1.)
        cam((lerp(-1.3, .8, u), lerp(-6.4, -5.8, u), lerp(1.3, 2.3, u)), (0, 0, 1.78), 33, roll=lerp(-.06, .05, u))
        return {}
    return anim


def freighter(par=None, s=1., cut=False):
    """A round, old freighter, bow to +x, water line z = 0; with cut the near wall is missing and one looks into its tank."""
    E = K.empty("frt", (0, 0, 0), par)
    E.scale = (s,) * 3
    rd, dk, iv = Q.mat("frr", (.58, .07, .02), .55, bump=.2, bscale=8), Q.mat("frk", (.04, .12, .11), .5, coat=.3), Q.IVORY()
    n, m = 60, 24
    v = []
    for i in range(n + 1):
        x = lerp(-2.6, 3.0, i / n)
        w = .74 * min(1, max(.02, 1 - max(0, (x - 1.3) / 1.7) ** 2)) ** .7 * min(1, max(.05, (x + 2.75) / .5)) ** .5
        up = .62 + .35 * max(0, (x - 1.3) / 1.7) ** 1.6
        for j in range(m + 1):
            q = j / m * PI
            yy, zz = -w * math.cos(q), -.78 * math.sin(q) ** .6 if 0 < j < m else 0
            if j in (0, m):
                zz = up
            v.append((x, yy, zz))
    f = [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)]
    if cut:
        f = [q for q in f if not (-1.75 < v[q[0]][0] < 1.45 and v[q[0]][1] < -.02 and v[q[3]][1] < .05 and v[q[2]][2] < .5)]
    o = K.mesh("fr", v, f, rd, E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .03
    Q.box((.1, 0, .56), (2.35, .62, .025), Q.mat("frd", (.40, .20, .07), .7, bump=.4, bscale=8), E, bev=0)
    Q.box((-1.75, 0, .98), (.46, .46, .42), iv, E, bev=.04)
    Q.box((-1.68, 0, 1.52), (.34, .40, .16), iv, E, bev=.03)
    for x in (-1.92, -1.68, -1.44):
        for s_ in (-1, 1):
            K.prim("cylinder", "fr", Q.LAMP(1.6), E, loc=(x, s_ * .465, 1.10), rot=(PI / 2, 0, 0), radius=.065, depth=.02, vertices=30)
    K.prim("cylinder", "fr", dk, E, loc=(-1.86, 0, 1.92), radius=.17, depth=.62, vertices=40, bevel=.01)
    K.prim("cylinder", "fr", Q.mat("fry", (.95, .52, .06), .5), E, loc=(-1.86, 0, 2.05), radius=.174, depth=.14, vertices=40)
    for i in range(6):
        c = ((.95, .46, .04), (.06, .36, .28), (.70, .12, .03))[i % 3]
        Q.box((-.70 + .62 * (i % 4), 0, .73 + .30 * (i // 4)), (.28, .40, .14), Q.mat("ct%d" % (i % 3), c, .6, bump=.15, bscale=10), E, bev=.01)
    K.tube("fr", [(2.1, 0, .6), (2.1, 0, 1.7)], .03, Q.GOLD(), E)
    return E


def s_belly(S, T):
    """In the belly of ships, with the water they carry. The ship is cut open like a cake: above, containers and the captain's lamp; below, a big green tank, and in it, quite comfortably, forty little bells with suitcases."""
    K.world((.05, .055, .035), 1)
    G.H_.gradient((0, 49, -45), (200, 100), [(0, (.004, .05, .05)), (.44, (.02, .24, .22)), (.452, (.80, .46, .12)), (.53, (.95, .66, .24)), (.70, (.24, .52, .44)), (1, (.02, .26, .30))], 1.)
    wa = K.pbr("wtr2", (.01, .22, .20), .08, coat=1., alpha=.55)
    n, m = 80, 40
    WA = K.mesh("wa", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], wa)
    F = freighter(None, 1., True)
    K.prim("cube", "tnk", K.pbr("tnk", (.05, .48, .36), .04, coat=1., alpha=.20, emit=(.05, .50, .34), es=.25), F, loc=(-.15, .12, -.12), scale=(1.55, .40, .44), size=2)
    q = random.Random(8)
    JL = [(Pd.Jelly(q.uniform(.10, .16)), -1.45 + .26 * (i % 11) + q.uniform(-.05, .05), q.uniform(-.28, .1), -.36 + .30 * (i // 11) + q.uniform(-.05, .05), q.uniform(0, 6)) for i in range(22)]
    for J, *_ in JL:
        J.E.parent = F
    KL = K.light("AREA", (-.15, -1.9, .1), 42, (.75, 1, .80), 1.6, (-.15, 0, -.1), F)
    KL.visible_glossy = False
    K.light("SUN", (-4, -5, 6), 1.9, (1, .76, .44), .05, (0, 0, .5))
    K.light("AREA", (3, 3, 3), 180, (.25, 1, .75), 2, (0, 0, .5)).visible_glossy = False

    def anim(t, lt, u):
        F.location = (lerp(-.35, .25, u), 0, .05 * math.sin(lt * 1.6))
        F.rotation_euler = (0, .035 * math.sin(lt * 1.4), 0)
        for J, x, y, z, p in JL:
            J.set(t + p, None, 0)
            J.E.location = (x + .04 * math.sin(lt + p), y, z + .03 * math.sin(lt * 3.4 + p))
            J.E.rotation_euler.z = lt + p
        X, Y = np.meshgrid((np.arange(n) / (n - 1) - .5) * 26, .85 + (np.arange(m) / (m - 1)) * 22)
        Z = -.05 + .06 * np.sin(X * 1.7 + lt * 2) + .05 * np.sin(Y * 1.9 + X * .6 - lt * 1.6)
        WA.data.vertices.foreach_set("co", np.stack([X, Y, Z], 2).ravel().astype(np.float32))
        WA.data.update()
        k = ease(u)
        cam((lerp(-1.6, .6, k), lerp(-6.4, -3.6, k), lerp(1.7, .35, k)), (lerp(.1, 0, k), 0, lerp(.55, -.02, k)), 32, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_world(S, T):
    """She travelled round the world and paid nothing! A tiny freighter circles the Earth with a puff of smoke and leaves a chain of red lamps in the sea; Burghi, a conductor beside the globe, runs after it with a punch and a ticket roll."""
    bb = Q.hall(.62, 3.8, window=True, xs=(-3.6, -2.2, 2.2, 3.6))
    R_ = K.empty("glr", (.45, .25, 1.35))
    plain(R_, .92)
    PV = K.empty("pv", (.45, .25, 1.35))
    PV.rotation_mode = "XYZ"
    F = freighter(PV, .11)
    F.location = (0, -.955, 0)
    F.rotation_euler = (PI / 2, 0, 0)
    LM = []
    for i in range(20):
        m = K.pbr("gl%d" % i, (1, .1, .01), .4, emit=(1, .03, .0), es=0)
        a = 2 * PI * i / 20
        LM.append((K.prim("uv_sphere", "gl", m, None, radius=.030, segments=20, ring_count=14), m, a))
    b = Q.burghi()
    TK = K.empty("tk", (0, 0, 0))
    n = 60
    RB = K.mesh("tkr", [(0, 0, 0)] * (n * 2), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], Q.mat("tkm", (.95, .60, .14), .8, sss=.2))
    RB.modifiers.new("t", "SOLIDIFY").thickness = .004
    CR = Vector((.45, .25, 1.35))
    tilt = .30

    def orb(a, r):
        p = Vector((r * math.sin(a), -r * math.cos(a), 0))
        return CR + Vector((p.x, p.y * math.cos(tilt), p.y * math.sin(tilt) + .0))

    def anim(t, lt, u):
        bb(t)
        a = lerp(-1.6, 4.2, u)
        PV.rotation_euler = (tilt, 0, 0)
        F.location = (.955 * math.sin(a), -.955 * math.cos(a), 0)
        F.rotation_euler = (PI / 2, 0, a)
        R_.rotation_euler = (.3, 0, lt * .25)
        for i, (o, m, c) in enumerate(LM):
            c_ = -1.6 + 6.28 * i / 20
            o.location = orb(c_, .93)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.6 * seg(a, c_ + .1, c_ + .25)
            o.scale = (max(1e-3, seg(a, c_ + .1, c_ + .25)),) * 3
        w = math.sin(lt * 5)
        bu(T, t, lt, b, -.95 + .04 * w, -.25, .75, look=(.7, .3), wide=.6, brow=.6, tilt=.06 * w, arms=(1.9 + .15 * w, 1.6 + .4 * T.amp(t, "B")), blink=lt - 1.3)
        co = []
        for z in (-.035, .035):
            for i in range(n):
                q = i / (n - 1)
                co += (-1.28 + .09 * math.sin(q * 10 - lt * 4) * q + z, -.60 + .06 * math.cos(q * 10 - lt * 4) * q, 1.22 - 1.18 * q)
        RB.data.vertices.foreach_set("co", co)
        RB.data.update()
        cam((lerp(1.0, -.7, u), lerp(-4.2, -4.6, u), lerp(1.2, 1.7, u)), (-.05, 0, 1.28), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hungry(S, T):
    """And if she got hungry on the way, she went back to being a child and waited. In the dark tank: iron wall with rivets, one drop of light through a hatch; the bell sinks, folds up, and on the iron sits a stalk with its arms closed, asleep; the ship hums."""
    K.world((.006, .022, .018), 1)
    Q.shaft(40, k=.25)
    ir = Q.mat("irn", (.10, .17, .13), .5, bump=.5, bscale=6, col2=(.24, .10, .03), cscale=2.5)
    K.prim("plane", "irf", ir, None, size=20)
    Q.box((0, 2.4, 2.), (6, .06, 2.), ir, bev=0)
    for x in (-2.4, -.8, .8, 2.4):
        Q.box((x, 2.25, 2.), (.07, .14, 2.), ir, bev=.01)
        for i in range(12):
            for s in (-1, 1):
                K.prim("uv_sphere", "rv", ir, None, loc=(x + s * .16, 2.32, .2 + .32 * i), radius=.040, segments=16, ring_count=10)
    SP = K.light("SPOT", (.4, -.1, 4.6), 420, (.92, 1, .70), .08, (0, 0, .3), None, 24)
    SP.visible_glossy = False
    K.light("AREA", (-2.4, -2.8, 2.4), 60, (1, .76, .42), 1.2, (0, 0, .6)).visible_glossy = False
    K.light("AREA", (2.6, .8, 2.4), 90, (.15, .9, .66), 1.2, (0, 0, .6)).visible_glossy = False
    bb = Q.bubbles(60, ((-2.4, 2.4), (-1, 2), (0, 3)), 4, .12)
    J, P = Pd.Jelly(.95), Pd.Polyp((0, 0, 0), 2.5)

    def anim(t, lt, u):
        bb(t)
        k = ease(seg(u, .04, .46))
        J.set(t * (1 - .5 * k), None if k < .1 else .4, .9 * k)
        J.E.location = (lerp(-.7, 0, k), lerp(.4, 0, k), lerp(1.75, .30, k))
        J.E.rotation_euler = (.2 * (1 - k), .3 * (1 - k), lt * .3)
        J.E.scale = (max(1e-3, .95 * (1 - .6 * k) * (1 - seg(u, .44, .52))),) * 3
        g = ease(seg(u, .48, .68))
        P.set(t * .7)
        s = 1 + .025 * math.sin(lt * 1.8)
        P.E.scale = (max(1e-3, 2.5 * g), max(1e-3, 2.5 * g), max(1e-3, 2.5 * g * s))
        c = ease(seg(u, .72, .92))
        for B in P.A:
            B.rotation_euler.y = lerp(B.rotation_euler.y, -1.35, c)
        SP.data.energy = 420 * (1 + .05 * math.sin(lt * 31))
        cam((lerp(1.2, -.5, ease(u)), lerp(-4.0, -3.1, u), lerp(1.3, .85, u)), (0, 0, lerp(1.02, .78, ease(u))), 31, roll=lerp(-.05, .03, u) + .006 * math.sin(lt * 9))
        return {}
    return anim
