"""FILM 35, scene 4: the first cry.

Lines: 0 Z we are back in the field; look closely | 1 B I see the ground swell! like a cake in the oven! | 2 Z it became higher than a man, then a long whistle came out of it | 3 B what is this smell?! who ate a rotten egg?! | 4 Z this is sulphur; it came from the belly of the earth | 5 B Ziad! these trees burn by themselves! | 6 Z Dionisio got on his horse, and did not find his wife or his son | 7 B please... tell me that they are well! | 8 Z he reached the village... and found them all alive | 9 B thank God! so... this little one was left alone in the field! | 10 Z no, Burghi. no. | 11 B I shall be his father!"""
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
    import milpa as M
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "Scientific American"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_again)), dict(t0=w(1) - .3, f=live(s_cake)), dict(t0=w(2) - .3, f=live(s_whistle)), dict(t0=w(3) - .3, f=live(s_smell)),
            dict(t0=w(4) - .3, f=live(s_sulphur)), dict(t0=w(5) - .3, f=live(s_trees)), dict(t0=w(6) - .4, f=live(s_horse)), dict(t0=w(7) - .3, f=live(s_please)),
            dict(t0=w(8) - .3, f=live(s_alive)), dict(t0=w(9) - .3, f=live(s_alone)), dict(t0=w(10) - .3, f=live(s_no)), dict(t0=w(11) - .3, f=live(s_father))]


CR = [(-.75, 1.35), (-.25, 1.75), (.10, 2.30), (.02, 3.1), (.25, 4.0), (.10, 5.2)]


def lights(k=1.):
    K.light("AREA", (2.8, 6.5, 3.4), 300 * k, (1, .56, .18), 1.4, (0, 2.4, .6)).visible_glossy = False
    K.light("AREA", (-1.8, -1.6, 2.4), 70 * k, (1, .82, .52), .8, (0, 2.2, .8)).visible_glossy = False


def corn(x0=-4., x1=4., y=5.0, n=22, h=1.7, hole=None):
    G_ = []
    for i in range(n):
        x = lerp(x0, x1, i / (n - 1)) + .1 * math.sin(5 * i)
        if not (hole and abs(x - hole[0]) < hole[1]):
            G_.append(M.maize((x, y + .5 * math.sin(3 * i), 0), h + .2 * math.sin(i), i))
    return G_


class Dome:
    """The swelling: a dome of earth with a star of cracks. set(t, h, r, g)."""

    def __init__(self, c=(0, 2.8), seed=4):
        self.c, n = c, 110
        self.a, self.q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 60))
        x, y = self.q * np.cos(self.a), self.q * np.sin(self.a)
        self.nz = CO.noise(2.5 * x + seed, 2.5 * y, seed)
        st = np.abs(((self.a * 7 / (2 * PI) + .12 * CO.noise(6 * x, 6 * y, 2)) % 1) - .5) * 2
        self.st = np.exp(-((1 - st) * self.q * 9) ** 2) * np.clip((.80 - self.q) * 5, 0, 1)
        self.o = K.mesh("dom", np.zeros((n * 60, 3)), OK.grid(n, 60), M.ERDE())
        self.g = K.mesh("dog", np.zeros((n * 60, 3)), OK.grid(n, 60), glow("w_dmg", (1, .11, .004), .8))

    def set(self, t, h, r, g=1., w=0.):
        z = h * (1 - self.q ** 2.4) ** .9 * (1 + .07 * self.nz) * (1 + w * np.sin(9 * t - 5 * self.q) * .04)
        x, y = self.c[0] + r * self.q * np.cos(self.a), self.c[1] + r * self.q * np.sin(self.a)
        rm = .30 * self.q ** 16
        A.put(self.o, np.stack([x, y, z - .10 * g * self.st - .02 - rm], -1).reshape(-1, 3))
        A.put(self.g, np.stack([x, y, z - .055 * g - .02 - (1 - g) * .2 - 1.5 * rm], -1).reshape(-1, 3))


def s_again(S, T):
    """Back in the field, later light: the small fire has gone out by itself; the farmer's hat lies on a stone; along the crack every little stone starts to roll... away from it."""
    PL = M.field(.85, "aft35", 5, 1.35)
    lights()
    C = M.Crack(CR, .07, es=1.)
    fr = M.fire((-.75, 2.9, 0), .7)
    SM = M.smoke(12, 6, (.30, .24, .16))
    r = np.random.default_rng(6).random((60, 4))
    PB = [K.prim("ico_sphere", "pbl", (M.ERDE(), M.CREAM(), U.TERRA())[i % 3], None, loc=(0, 0, 0), scale=(.016 + .030 * r[i, 0],) * 3, subdivisions=2) for i in range(60)]
    z = M.ziad((1.0, 3.0, 0), -.5)

    def anim(t, lt, u):
        for e, p in PL:
            e.rotation_euler.x = .02 * math.sin(1.7 * t + 9 * p)
        C.set(1, 1 + .1 * math.sin(6 * t))
        fr(t, .35 * (1 - seg(u, .1, .4)))
        SM(t, (-.75, 2.9, .2), .5, 1.8, .3, .2, .22)
        k = ease(seg(u, .35, 1.))
        for i, o in enumerate(PB):
            j = int(r[i, 1] * 5.999) % 6
            s = -1 if i % 2 else 1
            d = .10 + .25 * r[i, 2] + (.55 + .3 * r[i, 3]) * k
            o.location = (CR[j][0] + s * d, CR[j][1] + .5 * (r[i, 3] - .5), .04)
            o.rotation_euler = (0, s * d * 14, r[i, 0] * 6)
        zi(T, t, z, (.20, -.42, 1.02, .1, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.45, pitch=.32, brows=.5, lean=.12, blink=lt - .9)
        dolly(u, (-1.05, -.55, .75), (-.35, -.35, .95), (.15, 2.7, .45), (.20, 2.7, .55), 22, (-.05, .05))
        return {}
    return anim


def s_cake(S, T):
    """The ground swells like a cake: between the furrows a round belly rises, its skin splits into a star; Burghi kneels... stands before it with two oven gloves, opens the arms wider and wider with it."""
    M.ground("aft35", .9, furrow=.05)
    lights()
    corn(y=6.)
    D_ = Dome((-.20, 3.0))
    b = M.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .05, .95))
        D_.set(t, .06 + .74 * k, .7 + .55 * k, seg(u, .25, .7), 1)
        bu(T, t, lt, b, 1.05 + .15 * k, 2.35, -.60, z=.03, look=(-.55, -.35 + .25 * k), wide=1.2 + .2 * k, brow=.8, tilt=-.06, arms=(1.3 + .9 * k, 1.3 + .9 * k), blink=lt - 1.3)
        dolly(u, (-.95, -.75, .85), (.05, -.95, 1.00), (.15, 2.8, .50), (.25, 2.8, .62), 22, (-.05, .05))
        return {}
    return anim


def s_whistle(S, T):
    """Higher than a man, then a whistle: the belly of earth beside the farmer, who shrinks into the shoulders; at the top it splits: a white jet shoots up with a scream; hats, leaves, crows fly."""
    M.ground("aft35", .85, furrow=.05)
    lights()
    G_ = corn(y=6.5)
    D_ = Dome((-.35, 3.6))
    f = M.farmer((1.35, 2.9, 0), -.6)
    J = W.Dots(700, (.92, .84, .66), .35, "jet")
    r = np.random.default_rng(3).random((700, 5))
    CW = [M.crow(None, (0, 0, -9), 0, 1.) for _ in range(4)]

    def anim(t, lt, u):
        k = ease(seg(u, 0, .42))
        j = seg(u, .44, .50)
        D_.set(t, .75 + 1.10 * k + .03 * j * math.sin(50 * t), 1.25 + .15 * k, 1., 1)
        q = (r[:, 0] + 2.0 * t) % 1
        w = .05 + .55 * q ** 1.4
        a = 2 * PI * r[:, 1]
        J.set(np.stack([-.35 + w * np.cos(a) * r[:, 2], 3.6 + w * np.sin(a) * r[:, 2], 1.80 + 4.2 * q ** .8], -1), j * (.010 + .055 * q * r[:, 3]) * (1 - q ** 4))
        for i, e in enumerate(G_):
            e.rotation_euler.y = .04 * math.sin(2 * t + i) + .35 * j * (1 if e.location.x > -.35 else -1) * math.exp(-.3 * abs(e.location.x)) * (1 + .2 * math.sin(20 * t + i))
        for i, (e, h) in enumerate(CW):
            v = seg(u, .46 + .02 * i, 1.)
            e.location = (-2.2 + .9 * i + 1.5 * v * (i - 1.2), 5.5 - 2 * v, 1.9 + 2.2 * v) if v > 0 else (-2.2 + 1.3 * i, 6.3, 1.75)
            e.rotation_euler = (.5 * math.sin(30 * t + i) * (v > 0), .8 * math.sin(24 * t + i) * (v > 0), i)
        sx, sz = M.shock(t, .015 * j)
        f.pose(t, look=(-.4, .35), nod=-.10, lean=-.15 * j, wide=.5 + .6 * j, brow=.8, a=(.30 - .05 * j, -.26, lerp(.9, 1.42, j)), b=(-.30 + .05 * j, -.26, lerp(.9, 1.42, j)), blink=lt - .8)
        f.R.location.x = 1.35 + .25 * j
        f.hat.location.z = .335 + .25 * j * abs(math.sin(4 * t))
        dolly(u, (.85 + sx, -1.0, .75), (.35 + sx, -1.9, .95 + sz), (.25, 3.4, 1.0), (.20, 3.4, 1.65 + sz), 22, (.05, -.06))
        return {}
    return anim


def cloud_(n=46, seed=3, col=(.42, .40, .045)):
    return M.smoke(n, seed, col)


def s_smell(S, T):
    """Who ate a rotten egg?! a yellow green cloud creeps round Burghi's face; the leaf on the hat wilts; he pinches the air where a nose would be, looks accusingly at the maize, at Ziad's side, at us."""
    M.ground("aft35", .9, furrow=.05)
    lights()
    corn(y=4.8)
    b = M.burghi()
    SM = cloud_()
    S2 = cloud_(34, 6)
    hat = bpy.data.objects["stw"]
    lf = [o for o in hat.children if o.name.startswith("stl")]

    def anim(t, lt, u):
        k = ease(seg(u, 0, .35))
        SM(t, (-1.4 + .7 * k, 2.3, .05), .9, 1.6, 1.2, .22, .19)
        S2(t, (1.4 - .7 * k, 2.4, .05), .9, 1.5, 1.2, .20, .19)
        for o in lf:
            o.rotation_euler = (0, .9 * k, 0)
        y = (.7 * seg(u, .30, .36) - 1.4 * seg(u, .52, .58) + .7 * seg(u, .74, .80))
        bu(T, t, lt, b, 0, 2.0, .35 * y, z=.03, look=(.75 * y, -.05), wide=lerp(1.2, .75, seg(u, .3, .4)), brow=lerp(.6, -.8, seg(u, .3, .4)), tilt=.10 * math.sin(2.2 * t), nod=-.05, arms=(2.75, 1.2 + .8 * abs(y)), blink=lt - .6)
        dolly(u, (.45, -.60, 1.0), (-.15, -.35, 1.15), (.0, 2.0, .98), (.0, 2.0, 1.02), 22, (.05, -.05))
        return {}
    return anim


def s_sulphur(S, T):
    """Sulphur from the belly of the earth: a hot small vent between stones; yellow needles grow round it like a flower, gold in the low light; Ziad, the scarf over the nose, lifts one with long tongs."""
    M.ground("aft35", .8, pits=((-.45, 2.0, .20, .5),))
    lights(1.1)
    SM = cloud_(16, 5, (.50, .46, .20))
    su = K.pbr("w_slf", (.86, .60, .020), .25, sss=.3, coat=.8, emit=(1, .62, .02), es=.10)
    r = random.Random(5)
    ND = []
    for i in range(120):
        a, d = r.uniform(0, 2 * PI), .19 + .28 * r.random() ** 1.6
        o = K.prim("cone", "ndl", su, None, loc=(-.45 + d * math.cos(a), 2.0 + d * math.sin(a), .02), rot=(r.uniform(-.5, .5) - .5 * math.sin(a), r.uniform(-.5, .5) + .5 * math.cos(a), 0), radius1=.014, radius2=.002, depth=1., vertices=6)
        ND.append((o, r.uniform(.07, .20) * (1.3 - d), r.random()))
    z = M.ziad((.45, 2.55, 0), -.35)
    V.scarf(None, 1.46, .125, (.80, .46, .06), "mask", 1.).location = (.44, 2.50, .04)
    tg = K.empty("tng", (0, 0, 0))
    for q in (-1, 1):
        K.tube("tng", [(0, 0, 0), (q * .02, 0, -.35), (q * .008, 0, -.62)], .009, M.IRON(), tg)
    cr = K.prim("cone", "nd2", su, tg, loc=(0, 0, -.68), rot=(0, .4, 0), radius1=.030, radius2=.004, depth=.16, vertices=6)     # noqa: F841

    def anim(t, lt, u):
        for o, h, p in ND:
            k = ease(seg(u, .02 + .4 * p, .35 + .5 * p))
            o.scale = (1, 1, h * k + .001)
        SM(t, (-.45, 2.0, -.05), .6, 1.2, .35, .35, .18)
        k = ease(seg(u, .45, .62))
        zi(T, t, z, RL, (lerp(-.34, -.22, k), -.48, lerp(.92, 1.22, k), .1, .3), 1, yaw=-.30 * (1 - .4 * k), pitch=lerp(.32, .05, k), lean=.10 * (1 - k), brows=.4, blink=lt - 1.)
        tg.location, tg.rotation_euler = (lerp(.02, .10, k), lerp(2.02, 1.98, k), lerp(.88, 1.24, k)), (.2, lerp(.55, .75, k), 0)
        dolly(u, (-1.05, -.55, .75), (-.25, -.65, 1.00), (-.05, 2.2, .72), (.10, 2.3, .95), 22, (-.07, .05))
        return {}
    return anim


def s_trees(S, T):
    """The trees burn by themselves: a line of pines at the edge of the field; nobody near; a dry crackle, one tip smokes, burns; the next; the next: like candles that are lit by an invisible hand."""
    M.ground("aft35", .55)
    lights(.6)
    r = random.Random(2)
    gr = K.pbr("w_pin", (.025, .115, .050), .85, bump=.5, bscale=30, col2=(.045, .17, .06), cscale=5)
    TR = []
    for i in range(6):
        x, y, h = -2.6 + 1.05 * i, 5.0 + .8 * (i % 2), 2.7 + .5 * r.random()
        K.tube("ptr", [(x, y, 0), (x, y, h * .6)], .09, O.WOOD(0), None, [1.2, .7])
        for j in range(6):
            q = j / 5
            K.prim("cone", "pcn", gr, None, loc=(x, y, h * (.28 + .13 * j)), radius1=.72 * (1 - .75 * q), radius2=.05, depth=h * .24, vertices=22)
        TR.append(((x, y, h), [M.fire((x + .32 * (k_ - 1), y - .45, h * (.30 + .24 * k_)), 1.3 - .2 * k_, 7, 60, False) for k_ in range(3)]))
    b = M.burghi()
    D = W.Dots(300, (1, .30, .03), 3., "spk")
    q0 = np.random.default_rng(3).random((300, 4))

    def anim(t, lt, u):
        n = u * 7.5 - .5
        for i, (p, F) in enumerate(TR):
            for j, f in enumerate(F):
                k = ease(max(0, min(1, (n - i - .25 * (2 - j)) * 1.4)))
                f(t + i, k)
        q = (q0[:, 0] + .5 * t) % 1
        on = q0[:, 1] * 6 < n
        D.set(np.stack([-2.6 + 1.05 * np.floor(q0[:, 1] * 6) + .7 * (q0[:, 2] - .5) + .4 * q, 4.8 + .5 * q0[:, 3], 1. + 3.2 * q], -1), .013 * q0[:, 3] * on * (1 - q))
        w = math.sin(10 * t)
        bu(T, t, lt, b, .55, 2.2, .5, z=.03, look=(-.35 + .7 * u, .35), wide=1.45, brow=1., tilt=.05 * w, arms=(2.2 + .3 * w, 2.2 - .3 * w), blink=9)
        dolly(u, (-.55, -1.2, 1.0), (.25, -1.0, .80), (.05, 4, 1.25), (.15, 4, 1.35), 21, (-.05, .05))
        return {}
    return anim


HM = (.24, .10, .040)


def s_horse(S, T):
    """On the horse: a gallop along the burning edge, mane and shirt in the wind, sparks go by; the farmer turns round in the saddle, calls names; behind, a column of smoke stands in the last light."""
    M.ground("aft35", .55)
    K.light("AREA", (-4.5, 5., 2.4), 420, (1, .42, .10), 1.8, (0, 2.6, 1.2)).visible_glossy = False
    K.light("AREA", (1.6, -1.6, 2.4), 60, (.70, 1, .82), .9, (0, 2.6, 1.2)).visible_glossy = False
    h = Z.horse((0, 0, 0), 0, 1.02, K.pbr("w_hrs", HM, .55, bump=.3, bscale=40, coat=.3, col2=(.15, .060, .024), cscale=3))
    h.rotation_euler.z = PI
    f = M.farmer((0, 0, 0), PI / 2 + .2, .86)
    G_ = [M.maize((0, 4.6 + .3 * (i % 3), 0), 1.8, i) for i in range(16)]
    SM = M.smoke(50, 3, (.10, .078, .060))
    D = W.Dots(260, (1, .30, .03), 3., "spk")
    r = np.random.default_rng(3).random((260, 4))
    D2 = W.Dots(200, (.50, .33, .18), .15, "dst")
    r2 = np.random.default_rng(4).random((200, 4))

    def anim(t, lt, u):
        g = 2 * PI * 2.1 * t
        x = -.35 + .5 * u
        z = .10 * abs(math.sin(g / 2))
        h.location, h.rotation_euler = (x, 2.7, z), (0, .09 * math.sin(g), PI)
        f.R.location = (x - .10, 2.70, .62 + z)
        c = math.sin(2.2 * t)
        f.pose(t, look=(.4 * c, .1), yaw=-.75 * c, nod=.0, lean=.12, wide=.7, brow=.9, a=(.30, -.42, .92), b=(-.52, -.10, .70), blink=9)
        f.hat.rotation_euler.x = -.25
        for i, e in enumerate(G_):
            e.location.x = 5 - (i * .66 + 5.5 * t) % 10.5
        SM(t, (-3.6, 11, 0), 2.6, 6.5, 1.4, .10, 1.0)
        q = (r[:, 0] + .8 * t) % 1
        D.set(np.stack([4 - 8 * q, 1.4 + 3 * r[:, 1], .3 + 2.4 * r[:, 2] + .2 * np.sin(6 * t + 9 * r[:, 3])], -1), .010 * r[:, 3])
        q = (r2[:, 0] + 1.7 * t) % 1
        D2.set(np.stack([x - .4 - 2.4 * q, 2.7 + .4 * (r2[:, 1] - .5), .04 + .6 * r2[:, 2] * q], -1), .05 * r2[:, 3] * (1 - q))
        dolly(u, (.95, -1.2, .75), (.15, -1.35, 1.25), (.05, 2.7, 1.12), (-.05, 2.7, 1.25), 22, (.06, -.06))
        return {}
    return anim


def s_please(S, T):
    """Please... tell me that they are well: Burghi alone in falling ash, the hat in both claws before the belly, small, brows up; one flake lands on the glass of the eye; he does not wipe it."""
    M.ground("nit35", .8, M.ASCHE())
    K.light("AREA", (2.4, 5.0, 2.2), 180, (1, .42, .10), 1.2, (0, 2, .8)).visible_glossy = False
    K.light("AREA", (-1.6, -1.2, 2.0), 50, (.70, 1, .84), .9, (0, 2, .9)).visible_glossy = False
    b = M.burghi(hat=False)
    h = M.straw(None, 1.15, K.pbr("w_bnd", (.020, .20, .10), .7))
    D = W.Dots(260, (.46, .42, .34), .25, "ash")
    r = np.random.default_rng(3).random((260, 4))

    def anim(t, lt, u):
        q = (r[:, 0] + .10 * t) % 1
        D.set(np.stack([4 * (r[:, 1] - .5) + .15 * np.sin(2 * t + 9 * r[:, 3]), .6 + 4 * r[:, 2], 2.8 * (1 - q)], -1), .006 + .010 * r[:, 3])
        bu(T, t, lt, b, 0, 2.0, -.06, z=.0, look=(.0, .25), wide=1.05, brow=.98, nod=-.02, tilt=.12 + .02 * math.sin(2 * t), arms=(1.05, 1.05), blink=lt - 1.4)
        h.location, h.rotation_euler = (0, 1.60, .58 + .006 * math.sin(9 * t)), (1.25, 0, .1)
        dolly(u, (-.30, -.50, 1.05), (.10, .05, 1.12), (.0, 2.0, .88), (.0, 2.0, 1.0), 22, (-.04, .03))
        return {}
    return anim


def s_alive(S, T):
    """All alive: the lane of the village at dusk, lamps in the windows; a door opens, light falls out; the boy runs, Paula runs; the farmer drops on the knees: three hats become one."""
    M.ground("nit35", 1.)
    M.house((-1.7, 4.4, 0), 1.05, .15, 0, 1.)
    M.house((2.2, 5.6, 0), 1., -.25, 1, 1.)
    M.house((-4.4, 6.5, 0), 1., .3, 2, .8)
    K.light("AREA", (-1.7, 3.6, 1.3), 90, (1, .60, .22), .7, (.2, 2.4, .6)).visible_glossy = False
    K.light("AREA", (2.2, -1., 2.2), 46, (.62, 1, .82), 1., (0, 2.4, .7)).visible_glossy = False
    lm, lf = M.lamp((.95, 2.15, 0), 1.1, 14)
    f, p, c = M.farmer((.30, 2.55, 0), -.6), M.paula((-1.6, 3.4, 0), .4), M.boy((-1.5, 3.2, 0), .5)
    h = Z.horse((2.0, 3.6, 0), 0, .92, K.pbr("w_hrs", HM, .55, bump=.3, bscale=40, coat=.3, col2=(.15, .060, .024), cscale=3))      # noqa: F841

    def anim(t, lt, u):
        lf(1, t)
        k, k2 = ease(seg(u, .05, .45)), ease(seg(u, .15, .55))
        hg = ease(seg(u, .45, .60))
        s = math.sin(16 * t)
        f.R.location.z = -.26 * ease(seg(u, .25, .42))
        c.R.location = (lerp(-1.5, .02, k), lerp(3.2, 2.32, k), .06 * abs(s) * (0 < k < 1))
        c.R.rotation_euler.z = lerp(.5, 1.1, k)
        p.R.location = (lerp(-1.6, -.18, k2), lerp(3.4, 2.72, k2), .04 * abs(s) * (0 < k2 < 1))
        p.R.rotation_euler.z = lerp(.4, 1.0, k2)
        f.pose(t, look=(-.3, -.1), yaw=-.35, nod=.16 * hg, tilt=.12 * hg, a=(lerp(.55, .20, hg), -.38, lerp(1.2, .95, hg)), b=(lerp(-.55, -.22, hg), -.42, lerp(1.2, .92, hg)), blink=lt - 2.2 if hg < 1 else 0.05)
        c.pose(t, look=(0, .2), nod=-.1, tilt=-.10 * hg, a=(lerp(.6, .26, hg), -.40, lerp(1.45, 1.15, hg)), b=(lerp(-.6, -.26, hg), -.40, lerp(1.45, 1.15, hg)), blink=lt - 1.)
        p.pose(t, look=(.1, -.1), nod=.12 * hg, tilt=-.12 * hg, a=(lerp(.5, .28, hg), -.42, 1.05), b=(lerp(-.4, -.16, hg), -.44, 1.05), blink=lt - 1.5)
        dolly(u, (1.05, -1.1, 1.25), (.15, -.35, 1.05), (.0, 3, .85), (.05, 2.6, .72), 22, (.05, -.04))
        return {}
    return anim


def s_alone(S, T):
    """Thank God! ...so the little one was left alone: Burghi throws the hat up; catches it; stops; turns the head slowly: far behind in the dark field a small red light breathes, all by itself."""
    M.ground("nit35", .9)
    M.key(.55)
    PL = corn(y=5.2, h=1.3, hole=(-1.05, .85))                                # noqa: F841
    cn = M.Cone((-1.6, 9.0, .0), 4, 90, 40, 90, 26, watt=60)
    b = M.burghi(hat=False)
    h = M.straw(None, 1.22, K.pbr("w_bnd", (.020, .20, .10), .7))

    def anim(t, lt, u):
        cn.set(t, .85, 1.0, .5 + .5 * math.sin(3 * t), smk=.7, sh=2.2, ss=.34, bs=1.4)
        j = seg(u, .04, .34)
        k = ease(seg(u, .55, .72))
        hz = 1.42 + 1.0 * math.sin(PI * j)
        bu(T, t, lt, b, .55, 2.1, lerp(-.1, .45, k), z=.03 + .06 * math.sin(PI * j), look=(lerp(0, -.9, k), lerp(.55 * math.sin(PI * j), .15, k)), wide=1.1 + .25 * k, brow=lerp(.4, .95, k), tilt=-.08 * k, arms=(lerp(2.6, 1.0, k), lerp(2.6, 1.0, k)), blink=lt - 2.4)
        h.location, h.rotation_euler = (.55, 2.12, hz), (6.28 * j - .14, .08, 0)
        dolly(u, (.95, -.75, 1.05), (.15, -.85, 1.15), (.25, 2.5, .95), (-.15, 3.2, .95), 22, (.05, -.05))
        return {}
    return anim


def s_no(S, T):
    """No, Burghi. No: Ziad's face, warm lamp light from below; the finger goes left, right; the head shakes with it; Burghi's hat brim comes into the picture from below, two begging eyes under it."""
    M.ground("nit35", .9)
    M.key(.8)
    corn(y=4.6, h=1.9)
    lm, lf = M.lamp((.55, 1.75, .55), 1.1, 10)
    box(O.WOOD(1), None, (.55, 1.75, .28), (.12, .12, .54))
    z = M.ziad((.05, 2.3, 0), -.05)
    b = M.burghi()

    def anim(t, lt, u):
        lf(1, t)
        s = math.sin(7 * t)
        zi(T, t, z, (.34 + .05 * s, -.44, 1.42, 1.2, .1), RR, 1, yaw=-.12 + .22 * s * (u < .8), pitch=.22, brows=.05, blink=lt - .8)
        k = ease(seg(u, .15, .5))
        bu(T, t, lt, b, -.52, 1.75, .55, z=-.75 + .55 * k, look=(.5, .75), wide=1.35, brow=.98, nod=-.20, tilt=.10, arms=(1.5, 1.5), blink=lt - 1.7)
        dolly(u, (.45, -.35, 1.45), (.10, -.10, 1.38), (-.05, 2.2, 1.28), (-.08, 2.2, 1.22), 22, (.05, -.04))
        return {}
    return anim


def s_father(S, T):
    """I shall be his father! low camera, a hero's picture: Burghi before the red glow, neckerchief in the wind, one claw on the heart, a rattle... a maize cob in the other like a sceptre; behind him the small vent coughs: paff."""
    M.ground("nit35", .9, M.ERDE())
    K.light("AREA", (.4, 5.4, 1.4), 150, (1, .36, .07), 1.2, (0, 2, 1.)).visible_glossy = False
    K.light("AREA", (-1.6, -1.2, 1.4), 56, (1, .84, .58), .9, (0, 2, .9)).visible_glossy = False
    corn(y=6.5, h=1.6, hole=(0, 1.3))
    cn = M.Cone((.0, 7.2, 0), 4, 110, 44, 160, 36, watt=120)
    b = M.burghi()
    er = K.empty("ear", (0, 0, 0))
    ball(U.SAFF(), er, (0, 0, .06), (.050, .050, .15))
    for i in range(4):
        ball(mat("w_mz1", (.12, .27, .045), .6), er, (.04 * math.cos(1.57 * i), .04 * math.sin(1.57 * i), -.05), (.024, .024, .12), (.2 * math.sin(1.57 * i), -.2 * math.cos(1.57 * i), 0))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .32))
        pf = math.exp(-5 * max(0, u - .70)) * (u > .70)
        cn.set(t, 1.0, 1.25, .5 + .5 * math.sin(3 * t) + .8 * pf, smk=.8 + .5 * pf, sh=3.4, ss=.40, bs=1.2)
        bu(T, t, lt, b, 0, 2.0, 0, z=.04 + .05 * k + .06 * pf, look=(.1, .45 - .4 * pf), wide=1.0 + .4 * pf, brow=lerp(.2, -.35, k) + .9 * pf, nod=-.10 * k, arms=(1.0, lerp(1.2, 2.75, k)), blink=lt - .7)
        er.location, er.rotation_euler = (lerp(.50, .44, k), 1.86, lerp(.65, 1.34, k)), (0, lerp(.6, .12, k), 0)
        dolly(u, (-.65, .05, .38), (.15, -.35, .50), (.02, 2.1, .92), (.04, 2.1, 1.0), 23, (-.07, .06))
        return {}
    return anim
