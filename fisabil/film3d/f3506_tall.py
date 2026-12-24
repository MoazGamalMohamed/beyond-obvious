"""FILM 35, scene 6: taller than my house.

Lines: 0 B good morning Pariku! come, let us measure you! | 1 Z look up | 2 B up... up... oh my mother! | 3 Z fifty metres! and he is one day old! | 4 B he grew fast! shall I make him a bigger hat? | 5 Z after a week he passed a hundred metres | 6 B my ruler was used up on the first day! | 7 Z after eight months he was higher than the Eiffel tower! | 8 B and I in eight months have not grown one single screw! | 9 Z do not cry. he does not eat as we do"""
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
SOURCES = [(3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_morning)), dict(t0=w(1) - .3, f=live(s_look)), dict(t0=w(2) - .3, f=live(s_up)), dict(t0=w(3) - .3, f=live(s_fifty)),
            dict(t0=w(4) - .3, f=live(s_hat)), dict(t0=w(5) - .3, f=live(s_week)), dict(t0=w(6) - .3, f=live(s_ruler)), dict(t0=w(7) - .3, f=live(s_tower)),
            dict(t0=w(8) - .3, f=live(s_screw)), dict(t0=w(9) - .3, f=live(s_cry))]


def fills(k=1.):
    K.light("AREA", (-2.2, -1.4, 2.6), 60 * k, (1, .82, .52), 1., (0, 2.2, .9)).visible_glossy = False


def s_morning(S, T):
    """Good morning! a door in the morning sun swings open; Burghi comes out with the measuring stick on the shoulder like a flag, a towel... a tape round the neck, sets it up in the maize, licks... polishes a pencil."""
    M.ground("mrn35", .95, furrow=.03)
    fills()
    E, d = M.house((-1.4, 4.0, 0), 1.05, .20, 2, 0)
    b = M.burghi()
    st = M.stick((0, 0, 0), 1.5)

    def anim(t, lt, u):
        d.rotation_euler.z = -1.6 * ease(seg(u, 0, .16))
        k = ease(seg(u, .06, .55))
        q = ease(seg(u, .60, .74))
        x, y = lerp(-1.15, .30, k), lerp(3.6, 2.3, k)
        hop = .07 * abs(math.sin(7 * t)) * (0 < k < 1)
        bu(T, t, lt, b, x, y, lerp(.7, -.1, k), z=.03 + hop, look=(.3, .2 + .3 * q), wide=1.05, brow=.6, tilt=.07 * math.sin(6 * t), arms=(1.7, lerp(2.0, 1.4, q)), blink=lt - 1.)
        st.location = (x + lerp(.36, .62, q), y - .16, lerp(.62, 0, q) + hop)
        st.rotation_euler = (0, lerp(-.75, 0, q), 0)
        dolly(u, (-1.05, -.75, .85), (.15, -1.0, 1.05), (-.20, 3.0, .80), (.30, 2.6, .88), 22, (-.05, .05))
        return {}
    return anim


def s_look(S, T):
    """Look up: Ziad's face, a big shadow slides over it from the hair to the chin; the eyes climb; the finger points past the edge of the picture; ash corns drop on the shoulders."""
    M.ground("mrn35", .75)
    fills(1.3)
    for i in range(16):
        M.maize((-3 + .4 * i, 4.8 + .4 * math.sin(3 * i), 0), 1.8, i)
    z = M.ziad((0, 2.3, 0), .12)
    D = W.Dots(160, (.12, .09, .07), .05, "ash")
    r = np.random.default_rng(3).random((160, 4))
    sh = box(mat("w_shd", (.02, .02, .02), 1), None, (0, 0, -9), (6, .05, 6), bevel=0)

    def anim(t, lt, u):
        sh.location = (-3.2, 3.8 - 5.0 * ease(seg(u, .1, .8)), 7.0)
        k = ease(seg(u, .15, .55))
        q = (r[:, 0] + .45 * t) % 1
        D.set(np.stack([2.6 * (r[:, 1] - .5), 1.5 + 1.8 * r[:, 2], 2.4 * (1 - q)], -1), .008 + .010 * r[:, 3])
        zi(T, t, z, (lerp(.30, .34, k), lerp(-.42, -.30, k), lerp(1.0, 1.86, k), 2.6 * k, .1), RR, 1, yaw=.22 * k, pitch=lerp(.10, -.38, k), brows=.6, blink=lt - .5)
        dolly(u, (-.45, -.30, 1.15), (-.10, .05, 1.10), (.05, 2.2, 1.32), (.10, 2.2, 1.45), 22, (-.05, .04))
        return {}
    return anim


def s_up(S, T):
    """Up... up...: from behind Burghi's brim the camera climbs along the stick (which ends), along the black flank, up, up, to the glowing mouth that breathes out over the whole sky; the hat falls off backwards."""
    M.ground("mrn35", .85)
    fills()
    cn = M.Cone((.35, 13.0, 0), 4, 240, 70, 260, 60, watt=500)
    b = M.burghi(hat=False)
    h = M.straw(None, 1.22, K.pbr("w_bnd", (.020, .20, .10), .7))
    st = M.stick((.66, 2.55, 0), 1.5)                                           # noqa: F841
    for i in range(12):
        M.maize((-4 + .7 * i, 6.0 + .4 * math.sin(3 * i), 0), 1.5, i)

    def anim(t, lt, u):
        cn.set(t, 5.6, 5.4, .5 + .5 * math.sin(3 * t), smk=1.1, sh=5.2, ss=1.15, sw=1.6, bs=.8)
        k = ease(seg(u, .08, .80))
        bu(T, t, lt, b, 0, 2.3, PI - .25, z=.03, look=(0, .8 * k), wide=1.4, brow=.9, nod=-.42 * k, arms=(1.2 + .7 * k, 1.2 + .7 * k), blink=9)
        f = seg(u, .50, .80)
        h.location, h.rotation_euler = (0, 2.3 - .28 * k - .5 * f, 1.42 - .05 * k - 1.25 * f * f), (.30 * k + 2.4 * f, 0, 0)
        dolly(k, (-.35, -.65, 1.30), (-.15, .10, .75), (.20, 6, 1.35), (.30, 9, 3.6), 21, (-.04, .06))
        return {}
    return anim


def s_fifty(S, T):
    """Fifty metres! next to the cone, real scale: a house, then a second house on it, a third... a tower of village houses stacks up like toys beside the mountain until it is as high; the top one wobbles."""
    M.ground("mrn35", .95)
    fills()
    cn = M.Cone((1.35, 7.8, 0), 4, 200, 60, 220, 50, watt=300)
    H_ = [M.house((0, 0, -9), .42, .2 * math.sin(4 * i), i % 4, .6)[0] for i in range(9)]
    f = M.farmer((-1.0, 3.4, 0), -.2)

    def anim(t, lt, u):
        cn.set(t, 3.3, 3.0, .5 + .5 * math.sin(3 * t), smk=1., sh=4.0, ss=.8, bs=.9)
        n = seg(u, .02, .72) * 9.4
        for i, e in enumerate(H_):
            q = max(0, min(1, n - i))
            w = .05 * math.sin(3 * t) * (i / 8) ** 2 * (n > i)
            e.location = (-1.75 + w * 2, 7.0, .40 * i + 2.4 * (1 - q) ** 2 if q > 0 else -9)
            e.rotation_euler.y = w
        f.pose(t, look=(-.2, .6), yaw=-.3, nod=-.22 * seg(u, .1, .7), wide=.9, brow=.9, a=(.36, -.30, 1.1), b=(-.36, -.30, 1.1), blink=lt - 1.)
        f.R.rotation_euler.z = PI + .25
        dolly(u, (-.65, -.75, .85), (.35, -1.35, 1.35), (-.20, 6, 1.30), (-.05, 6, 1.75), 21, (-.05, .05))
        return {}
    return anim


def s_hat(S, T):
    """A bigger hat? Burghi drags a straw hat as wide as a cart wheel... as a pond, puts it up on a pole; the giant hat hovers for a moment over the crater, smoke lifts it, it sails away like a flying saucer."""
    M.ground("mrn35", .95)
    fills()
    cn = M.Cone((.5, 9.0, 0), 4, 160, 60, 200, 50, watt=300)
    b = M.burghi()
    H = M.straw(None, 3.6, K.pbr("w_bnd", (.020, .20, .10), .7))
    pl = K.tube("pol", [(0, 0, 0), (0, 0, 1)], .022, O.WOOD(1))

    def anim(t, lt, u):
        cn.set(t, 2.5, 2.7, .5 + .5 * math.sin(3 * t), smk=.9, sh=3.6, ss=.7, bs=.9)
        k = ease(seg(u, .05, .42))
        f = seg(u, .52, 1.)
        p = Vector((lerp(-.9, .45, k), lerp(3.2, 7.6, k), lerp(1.0, 2.75, k)))
        p += Vector((2.4 * f * f, -1.5 * f, 1.0 * math.sin(PI * .6 * f) + .05 * math.sin(6 * t)))
        H.location, H.rotation_euler = p, (.25 * math.sin(3 * t) * f, .35 * f, 5 * f)
        a = Vector((-.62, 2.15, .95))
        A.pts(pl, [tuple(a), tuple(a + (Vector((lerp(-.9, .30, k), lerp(3.2, 6.8, k), lerp(1.0, 2.6, k))) - a) * (1 - .35 * min(1, 2 * f)))])
        bu(T, t, lt, b, -.95, 2.3, lerp(.5, .75, f), z=.03, look=(.5, .4 + .3 * f), wide=1.1 + .3 * f, brow=.5 + .4 * f, nod=-.12, arms=(1.9, 2.3), blink=lt - 1.4)
        dolly(u, (.85, -.95, .90), (.15, -1.15, 1.10), (-.25, 4, 1.15), (.05, 5, 1.55), 22, (.05, -.05))
        return {}
    return anim


def s_week(S, T):
    """After a week: seven days in one sweep: sun, night, sun, night: the shadows run round the house like clock hands; with each day the mountain jumps up a step, the maize before it sinks in grey."""
    P.air("mrn35", .35)
    M.house((-1.6, 5.0, 0), 1.0, .2, 1, .8)
    gs = K.mesh("fld", *_plane(), M.ERDE())                                     # noqa: F841
    PL = [M.maize((-3.6 + .42 * i, 4.2 + .35 * math.sin(3 * i), 0), 1.5, i) for i in range(18)]
    ap = K.mesh("asp", *_plane(), M.ASCHE())
    cn = M.Cone((1.3, 11.0, 0), 4, 220, 70, 260, 60, watt=500)
    sn = K.light("AREA", (0, 0, 9), 900, (1, .78, .42), 1.5, (0, 5, 0))
    sn.visible_glossy = False

    def anim(t, lt, u):
        d = u * 7
        n = int(d) + ease(min(1, (d % 1) * 2.5))
        a = 2 * PI * d
        sn.location = (7 * math.cos(a + 2.6), 3 - 3 * abs(math.sin(a)), 1.5 + 5.5 * max(0, math.sin(a + 2.6)))
        sn.rotation_euler = (Vector((0, 5, 0)) - sn.location).to_track_quat("-Z", "Y").to_euler()
        day = .5 + .5 * math.sin(a)
        sn.data.energy = 90 + 1200 * day
        cn.set(t, 1.6 + .45 * n, 1.7 + .45 * n, .5 + .5 * math.sin(5 * t), smk=1., sh=5, ss=.9, sw=1.3, bs=.8)
        ap.location.z = -.03 + .055 * n
        for i, e in enumerate(PL):
            e.rotation_euler = (.05 * math.sin(5 * t + i), .18 * (n / 7) * math.sin(3 * i), 0)
            e.scale = (1, 1, 1 - .5 * n / 7)
        dolly(u, (-.75, -1.2, 1.10), (.60, -1.45, 1.60), (.05, 6, 1.35), (.15, 7, 2.0), 21, (-.06, .05))
        return {}
    return anim


def _plane(n=70):
    x, y = np.meshgrid(np.linspace(-26, 26, n), np.linspace(-6, 60, n))
    z = .05 * CO.noise(x * .5, y * .5, 4)
    return np.stack([x, y, z], -1).reshape(-1, 3), OK.grid(n, n)


def s_ruler(S, T):
    """The ruler was used up: Burghi stands on a chair on a table on a barrel, holds the stick up against the mountain far behind: it covers it just to the knee; he pulls a tape out of the belly: it runs, runs, ends: snap, back."""
    M.ground("mrn35", .95)
    fills()
    cn = M.Cone((1.6, 14.0, 0), 4, 160, 60, 200, 60, watt=500)
    cyl(O.WOOD(0), None, (-.35, 2.4, .22), .26, .44)
    box(O.WOOD(1), None, (-.35, 2.4, .47), (.70, .55, .05), bevel=.01)
    b = M.burghi()
    st = M.stick((0, 0, 0), 1.1)
    tp = box(U.SAFF(), None, (0, 0, -9), (1, 1, 1), bevel=0)

    def anim(t, lt, u):
        cn.set(t, 6.4, 5.8, .5 + .5 * math.sin(3 * t), smk=1., sh=5, ss=1.1, sw=1.6, bs=.8)
        k = seg(u, .30, .62) - seg(u, .70, .76)
        w = .05 * math.sin(4 * t)
        bu(T, t, lt, b, -.35 + w * .3, 2.4, -.35, z=.50, look=(.6, .5), wide=1.1 + .3 * (u > .7), brow=.4 + .5 * (u > .7), tilt=w, arms=(1.4, 2.5), blink=lt - 1.)
        st.location, st.rotation_euler = (.12 + w, 2.25, 1.35), (0, .10 + w, 0)
        q = max(.01, k)
        tp.location, tp.scale = (-.05 + .9 * q * .85, 2.0, 1.30 + .9 * q * .52), (.9 * q, .003, .024)
        tp.rotation_euler = (0, -.55, 0)
        dolly(u, (-.65, -.75, 1.05), (-.05, -1.10, .90), (.15, 3, 1.35), (.30, 3, 1.55), 22, (-.06, .05))
        return {}
    return anim


def s_tower(S, T):
    """Higher than the Eiffel tower: on a cut out hill two wire drawings: an iron lace tower, light brass, grows up from the ground bar by bar; beside it the black mountain grows too, passes the flag, one puff."""
    M.ground("aft35", 1.05)
    K.light("AREA", (-3.4, 1.5, 4.4), 200, (1, .74, .36), 1.4, (-1.2, 6.5, 2.0)).visible_glossy = False
    cn = M.Cone((1.9, 8.8, 0), 4, 160, 60, 200, 50, watt=400)
    br = K.pbr("w_brs", (.66, .36, .10), .35, metal=.8, bump=.1, bscale=60)
    E = K.empty("eif", (-1.45, 7.0, 0))
    G_ = []
    lv = [0, .55, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    hw = lambda z: .62 * math.exp(-1.05 * z) + .028                                          # noqa: E731
    for i in range(7):
        g = K.empty("eg", (0, 0, lv[i]), E)
        z1 = lv[i + 1] - lv[i]
        a, c = hw(lv[i]), hw(lv[i + 1])
        r = .030 * (1 - .09 * i)
        C4 = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        for j, (x, y) in enumerate(C4):
            x2, y2 = C4[(j + 1) % 4]
            K.tube("ei", [(x * a, y * a, 0), (x * c, y * c, z1)], r, br, g)
            K.tube("ei", [(x * a, y * a, 0), (x2 * c, y2 * c, z1)], r * .5, br, g)
            K.tube("ei", [(x2 * a, y2 * a, 0), (x * c, y * c, z1)], r * .5, br, g)
            K.tube("ei", [(x * c, y * c, z1), (x2 * c, y2 * c, z1)], r * .7, br, g)
        if i in (0, 2):
            box(br, g, (0, 0, z1), (2.4 * c, 2.4 * c, .06), bevel=.01)
        if i == 0:
            for sx in (0, PI / 2, PI, 3 * PI / 2):
                e = K.empty("ar", (0, 0, 0), g)
                e.rotation_euler.z = sx
                K.tube("ei", [(-a * .82 * math.cos(q), -.50, .06 + .36 * math.sin(q)) for q in np.linspace(0, PI, 15)], .020, br, e)
        G_.append(g)
    K.tube("ei", [(0, 0, 3.5), (0, 0, 3.85)], .012, br, E)
    tip = E.children[-1]
    z = M.ziad((-.10, 2.7, 0), 0)

    def anim(t, lt, u):
        n = seg(u, .02, .45) * 7.5
        for i, g in enumerate(G_):
            q = ease(max(0, min(1, n - i)))
            g.scale = (q + .001,) * 3
        tip.scale = (1, 1, 1) if n > 7.2 else (.001,) * 3
        k = ease(seg(u, .15, .85))
        cn.set(t, 1.6 + 3.0 * k, 1.9 + 2.0 * k, .5 + .5 * math.sin(3 * t), smk=.8, sh=2.6, ss=.75, sw=1.2, bs=.7)
        g = seg(u, .1, .9)
        zi(T, t, z, (.52, -.22, lerp(.9, 1.70, g), .8, .1), (-.50, -.22, lerp(.9, 1.42, min(1, 2 * g)), .8, .1), 1, yaw=.35 * math.sin(2.2 * t), pitch=-.05, brows=.5, blink=lt - 1.)
        dolly(u, (.55, -1.35, .85), (-.35, -1.55, 1.15), (.0, 6, 1.55), (.05, 6, 1.95), 21, (.05, -.05))
        return {}
    return anim


def s_screw(S, T):
    """Not one screw: the door post of the house with pencil marks: Burghi stands with the back to it, a book flat on the hat, reaches up, turns: the new mark sits exactly on the old eleven; the lip... the brows fall."""
    P.air("mrn35", .8)
    fills(1.2)
    wl = K.pbr("w_wl1", M.WALLS[0], .92, bump=.5, bscale=7, col2=tuple(.75 * q for q in M.WALLS[0]), cscale=2)
    box(wl, None, (0, 2.9, 1.4), (7, .16, 2.8), bevel=0)
    box(K.pbr("w_flr", (.36, .135, .050), .7, bump=.3, bscale=8, col2=(.26, .095, .034), cscale=4), None, (0, 1, -.03), (9, 5, .06), bevel=0)
    box(M.Y_G(), None, (.10, 2.74, 1.10), (.26, .16, 2.2), bevel=.012)
    for i in range(9):
        box(M.CREAM(), None, (.10, 2.655, 1.395 + .012 * (i % 3) - .006), (.20 - .016 * i, .004, .008), (0, .02 * math.sin(5 * i), 0), bevel=0)
    for i, (x, m) in enumerate(((-1.6, U.TERRA()), (-1.25, M.SAFF()), (1.55, U.TERRA()))):
        e = V.lathe("jar", [(0, 0), (.11, 0), (.18, .16), (.15, .32), (.09, .39), (.115, .43), (.08, .43), (0, .35)], m, None, n=50)
        e.location = (x, 2.5, 0)
        K.tube("stm", [(x, 2.5, .3), (x + .05, 2.5, .75), (x + .12, 2.45, .95)], .012, mat("w_stg", (.05, .22, .05), .6))
        for j in range(6):
            ball((U.SAFF(), U.TERRA())[j % 2], None, (x + .12 + .07 * math.cos(1.05 * j), 2.43, .97 + .07 * math.sin(1.05 * j)), (.034, .014, .034))
    b = M.burghi(hat=False)
    bk = box(K.pbr("w_lth", (.22, .070, .022), .6, bump=.6, bscale=40, coat=.3), None, (0, 0, -9), (.42, .30, .06), bevel=.006)

    def anim(t, lt, u):
        k = ease(seg(u, .42, .56))
        s = ease(seg(u, .64, .80))
        bu(T, t, lt, b, lerp(.10, -.42, k), lerp(2.35, 2.25, k), lerp(0, -.75, k) + .35 * s, z=.03 + .05 * (1 - k) * seg(u, .05, .3), look=(lerp(0, .7, k) * (1 - s), lerp(.75, .25, k) - .5 * s), wide=lerp(1.0, 1.3, k) - .2 * s, brow=lerp(.2, .8, k) + .18 * s, nod=.16 * s, arms=(1.0, lerp(2.7, 1.9, k) - 1. * s), blink=lt - .9)
        q = seg(u, .42, .56)
        bk.location, bk.rotation_euler = (.10 + .7 * q, 2.30, 1.43 - 1.35 * q * q), (0, 2.5 * q, 0)
        dolly(u, (.65, -.35, 1.10), (.25, .15, 1.22), (.0, 2.5, 1.05), (-.10, 2.5, 1.20), 22, (.05, -.04))
        return {}
    return anim


def s_cry(S, T):
    """Do not cry: Ziad sits down beside him on the door step, gives him his own scarf... handkerchief; Burghi blows into it: ash comes out; behind both the mountain blows into the sky, in the same moment, the same way."""
    M.ground("mrn35", .95)
    fills(1.2)
    cn = M.Cone((.3, 14.0, 0), 4, 120, 50, 160, 60, watt=400)
    box(M.CREAM(), None, (0, 2.55, .12), (2.6, .5, .24), bevel=.03)
    z = M.ziad((-.52, 2.75, -.12), .25)
    b = M.burghi()
    hk = K.pbr("w_hnk", (.70, .30, .060), .9, bump=.6, bscale=60)
    n = 24
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
    H = K.mesh("hnk", np.zeros((n * n, 3)), OK.grid(n, n), hk)
    SM = M.smoke(14, 3, (.20, .16, .12))

    def anim(t, lt, u):
        pf = max(math.exp(-5 * max(0, u - x)) * (u > x) for x in (.45, .72))
        cn.set(t, 4.6, 4.8, .2 + 1.0 * pf, smk=.7 + .6 * pf, sh=4 + 1.2 * pf, ss=1.1, sw=1.5, bs=.4 + .9 * pf)
        k = ease(seg(u, .05, .32))
        p = (lerp(-.10, .42, k), 2.02, lerp(1.05, .92, k) + .04 * pf)
        A.put(H, np.stack([p[0] + .13 * a * (1 + .15 * c), p[1] - .03 * np.sin(7 * a + 6 * t) - .10 * pf * (1 - a * a), p[2] - .02 + .13 * c + .02 * np.sin(5 * a)], -1).reshape(-1, 3))
        SM(t, (p[0], p[1] - .1, p[2]), .45 * pf, .5, .3, .4, .16)
        zi(T, t, z, (lerp(.40, .62, k), -.52, lerp(1.18, 1.10, k), .2, .2), RR, 1, yaw=.42, pitch=.10, tilt=.06, brows=.35, blink=lt - 1.2)
        bu(T, t, lt, b, .46, 2.45, -.30, z=.20 + .03 * pf, look=(-.3, .1 - .5 * pf), wide=1.05 - .3 * pf, brow=.95, nod=.10 + .12 * pf, arms=(1.7 * k + 1. * (1 - k), 1.9), blink=.05 if pf > .5 else 9)
        dolly(u, (.55, -.60, 1.15), (-.10, -.75, 1.20), (.0, 2.6, 1.05), (.0, 3, 1.25), 22, (.05, -.04))
        return {}
    return anim
