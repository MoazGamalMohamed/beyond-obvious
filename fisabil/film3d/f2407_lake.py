"""FILM 24, scene 7: the lake room, no bigger than a small car; the rest of the house is under water."""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import grove as GV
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
SOURCES = [(1, 1, "Science World"), (3, 3, "Movile Cave, Wikipedia"), (9, 9, "Science World")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .42
    m1 = w(1) + (e(1) - w(1)) * .45
    m3 = w(3) + (e(3) - w(3)) * .42
    m9 = w(9) + (e(9) - w(9)) * .42
    return [dict(t0=0, f=live(s_drip)), dict(t0=w(0) - .3, f=live(s_pool)), dict(t0=m0, f=live(s_chair)), dict(t0=w(1) - .3, f=live(s_lake)), dict(t0=m1, f=live(s_car)), dict(t0=w(2) - .3, f=live(s_finger)), dict(t0=w(3) - .3, f=live(s_deep)), dict(t0=m3, f=live(s_seasons)),
            dict(t0=w(4) - .3, f=live(s_free)), dict(t0=w(5) - .3, f=live(s_fins)), dict(t0=w(6) - .3, f=live(s_rust)), dict(t0=w(7) - .3, f=live(s_yousaid)), dict(t0=e(7) + .1, f=live(s_splash)), dict(t0=w(8) - .3, f=live(s_saw)),
            dict(t0=w(9) - .3, f=live(s_nepa)), dict(t0=m9, f=live(s_knows)), dict(t0=w(10) - .3, f=live(s_pipe)), dict(t0=w(11) - .3, f=live(s_diver))]


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def grotto(seed, k=1.05, doors=((-1.5, 1.2, .8),), size=(4.6, 4.2, 3.0), pool=((0, 1.7), 1.75, 1.05)):
    """The lake room: olive stone, a green pool with a pale lip, light that comes out of the water."""
    h = U.hall(size, (0, 1.4), seed=seed, k=k, kind=1, doors=doors, puddles=0, stones=6)
    U.pool(pool[0], pool[1], pool[2], .10, seed=seed)
    K.light("AREA", (pool[0][0], pool[0][1], .16), 34 * k, (.45, 1, .55), 1.4, (pool[0][0], pool[0][1], 3)).visible_glossy = False
    return h


RNG = lambda: K.pbr("u_rng", (.24, .50, .24), .05, coat=1.)


class Ripples:
    def __init__(self, c, z=.106, n=4):
        self.c, self.z = c, z
        self.R = [K.prim("torus", "rpl", RNG(), None, loc=(c[0], c[1], z), major_radius=1, minor_radius=.018, major_segments=90) for _ in range(n)]

    def set(self, t, r=.8, sp=.5, k=1.):
        for i, o in enumerate(self.R):
            f = (t * sp + i / len(self.R)) % 1
            s = max(.001, r * f)
            o.scale = (s, s * .8, max(.001, (1 - f) * k))


def ringduck(par=None, s=1.):
    """A swimming ring in green and cream for a robot's waist."""
    e = K.empty("swr", (0, 0, 0), par)
    e.scale = (s,) * 3
    n = 12
    for i in range(n):
        a0, a1 = 2 * PI * i / n, 2 * PI * (i + 1) / n
        K.tube("sr", [(.36 * math.cos(lerp(a0, a1, j / 5)), .36 * math.sin(lerp(a0, a1, j / 5)), 0) for j in range(6)], .100, K.pbr("u_sr%d" % (i % 2), ((.05, .30, .15), (.78, .70, .44))[i % 2], .25, coat=1.), e)
    return e


def s_drip(S, T):
    """A drop falls into a small lake; rings run to the pale lip; warm water breathes: thin veils of steam wander over the green."""
    h = grotto(101)
    RP = Ripples((.05, 1.45))
    DP = K.empty("dpp", (0, 0, 0))
    V.lathe("dw", [(0, -.030), (.020, -.023), (.030, -.005), (.024, .018), (.010, .04), (0, .058)], K.pbr("u_drq", (.10, .46, .30), .03, coat=1., emit=(.20, .55, .20), es=.15), DP, n=30)
    CR = [K.prim("uv_sphere", "crw", K.pbr("u_drq", (.10, .46, .30), .03, coat=1., emit=(.20, .55, .20), es=.15), None, radius=1, segments=16, ring_count=10) for _ in range(12)]
    HZ = U.Haze(8, ((-1.2, 1.2), (1.0, 2.4), (.18, .45)), 6, col=(.70, .80, .58), a=.18, r=(.3, .7))
    U.drips([(.05, 1.45, 2.7), (-.6, 1.9, 2.8), (.8, 2.2, 2.7)], seed=5)

    def anim(t, lt, u):
        HZ.set(t)
        f = seg(u, .12, .42)
        DP.location = (.05, 1.45, lerp(2.0, .1, f * f))
        for o in DP.children:
            o.hide_render = u > .42
        g = max(0, lt * (1 - .42 / max(u, 1e-3))) if u > .42 else 0
        for i, r in enumerate(RP.R):
            s = max(.001, .55 * g - .16 * i)
            r.scale = (s, s * .85, max(.001, .8 - .55 * g))
            r.hide_render = u < .42 or s < .002
        for i, o in enumerate(CR):
            a = 2 * PI * i / 12
            z = .1 + 1.5 * g - 4.2 * g * g
            o.location = (.05 + .35 * g * math.cos(a), 1.45 + .35 * g * math.sin(a), z)
            o.scale = (.012,) * 3
            o.hide_render = g <= 0 or z < .1
        cam((lerp(-1.0, .15, ease(u)), lerp(-.55, -.10, u), lerp(1.35, .62, ease(u))), (.05, 1.5, lerp(.45, .22, u)), 21, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_pool(S, T):
    """A swimming pool! Burghi rolls to the edge with a green and cream swimming ring round his belly, arms in the air."""
    h = grotto(102, 1.15)
    b = U.burghi(lamp=True)
    SR = ringduck()
    RP = Ripples((.5, 1.6))
    U.key(.6, (0, .5, 1.0))

    def anim(t, lt, u):
        RP.set(t, .7, .4)
        k = ease(seg(u, .0, .5))
        x, y = lerp(-1.3, -.15, k), .35
        hop = .10 * abs(math.sin(8 * lt)) * (u > .45)
        bu(T, t, lt, b, x, y, lerp(.8, .05, k), z=h(x, y) + hop, look=(lerp(.6, 0, k), .2), wide=1., brow=1, tilt=.08 * math.sin(8 * lt), arms=(2.7, 2.7), blink=lt - 1.6)
        SR.location, SR.rotation_euler = (x, y, h(x, y) + .56 + hop), (.05 * math.sin(6 * lt), .05 * math.cos(5 * lt), .4 * math.sin(lt))
        cam((lerp(.55, -.25, ease(u)), lerp(-1.95, -1.75, u), lerp(1.0, 1.25, u)), (lerp(-.35, -.05, u), .6, lerp(.95, .98, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_chair(S, T):
    """I did not know that the house has a swimming pool! Already the parasol is up, although there is no sun, and he lies in a deck chair beside the green water with a straw in a coconut cup."""
    h = grotto(103, 1.15, pool=((.75, 1.8), 1.5, .95))
    b = U.burghi(lamp=False)
    H_.parasol((-1.30, 1.35, h(-1, 1)), 2.35, .85, a=(.10, .30, .16), b=(.78, .70, .44), tilt=(.05, .16))
    fr, cl = U.WALN(), K.pbr("u_dck", (.60, .30, .06), .85, bump=.3, bscale=30)
    E = K.empty("dkc", (-.30, .55, h(-.3, .5)))
    for q in (-1, 1):
        K.tube("dc", [(q * .40, -.55, .02), (q * .40, .10, .48), (q * .40, .62, 1.0)], .024, fr, E)
        K.tube("dc", [(q * .40, .50, .02), (q * .40, .10, .40), (q * .40, -.40, .42)], .024, fr, E)
    n = 20
    v = []
    for i in range(n):
        f = i / (n - 1)
        v += [(-.38, lerp(-.42, .60, f), lerp(.40, .98, f ** 1.6) - .16 * math.sin(PI * f)), (.38, lerp(-.42, .60, f), lerp(.40, .98, f ** 1.6) - .16 * math.sin(PI * f))]
    K.mesh("dc", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], cl, E).modifiers.new("s", "SOLIDIFY").thickness = .012
    CP = K.empty("cup", (0, 0, 0))
    V.lathe("cp", [(0, -.08), (.05, -.075), (.085, -.02), (.080, .04), (.070, .04), (.07, -.01), (0, -.03)], mat("u_coc", (.24, .11, .04), .8, bump=.8, bscale=40), CP, n=50)
    K.tube("cp", [(.01, 0, -.01), (.03, 0, .10), (.09, 0, .16)], .007, U.RUST(), CP)
    U.key(.6, (-.2, .4, 1.0))

    def anim(t, lt, u):
        bu(T, t, lt, b, -.30, .44, .12, z=h(-.3, .4) + .30, look=(lerp(.5, 0, seg(u, .4, .6)), .2), wide=.6, brow=.6, tilt=.05 * math.sin(2 * lt), arms=(1.5, 1.95), blink=lt - 1.1)
        b.rotation_euler.x = -.26
        bpy.context.view_layer.update()
        CP.location = claw(1) + Vector((.01, -.05, .10))
        CP.rotation_euler = (0, .08 * math.sin(3 * lt), 0)
        cam((lerp(-.85, .35, ease(u)), lerp(-1.75, -1.95, u), lerp(1.05, 1.30, u)), (lerp(-.25, .0, u), .6, lerp(1.0, .92, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_lake(S, T):
    """This is the deepest room. From above, through the hole in the roof: a green eye in the stone; two small figures at its rim."""
    h = grotto(104, 1.05, doors=(), pool=((0, 1.4), 1.35, 1.0))
    z, b = U.ziad(), U.burghi(lamp=True)
    RP = Ripples((.2, 1.4))

    def anim(t, lt, u):
        RP.set(t, .8, .35)
        z.location, z.rotation_euler = (-.75, .25, h(-.75, .25)), (0, 0, 2.4)
        zi(T, t, z, None, None, 1, yaw=.2 * math.sin(lt), pitch=.2, brows=.6, blink=9)
        bu(T, t, lt, b, .65, .10, 2.9, z=h(.65, .1), look=(0, -.4), wide=.8, brow=.8, arms=(2.0, 2.0), blink=9)
        a = lerp(-.4, .5, u)
        cam((1.1 * math.sin(a), .8 - 1.0 * math.cos(a), lerp(3.0, 2.55, u)), (0, 1.0, .35), 17, roll=lerp(-.25, .15, u))
        return {}
    return anim


def s_car(S, T):
    """And it is only as big as a small car: one with round eyes is stuck exactly between the walls of the lake room; it honks; its wheels turn in the air."""
    h = grotto(105, .95, doors=(), size=(2.5, 2.4, 2.2), pool=((0, 1.35), 1.5, .75))
    E, WH = GV.car((0, 1.0, .20), 1.25, (.60, .34, .05))
    b = U.burghi(lamp=True)
    U.key(.62, (0, .6, .9))
    hl = K.light("SPOT", (1.0, .8, .9), 40, (1, .84, .5), .06, (3, .6, .5), None, 60, .5)

    def anim(t, lt, u):
        E.rotation_euler = (0, .030 * math.sin(22 * lt), .02 * math.sin(17 * lt))
        E.location.z = .20 + .02 * abs(math.sin(16 * lt))
        for w_ in WH:
            w_.rotation_euler.y = 9 * lt
        bu(T, t, lt, b, .05, -.05, .0, z=h(0, 0) - .32, look=(.6 * math.sin(4 * lt), .3), wide=1., brow=1, tilt=.07 * math.sin(5 * lt), arms=(2.75, 2.75), blink=lt - .8)
        cam((lerp(-.9, .55, ease(u)), lerp(-1.75, -2.05, u), lerp(1.25, 1.05, u)), (0, .8, lerp(.78, .74, u)), 21, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_finger(S, T):
    """Warm water! Who has heated it? He dips one finger in; small steam curls; he looks under the lip of the pool for the stove."""
    h = grotto(106, 1.1, pool=((.35, 1.15), 1.35, .80))
    b = U.burghi(lamp=True)
    RP = Ripples((.02, .72), n=3)
    HZ = U.Haze(5, ((-.4, .9), (.7, 1.5), (.18, .40)), 7, col=(.70, .80, .58), a=.18, r=(.2, .4))
    U.key(.55, (0, .5, .8))

    def anim(t, lt, u):
        HZ.set(t)
        RP.set(t, .35, .8)
        d = ease(seg(u, .05, .30)) - .25 * ease(seg(u, .6, .75))
        bu(T, t, lt, b, -.42, .50, .95, z=h(-.4, .5) - .16 * d, look=(.3, lerp(.0, -.8, d)), wide=1., brow=.9, tilt=.22 * d, nod=.22 * d, arms=(1.5, lerp(1.6, .95, d)), blink=lt - 1.0)
        cam((lerp(.65, -.05, ease(u)), lerp(-1.55, -1.40, u), lerp(.95, .80, u)), (lerp(-.15, -.18, u), .6, lerp(.78, .72, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_deep(S, T):
    """It comes hot from the depth of the Earth. The rock cut open: far below an amber glow; from it water climbs through a crooked crack, orange, gold, green, into the little lake on top."""
    n, m = 170, 130
    v, c = [], []
    cx = lambda z: .42 * math.sin(1.25 * z) + .18 * math.sin(2.9 * z + 1)
    for j in range(m):
        z = lerp(1.6, -7.2, j / (m - 1))
        for i in range(n):
            x = lerp(-5.5, 5.5, i / (n - 1))
            f = K.fbm(x * .7, z * .7, 15, 4)
            d1 = math.hypot(x / 1.7, (z - .35) / .85) + .16 * f
            k = 1 - ease(seg(d1, .8, 1.05))
            if z < .1:
                k = max(k, 1 - ease(seg(abs(x - cx(z)) + .06 * f, .10, .22)))
            d3 = math.hypot((x - cx(-7)) / 4.2, (z + 7.6) / 1.7) + .12 * f
            k = max(k, 1 - ease(seg(d3, .85, 1.05)))
            v.append((x, .14 * f + 1.3 * k, z))
            c.append(U.strata(max(0, (1.6 - z) * 2.6 + 1.2 * f)) * (1 + .3 * f) * lerp(1, .5, k))
    o = K.mesh("cut", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .75, 1.2, 7), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    K.world((.03, .028, .016), 1)
    K.light("AREA", (-3, -6, 1.5), 420, (1, .82, .52), 2.2, (0, 0, -2.5)).visible_glossy = False
    LV = K.light("POINT", (cx(-7), .1, -6.6), 260, (1, .42, .08), .5)
    ws = []
    for i, (col, z0, z1) in enumerate((((1, .30, .03), -7.0, -5.0), ((1, .55, .08), -5.0, -2.8), ((.62, .72, .14), -2.8, -1.0), ((.16, .60, .28), -1.0, .10))):
        P = [(cx(lerp(z0, z1, k / 7)), .18, lerp(z0, z1, k / 7)) for k in range(8)]
        ws.append(K.tube("wst", P, .10, K.pbr("u_ws%d" % i, tuple(.6 * q for q in col), .12, coat=1., emit=col, es=.55), None))
    K.prim("uv_sphere", "wst", K.pbr("u_ws3", (.1, .36, .17), .12, coat=1., emit=(.16, .60, .28), es=.55), None, loc=(0, .55, .10), scale=(1.45, .55, .16), segments=70, ring_count=30)
    N_ = 90
    D_ = W.Dots(N_, (1, .86, .48), .8, "u_hot")
    r_ = np.random.default_rng(4).random((N_, 4))
    STM = U.Haze(5, ((-.8, .8), (.2, .6), (.35, .7)), 8, col=(.75, .82, .60), a=.2, r=(.3, .6))

    def anim(t, lt, u):
        STM.set(t)
        LV.data.energy = 260 * (1 + .12 * math.sin(6 * lt))
        f = (lt * .22 + r_[:, 0]) % 1
        z = -7.0 + 7.15 * f
        x = .42 * np.sin(1.25 * z) + .18 * np.sin(2.9 * z + 1) + .10 * (r_[:, 1] - .5)
        D_.set(np.column_stack([x, .04 + .05 * r_[:, 2], z]), .010 + .020 * r_[:, 3])
        k = ease(u)
        cam((lerp(-1.0, .5, k), lerp(-3.1, -3.7, u), lerp(-5.9, .3, k)), (lerp(-.3, 0, k), 0, lerp(-6.0, -.1, k)), 22, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_seasons(S, T):
    """And the cave is always warm, summer and winter. The cut hill: above, the field turns from gold to snow and back to gold, the small figure on it puts on a scarf, sweats, freezes; below, in the round room, Ziad in his jumper beside a thermometer that does not move by a hair."""
    K.world((.05, .055, .04), 1)
    n, m = 170, 90
    v, c = [], []
    for j in range(m):
        z = lerp(.0, -4.4, j / (m - 1))
        for i in range(n):
            x = lerp(-5.5, 5.5, i / (n - 1))
            f = K.fbm(x * .7, z * .8, 17, 4)
            d = math.hypot(x / 1.9, (z + 2.15) / 1.35) + .10 * f
            k = 1 - ease(seg(d, .86, 1.04))
            v.append((x, .12 * f + 1.7 * k * math.sqrt(max(0, 1 - .5 * d * d)), z))
            c.append(U.strata(max(0, -z * 4 + 1.2 * f)) * (1 + .3 * f) * lerp(1, .8, k))
    o = K.mesh("cut", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], U.vcol("u_cut", .75, 1.2, 7), None)
    U.paint(o, np.clip(np.array(c), .004, 1))
    H_.gradient((0, 30, -19), (110, 50), [(0, (.80, .66, .36)), (.38, (.80, .66, .36)), (.6, (.40, .58, .44)), (1, (.05, .30, .32))], 1.)
    gm = mat("u_ssn", (.40, .26, .075), .9, bump=1., bscale=8, col2=(.25, .16, .05), cscale=1.4)
    SNW = K.pbr("u_snw", (.84, .86, .76), .75, bump=.4, bscale=6, sss=.1)
    K.mesh("cug", [(-7, 0, .0), (7, 0, .0), (30, 30, .3), (-30, 30, .3)], [(0, 1, 2, 3)], gm, None, smooth=False)
    nx, ny = 90, 24
    SN = K.mesh("snw", [(lerp(-6, 6, i / (nx - 1)), lerp(-.12, 7, j / (ny - 1)), .10 + .05 * K.fbm(i * .11, j * .2, 3, 3) - (.09 if j == 0 else 0)) for j in range(ny) for i in range(nx)], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], SNW, None)
    q = random.Random(3)
    ST_ = [K.prim("cone", "stb", K.pbr("u_st0", (.66, .43, .11), .8), None, loc=(q.uniform(-5, 5), q.uniform(.05, 3), .09), radius1=.014, radius2=.004, depth=.22, vertices=6) for _ in range(220)]
    M_ = A.Man((.0, .55, .02), .0, (.42, .16, .04), hat="cap", beard=None, skin=(.60, .36, .22), pants=(.10, .12, .08))
    M_.E.scale = (.75,) * 3
    SC = K.prim("torus", "scf", K.pbr("u_scf", (.08, .34, .18), .85, bump=.4, bscale=40), M_.H, loc=(0, 0, -.02), major_radius=.15, minor_radius=.055, major_segments=40)
    FL = W.Dots(200, (.92, .94, .84), .3, "u_flk")
    r_ = np.random.default_rng(5).random((200, 4))
    z = U.ziad(mask=False)
    TH = L.Thermo((.80, .45, -3.25), .95)
    TH.set(.52)
    K.light("AREA", (-3, -5, 3), 420, (1, .84, .55), 1.8, (0, 0, -.6)).visible_glossy = False
    K.light("AREA", (.2, -1.1, -1.4), 34, (1, .74, .40), .5, (0, .6, -2.4)).visible_glossy = False
    K.light("POINT", (-1.1, .9, -2.9), 26, (.45, 1, .55), .3).visible_glossy = False

    def anim(t, lt, u):
        wi = ease(seg(u, .22, .36)) * (1 - ease(seg(u, .62, .76)))
        SN.location.z = -.22 + .22 * wi
        s = (t * .35 + r_[:, 0]) % 1
        FL.set(np.column_stack([-4 + 8 * r_[:, 1] + .3 * np.sin(3 * s + 6 * r_[:, 2]), -.2 + 3 * r_[:, 2], 3 * (1 - s)]), (.014 + .012 * r_[:, 3]) * (wi > .1) + 1e-6)
        SC.scale = (max(.001, wi),) * 3
        sh = wi * .02 * math.sin(60 * lt)
        M_.E.location.x = sh
        for s_ in (-1, 1):
            M_.arm(s_, (s_ * lerp(.40, .10, wi), -.25, lerp(1.55, 1.05, wi)))
        M_.look(0, .1, mouth=1 - wi)
        z.location, z.rotation_euler = (-.05, .70, -3.30), (0, 0, .15)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), None, 1, yaw=.10, pitch=.0, brows=.5, blink=lt - 1.2)
        cam((lerp(-.7, .55, ease(u)), lerp(-4.9, -5.3, u), lerp(-.7, -.95, u)), (0, .2, lerp(-.98, -1.05, u)), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_free(S, T):
    """Free heating! I shall raise the price! He lies with his cheek on a warm radiator of copper pipes that grows out of the pool; steam puffs; the price tag swings."""
    h = grotto(107, 1.15, pool=((1.1, 1.7), 1.3, .85))
    b = U.burghi(lamp=True)
    RD = K.empty("rad", (.38, .18, h(.4, .2)))
    for i in range(7):
        x = -.30 + .10 * i
        K.tube("rd", [(x, 0, .10), (x, 0, .45), (x, 0, .84)], .036, U.COPPER(), RD)
    for zz in (.12, .82):
        K.prim("cylinder", "rd", U.COPPER(), RD, loc=(0, 0, zz), rot=(0, PI / 2, 0), radius=.030, depth=.72, vertices=30)
    K.tube("rd", [(.36, 0, .12), (.55, .2, .10), (.70, .8, .15), (.72, 1.2, .02)], .028, U.COPPER(), RD)
    K.prim("torus", "rd", U.RUST(), RD, loc=(-.40, 0, .82), rot=(0, PI / 2, 0), major_radius=.060, minor_radius=.012, major_segments=40)
    TG = U.Tag(None, (0, 0, 0), 1.0)
    PF = [K.prim("uv_sphere", "pf", X.PUFF(.35, (.78, .80, .62)), None, segments=24, ring_count=14) for _ in range(8)]
    X.thin(*PF)
    U.key(.66, (0, .3, 1.0))

    def anim(t, lt, u):
        bu(T, t, lt, b, .02, .52, .10, z=h(0, .5), look=(.2 * math.sin(2 * lt), .3), wide=.55, brow=.8, tilt=.20 + .04 * math.sin(3 * lt), arms=(2.2, 1.75), blink=lt - .8)
        bpy.context.view_layer.update()
        TG.E.location = claw(-1) + Vector((-.02, -.05, .0))
        TG.E.rotation_euler = (0, .18 * math.sin(6 * lt), 0)
        TG.set(1)
        for i, o in enumerate(PF):
            f = (lt * .7 + i / 8) % 1
            o.location = (.02 + .05 * math.sin(i) - .1 * f, .16, h(.4, .2) + .85 + .7 * f)
            o.scale = (.02 + .10 * f * (1 - f ** 3),) * 3
        cam((lerp(-.50, .30, ease(u)), lerp(-1.60, -1.40, u), 1.15), (.05, .3, lerp(.98, 1.05, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def fins():
    """A pair of green rubber fins."""
    o = []
    for q in (-1, 1):
        e = K.empty("fin", (0, 0, 0))
        n = 14
        v = []
        for zz in (-.008, .008):
            for i in range(n):
                f = i / (n - 1)
                w = lerp(.055, .125, f ** .8)
                v += [(-w, -.05 - .42 * f, zz + .03 * f * f), (w, -.05 - .42 * f, zz + .03 * f * f)]
        k = 2 * n
        fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)] + [(k + 2 * i + 2, k + 2 * i + 3, k + 2 * i + 1, k + 2 * i) for i in range(n - 1)]
        gm = K.pbr("u_fin", (.04, .30, .13), .4, coat=.5)
        K.mesh("fn", v, fs, gm, e)
        K.prim("uv_sphere", "fn", gm, e, loc=(0, .06, .02), scale=(.062, .13, .055), segments=30, ring_count=18)
        for i in range(4):
            K.tube("fn", [(-.045 + .03 * i, -.10, .012), ((-.045 + .03 * i) * 2.0, -.44, .036)], .006, gm, e)
        o.append(e)
    return o


def s_fins(S, T):
    """And the rest of the house is under water. Take your fins. Ziad stands on the rim, hangs a pair of green fins round Burghi's neck; behind him the pool goes down and down into green light."""
    h = grotto(108, 1.05, pool=((.2, 1.9), 1.7, 1.1))
    z, b = U.ziad(), U.burghi(lamp=True)
    F_ = fins()
    U.key(.62, (0, .4, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .35, .60))
        z.location, z.rotation_euler = (-.52, .50, h(-.5, .5)), (0, 0, .60)
        P = Vector((lerp(-.12, .22, k), lerp(-.10, .06, k), lerp(1.12, 1.20, k)))
        zi(T, t, z, A.grip(z, P + Vector((-.05, .03, .04)), -.7, .6), None, 1, yaw=.40, pitch=.05, brows=.7, blink=lt - .6)
        bu(T, t, lt, b, .52, .45, -.35, z=h(.5, .4), look=(-.5, lerp(.1, -.4, k)), wide=.9 + .3 * k, brow=1, tilt=.05, arms=(1.4, 1.4), blink=lt - 1.3)
        for i, e in enumerate(F_):
            e.location = P + Vector((-.07 + .14 * i, -.02 * i, 0))
            e.rotation_euler = (PI / 2 + .1 * math.sin(4 * lt + i), .10 * (2 * i - 1) + .06 * math.sin(3 * lt), .1)
        cam((lerp(.40, -.15, ease(u)), lerp(-1.85, -1.60, u), 1.32), (0, .5, lerp(1.08, 1.12, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_rust(S, T):
    """I rust in water! He looks down at himself: on his shining belly brown freckles come out one after the other; he rubs at them; more come."""
    h = grotto(109, 1.1)
    b = U.burghi(lamp=True)
    SP_ = []
    q = random.Random(5)
    for i in range(16):
        a, e = q.uniform(-1.0, 1.0), q.uniform(-.7, .8)
        s = q.uniform(.018, .042)
        o = K.prim("uv_sphere", "rsp", U.RUST(), None, scale=(s, s * .8, .007), segments=20, ring_count=10)
        SP_.append((o, a, e, s))
    U.key(.66, (0, .3, 1.0))

    def anim(t, lt, u):
        sh = .02 * math.sin(32 * lt)
        bu(T, t, lt, b, .0 + sh, .42, .0, z=h(0, .4), look=(.2 * math.sin(6 * lt), -.9), wide=1.2, brow=1, tilt=.04, nod=.20, arms=(1.55 + .1 * math.sin(16 * lt), 1.55 - .1 * math.sin(16 * lt)), blink=lt - 1.4)
        c = Vector((sh, .42, h(0, .4) + .62))
        for i, (o, a, e, s) in enumerate(SP_):
            k = max(.001, ease(seg(u, .08 + .045 * i, .16 + .045 * i)))
            d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
            o.location = c + Vector((d.x * .272, d.y * .238, d.z * .272))
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            o.scale = (s * k, s * .8 * k, .007 * k)
        cam((lerp(.40, -.20, ease(u)), lerp(-1.45, -1.20, u), lerp(1.05, .98, u)), (0, .3, lerp(.98, .92, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_yousaid(S, T):
    """You said that it is a swimming pool. Ziad, mask and helmet on, very calm; one finger points to the water."""
    h = grotto(110, 1.1)
    z = U.ziad(mask=True)
    U.key(.66, (0, .3, 1.3))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.05, .45, h(0, .45)), (0, 0, .15)
        k = ease(seg(u, .2, .4))
        zi(T, t, z, (lerp(.24, .52, k), -.20, lerp(.9, 1.12, k), .1, .2), None, 1, yaw=.12, pitch=.03, brows=.35, lids=.25, tilt=-.07, blink=lt - .5)
        cam((lerp(-.28, .12, ease(u)), lerp(-1.20, -1.0, u), 1.44), (.06, .3, 1.36), 22, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_splash(S, T):
    """Splash! From below: the silver skin breaks; Burghi comes down in a tower of bubbles, rump first; everything becomes quiet."""
    h = U.below(111, 1.2)
    b = U.burghi(lamp=False)
    BW = U.Bowl(.44)
    HD = bpy.data.objects["b_head"]
    bpy.data.objects["bhat"].scale = (.001,) * 3
    BB = U.Bubbles(110, 3, (.012, .055), 1.7)

    def anim(t, lt, u):
        k = 1 - math.exp(-3.4 * u)
        z_ = lerp(2.6, .55, k)
        bu(T, t, lt, b, .1 * math.sin(2 * lt), .9, .2 * math.sin(1.5 * lt), z=z_, look=(.4 * math.sin(3 * lt), .6 * (1 - u)), wide=1.2, brow=1, tilt=.18 * math.sin(2.4 * lt), arms=(2.75 - .6 * u, 2.75 - .6 * u), blink=9)
        bpy.context.view_layer.update()
        p = HD.matrix_world @ Vector((0, .0, .20))
        BW.set(p, (.2, 1.6, 3.2))
        BB.set(t, [(x, .9 + y, z_ + .2) for x, y in ((-.3, 0), (.3, .1), (0, -.25), (.1, .3), (-.15, .2))], lerp(1.2, .5, u), .9, .26)
        cam((lerp(-1.1, .1, ease(u)), lerp(-1.5, -1.7, u), lerp(.45, 1.0, u)), (0, .9, lerp(1.9, 1.15, ease(u))), 20, roll=lerp(-.18, .05, u))
        return {}
    return anim


def s_saw(S, T):
    """I saw something swimming... and it has a pipe in its back! Burghi under his glass bowl, eyes to the left, to the right; behind his back a flat pale shape glides from one side to the other."""
    h = U.below(112, 1.25)
    b = U.burghi(lamp=False)
    bpy.data.objects["bhat"].scale = (.001,) * 3
    BW = U.Bowl(.44)
    HD = bpy.data.objects["b_head"]
    NP = U.Nepa(s=.85)
    BB = U.Bubbles(26, 4, (.010, .030), 1.4)

    def anim(t, lt, u):
        b_z = .28 + .05 * math.sin(1.6 * lt)
        x = lerp(-2.3, 2.2, u)
        bu(T, t, lt, b, .0, .45, .0, z=b_z, look=(-.8 if (lt % 1.6) < .8 else .8, .05), wide=1.2, brow=1, tilt=.06 * math.sin(2 * lt), arms=(1.9 + .3 * math.sin(2.2 * lt), 1.9 - .3 * math.sin(2.2 * lt)), blink=lt - 1.9)
        bpy.context.view_layer.update()
        p = HD.matrix_world @ Vector((0, 0, .20))
        BW.set(p, (.3, 1.4, 3.2))
        NP.E.location = (x, 1.55, 1.55 + .12 * math.sin(2 * lt))
        NP.E.rotation_euler = (.55, .18 * math.sin(3 * lt), PI / 2 + .12 * math.sin(2 * lt))
        NP.set(t, swim=9 * lt)
        BB.set(t, [(p.x + .30, .35, p.z + .25)], 1., .5, .06)
        cam((lerp(.45, -.35, ease(u)), lerp(-1.75, -1.50, u), lerp(1.25, 1.38, u)), (0, .5, lerp(1.22, 1.30, u)), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_nepa(S, T):
    """A water scorpion. The lens swims beside it: flat as a leaf, pale as candle wax, two folded arms, a smooth face without eyes."""
    h = U.below(113, 1.35)
    NP = U.Nepa(s=1.25)
    BB = U.Bubbles(24, 5, (.006, .018), 1.8)

    def anim(t, lt, u):
        NP.E.location = (lerp(.55, -.12, u), .35, 1.05 + .05 * math.sin(2 * lt))
        NP.E.rotation_euler = (.50 + .06 * math.sin(2 * lt), .16 * math.sin(2.4 * lt), lerp(-1.25, -.35, ease(u)))
        NP.set(t, swim=6 * lt, grab=.4 + .3 * math.sin(2 * lt))
        BB.set(t, [(-.9, 1.4, .1), (1.2, 1.8, .1)], 1., .4, .05)
        cam((lerp(-.75, .35, ease(u)), lerp(-1.35, -1.05, u), lerp(1.45, 1.25, u)), (lerp(.15, -.08, u), .3, 1.02), 23, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_knows(S, T):
    """It does not see you, but it knows that you are here. Rings run through the water from Burghi's trembling hands; where they reach the long arms, these lift, and turn exactly to him."""
    h = U.below(114, 1.25)
    b = U.burghi(lamp=False)
    bpy.data.objects["bhat"].scale = (.001,) * 3
    BW = U.Bowl(.44)
    HD = bpy.data.objects["b_head"]
    NP = U.Nepa(s=.95)
    RM = K.pbr("u_wav", (.70, .95, .60), .1, emit=(.6, 1, .5), es=.35, alpha=.30)
    RS = [K.prim("torus", "wav", RM, None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.008, major_segments=80) for _ in range(5)]
    X.thin(*RS)

    def anim(t, lt, u):
        sh = .014 * math.sin(44 * lt)
        bu(T, t, lt, b, .62 + sh, .55, -.65, z=.28, look=(-.75, .0), wide=1.25, brow=1, tilt=-.05, arms=(1.8 + 3 * sh, 1.5 - 3 * sh), blink=9)
        bpy.context.view_layer.update()
        BW.set(HD.matrix_world @ Vector((0, 0, .20)), (.8, 1.6, 3.2))
        a = claw(-1)
        k = ease(seg(u, .35, .62))
        NP.E.location = (lerp(-1.0, -.72, u), .40, 1.15 + .03 * math.sin(2 * lt))
        NP.E.rotation_euler = (.30, 0, lerp(.1, 1.25, k))
        NP.set(t, swim=2.2 * lt, grab=k)
        for i, o in enumerate(RS):
            f = (lt * .75 + i / 5) % 1
            o.location = (a.x - .10 - 1.25 * f, a.y, a.z)
            s = .05 + .42 * f
            o.scale = (s, s, max(.001, 1 - f))
        cam((lerp(.35, -.25, ease(u)), lerp(-1.75, -1.55, u), lerp(1.1, 1.35, u)), (-.05, .45, 1.08), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_pipe(S, T):
    """And that pipe? Burghi's eyes climb along a thin tube, higher, higher, to the silver skin above, where its end just looks out."""
    h = U.below(115, 1.35, top=2.3)
    NP = U.Nepa(s=1.0)
    b = U.burghi(lamp=False)
    bpy.data.objects["bhat"].scale = (.001,) * 3
    BW = U.Bowl(.44)
    HD = bpy.data.objects["b_head"]

    def anim(t, lt, u):
        NP.E.location = (-.35, .55, lerp(1.24, 1.20, u))
        NP.E.rotation_euler = (PI / 2 - .22, .06 * math.sin(2 * lt), .35)
        NP.set(t, swim=1.5 * lt, grab=.2)
        k = ease(seg(u, .1, .7))
        bu(T, t, lt, b, .55, .75, -.45, z=.18, look=(-.5, lerp(-.3, .95, k)), wide=1., brow=1, tilt=-.08, arms=(1.8, 1.6), blink=lt - 1.2)
        bpy.context.view_layer.update()
        BW.set(HD.matrix_world @ Vector((0, 0, .20)), (.9, 1.6, 3.2))
        cam((lerp(-.95, -.15, ease(u)), lerp(-1.25, -1.45, u), lerp(.95, 1.15, u)), (lerp(-.25, .02, u), .6, lerp(1.0, 1.65, k)), 20, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_diver(S, T):
    """It breathes through it, like a diver of old! Side by side they walk over the ground: the water scorpion with its pipe, and a small diver of a hundred years ago in a copper helmet with a hose; in step."""
    h = U.below(116, 1.35, top=2.6, clear=1.0)
    M_ = A.Man((.62, .55, h(.6, .5)), .0, (.50, .36, .14), hat=None, beard=None, skin=(.60, .36, .22), pants=(.44, .32, .13))
    HE = K.empty("dhl", (0, 0, .15), M_.H)
    K.prim("uv_sphere", "dh", U.COPPER(), HE, radius=.235, segments=60, ring_count=40)
    for a, r in ((0, .105), (1.45, .075), (-1.45, .075)):
        d = Vector((math.sin(a), -math.cos(a), .05))
        for mt, rr, nm in ((U.BRASS(), r, "torus"),):
            K.prim("torus", "dh", mt, HE, loc=tuple(d * .222), rot=(PI / 2, 0, a), major_radius=rr, minor_radius=.018, major_segments=50)
        K.prim("cylinder", "dh", K.pbr("u_prt", (.62, .70, .36), .05, coat=1., emit=(.8, .9, .4), es=.25), HE, loc=tuple(d * .218), rot=(PI / 2, 0, a), radius=r, depth=.012, vertices=50)
    V.lathe("dh", [(.17, -.21), (.27, -.27), (.29, -.33), (.25, -.36), (.0, -.36)], U.COPPER(), HE, n=60)
    HS = K.tube("hos", [(0, 0, 0)] * 6, .024, K.pbr("u_rub", (.035, .030, .018), .55, coat=.3, bump=.2, bscale=30), None)
    NP = U.Nepa(s=1.15)
    BB = U.Bubbles(40, 6, (.010, .030), 1.2)

    def anim(t, lt, u):
        ph = 4.2 * lt
        M_.walk(ph, .8)
        M_.E.location = (.55, lerp(.95, .35, u), h(.5, .5) + .04 * abs(math.sin(ph)))
        M_.E.rotation_euler = (.0, .07 * math.sin(ph), .05)
        for s in (-1, 1):
            M_.arm(s, (s * .42, -.12 + .10 * math.sin(ph + s), .82))
        bpy.context.view_layer.update()
        p = HE.matrix_world.translation + Vector((0, .14, .18))
        A.pts(HS, [tuple(p.lerp(Vector((.85, 1.4, 2.9)), i / 5) + Vector((.06 * math.sin(2 * i + 2 * lt), 0, 0))) for i in range(6)])
        NP.E.location = (-.55, lerp(.95, .35, u), 1.36 + .05 * abs(math.sin(ph)))
        NP.E.rotation_euler = (PI / 2 - .30, .10 * math.sin(ph), .15)
        NP.set(t, swim=ph, grab=.3 + .2 * math.sin(ph))
        BB.set(t, [tuple(p), (-.5, .9, 2.0)], 1., .5, .06)
        cam((lerp(-.85, .45, ease(u)), lerp(-2.0, -2.25, u), lerp(1.0, 1.35, u)), (0, .5, lerp(1.22, 1.32, u)), 20, roll=lerp(-.07, .06, u))
        return {}
    return anim
