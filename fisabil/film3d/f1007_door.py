"""FILM 10, scene 7: the door. One strait, narrower than a kitchen door; two continents that push; an ocean that knocks; and a sea left alone with a very thirsty lady.

Lines: 0 Z yes, one door to the ocean: the strait of Gibraltar | 1 B is this all? the door of my kitchen is wider! | 2 Z it had two passages. Then the ground rose here... and the door became narrow | 3 B who closed it?! I have a key for every room!
4 Z it was the continents. Africa pushes Europe, very slowly | 5 B Africa! please! one step back! | 6 Z and the ocean behind the door, knocks and knocks | 7 B and nobody opens for him? this is a bad hotel! | 8 Z and when the door is shut, the sea stays alone... with the Sun | 9 B and what of it? the Sun is nice | 10 Z nice? she is the thirstiest guest in the world!
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import norse as N
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1004_salt import chair
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_shut",)
SOURCES = [(2, 2, "Krijgsman et al. 1999"), (8, 8, "Hsü, Ryan & Cita 1973")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_strait)), dict(t0=w(1) - .3, f=live(s_kitchen)), dict(t0=w(2) - .3, f=live(s_narrow)), dict(t0=w(3) - .3, f=live(s_shut)), dict(t0=w(4) - .3, f=live(s_push)), dict(t0=w(5) - .3, f=live(s_please)),
            dict(t0=w(6) - .3, f=live(s_knock)), dict(t0=w(7) - .3, f=live(s_bad)), dict(t0=w(8) - .3, f=live(s_alone)), dict(t0=w(9) - .3, f=live(s_nice)), dict(t0=w(10) - .3, f=live(s_thirst))]


def paintland(o, dry=-.9):
    TB.paint(o, lambda c, n: TB.mix((.92, .85, .68), (.72, .42, .18), seg(c.z, dry, dry + .5)) if c.z < dry + .5 else TB.mix(H_.strata(c.z, c.x, c.y, .5), (.24, .30, .07), seg(n.z, .80, .93) * seg(c.z, .1, .5)))


def s_strait(S, T):
    """We fly low over the ocean, between two cliffs like the posts of a door, and the ground falls away: behind lies a white hole."""
    H_.air("dusk", tgt=(0, 0, 1), sunx=8, y=70, z=-14)
    def h(x, y):
        g = .9 + .35 * K.fbm(y * .5, 1, 0, 4) + .30 * max(0, abs(y - 1) - 1.5)
        q = seg(abs(x + .25 * math.sin(y * .7)) - g, 0, 1.0)
        z = -1.2 + 5.2 * q ** .6 * (.75 + .5 * K.fbm(x * .3, y * .3, 3, 5)) * math.exp(-((y - 1) / 5.5) ** 4)
        z += .5 * K.fbm(x * 1.1, y * 1.1, 1, 5) * q
        return z - 7.5 * seg(y, 5.5, 13) * 1.0
    G = K.terrain("gd", TB.painted("gdm", .95, .8, 5.), (44, 40), 230, h)
    G.location.y = 0
    TB.paint(G, lambda c, n: H_.SALT if c.z < -7.6 else TB.mix(H_.strata(c.z, c.x, c.y, .45), (.22, .28, .06), seg(n.z, .78, .92) * seg(c.z, .8, 1.6)))
    H_.salt((130, 60), -8.0, 1.0, y0=8)
    H_.walls(58, 8, 8, 130, z=-8)
    WS = N.Sea((.01, .30, .33), 34, -26, 5.4, 150, 170, .55)
    WS.o.location.z = -.35
    G_ = [H_.gull((0, 0, 0), 1.2, 0) for _ in range(2)]
    WG = []
    for E, H, LG in G_:
        for q in (-1, 1):
            a = K.empty("wg", (q * .06, .03, .25), E)
            K.mesh("wg", [(0, -.08, 0), (q * .24, -.10, .03), (q * .52, .06, 0), (q * .22, .10, .02), (0, .10, 0)], [(0, 1, 2, 3, 4)], K.pbr("gug", (.32, .36, .36), .7), a, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .014
            WG.append((a, q))
    FL = [(K.prim("uv_sphere", "fl", K.pbr("foa", (.92, .98, .94), .8), None, segments=14, ring_count=8), random.Random(i).uniform(-.7, .7), random.Random(i + 50).random()) for i in range(40)]

    def anim(t, lt, u):
        WS.move(t)
        k = ease(u)
        y = lerp(-13, -4.4, k)
        for i, (E, H, LG) in enumerate(G_):
            E.location = ((-.55, .75)[i] + .2 * math.sin(lt * 1.5 + i), y + 3.6 + .9 * i, lerp(1.0, 2.9, k) - .1 * i + .1 * math.sin(lt * 2 + i))
            E.rotation_euler = (0, .12 * math.sin(lt * 1.6 + i), PI)
        for i, (a, q) in enumerate(WG):
            a.rotation_euler.y = -q * (.15 + .5 * math.sin(lt * 8 + i // 2))
        for o, x, a in FL:                                                                 # water over the sill
            f = (lt * .6 + a) % 1
            o.location, o.scale = (x, 4.6 + 1.6 * f, -.3 - 3.0 * f * f), (.09 + .10 * f, .12, .05 + .05 * f)
        cam((lerp(-.7, .25, k), y, lerp(.75, 3.2, k)), (lerp(.3, 0, k), y + 8, lerp(1.0, .75, k)), 21, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_kitchen(S, T):
    """Is this all? My kitchen's door is wider! He has brought it: a swing door with a porthole, and holds it before the crack between the cliffs; the door sticks out on both sides."""
    H_.air("day", tgt=(0, 0, 1.1), sunx=-11, y=60, z=-6)
    H_.salt(scale=1.5)
    for q in (-1, 1):
        o = K.terrain("cl", TB.painted("clp%d" % q, .95, .8, 4.), (9, 5), 170, lambda x, y, q=q: 4.6 * seg(x * q + .15 * math.sin(y * 3) + .18 * K.fbm(x, y * 2, q, 4), -4.1, -3.4) ** .5 * (.8 + .4 * K.fbm(x * .4, y * .4, q, 5)) * seg(y, -2.4, -1.4) ** .6 - .05)
        TB.paint(o, lambda c, n: TB.mix(H_.strata(c.z, c.x, c.y, .42), (.24, .30, .07), seg(n.z, .82, .94) * seg(c.z, 2.6, 3.2)))
        o.location = (q * 4.42, 3.0, 0)
    H_.gradient((0, 6.5, .0), (2.4, 5.), [(0, (.02, .42, .42)), (1, (.55, .82, .74))], 1.3)
    b = H_.burghi()
    D = K.empty("kd", (0, 0, 0))
    wd = K.pbr("kdr", (.86, .30, .04), .45, coat=.5, bump=.3, bscale=8)
    K.prim("cube", "kd", wd, D, loc=(0, 0, 1.0), scale=(.62, .035, 1.0), size=2, bevel=.02)
    K.prim("cylinder", "kd", H_.GOLD(), D, loc=(0, 0, 1.50), rot=(PI / 2, 0, 0), radius=.235, depth=.10, vertices=60, bevel=.012)
    K.prim("cylinder", "kd", K.pbr("kdg", (.10, .42, .40), .04, coat=1., emit=(.1, .5, .45), es=.25), D, loc=(0, 0, 1.50), rot=(PI / 2, 0, 0), radius=.185, depth=.115, vertices=60)
    for z_, h in ((.20, .16),):
        K.prim("cube", "kd", K.pbr("kds", (.70, .68, .60), .25, .9), D, loc=(0, -.038, z_), scale=(.56, .006, h), size=2)
    K.prim("cube", "kd", H_.GOLD(), D, loc=(.48, -.06, 1.0), scale=(.03, .03, .16), size=2, bevel=.01)
    CR = H_.crabs(3, (1.35, -.3, 0), 1.3, towels=False)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .9))
        w = math.sin(lt * 6)
        D.location, D.rotation_euler = (.12, lerp(-.8, .55, k), .06 * abs(w) * (1 - k)), (.0, .05 * w * (1 - k) + .02 * w, .16 * w * (1 - k))
        place(b, -.95, .15, 0, .35 - .5 * seg(lt, 1.0, 1.4))
        C.act(t, T.amp(t, "B"), look=(.7 * (1 - seg(lt, 1.0, 1.4)), .2), wide=.4, brow=-.6 + 1.4 * seg(lt, 1.2, 1.5), yaw=.10 * math.sin(lt * 3), arms=(1.2 + .3 * w, 1.75), blink=lt - 1.5)
        for i, (E, mv, h) in enumerate(CR):
            mv(lt + i, .4)
            E.location.z = .10 * abs(math.sin(lt * 8 + i))
        cam((lerp(1.8, -.4, ease(u)), lerp(-3.6, -4.4, u), lerp(.75, 1.25, u)), (lerp(.15, .0, u), .4, lerp(1.2, 1.32, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_narrow(S, T):
    """It had two passages. A model on a table in the salt: ocean on the left, sea on the right, two straits between them; then the ground swells like dough, one strait closes, the other becomes a thread, and the right half falls dry."""
    H_.air("copper", tgt=(0, 0, 1), sunx=-10, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 15, 130)
    K.prim("cube", "tb", K.pbr("dkw2", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6), None, loc=(0, 0, .42), scale=(2.05, 1.15, .10), size=2, bevel=.03)
    for x in (-1.8, 1.8):
        for y in (-.9, .9):
            K.prim("cube", "tb", K.pbr("dkw2", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6), None, loc=(x, y, .17), scale=(.07, .07, .18), size=2)
    n = 170
    ny = 100
    xs, ys = np.linspace(-1.95, 1.95, n), np.linspace(-1.08, 1.08, ny)
    X, Y = np.meshgrid(xs, ys)
    F = np.array([[K.fbm(x * 1.6, y * 1.6, 2, 5) for x in xs] for y in ys])
    sg = lambda a, lo, hi: np.clip((a - lo) / (hi - lo), 0, 1)
    land = np.exp(-(X / .62) ** 4)
    edge = sg(np.abs(Y) + .10 * F, .86, 1.05)
    ch1, ch2 = np.exp(-((Y - .42 - .10 * np.sin(X * 3)) / .14) ** 2), np.exp(-((Y + .36 + .10 * np.sin(X * 4)) / .13) ** 2)
    def height(k):
        ls = land * (.20 + .09 * F + .13 * k * np.exp(-((X - .05) ** 2) * 3))
        cut = np.clip(ch1 * (1 - k * 1.15) + ch2 * (1 - k * .75), 0, 1)
        return -.24 + (.24 + ls) * np.maximum(land * (1 - cut * .98), edge * (.8 + .4 * F)) + .03 * F
    G = K.mesh("md", np.stack([X, Y, height(0)], -1).reshape(-1, 3).tolist(), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(ny - 1) for i in range(n - 1)], TB.painted("mdm", .9, .5, 14.), None)
    TB.paint(G, lambda c, nn: TB.mix((.94, .86, .66), (.76, .44, .18), seg(c.z, -.24, -.08)) if c.z < -.04 else TB.mix((.78, .48, .18), (.26, .36, .08), seg(c.z, .02, .13)))
    G.location.z = .80
    wm = K.pbr("mdw", (.01, .42, .44), .06, coat=1., alpha=.86, emit=(0, .30, .30), es=.4)
    A_ = K.prim("cube", "wa", wm, None, loc=(-1.05, 0, .70), scale=(.90, 1.08, .075), size=2)
    B_ = K.prim("cube", "wa", wm, None, loc=(.92, 0, .70), scale=(1.03, 1.08, .075), size=2)
    TH = K.prim("cube", "wa", wm, None, loc=(-.05, -.36, .70), scale=(.30, .16, .075), size=2)
    gl = K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.12)
    K.prim("cube", "gs", gl, None, loc=(0, -1.10, .74), scale=(1.96, .012, .22), size=2)
    z = H_.ziad((-1.35, 1.75, 0), .25)
    z.scale = tuple(1. * s for s in z.scale)
    BT = [H_.rowboat((0, 0, 0), (0, 0, 0), .16, c) for c in ((.80, .14, .02), (.90, .52, .05))]
    SP = K.empty("sp", (0, 0, 0))
    b = H_.burghi()
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .40, d * .80))
        co = np.stack([X, Y, height(k)], -1).astype(np.float32).ravel()
        G.data.vertices.foreach_set("co", co)
        G.data.update()
        q = ease(seg(lt, d * .55, d * .98))
        B_.location.z, B_.scale.z = .70 - .11 * q, .075
        TH.scale.y = lerp(.16, .025, k)
        for i, E in enumerate(BT):                                                         # two boats sail through; the second stays behind
            f = (lt * .28 + .35 * i)
            x = lerp(-1.6, 1.5, min(f, .95 if i == 0 else .42))
            E.location = (x, (.42 + .10 * math.sin(x * 3)) if i else (-.36 - .10 * math.sin(x * 4)), .775 + (.02 + .16 * k * (i == 1)) - .11 * q * (i == 0) + .004 * math.sin(lt * 5 + i))
            E.rotation_euler = (.5 * k * (i == 1), 0, PI / 2)
        p = ease(seg(lt, .1, .6))
        hands(z, HANG, ((.46, -.52, lerp(1.0, 1.22, p) + .05 * math.sin(lt * 2), .2, .2), (-.34, -.22, 1.04, .1, .7)), 1)
        K.face(z, brows=.4, lids=.1, jaw=T.amp(t, "Z"), yaw=.18, pitch=.20, blink=lt - 1.9)
        S3.wear(z)
        place(b, 1.5, 1.7, 0, -.4)
        C.act(t, 0, look=(-.5, -.7), wide=.6 + .3 * k, brow=-.5 * k, nod=.2, arms=(1.1, 1.1), blink=lt - 2.6)
        kk = ease(u)
        cam((lerp(-2.1, 1.0, kk), lerp(-3.7, -2.9, kk), lerp(1.9, 2.55, kk)), (lerp(-.35, .1, kk), .25, lerp(.98, .80, kk)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_shut(S, T):
    """Who closed it?! I have a key for every room! He runs along the wall of rock with his ring of keys; the last key goes into a crack, he turns it, it turns into a corkscrew."""
    H_.air("copper", tgt=(0, 0, 1.1), sunx=-12, y=60, z=-6)
    H_.salt(scale=1.5)
    n = 200
    v = []
    for j in range(90):
        for i in range(n):
            x, z_ = lerp(-5, 5, i / (n - 1)), lerp(-.1, 5.5, j / 89)
            v.append((x, 1.05 + .30 * K.fbm(x * .7, z_ * .7, 2, 5) + .05 * math.sin(z_ * 9 + x) + .35 * z_ * .2 + .18 * math.exp(-((x - .55 - .12 * math.sin(z_ * 4)) / .05) ** 2), z_))
    o = K.mesh("rk", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(89) for i in range(n - 1)], TB.painted("rkm", .95, .9, 5.), None)
    TB.paint(o, lambda c, nn: tuple(q * (.25 if abs(c.x - .55 - .12 * math.sin(c.z * 4)) < .04 else 1) for q in H_.strata(c.z, c.x, c.y, .34)[:3]))
    b = H_.burghi()
    KY = K.empty("ky", (0, 0, 0))
    K.prim("torus", "ky", H_.GOLD(), KY, loc=(0, -.62, 0), rot=(0, PI / 2, 0), major_radius=.12, minor_radius=.028, major_segments=50)
    m, nn_ = 60, 10
    SH = K.mesh("ks", [(0, 0, 0)] * (m * nn_), [(j * nn_ + i, j * nn_ + (i + 1) % nn_, (j + 1) * nn_ + (i + 1) % nn_, (j + 1) * nn_ + i) for j in range(m - 1) for i in range(nn_)], H_.GOLD(), KY)
    RG = K.prim("torus", "rg", H_.GOLD(), None, major_radius=.17, minor_radius=.012, major_segments=60)
    KS = [K.tube("k2", [(0, 0, 0), (0, 0, -.08), (0, 0, -.17)], .016, (H_.GOLD(), K.pbr("kyt", H_.TURQ, .3, coat=.6), K.pbr("kyr", (.70, .14, .03), .3, coat=.6))[i % 3], None) for i in range(10)]
    SP, A = W.Dots(50, (1, .66, .2), 7., "spk"), [(random.Random(i).uniform(0, 6.28), random.Random(i + 60).uniform(.3, 1.2)) for i in range(50)]
    d = T.we(3) - T.w(3) + .3
    h0 = d * .55

    def anim(t, lt, u):
        r = ease(seg(lt, 0, .8))
        s = T.amp(t, "B")
        v_ = max(0, lt - h0)
        tw = 7.5 * (1 - math.exp(-2.2 * v_))
        e = .05 * math.sin(v_ * 26) * (0 < v_ < 1.2)
        place(b, lerp(-2.6, -.10, r) + e, .10, .05 * abs(math.sin(lt * 12)) * (1 - r), lerp(1.2, .75, r))
        b.rotation_euler.y = .12 * math.sin(v_ * 13) * (0 < v_ < 1.2)
        C.act(t, s, look=(.7, 0), wide=.3 + .7 * (v_ > 1.), brow=-1 + 1.6 * seg(v_, .9, 1.1), yaw=lerp(-.2, -.55, seg(v_, .9, 1.2)), arms=(1.3 + .3 * math.sin(lt * 9), 1.55), blink=lt - 1.)
        KY.location = (.55, lerp(.55, .95, seg(lt, h0 - .3, h0)), 1.12)
        co = []
        for j in range(m):
            q = j / (m - 1)
            R_ = .055 * tw / 7.5 * math.sin(PI * min(1, q * 1.05))
            a = tw * q * 2.2
            for i in range(nn_):
                g = 2 * PI * i / nn_
                w_ = .024
                co += (R_ * math.cos(a) + w_ * math.cos(g), lerp(-.52, .12, q), R_ * math.sin(a) + w_ * math.sin(g))
        SH.data.vertices.foreach_set("co", co)
        SH.data.update()
        KY.children[0].rotation_euler.x = 0
        KY.rotation_euler = (0, tw * .35, 0)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        RG.location, RG.rotation_euler = (p.x, p.y - .02, p.z - .16), (PI / 2, 0, .3 * math.sin(lt * 7))
        for i, o_ in enumerate(KS):
            a = -PI * (.1 + .8 * i / 9)
            o_.location = (p.x + .17 * math.cos(a), p.y - .02, p.z - .16 + .17 * math.sin(a))
            o_.rotation_euler = (0, .4 * math.sin(lt * 14 + i), 0)
        SP.set([(.55 + r_ * math.cos(a) * v_ * 1.4, .85 - r_ * v_, 1.12 + r_ * math.sin(a) * v_ * 1.4 - 3 * v_ * v_) for a, r_ in A], [.010 * (0 < v_ < .7) + .0001] * 50)
        cam((lerp(-1.5, .9, ease(u)), lerp(-3.0, -2.3, u), lerp(.9, 1.3, u)), (lerp(-.5, .22, ease(seg(lt, 0, 1.2))), .3, lerp(1.1, 1.14, u)), 25, roll=lerp(-.08, .07, u))
        return {}
    return anim


AFR = ((-.17, 1.02), (.30, 1.12), (.33, .97), (.60, .88), (.98, .93), (1.05, .80), (1.12, .52), (1.32, .20), (1.62, .22), (1.55, .02), (1.28, -.30), (1.20, -.52), (1.25, -.82), (1.02, -1.02), (1.00, -1.22), (.78, -1.52), (.45, -1.62), (.34, -1.50), (.22, -1.15), (.12, -.88), (.20, -.60), (.02, -.28), (.02, -.05), (-.30, -.02), (-.72, -.04), (-1.02, .20), (-1.06, .42), (-.90, .72), (-.62, .98))
EUR = ((-.66, .10), (-.36, .04), (-.24, .22), (-.02, .34), (.16, .36), (.34, .14), (.50, -.02), (.46, .14), (.28, .36), (.42, .44), (.66, .12), (.80, .06), (.82, .28), (1.05, .38), (1.45, .44), (1.50, .95), (1.30, 1.45), (.90, 1.55), (.60, 1.18), (.30, 1.00), (.02, .92), (-.36, .74), (-.12, .56), (-.18, .40), (-.62, .42))


def continent(P, col, side, name, th=.16, s=1.):
    """A thick land of clay with a green top; stands on edge facing -y."""
    E = K.empty(name, (0, 0, 0))
    E.scale = (s,) * 3
    Q = []
    n = len(P)
    for i in range(n):                                                                     # rounded coast (Catmull-Rom)
        a, b, c, d = (Vector((*P[(i + k) % n], 0)) for k in (-1, 0, 1, 2))
        for k in range(4):
            f = k / 4
            p = .5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
            Q.append((p.x + .018 * K.fbm(p.x * 6, p.y * 6, 1, 3), p.y + .018 * K.fbm(p.x * 6, p.y * 6, 7, 3)))
    m = len(Q)
    o = K.mesh(name, [(x, -th, y) for x, y in Q] + [(x, th, y) for x, y in Q], [tuple(range(m)), tuple(range(m, 2 * m))[::-1]] + [(i, m + i, m + (i + 1) % m, (i + 1) % m) for i in range(m)], K.pbr(name + "m", col, .85, bump=.9, bscale=6., col2=side, cscale=1.6), E, smooth=False)
    o.modifiers.new("b", "BEVEL").width = .035
    return E


def s_push(S, T):
    """The continents. Two lands of clay with faces and arms, head to head like two wrestlers: Africa below, red in the face, pushes; Europe above holds her hat; between them the blue is squeezed; the crab family overtakes them all with its cases."""
    H_.air("dusk", tgt=(0, 0, 1.6), sunx=-14, y=60, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 17, 130)
    AF = continent(AFR, (.86, .44, .08), (.60, .22, .04), "afr")
    EU = continent(EUR, (.20, .40, .10), (.42, .46, .12), "eur")
    WT = K.prim("cube", "wt", K.pbr("wtk", (.01, .42, .44), .06, coat=1., alpha=.75, emit=(0, .30, .30), es=.4), None, loc=(.35, .10, 2.95), scale=(1.45, .06, .32), size=2, bevel=.05)
    EY = [H_.Z5.eyes(AF, .15, .22, -.17, .55), H_.Z5.eyes(EU, .11, .17, -.17, 1.0)]
    MO = []
    for E, x, z_, s in ((AF, 0, .16, 1.), (EU, 0, .74, .7)):
        MO.append(K.prim("uv_sphere", "mo", K.pbr("sumo", (.26, .03, .005), .5), E, loc=(x, -.17, z_), scale=(.12 * s, .04, .05 * s), segments=30, ring_count=18))
    for E, x in ((EY, 0),):
        pass
    AR = []
    for q in (-1, 1):
        AR.append((K.tube("ar", [(q * .80, -.16, .62), (q * 1.10, -.34, 1.02), (q * .62, -.24, 1.42)], .075, K.pbr("afrm2", (.80, .36, .06), .8), AF), q))
        K.prim("uv_sphere", "ar", K.pbr("afrm2", (.80, .36, .06), .8), AF, loc=(q * .60, -.24, 1.45), scale=(.12, .10, .12), segments=30, ring_count=18)
    HB = [K.tube("hb", [(-.42, -.14, .84), (0, -.20, .92), (.42, -.14, .86)], .055, K.pbr("prt", H_.RED, .55), AF)]
    HT = K.empty("ht", (.05, 0, 1.28), EU)                                                  # Europe's hat
    V.lathe("ht", [(0, .26), (.17, .25), (.19, .05), (.36, .0), (.36, -.03), (.17, .0)], K.pbr("eht", (.05, .16, .15), .7, bump=.4, bscale=40), HT, n=50)
    K.prim("torus", "ht", H_.GOLD(), HT, loc=(0, 0, .06), major_radius=.19, minor_radius=.025, major_segments=50)
    MT = [K.prim("cone", "mt", K.pbr("mtp", (.95, .92, .84), .6), EU, loc=(-.05 + .09 * i, -.13, .36 + .03 * (i % 2)), radius1=.06, radius2=.0, depth=.14, vertices=9) for i in range(5)]
    CR = H_.crabs(3, (0, -1.0, 0), 1.3)
    DR = [(K.prim("uv_sphere", "dr", K.pbr("wtx2", (.02, .50, .50), .05, coat=1., emit=(0, .4, .4), es=.5), None, segments=14, ring_count=10), random.Random(i).uniform(-.9, .9), random.Random(i + 9).random()) for i in range(12)]
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .3, d))
        sh = .012 * math.sin(lt * 31)
        AF.location, AF.rotation_euler = (sh, .2, 1.72 + .12 * k), (0, .02 * math.sin(lt * 5), 0)
        EU.location, EU.rotation_euler = (.20 + sh, .2, 3.10 + .02 * k), (0, -.03 + .05 * k + .015 * math.sin(lt * 7), 0)
        WT.scale.z, WT.location.z = lerp(.26, .13, k), lerp(3.02, 3.08, k)
        H_.Z5.look(EY[0], .1, .9, .15, lt - 2.0, -.25)
        H_.Z5.look(EY[1], .1, -.9, .11, lt - 1.2, .5 + .5 * k)
        MO[0].scale = (.15, .04, .035 + .012 * math.sin(lt * 25))
        MO[1].scale = (.055, .04, .05 + .02 * math.sin(lt * 6))
        HT.location.z = 1.30 + .05 * abs(math.sin(lt * 9)) * k
        for i, m in enumerate(MT):
            m.scale.z = 1 + .9 * k
        for o, x, a in DR:
            f = (lt * .8 + a) % 1
            o.location, o.scale = (x * .7 + x * .9 * f, -.1 - .4 * f, 2.45 + .5 * f - 1.8 * f * f), (.035,) * 3
        for i, (E, mv, h) in enumerate(CR):
            mv(lt * 1.6 + i, .6)
            E.location = (lerp(-2.0, 2.3, u) - .55 * i, -1.0 + .12 * i, .03 * abs(math.sin(lt * 11 + i)))
        cam((lerp(-1.5, .7, ease(u)), lerp(-5.0, -5.8, u), lerp(1.1, 1.9, u)), (lerp(-.1, .15, u), 0, lerp(1.95, 2.1, u)), 20.5, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_please(S, T):
    """Africa! Please! One step back! He stands with a traffic paddle before a cliff as high as the picture; in the rock an eye opens, as big as he is, and looks down at him; a breath of dust blows his cap away."""
    H_.air("copper", tgt=(0, 0, 1.6), sunx=12, y=60, z=-6)
    H_.salt(scale=1.5)
    n = 210
    v = []
    for j in range(150):
        for i in range(n):
            x, z_ = lerp(-6, 7, i / (n - 1)), lerp(-.1, 8, j / 149)
            r = math.hypot((x - 1.55) / 1.05, (z_ - 2.55) / .78)
            v.append((x, 2.1 + .45 * K.fbm(x * .5, z_ * .5, 5, 5) + .05 * math.sin(z_ * 7 + x) + .10 * z_ + (.55 * (1 - r * r) if r < 1 else 0) - .28 * math.exp(-((r - 1.12) / .16) ** 2), z_))
    o = K.mesh("rk", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(149) for i in range(n - 1)], TB.painted("rkm", .95, .9, 4.), None)
    TB.paint(o, lambda c, nn: H_.strata(c.z, c.x, c.y, .45))
    EB = K.empty("eb", (1.55, 2.60, 2.55))
    K.prim("uv_sphere", "eb", K.pbr("ebw", (.95, .90, .78), .15, coat=1., sss=.2), EB, scale=(.98, .55, .72), segments=80, ring_count=50)
    IR = K.empty("ir", (0, 0, 0), EB)
    K.prim("cylinder", "eb", K.pbr("eir", (.95, .42, .03), .25, coat=1., bump=.8, bscale=16, col2=(.40, .12, .01), cscale=9), IR, loc=(0, -.53, 0), rot=(PI / 2, 0, 0), radius=.34, depth=.05, vertices=70, bevel=.01)
    K.prim("cylinder", "eb", K.pbr("drk", (.004, .004, .004), .9), IR, loc=(0, -.56, 0), rot=(PI / 2, 0, 0), radius=.16, depth=.04, vertices=50)
    K.prim("uv_sphere", "eb", K.pbr("cat", (1, 1, .95), .2, emit=(1, 1, .9), es=2.), IR, loc=(-.10, -.585, .13), radius=.045, segments=20, ring_count=12)
    LD = []
    for q in (-1, 1):                                                                      # lids of rock
        L = K.prim("uv_sphere", "ld", K.pbr("ldm", (.50, .22, .07), .95, bump=1., bscale=6), EB, scale=(1.06, .68, .80), segments=80, ring_count=40)
        K.keep(L, (lambda c: c.z > .01) if q > 0 else (lambda c: c.z < -.01))
        LD.append((L, q))
    b = H_.burghi()
    CP = bpy.data.objects["cap"]
    PD = K.empty("pd", (0, 0, 0))
    K.tube("pd", [(0, 0, -.20), (0, 0, 0), (0, 0, .30)], .016, K.pbr("bdw", (.34, .13, .04), .45, coat=.4), PD)
    K.prim("cylinder", "pd", K.pbr("prt", H_.RED, .55), PD, loc=(0, 0, .46), rot=(PI / 2, 0, 0), radius=.19, depth=.02, vertices=60)
    K.prim("cylinder", "pd", K.pbr("cre", H_.CREAM, .6), PD, loc=(0, -.004, .46), rot=(PI / 2, 0, 0), radius=.13, depth=.022, vertices=60)
    import race as R
    DU = R.Dust(26, (1, .86, .62), 3, .30)
    K.light("SPOT", (-2.5, -4, 4), 900, (1, .86, .6), .3, (1.5, 2.4, 2.5), angle=34, blend=.6)
    d = T.we(5) - T.w(5) + .3
    h0 = d * .40

    def anim(t, lt, u):
        op = ease(seg(lt, h0, h0 + .35)) - .25 * math.sin(PI * seg(lt, h0 + .9, h0 + 1.1))
        for L, q in LD:
            L.rotation_euler.x = -q * lerp(.0, 1.05 if q > 0 else .55, op)
        IR.rotation_euler = (.38, 0, -.38 + .05 * math.sin(lt * 4))
        s = T.amp(t, "B")
        bl = seg(lt, d * .80, d * .92)
        place(b, -.75 - .15 * bl, -.05, .03 * abs(math.sin(lt * 8)), .85)
        b.rotation_euler.y = -.25 * bl
        C.act(t, s, look=(.7, lerp(.2, .9, op)), wide=.3 + .7 * op, brow=lerp(-.3, -1., op), yaw=lerp(-.5, -.1, op), nod=-.16 * op, arms=(1.0 + .4 * math.sin(lt * 9), 2.15 + .15 * math.sin(lt * 9)), blink=lt - .5)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        PD.location, PD.rotation_euler = (p.x, p.y - .03, p.z + .02), (0, .20 * math.sin(lt * 9), .3)
        CP.location = (0 - .9 * bl * bl, .0, .435 + .7 * bl)
        CP.rotation_euler = (0, -3 * bl, 0)
        DU.move(t, (1.2, 1.9), (-1, -.5), bl * 1.2, 2.2)
        cam((lerp(-2.6, -.9, ease(u)), lerp(-4.0, -4.8, u), lerp(.65, 1.0, u)), (lerp(-.1, .45, ease(seg(lt, h0 - .3, h0 + .5))), .5, lerp(1.25, 1.85, ease(seg(lt, h0 - .3, h0 + .5)))), 23, roll=lerp(-.05, .07, u))
        return {}
    return anim


def wavefolk(par=None, s=1.):
    """The ocean as a guest: a big wave with a curl for hair, two eyes and two hands of water."""
    E = K.empty("wv", (0, 0, 0), par)
    E.scale = (s,) * 3
    wm = K.pbr("wvm", (.01, .36, .40), .06, coat=1., emit=(0, .26, .28), es=.40, sss=.3, bump=.25, bscale=5.)
    fo = K.pbr("foa", (.92, .98, .94), .8, bump=.6, bscale=14)
    V.lathe("wv", [(1.5, -.4), (1.25, .1), (.98, .55), (.86, 1.0), (.80, 1.45), (.62, 1.85), (.34, 2.08), (0, 2.14)], wm, E, n=90, sy=.75, wave=.05, k=7)
    K.tube("wv", [(-.62, 0, 1.68), (-.25, -.10, 2.12), (.30, -.16, 2.32), (.78, -.22, 2.16), (.90, -.28, 1.86), (.70, -.32, 1.74)], .24, fo, E, [.7, 1.2, 1.25, 1., .6, .2])
    for i in range(16):
        a = i / 16 * 2 * PI
        K.prim("ico_sphere", "wv", fo, E, loc=(1.38 * math.cos(a), 1.05 * math.sin(a), .02), scale=(.26, .24, .15), subdivisions=3)
    EY = H_.Z5.eyes(E, .17, .25, -.60, 1.42)
    MO = K.prim("uv_sphere", "wv", K.pbr("sumo", (.26, .03, .005), .5), E, loc=(0, -.67, 1.02), scale=(.14, .05, .05), segments=30, ring_count=18)
    HD = []
    for q in (-1, 1):
        A = K.empty("wa", (q * .74, -.30, 1.05), E)
        K.tube("wv", [(0, 0, 0), (q * .22, -.22, -.02), (q * .16, -.52, .10)], .13, wm, A, [1.1, .9, .8])
        K.prim("ico_sphere", "wv", wm, A, loc=(q * .14, -.60, .13), scale=(.19, .17, .18), subdivisions=4)
        for k in range(3):
            K.prim("ico_sphere", "wv", fo, A, loc=(q * .14 + .09 * (k - 1), -.74, .16), scale=(.05, .05, .06), subdivisions=3)
        HD.append((A, q))
    return E, EY, MO, HD


def s_knock(S, T):
    """The ocean behind the door knocks and knocks: a cut through the wall; left the sea stands to the top, a big wave in it with fists of water bangs on the rock; at every bang pebbles jump on the dry side, and the small crab puts them back."""
    H_.air("day", tgt=(0, 0, 1.5), sunx=14, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 19, 130)
    DM = K.empty("dm", (.15, .4, 0))
    n = 70
    v = []
    for sy in (-1, 1):
        for j in range(n):
            z_ = 3.6 * j / (n - 1)
            for sg in (-1, 1):
                v.append((sg * (.62 - .055 * z_ + .09 * K.fbm(z_ * 2, sg * 3, sy, 4)), sy * 1.3, z_))
    f = []
    for j in range(n - 1):
        a = 2 * j
        f += [(a, a + 1, a + 3, a + 2), (2 * n + a, 2 * n + a + 2, 2 * n + a + 3, 2 * n + a + 1), (a, a + 2, 2 * n + a + 2, 2 * n + a), (a + 1, 2 * n + a + 1, 2 * n + a + 3, a + 3)]
    f.append((2 * n - 2, 2 * n - 1, 4 * n - 1, 4 * n - 2))
    o = K.mesh("dm", v, f, TB.painted("dmm", .95, .8, 5.), DM, smooth=False)
    TB.paint(o, lambda c, nn: H_.strata(c.z, c.x, c.y, .40))
    WB = K.prim("cube", "wb", K.pbr("wtk2", (.01, .40, .43), .05, coat=1., alpha=.50, emit=(0, .30, .32), es=.5), None, loc=(-4.9, .5, 1.55), scale=(4.5, 1.2, 1.6), size=2)
    E, EY, MO, HD = wavefolk(None, 1.25)
    FO = [K.prim("ico_sphere", "fo", K.pbr("foa", (.92, .98, .94), .8, bump=.6, bscale=14), None, subdivisions=3, scale=(.22, .3, .10)) for _ in range(20)]
    PB = [(K.prim("ico_sphere", "pb", K.pbr("pbm", (.62, .30, .10), .9, bump=.6, bscale=12), None, subdivisions=2, radius=random.Random(i).uniform(.03, .08)), random.Random(i + 7).uniform(.6, 1.7), random.Random(i + 17).uniform(-.9, .5), random.Random(i + 27).uniform(.6, 1.)) for i in range(24)]
    CR = H_.crabs(1, (1.55, -.55, 0), 1.6, towels=False)
    b = H_.burghi()
    per = .62

    def anim(t, lt, u):
        c = (lt / per) % 1
        i = int(lt / per)
        hit = math.exp(-7 * c)
        E.location, E.rotation_euler = (-1.95 + .10 * hit, -.95, -.05), (0, .05 * hit, .75)
        for A, q in HD:
            on = (i % 2 == 0) == (q > 0)
            A.rotation_euler = (-.5 + (.9 * math.sin(PI * c) if on else 0) - .2, 0, .25)
        H_.Z5.look(EY, .6, .1, .17, lt - 1.1, .25)
        MO.scale = (.15, .05, .04 + .10 * hit)
        DM.rotation_euler.y, DM.location.x = .022 * hit, .15 + .03 * hit
        for k, o_ in enumerate(FO):
            o_.location = (-8.5 + .42 * k, -.45 + .3 * math.sin(k), 3.16 + .06 * math.sin(t * 3 + k * 1.7) + .12 * hit * (k > 15))
        for o_, x, y, a in PB:
            j = 1.5 * a * c * per - 4.9 * (c * per) ** 2
            o_.location = (x + .2, y, .05 + max(0, j))
            o_.rotation_euler = (lt * 3 * a, i + a, 0)
        for E_, mv, h in CR:
            mv(lt * 1.4, .6)
            E_.location.z = .12 * max(0, math.sin(PI * min(1, c * 2.2)))
        place(b, 2.35, .45, .06 * hit, -.75)
        C.act(t, 0, look=(-.7, .4), wide=.6 + .3 * hit, brow=.4, arms=(1.0 + .4 * hit, 1.0 + .4 * hit), blink=lt - 1.9)
        cam((lerp(2.4, -.5, ease(u)), lerp(-5.4, -6.4, u), lerp(1.0, 1.8, u)), (lerp(.1, -.10, u), 0, lerp(1.65, 1.60, u)) , 23, roll=lerp(.06, -.05, u) + .012 * hit)
        return {}
    return anim


def s_bad(S, T):
    """And nobody opens? A bad hotel! The wave leans over the wall with a small suitcase on its head and rings the desk's bell; Burghi in front bows and shakes the book of guests."""
    H_.air("day", tgt=(0, 0, 1.5), sunx=-14, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 6, 19, 130)
    o = K.terrain("wl", TB.painted("dmm", .95, .8, 5.), (16, 4), 180, lambda x, y: 1.75 * seg(y, -1.6, -1.1) ** .5 * (1 + .12 * K.fbm(x * .8, y, 2, 5)) - .05 + .06 * K.fbm(x * 3, y * 3, 1, 3))
    o.location.y = 3.0
    TB.paint(o, lambda c, nn: H_.strata(c.z, c.x, c.y, .32))
    E, EY, MO, HD = wavefolk(None, 1.35)
    CS = H_.suitcase((.0, .0, 2.42), .8, (.70, .14, .03), E)
    H_.desk((.72, .15, 0))
    BE = H_.bell(None, (.55, .10, .90), 1.6)
    b = H_.burghi()
    BK = K.empty("bk", (0, 0, 0))
    for q in (-1, 1):
        K.prim("cube", "bk", K.pbr("bkc", (.70, .12, .03), .6), BK, loc=(q * .11, 0, 0), rot=(0, 0, q * .12), scale=(.11, .012, .15), size=2, bevel=.008)
        K.prim("cube", "bk", K.pbr("bkp", H_.CREAM, .8), BK, loc=(q * .105, .018, 0), rot=(0, 0, q * .12), scale=(.10, .012, .14), size=2)
    SP = [(K.prim("uv_sphere", "sp", K.pbr("wtx2", (.02, .50, .50), .05, coat=1., emit=(0, .4, .4), es=.5), None, segments=14, ring_count=10), random.Random(i).uniform(-1, 1), random.Random(i + 9).random()) for i in range(18)]

    def anim(t, lt, u):
        c = (lt / .5) % 1
        sl = math.sin(lt * 2.2)
        E.location, E.rotation_euler = (.75 + .08 * sl, 2.55, .30 + .08 * math.sin(lt * 3)), (.20, .06 * sl, -.10)
        HD[0][0].rotation_euler = (.15 + .35 * math.sin(PI * c), 0, 0)
        HD[1][0].rotation_euler = (-.9, 0, .3 * math.sin(lt * 6))
        H_.Z5.look(EY, -.3, -.7, .17, lt - .8, .2)
        MO.scale = (.10, .05, .03 + .02 * sl)
        for o_, x, a in SP:
            f = (lt * .9 + a) % 1
            o_.location, o_.scale = (.75 + 1.1 * x, 1.45 - .3 * f, 1.8 + .5 * f - 2.2 * f * f), (.04,) * 3
        s = T.amp(t, "B")
        w = math.sin(lt * 11)
        place(b, -.75, .0, .03 * abs(w), .35)
        C.act(t, s, look=(.3, .5), wide=.5, brow=-.9, yaw=.25 * math.sin(lt * 2.7), nod=.05, arms=(1.7 + .15 * w, 1.7 + .15 * w), blink=lt - 1.4)
        bpy.context.view_layer.update()
        p, q = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        BK.location, BK.rotation_euler = ((p.x + q.x) / 2, min(p.y, q.y) - .04, (p.z + q.z) / 2 + .06), (-.2, .10 * w, .35)
        cam((lerp(-1.9, .3, ease(u)), lerp(-3.8, -4.6, u), lerp(.9, 1.45, u)), (lerp(-.1, .1, u), .5, lerp(1.4, 1.62, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_alone(S, T):
    """The sea stays alone, with the Sun. A blue sea with two worried eyes lies in its bowl; the last trickle from the left dries; behind the rim she rises, bigger and bigger, with a hat and a very friendly smile."""
    H_.air("dusk", tgt=(0, 0, .6), sunx=0, y=60, z=-8, disc=False)
    def h(x, y):
        a = (x / 4.6) ** 2 + (y / 2.5) ** 2 + .18 * K.fbm(x * .5, y * .5, 1, 4)
        return .55 * seg(a, .75, 1.5) + .28 * K.fbm(x * .6, y * .6, 4, 5) * seg(a, .9, 1.6) - 1.0 * (1 - seg(a, .45, 1.0)) - .10
    G = K.terrain("bs", TB.painted("bsm3", .95, .7, 5.), (26, 15), 200, h)
    G.location.y = 2
    for w in G.data.vertices:
        w.co.z = h(w.co.x, w.co.y)
    TB.paint(G, lambda c, n: H_.SALT if c.z < -.35 else TB.mix((.92, .70, .40), H_.strata(c.z, c.x, c.y, .22), seg(c.z, -.2, .1)))
    WS = K.terrain("ws", K.pbr("wsq", (.01, .34, .38), .08, coat=1., emit=(0, .22, .24), es=.45), (9.4, 5.2), 110, lambda x, y: 0)
    WS.location = (0, 2, 0)
    P0 = np.array([tuple(v.co) for v in WS.data.vertices])
    EY = H_.Z5.eyes(None, .26, .36, .6, .28)
    MO = K.tube("mo", [(-.14, .42, -.03), (0, .40, .0), (.14, .42, -.03)], .025, K.pbr("sumo", (.26, .03, .005), .5), None)
    SU = H_.Sun((1.2, 13, -2), 3.0)
    K.light("POINT", (1.0, 8, 3.5), 900, (1, .62, .22), 1.)
    TR = [K.prim("uv_sphere", "tr", K.pbr("wtx2", (.02, .50, .50), .05, coat=1., emit=(0, .4, .4), es=.5), None, segments=16, ring_count=10) for _ in range(8)]
    d = T.we(8) - T.w(8) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .35, d * .95))
        lv = lerp(-.02, -.12, u)
        co = P0.copy()
        co[:, 2] = lv + .035 * np.sin(P0[:, 0] * 3 + t * 2.6) + .03 * np.sin(P0[:, 1] * 4 - t * 2) + .02 * np.sin((P0[:, 0] + P0[:, 1]) * 7 + t * 4)
        WS.data.vertices.foreach_set("co", co.astype(np.float32).ravel())
        WS.data.update()
        SU.R.location = (lerp(3.4, 1.6, k), 13, lerp(-2.6, 3.4, k))
        SU.set(t, look=(-.4 * k, -.7), wide=.2, mouth=lerp(0, .7, seg(lt, d * .8, d)), blink=lt - d * .75, nod=.15)
        H_.Z5.look(EY, lerp(-.7, .5, seg(lt, d * .3, d * .45)), lerp(-.1, .8, k), .26, lt - .9, .3 + .7 * k)
        for i, o in enumerate(TR):                                                         # the last drops over the sill on the left
            f = (lt * .7 + i / 8) % 1
            o.location, r = (-5.0 + 1.1 * f, 1.6, .55 - .15 * f - .55 * f * f), .07 * (1 - seg(lt, d * .3, d * .6))
            o.scale = (r + .0005,) * 3
        cam((lerp(-2.4, .3, ease(u)), lerp(-5.2, -6.4, u), lerp(1.3, 2.2, u)), (lerp(-.4, .55, ease(u)), 3, lerp(.4, 1.55, ease(u))), 24, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_nice(S, T):
    """And what of it? The Sun is nice. He lies in the deck chair with sunglasses and a tin reflector round his neck; behind him, very close, her chin on her hand of fire, she looks over his shoulder at his lemonade."""
    H_.air("day", tgt=(0, 0, .9), sunx=0, y=60, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(46, 5, 23, 130)
    SU = H_.Sun((1.35, 4.2, 1.7), 1.5)
    K.light("POINT", (.9, 2.2, 2.0), 90, (1, .60, .22), .6)
    CH = chair((-.35, .10, 0), .45, (.02, .30, .28), 1.15)
    b = H_.burghi()
    HD = bpy.data.objects["b_head"]
    GS = K.empty("gs", (0, -.335, .17), HD)
    bk = K.pbr("sgk", (.01, .01, .012), .08, coat=1.)
    for q in (-1, 1):
        K.prim("cylinder", "gs", bk, GS, loc=(q * .145, -.02, 0), rot=(PI / 2, 0, 0), radius=.135, depth=.03, vertices=50, bevel=.008)
    K.tube("gs", [(-.05, -.02, .05), (0, -.03, .06), (.05, -.02, .05)], .014, H_.GOLD(), GS)
    TB_ = K.prim("cylinder", "tb", K.pbr("dkw2", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6), None, loc=(.85, .05, .52), radius=.26, depth=.03, vertices=60)
    K.tube("tb", [(.85, .05, 0), (.85, .05, .25), (.85, .05, .5)], .025, H_.GOLD())
    GL = K.empty("gl", (.85, .05, .535))
    V.lathe("gl", [(0, .01), (.075, .01), (.10, .27), (.11, .27), (.085, 0), (0, 0)], K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.18), GL, n=50)
    LQ = K.prim("cylinder", "gl", K.pbr("lem", (1, .74, .08), .06, coat=1., alpha=.85, emit=(1, .6, .05), es=.3), GL, radius=.082, depth=1., vertices=50)
    K.prim("cylinder", "gl", K.pbr("lms", (1, .80, .16), .5, bump=.3, bscale=30), GL, loc=(.10, 0, .27), rot=(PI / 2, .3, 0), radius=.065, depth=.014, vertices=40)
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .15, d * .7))
        SU.R.location = (lerp(1.9, 1.05, k), lerp(5.4, 2.7, k), lerp(1.5, 1.95, k))
        SU.set(t, look=(lerp(-.4, -.1, k), lerp(-.3, -1., k)), wide=.3 * k, mouth=.15 + .5 * k, blink=lt - .8, tilt=-.15 * k, nod=.22 * k)
        place(b, -.42, .20, .30, .45)
        b.rotation_euler.x = -.45
        C.act(t, T.amp(t, "B"), look=(0, 0), wide=0, brow=.6, nod=.30, yaw=.12 * math.sin(lt * 2.2), arms=(.9, 1.0 + .7 * math.sin(PI * seg(lt, .3, 1.2))), blink=9)
        h = .20 * (1 - .75 * seg(lt, d * .3, d)) + .004
        LQ.scale, LQ.location = (1, 1, h), (0, 0, .015 + h / 2)
        cam((lerp(-1.6, .2, ease(u)), lerp(-3.0, -3.3, u), lerp(.75, 1.25, u)), (lerp(-.15, .22, u), .3, lerp(1.0, 1.22, u)), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_thirst(S, T):
    """Nice? She is the thirstiest guest in the world! She fills the sky; out of her mouth a striped straw comes down to the horizon, and with one pull the pools before Ziad's feet run empty; his hat is drawn along."""
    H_.air("noon", tgt=(0, 0, 1), sunx=0, y=70, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(60, 3.4, 25, 150)
    SU = H_.Sun((2.4, 26, 9.4), 7.2, es=.75)
    ST = H_.straw([(2.45, 19.4, 5.75), (2.1, 17.0, 4.9), (1.3, 14.0, 3.0), (.9, 9.0, .9), (.8, 7.2, .05)], .26)
    PL = [H_.pool((x, y, .012 + .001 * i), r, (.02, .42, .30), 30 + i) for i, (x, y, r) in enumerate(((.8, 6.8, 2.3), (-3.0, 7.6, 1.5), (3.8, 4.6, 1.3)))]
    z = H_.ziad((-.72, .15, 0), .35)
    b = H_.burghi()
    BL = [(K.prim("uv_sphere", "bl", K.pbr("wtx2", (.02, .50, .50), .05, coat=1., emit=(0, .4, .4), es=.5), None, segments=20, ring_count=12, radius=1), i / 9) for i in range(9)]
    P = [Vector(p) for p in ((.8, 7.2, .05), (.9, 9.0, .9), (1.3, 14.0, 3.0), (2.1, 17.0, 4.9), (2.45, 19.4, 5.75))]
    d = T.we(10) - T.w(10) + .3

    def anim(t, lt, u):
        g = seg(lt, d * .35, d * .5)
        SU.set(t, look=(-.2, -.9), wide=.3 + .5 * g, mouth=lerp(.5, .12, g), blink=lt - .7, nod=.25, tilt=.05 * math.sin(lt * 2))
        for i, o in enumerate(PL):
            q = 1 - .80 * ease(seg(lt, d * .40, d * 1.0))
            try:
                o.scale = (q, q, 1)
            except AttributeError:
                pass
        for o, a in BL:                                                                    # gulps run up the straw
            f = (lt * .9 + a) % 1
            j = min(3, int(f * 4))
            o.location = P[j].lerp(P[j + 1], f * 4 - j)
            o.scale = (.36 * g + .0005,) * 3
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((.24, -.10, 1.80, .5, .4), (-.40, -.30, 1.06, .4, .5)), k)
        K.face(z, brows=.7, lids=-.1, jaw=T.amp(t, "Z"), yaw=-.15, pitch=-.02, blink=lt - 1.4)
        z.rotation_euler.x = -.05 * g
        S3.wear(z)
        place(b, .70, .0, 0, lerp(-.2, 2.7, ease(seg(lt, .2, .7))))
        C.act(t, 0, look=(0, .8), wide=1., brow=-.8, nod=-.25 * g, arms=(1.4, 1.4), blink=9)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.4, -4.6, u), lerp(.65, 1.05, u)), (lerp(-.1, .20, u), .5, lerp(1.45, 1.95, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim
