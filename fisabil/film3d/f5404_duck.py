"""FILM 54, scene 4: an angry duck

Lines: 0 B it is an angry duck, she says: give me back my bill! | 1 Z my lady duck, is your bill hard like wood? | 2 B she says: of course, try it on your head! | 3 Z but this one, his bill is soft like leather! | 4 B I touched it, it is soft, and he laughs! | 5 Z in it are forty thousand points that feel electricity! | 6 B electricity?! my lady, have you got electricity? | 7 Z she has none! so this bill is not hers! | 8 B she went off angry and took my hat!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    import club as CB
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import CANV, LAVA, MUST, PETR, clouds, stars
    from iceship import parcel
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import RED
    import skymeat as M3
    import tailor as M4
    from skymeat import Puff, cloud, doctor, meadow, postman, prof, tree
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, spool, stitches, thimble, threadriver, ziad
    import milky as Y0
    from atlas import coast, palm
    from lostprop import carton, crate, dbell, hammer, person
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from circus import DROP, GLASS, tophat
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(3, 3, "EarthSky"), (5, 5, "EarthSky")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_enter)), dict(t0=w(1) - .3, f=live(s_tap)), dict(t0=w(2) - .3, f=live(s_drum)), dict(t0=w(3) - .3, f=live(s_bend)),
            dict(t0=w(4) - .3, f=live(s_tickle)), dict(t0=w(5) - .3, f=live(s_points)), dict(t0=w(6) - .3, f=live(s_plug)), dict(t0=w(7) - .3, f=live(s_scale)),
            dict(t0=w(8) - .3, f=live(s_hatoff))]


def s_enter(S, T):
    """The door flies open, evening light; the duck marches in with stamping feet, her flat shadow is twice as tall as she; she jumps on the table, throws down a sheet with a drawing of a bill, and slaps a wing on it; Burghi hides behind the animal, who hides behind Burghi."""
    P.air("shop54", 1.7)
    shop(0, 8.6, 41)
    h = bench(.35, 5.5, 1.05, .55, .70, 6)
    hb(glow("h_dor", (1, .66, .28), .9), None, (-2.9, 7.72, 1.45), (.75, .02, 1.45), bevel=0)
    hb(O.WOOD(1), None, (-3.72, 7.7, 1.5), (.09, .30, 1.55), bevel=.02)
    hb(O.WOOD(1), None, (-2.08, 7.7, 1.5), (.09, .30, 1.55), bevel=.02)
    hb(O.WOOD(1), None, (-2.9, 7.7, 3.02), (.92, .32, .10), bevel=.02)
    LF = K.empty("lef", (-3.62, 7.58, 0))
    hb(O.WOOD(2), LF, (.72, 0, 1.45), (.72, .04, 1.42), bevel=.02)
    d = Duck()
    b, _ = burghi()
    p = Plat()
    PG = K.empty("pag", (0, 0, 0))
    hb(PAPER(), PG, (0, 0, 0), (.24, .18, .004), bevel=0)
    K.tube("pgi", [(-.10, .05, .006), (0, .08, .006), (.10, .05, .006), (.13, -.06, .006), (0, -.10, .006), (-.13, -.06, .006), (-.10, .05, .006)], .007, INK(), PG)
    PF = Puff(16, (.56, .44, .26), .5, 41)
    LI = K.light("POINT", (-2.6, 7.4, 1.6), 1, (1, .64, .28), .3)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        op = ease(seg(u, .0, .06))
        LF.rotation_euler = (0, 0, -1.9 * op + .08 * math.sin(20 * u * 5) * math.exp(-20 * u))
        LI.data.energy = 60 * op
        g = seg(u, .06, .48)
        j = seg(u, .50, .60)
        c = Vector((-2.8, 7.3, 0)).lerp(Vector((-.75, 5.2, 0)), g)
        rot = math.atan2(2.05, 2.7) if g < 1 else lerp(.65, .0, j)
        if j > 0:
            c = c.lerp(Vector((.15, 5.40, h)), ease(j)) + Vector((0, 0, .55 * math.sin(PI * j)))
        sl = seg(u, .66, .70)
        d.put(t, c, rot, 1.25, (.1, .1) if u < .6 else (.5, .3), .75, lt - 3.2, -1.1, jaw=(.5 + .5 * math.sin(17 * t)) * (u > .62), flap=.9 * (0 < j < 1) + .7 * (sl > 0) * (.5 + .5 * math.sin(11 * t)), step=11 * t if g < 1 else None, nod=.05 + .1 * math.sin(11 * t) * (g < 1), yaw=.45 * (u > .7))
        q = seg(u, .62, .67)
        PG.location = Vector((.15, 5.1, h + .75)).lerp(Vector((.25, 5.13, h + .015)), q) if q > 0 else (0, 0, -30)
        PG.rotation_euler = (1.2 * (1 - q), 0, .1)
        PF.put(seg(u, .665, .85), (.25, 5.1, h + .1), .4)
        sh = math.sin(30 * t) * .012 * (u > .06)
        bu(T, t, lt, b, 1.55 + sh, 6.15, -.45, z=.02, look=(-.8, -.1), wide=1.5, brow=1.0, tilt=.10 * math.sin(2 * t), arms=(1.5, 1.5), blink=lt - 2.7)
        p.put(t, (1.95 - sh, 5.55, 0), -.7, 1.15, (-.7, .5), 1.3, lt - 2.2, .9, bob=-.03, nod=-.1, tail=.5)
        dolly(ease(u), (.95, .75, 1.35), (-.15, 1.25, 1.35), (-.65, 6, 1.18), (.35, 6, 1.12), lerp(21, 26, ease(seg(u, .3, .8))), (-.05, .05))
        return {}
    return anim


def s_tap(S, T):
    """Ziad with a small hammer knocks on three things in a row, like a doctor: a plank, a pumpkin of felt, and, carefully, the duck's bill: a wooden sound, the shelf rings; she looks along the hammer at him."""
    P.air("shop54", 1.8)
    shop(1, 8.4, 42)
    h = bench(.1, 5.3, 1.7, .5, .74, 0)
    d = Duck()
    z = ziad()
    HM = hammer(None, .55)
    hb(O.WOOD(0), None, (-1.15, 5.25, h + .16), (.24, .05, .16), bevel=.01)
    cushion(None, (-.45, 5.28, h), 1.0, 3, 0)
    RG = [ring(K.pbr("h_rng", (.86, .66, .30), .3, alpha=.7), None, (0, 0, -30), 1., .05, (PI / 2, 0, 0)) for _ in range(3)]
    keylight(1.4, (0, 1.7, 1.8))
    X_ = (-1.15, -.45, .50)
    Z_ = (h + .30, h + .40, h + .90)

    def anim(t, lt, u):
        k = 0 if u < .24 else 1 if u < .46 else 2
        a = (.0, .24, .46)[k]
        q = seg(u, a, a + .22)
        prev = X_[max(0, k - 1)], Z_[max(0, k - 1)]
        x, zz = lerp(prev[0], X_[k], ease(min(1, q * 2.5))), lerp(prev[1], Z_[k], ease(min(1, q * 2.5)))
        hit = ((.13, .19), (.36, .42), (.62, .72))[k]
        s = min(abs(u - m) for m in hit)
        dn = max(0, 1 - s / .045)
        c = Vector((x + .02, 5.12, zz + .30 * (1 - dn) + .05))
        HM.location, HM.rotation_euler = c + Vector((.10, 0, .05)), (0, -.5 - .9 * (1 - dn) + .3, 0)
        for i, o in enumerate(RG):
            v = -1
            for m in (.13, .19, .36, .42, .62, .72):
                if u > m:
                    v = (u - m) * 7 - .15 * i
            o.location = (x - .06, 5.05, zz) if 0 < v < 1 else (0, 0, -30)
            o.scale = (.06 + .30 * v,) * 2 + (.06,)
        z.location = (lerp(-.35, 1.22, ease(seg(u, .20, .55))), 6.02, 0)
        hl = c + Vector((.24, .10, .06)) - Vector(z.location)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (hl.x, hl.y, hl.z, -.9, .2), 1, yaw=lerp(.35, -.35, seg(u, .3, .6)), pitch=.14, lean=.08, brows=.5, blink=lt - 2.9)
        w = math.exp(-20 * max(0, u - .62)) * math.sin(150 * (u - .62)) * (u > .62)
        d.put(t, (.50, 5.38, h), .05, 1.2, (.0, .0) if u < .60 else (.7, .5), .85, lt - 3.6, -.5 - .5 * (u > .6), jaw=.0, nod=.04 * w, yaw=.05 * w, flap=.0)
        dolly(ease(u), (-.75, 1.45, 1.45), (.55, 1.45, 1.55), (-.55, 6, 1.28), (.55, 6, 1.38), lerp(26, 27, u), (.04, -.04))
        return {}
    return anim


def s_drum(S, T):
    """The duck needs no hammer: she drums with her bill on Burghi's thimble, a roll like a woodpecker, the spools dance in time on the table, his eyes go round one against the other; three small birds of felt fly round his head."""
    P.air("shop54", 1.8)
    shop(2, 8.4, 43)
    d = Duck()
    b, TH = burghi()
    h = bench(-1.45, 5.6, .72, .5, .74, 3)
    SPS = [spool(None, (0, 0, 0), .34, i) for i in range(4)]
    V.lathe("stl", [(0, 0), (.36, 0), (.36, .06), (.10, .12), (.08, 1.12), (.34, 1.20), (.34, 1.27), (0, 1.27)], O.WOOD(1), None, n=60).location = (.95, 5.7, 0)
    BD = []
    for i in range(3):
        e = K.empty("brd", (0, 0, 0))
        ball(FELT((1, 6, 0)[i]), e, (0, 0, 0), (.055, .09, .055))
        ball(FELT((1, 6, 0)[i]), e, (0, -.08, .045), (.045, .045, .045))
        K.prim("cone", "bdk", INK(), e, loc=(0, -.135, .042), rot=(PI / 2, 0, 0), radius1=.012, radius2=.001, depth=.03, vertices=12)
        w = [hb(FELT(4), e, (q * .08, .01, .02), (.07, .035, .008), bevel=.004) for q in (-1, 1)]
        BD.append((e, w))
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        on = seg(u, .16, .20) * (1 - seg(u, .66, .70))
        k = (.5 + .5 * math.sin(38 * t)) * on
        d.put(t, (.95, 5.72, 1.27), -.85, 1.2, (-.2, -.5), .75, lt - 3.6, -1.0, nod=.35 + .45 * k - .30 * (1 - on) * .4, yaw=.1, flap=.25 * on, jaw=.4 * (u > .74) * abs(math.sin(14 * t)))
        after = seg(u, .68, .74)
        a = 7 * t
        lk = (.7 * math.cos(a), .7 * math.sin(a)) if u > .3 else (.7, .6)
        bu(T, t, lt, b, .05, 5.25, .05, z=.02 - .03 * k, look=lk, wide=1.2, brow=.5, nod=.04 + .05 * k, tilt=.02 * math.sin(38 * t) * on + .16 * math.sin(3 * t) * after, arms=(1.4 + .3 * after, 1.4 + .3 * after), blink=lt - 9)
        TH.rotation_euler = (.03 * math.sin(38 * t) * on, 0, .6 * on * math.sin(9 * t))
        for i, o in enumerate(SPS):
            o.location = (-1.95 + .32 * i, 5.55, h + .10 * abs(math.sin(19 * t + .8 * i)) * on)
            o.rotation_euler = (0, .12 * math.sin(19 * t + i) * on, 0)
        for i, (e, w) in enumerate(BD):
            q = 3.4 * t + 2.1 * i
            e.location = (.05 + .55 * math.cos(q), 5.25 + .45 * math.sin(q), 2.12 + .05 * math.sin(6 * t + i)) if after > 0 else (0, 0, -30)
            e.rotation_euler = (0, 0, q + PI)
            for s_, o in zip((-1, 1), w):
                o.rotation_euler = (0, s_ * .7 * math.sin(26 * t + i), 0)
        dolly(ease(u), (-.75, 1.05, 1.25), (.35, 1.45, 1.55), (-.15, 6, 1.42), (.15, 6, 1.52), lerp(24, 26, u), (.05, -.05))
        return {}
    return anim


def s_bend(S, T):
    """The animal lies on a velvet cushion like a jewel; Ziad rolls his bill up with two fingers like a carpet; it springs back, wobbles and lies flat again; beside it a leather glove does exactly the same."""
    P.air("shop54", 1.8)
    shop(4, 8.4, 44)
    h = bench(0, 5.4, 1.35, .55, .72, 2)
    hb(FELT(0), None, (-.10, 5.42, h + .08), (.52, .44, .085), bevel=.07)
    for a in (-1, 1):
        for q in (-1, 1):
            ball(FELT(1), None, (-.10 + a * .54, 5.42 + q * .46, h + .08), (.055, .055, .055))
    p = Plat()
    bl = K.pbr("h_bill", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30)
    n, m = 16, 14
    BL = K.mesh("rol", np.zeros((n * m, 3)), OK.grid(n, m), bl, None)
    BL.modifiers.new("s", "SOLIDIFY").thickness = .045
    GL = K.mesh("glv", np.zeros((n * m, 3)), OK.grid(n, m), LEATHER(), None)
    GL.modifiers.new("s", "SOLIDIFY").thickness = .04
    z = ziad()
    keylight(1.4, (0, 1.8, 1.7))

    def sheet(c, w, L_, r):
        """A tongue of leather from c towards us; r = how far it is rolled up."""
        X_, S_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
        wd = w * (1 - .55 * np.clip(np.abs(S_ - .55) / .45, 0, 1) ** 3.0)
        th = r * 4.6 * np.clip(S_ - .25, 0, 1)
        ds = L_ / (m - 1)
        y = np.cumsum(-np.cos(th) * ds, 0)
        z_ = np.cumsum(np.sin(th) * ds, 0)
        return np.stack([c[0] + X_ * wd, c[1] + y - y[0], c[2] + z_ - z_[0]], -1).reshape(-1, 3)

    def anim(t, lt, u):
        r = ease(seg(u, .18, .42)) if u < .52 else 0
        q = max(0, u - .52) * 5
        r = r if u < .52 else max(-.25, math.exp(-4 * q) * math.cos(17 * q))
        sq = seg(u, .2, .42) * (u < .55)
        p.put(t, (-.10, 5.55, h + .15), 0, 1.25, (0, -.5) if u < .55 else (.2, .2), .9 + .3 * sq, lt - 3.4, .4 + .4 * sq, tail=.2, nod=.0, bob=0)
        p.J.location.z = -30
        for o in p.H.children:
            if o.name.startswith("rbl") and o.location.y < -.24:
                o.location.z = -30
        A.put(BL, sheet((-.10, 5.55 - 1.25 * .38, h + .15 + 1.25 * .200), .135, .30, r))
        r2 = ease(seg(u, .26, .46)) if u < .56 else math.exp(-4 * (u - .56) * 5) * math.cos(17 * (u - .56) * 5)
        A.put(GL, sheet((.88, 5.45, h + .05), .11, .34, max(-.12, r2)))
        z.location = (.92, 6.15, 0)
        f = r if u < .52 else 0
        zi(T, t, z, (.02, -.62, h + .28 + .10 * r2 * (u < .56), -.6, .2), (-.78, -1.02 + .10 * f, h + .46 + .10 * f + .15 * seg(u, .52, .56), -.7, .2), 1, yaw=-.25, pitch=.22, lean=.16, brows=.5 + .4 * (u > .5), blink=lt - 2.5)
        dolly(ease(u), (-.65, 2.35, 1.50), (.35, 2.05, 1.55), (-.05, 6, 1.02), (.10, 6, 1.12), lerp(29, 27, u), (-.04, .04))
        return {}
    return anim


def s_tickle(S, T):
    """Burghi touches the bill with a feather: the animal rolls on his back, drums with four feet in the air, and the whole house laughs with him: the drawers go in and out, the buttons bounce; even the angry duck has to turn away with a snort."""
    P.air("shop54", 1.8)
    shop(3, 8.6, 45)
    p = Plat()
    b, _ = burghi()
    d = Duck()
    FE = K.empty("fea", (0, 0, 0))
    K.tube("fea", [(0, 0, -.16), (.01, 0, 0), (.05, 0, .30), (.12, 0, .46)], .009, IVOR(), FE)
    n = 24
    v = []
    for i in range(n):
        q = i / (n - 1)
        c = Vector((.01 + .11 * q * q, 0, .02 + .46 * q))
        w = .075 * math.sin(PI * min(1, q * 1.02)) ** .6
        v += [c - Vector((w, 0, .02)), c + Vector((w, 0, .02))]
    K.mesh("fea", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], FELT(1), FE).modifiers.new("s", "SOLIDIFY").thickness = .006
    CB_ = hb(FELT(6), None, (.05, 5.35, .10), (1.05, .62, .10), bevel=.08)
    BN = [(button(None, (0, 0, 0), .07, i), i) for i in range(12)]
    keylight(1.4, (0, 1.4, 1.8))

    def anim(t, lt, u):
        ro = ease(seg(u, .20, .32))
        la = seg(u, .22, .30)
        j = abs(math.sin(10 * t)) * la
        CB_.scale = (1.05 + .01 * j, .62, .10 - .015 * j)
        p.put(t, (.10, 5.35, .22 + .30 * ro + .08 * j), -.95 + .2 * math.sin(5 * t) * la, 1.35, (.3, 0), 1.0 - .75 * la, .05 if u > .32 else lt - 1.0, .9, open=1.0 * la * (.3 + .7 * j), roll=PI * .92 * ro, swim=2.4 * la, tail=.3 + .6 * la, nod=-.1 * la)
        bu(T, t, lt, b, -1.45, 5.45, .60, z=.02 + .03 * j, look=(.6, -.4), wide=1.2, brow=.9, tilt=.08 * math.sin(4 * t), nod=.08, arms=(1.3, 1.75 + .15 * math.sin(8 * t) * (u < .7)), blink=lt - 2.4)
        FE.location, FE.rotation_euler = (-.86, 4.95, .98), (.35, 1.75 + .20 * math.sin(16 * t) * (u < .75), 0)
        sn = seg(u, .55, .62)
        d.put(t, (1.75, 6.15, 0), lerp(-.65, 1.0, sn), 1.25, (-.6, -.2) if sn < .5 else (-.9, 0), .8, lt - 2.9, -.9 + .9 * sn, jaw=.6 * abs(math.sin(9 * t)) * (sn == 1), nod=.10, flap=.2 * sn * abs(math.sin(9 * t)))
        for o, i in BN:
            q = abs(math.sin(5 * t + 1.3 * i)) * la
            o.location = (-2.6 + .47 * i, 6.9 + .2 * (i % 3), .07 + .55 * q * (.5 + .1 * (i % 5)))
            o.rotation_euler = (PI / 2 + .3 * math.sin(5 * t + i), 5 * t * la + i, 0)
        dolly(ease(u), (.55, .85, 1.65), (-.35, .95, 1.15), (.0, 6, .98), (.05, 6, .95), lerp(24, 23, u), (-.05, .05))
        return {}
    return anim


def s_points(S, T):
    """The bill as large as a stage, from above like a town at night: thousands of tiny points in rows light up in waves from the edge to the nostrils; Ziad in felt shoes walks over it and wherever he steps, rings of light run out; he bends down and listens."""
    P.air("nite54", 1.7)
    bl = K.pbr("h_bill2", (.055, .070, .048), .40, coat=.6, bump=.3, bscale=22)
    n, k = 120, 70

    def h_(x, y):
        r = np.sqrt((x / 4.3) ** 2 + ((y - 6.0) / 4.4) ** 2)
        return .42 * np.sqrt(np.clip(1 - r ** 4, 0, 1)) + .05 * np.sin(1.2 * x) * np.cos(y)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    X, Y = 4.3 * q * np.cos(a), 6.0 + 4.4 * q * np.sin(a)
    K.mesh("bil", np.stack([X, Y, h_(X, Y)], -1).reshape(-1, 3), OK.grid(n, k), bl, None)
    for s in (-1, 1):
        o = ball(INK(), None, (s * .85, 9.0, float(h_(s * .85, 9.0)) - .02), (.34, .24, .10))
    PT = []
    for j in range(24):
        y = 2.1 + .29 * j
        for i in range(30):
            x = -4.0 + .275 * i + .13 * (j % 2)
            if (x / 4.05) ** 2 + ((y - 6) / 4.15) ** 2 < 1 and not (abs(abs(x) - .85) < .5 and abs(y - 9) < .4):
                PT.append((x, y, float(h_(np.float64(x), np.float64(y)))))
    BK = []
    for g in range(6):
        m = glow("h_pt%d" % g, (1, .66, .22), .1 + .22 * g)
        BK.append(m)
    PO = [ball(BK[0], None, p, (.030, .030, .018)) for p in PT]
    z = ziad()
    stars(60, 9, (16, 30))
    LI = K.light("POINT", (0, 5, 1.2), 18, (1, .74, .40), .15)
    keylight(1.1, (0, 5, 1.5))

    def anim(t, lt, u):
        g = seg(u, .02, .62)
        sx, sy = lerp(-1.75, .15, g), lerp(6.0, 5.2, g)
        st = abs(math.sin(7 * t)) * (g < 1)
        be = ease(seg(u, .64, .76))
        zf = float(h_(np.float64(sx), np.float64(sy)))
        z.location = (sx, sy, zf + .04 * st)
        zi(T, t, z, (.34, -.30, 1.10, -.4, .1), (-.30, -.19, .98, 1.05, .35) if be < .1 else (-.22, -.24, 1.46, -1.3, .1), 1, yaw=.45 - .3 * be, pitch=.10 + .15 * be, lean=.10 + .30 * be, brows=.8, blink=lt - 2.7)
        for o, (x, y, zz) in zip(PO, PT):
            d = math.hypot(x - sx, y - sy)
            r1 = math.exp(-14 * (d - (1.5 * t % 1.5) * 1.3) ** 2) * math.exp(-.8 * d)
            e = 1 - math.hypot(x / 4.05, (y - 6) / 4.15)
            r2 = math.exp(-60 * (e - (.45 * t % 1.25)) ** 2) * .85
            v = min(1, r1 * 1.4 + r2)
            w = BK[int(v * 5.4)]
            if o.data.materials[0] is not w:
                o.material_slots[0].link = "OBJECT"
                o.material_slots[0].material = w
            s = 1 + 1.0 * v
            o.scale = (.030 * s, .030 * s, .020 * s)
        LI.location = (sx + .3, sy - .4, zf + .9)
        dolly(ease(u), (-1.05, .55, 3.25), (.75, 1.35, 2.35), (-.45, 6, .75), (.15, 6, 1.12), lerp(21, 24, u), (-.05, .05))
        return {}
    return anim


def s_plug(S, T):
    """Burghi holds a bulb to the bill of the duck: nothing; he screws it to her head, her foot, her tail: nothing; he touches it himself: it blazes, his eyes light up, all lamps in the shop flash; she blows it out like a candle."""
    P.air("nite54", 1.9)
    shop(0, 8.4, 47)
    d = Duck()
    b, TH = burghi()
    V.lathe("stl", [(0, 0), (.40, 0), (.40, .06), (.12, .12), (.10, .60), (.40, .68), (.40, .75), (0, .75)], O.WOOD(1), None, n=60).location = (.65, 5.45, 0)
    BU = K.empty("blb", (0, 0, 0))
    gls = glow("h_bul", (1, .76, .34), .05)
    ball(gls, BU, (0, 0, .15), (.095, .095, .105))
    cyl(BRAS(), BU, (0, 0, .03), .042, .08, n=30)
    LI = K.light("POINT", (0, 0, 2), 0, (1, .74, .36), .08)
    LS = []
    for i in range(7):
        x = -3 + i
        K.tube("cor", [(x, 7.2, 4.6), (x, 7.2, 3.35 - .15 * (i % 2))], .008, INK(), None)
        LS.append(ball(glow("h_bl2", (1, .72, .30), .05), None, (x, 7.2, 3.25 - .15 * (i % 2)), (.09, .09, .10)))
    L2 = K.light("AREA", (0, 5, 4.4), 0, (1, .78, .44), 3.0)
    keylight(1.2, (0, 1.6, 1.8))

    def anim(t, lt, u):
        P_ = [(.30, 4.90, 1.62), (.62, 5.36, 2.02), (.42, 5.05, .86), (1.30, 5.60, 1.38), (-.28, 4.80, 1.30)]
        K_ = [.0, .18, .34, .50, .66]
        i = max(j for j, k in enumerate(K_) if u >= k)
        a = P_[max(0, i - 1)]
        c = Vector(a).lerp(Vector(P_[i]), ease(seg(u, K_[i], K_[i] + .07)))
        on = seg(u, .735, .75) * (1 - seg(u, .90, .915))
        fl = on * (.85 + .15 * math.sin(60 * t))
        BU.location, BU.rotation_euler = c, (0, .10 * math.sin(4 * t), 0)
        for m, k_ in ((gls, 1.3), (bpy.data.materials.get("h_bl2"), 1.2)):
            if m:
                for nd in m.node_tree.nodes:
                    for s in nd.inputs:
                        if s.name in ("Emission Strength", "Strength"):
                            s.default_value = .05 + k_ * fl
        LI.location, LI.data.energy = c + Vector((0, -.15, .3)), 70 * fl
        L2.data.energy = 160 * fl
        bl = seg(u, .86, .90) * (1 - seg(u, .94, .97))
        d.put(t, (.65, 5.45, .75), -.18 + .0 * u, 1.2, (-.5, .3) if u < .8 else (-.6, .0), .75, lt - 3.0, -.8 - .3 * bl, jaw=.35 * bl, nod=.10 * bl, yaw=-.30 * seg(u, .8, .86))
        x = lerp(-.65, -.80, seg(u, .6, .7))
        bu(T, t, lt, b, x, 5.55, .42, z=.02 + .02 * fl * math.sin(50 * t), look=(.7, .2) if on < .5 else (0, .2), wide=1.1 + .7 * on, brow=.3 + .7 * on, tilt=.04 * math.sin(3 * t) + .05 * math.sin(48 * t) * on, arms=(1.4 + 1.1 * on, 1.9 if i in (0, 1, 4) else 1.6), blink=lt - 2.3)
        TH.location.z = .225 + .16 * on
        dolly(ease(u), (.55, 1.25, 1.35), (-.25, 1.15, 1.65), (.05, 6, 1.42), (-.05, 6, 1.42), lerp(26, 24, u), (.04, -.04))
        return {}
    return anim


def s_scale(S, T):
    """A tailor's court: on a pair of scales sit the two bills in plaster; Ziad pulls a cloth from a board: on the left a hard yellow spoon of a bill, on the right a soft grey one with lights; he stamps the paper of the duck with a cotton reel: no; she faints elegantly on the cushion with one wing at her forehead."""
    P.air("shop54", 1.8)
    shop(5, 8.6, 48)
    h = bench(.25, 5.5, 1.55, .55, .70, 0)
    ye = K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6)
    bl = K.pbr("h_bill", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30)
    SCL = K.empty("scl", (.95, 5.6, h))
    V.lathe("scl", [(0, 0), (.20, 0), (.20, .03), (.04, .08), (.025, .78), (.05, .82), (0, .86)], BRAS(), SCL, n=50)
    BM = K.empty("scb", (0, 0, .80), SCL)
    hb(BRAS(), BM, (0, 0, 0), (.52, .014, .018), bevel=.006)
    PN = []
    for q in (-1, 1):
        e = K.empty("scp", (q * .50, 0, 0), SCL)
        V.lathe("scp", [(0, -.40), (.14, -.38), (.19, -.33), (.185, -.33), (.13, -.365), (0, -.385)], BRAS(), e, n=50)
        for a in (0, 2.1, 4.2):
            K.tube("sct", [(0, 0, 0), (.18 * math.cos(a), .18 * math.sin(a), -.33)], .004, BRAS(), e)
        PN.append((q, e))
    K.mesh("dki", [(-.060, .10, -.33), (.060, .10, -.33), (.095, -.08, -.345), (.06, -.17, -.35), (-.06, -.17, -.35), (-.095, -.08, -.345)], [(0, 1, 2, 3, 4, 5)], ye, PN[0][1], smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .05
    ball(bl, PN[1][1], (0, -.03, -.34), (.150, .155, .032))
    for i in range(14):
        a = 2 * PI * i / 14
        ball(glow("h_pte", (1, .66, .22), 1.0), PN[1][1], (.115 * math.cos(a), -.03 + .12 * math.sin(a), -.312), (.010, .010, .007))
    d = Duck()
    hb(FELT(1), None, (-1.75, 5.35, .16), (.62, .46, .16), bevel=.12)
    z, p = ziad(), Plat()
    PG = hb(PAPER(), None, (.05, 5.25, h + .006), (.24, .17, .005), bevel=0)
    SP = spool(None, (0, 0, 0), .40, 0)
    NO = K.empty("nox", (.05, 5.22, h + .014))
    ring(RED(), NO, (0, 0, 0), .10, .012)
    hb(RED(), NO, (0, 0, 0), (.10, .012, .004), (0, 0, .75), bevel=0)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        ti = .22 * math.sin(3.2 * t) * math.exp(-.55 * lt) + .26 * ease(seg(u, .30, .45))
        BM.rotation_euler = (0, ti, 0)
        for q, e in PN:
            e.location = (q * .50 * math.cos(ti), 0, .80 - q * .50 * math.sin(ti))
        st = seg(u, .44, .50)
        c = Vector((-.02, 5.22, h + .45)).lerp(Vector((.05, 5.22, h + .02)), ease(st)) + Vector((0, 0, .30 * ease(seg(u, .54, .62))))
        SP.location = c
        NO.location.z = h + .014 if u > .51 else -30
        z.location = (.10, 6.35, 0)
        zi(T, t, z, (.55, -.30, 1.18, -.3, .2), (c.x - .10 - .12, c.y - 6.35 + .14, c.z + .30, -.6, .2), 1, yaw=.10, pitch=.14, lean=.10, brows=.0 + .6 * (u > .55), blink=lt - 2.6)
        fa = ease(seg(u, .60, .76))
        d.put(t, Vector((-1.10, 5.05, 0)).lerp(Vector((-1.75, 5.40, .34)), fa) + Vector((0, 0, .25 * math.sin(PI * fa))), .55 - .1 * fa, 1.2, (.6, .3) if fa < .3 else (0, .8), .9 - .4 * fa, .05 if fa > .9 else lt - 2.0, .2 + .8 * fa, jaw=.8 * (.52 < u < .62), flap=.5 * fa * (1 - .7 * seg(u, .8, .9)), nod=-.55 * fa, yaw=.2)
        d.E.rotation_euler = (0, -1.25 * fa, d.E.rotation_euler.z)
        p.put(t, (1.45, 4.75, 0), -.35, 1.2, (-.3, .4), 1.0, lt - 3.1, .6, nod=-.1, tail=.6, open=.4 * (u > .55))
        dolly(ease(u), (.65, 1.05, 1.45), (-.45, .85, 1.35), (.35, 6, 1.12), (-.15, 6, .98), lerp(25, 22, u), (-.04, .04))
        return {}
    return anim


def s_hatoff(S, T):
    """The duck waddles off over the patchwork hills into the evening, Burghi's thimble on her head, nose in the air; Burghi, bald, runs after her on his wheel, trips over a seam; she turns once, pulls the thimble lower and goes on; behind the hill a queue of animals is already waiting."""
    P.air("eve54", 1.9)
    h = patch(-.05, 49, amp=.5, flat=9)
    button(None, (3.4, 25, 3.6), 1.6, 1)
    tree((-5.6, 13, h(-5.6, 13)), 1.6, 1)
    needle(None, (5.0, 11, h(5, 11) - .3), 3.6)
    d = Duck()
    b, TH = burghi()
    TH.location.z = -30
    T2 = thimble(d.T, (0, 0, -.06), .62)
    QU = [(Beaver(), 0), (Otter(), 1), (Hen(), 2), (Viper(), 3)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = u
        tn = seg(u, .52, .58) * (1 - seg(u, .72, .78))
        x = lerp(-.85, 1.75, g - .16 * seg(u, .52, .78))
        y = lerp(4.7, 6.7, g)
        w = tn < .1
        d.put(t, (x, y, max(0, h(x, y)) + .02), lerp(2.35, .25, ease(tn)), 1.3, (0, .4), .7, lt - 3.4, -.9, step=9 * t if w else None, nod=-.22, jaw=.5 * abs(math.sin(12 * t)) * (tn > .8))
        T2.location.z = -.06 - .035 * seg(u, .60, .66)
        tr = seg(u, .36, .42)
        up = ease(seg(u, .80, .92))
        fa = ease(tr) * (1 - up)
        bx = lerp(-2.6, -1.25, ease(seg(u, .02, .40)))
        bu(T, t, lt, b, bx, 5.1, .75 * (1 - fa * .6), z=.03 + .04 * abs(math.sin(12 * t)) * (tr == 0) + .16 * fa, look=(.8, .1), wide=1.3, brow=1.0, tilt=.06 * math.sin(6 * t), arms=(1.6 + 1.1 * fa, 2.2 + .4 * fa), blink=lt - 2.9)
        b.rotation_euler.x = 1.05 * fa
        for c, i in QU:
            qx, qy = 3.2 - .85 * i + .1, 12.0 + .15 * i
            hz = h(qx, qy)
            c.put(t, (qx, qy, hz + .02 + .06 * abs(math.sin(4 * t + i))), .25 * math.sin(t + i), 1.35, look=(-.2, -.2), blink=lt - 1.5 - .4 * i)
        dolly(ease(u), (-.75, .55, 1.15), (.55, 1.15, 1.75), (-.45, 6, 1.22), (.35, 6, 1.18), lerp(21, 23, u), (.05, -.05))
        return {}
    return anim
