"""FILM 33, scene 2: forty times in a minute.

Lines: 0 Z we are in Venezuela, over Lake Maracaibo | 1 B one, two, three... stop! I am counting! | 2 Z it can flash forty times in one minute! | 3 B it leaves me no time to blink | 4 Z ships knew their way by it. so they called it: the lighthouse of Maracaibo | 5 B but where is the thunder? | 6 Z we are far. the light reaches us, the sound gets lost | 7 B then I make the thunder! give me the pan! | (he bangs) | 8 Z when we come nearer you will not need it"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (6, 6, "NOAA")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_globe)), dict(t0=w(1) - .3, f=live(s_count)), dict(t0=w(2) - .3, f=live(s_forty)), dict(t0=w(3) - .3, f=live(s_blink)),
            dict(t0=w(4) - .3, f=live(s_ships)), dict(t0=g(4, .52), f=live(s_name)), dict(t0=w(5) - .3, f=live(s_mute)), dict(t0=w(6) - .3, f=live(s_lost)),
            dict(t0=w(7) - .3, f=live(s_pan)), dict(t0=e(7) + .1, f=live(s_bang)), dict(t0=w(8) - .3, f=live(s_near))]


def s_globe(S, T):
    """We are in Venezuela: the Earth from space at night turns until South America's north edge comes to the front: there, one single spot winks and winks; the camera falls towards it."""
    P.air("spc32", .9)
    O.stars(500, big=2.3)(0)
    E = G.earth((0, 6, .2), 2.3, clouds=.0)
    v = np.array(G.unit(-71.6, 9.6))
    sp = ball(glow("l_spt", (1, .78, .30), 0.), E, tuple(v * 1.004), (.018,) * 3)
    rg = [ring(glow("l_rgs", (1, .56, .10), 1.6), E, tuple(v * 1.006), .045, .0035) for _ in range(2)]
    for r in rg:
        r.rotation_mode = "QUATERNION"
        from mathutils import Vector
        r.rotation_quaternion = Vector(v).to_track_quat("Z", "Y")
    l = K.light("POINT", tuple(v * 1.14), 0, (1, .76, .36), .05, None, E)

    def anim(t, lt, u):
        k = ease(seg(u, 0, .55))
        G.aim(E, lerp(-20, -71.6, k), lerp(2, 9.6, k))
        f = max(0, math.sin(13 * t)) * max(0, math.sin(3.1 * t + 1)) ** .5
        H.power(sp.data.materials[0], 14 * f)
        l.data.energy = 26 * f
        for i, r in enumerate(rg):
            q = (.7 * t + .5 * i) % 1
            r.scale = (.4 + 2.2 * q,) * 3 if u > .45 else (.0001,) * 3
        dolly(u, (1.4, -2.4, 1.2), (0, 1.3, .35), (0, 6, .25), (0, 6, .25), 23, (-.10, .02), f2=21)
        return {}
    return anim


def s_count(S, T):
    """One, two, three: Burghi at the rail of a porch with an abacus as big as he is; beads fly left and right; the sky is faster; beads begin to smoke, one jumps off."""
    oc = L.lake(.85)
    st = L.Storm()
    b = L.burghi()
    L.key(1.1, (0, 2.5, 1.))
    E = K.empty("aba", (.72, 2.2, 0))
    for x in (-.42, .42):
        box(O.WOOD(1), E, (x, 0, .72), (.05, .06, 1.44))
    for z in (.18, 1.42):
        box(O.WOOD(1), E, (0, 0, z), (.92, .07, .05))
    BD = []
    for j in range(7):
        z = .32 + .16 * j
        cyl(U.GOLD(), E, (0, 0, z), .008, .84, (0, PI / 2, 0))
        for i in range(8):
            BD.append((K.prim("torus", "bd", (U.TERRA(), U.SAFF(), U.TEAL())[j % 3], E, loc=(0, 0, z), rot=(0, PI / 2, 0), major_radius=.040, minor_radius=.026, major_segments=30), i, j, z))
    fl = ball(U.TERRA(), None, (0, 0, -5), .06)

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.4, [(.3, 0), (.9, 2), (1.5, 1), (2.1, 3), (2.6, 4)], lt, rate=1.5)
        sp = 3 + 6 * u
        for o, i, j, z in BD:
            n = (math.sin(sp * t * .8 + 1.9 * j) * .5 + .5) * 8
            o.location.x = lerp(-.36 + .056 * i, .36 - .056 * (7 - i), min(1, max(0, n - i)))
        k = .5 + .5 * math.sin(sp * t)
        bu(T, t, lt, b, -.30, 2.5, .45, z=.0, look=(.7 * math.sin(4 * t), .5 * (int(2.2 * t) % 2)), wide=1.1 + .3 * u, brow=.8 - u, tilt=.05 * math.sin(9 * t), arms=(1.3, 1.4 + .8 * k), blink=lt - .8)
        v = seg(u, .72, .98)
        fl.location = (.72 + 1.0 * v, 2.1 - .8 * v, 1.2 + 1.6 * v - 2.6 * v * v) if v > 0 else (0, 0, -5)
        dolly(u, (-.6, -1.1, 1.0), (.25, -.75, 1.35), (.15, 2.6, 1.05), (.2, 2.6, 1.15), 20, (-.05, .05))
        return {}
    return anim


def s_forty(S, T):
    """Forty in a minute: we fly over the village roofs towards the wall of light; flash after flash, forks walk over the water like legs."""
    oc = L.lake(.85)
    st = L.Storm(watt=1.4)
    L.village()

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.7, [(.25 + .32 * i, (2 * i) % 5) for i in range(12)], lt, rate=1.7, base=.05)
        dolly(u, (1.6, -1.6, 3.6), (-.5, 6.0, 3.0), (.2, 20, 3.6), (0, 30, 5.4), 21, (.07, -.05))
        return {}
    return anim


def s_blink(S, T):
    """No time to blink: Burghi holds his eyelids open with two matches; lets go: a flash: opens them again; his eyes water."""
    oc = L.lake(.8)
    b = L.burghi()
    L.key(1., (0, 2.6, 1.3))
    F = K.light("AREA", (.8, .3, 3.2), 0, (1, .84, .46), 1.4, (0, 2.6, 1.3))
    st = L.Storm(c=(3, 36), light=False)

    def anim(t, lt, u):
        oc.set(t, .04)
        f = st.set(t, 1.5, [(.55 + .62 * i, i % 5) for i in range(6)], lt, rate=1.6)
        F.data.energy = 260 * f
        c = (lt - .30) % .62
        bu(T, t, lt, b, 0, 2.6, .05, z=0, look=(.15 * math.sin(3 * t), .35), wide=1.3 if c > .20 else .55, brow=1, tilt=.07 * math.sin(5 * t), nod=-.05, arms=(2.75, 2.75), blink=c)
        dolly(u, (-.55, .2, 1.35), (.10, .75, 1.45), (0, 2.6, 1.30), (0, 2.6, 1.38), 22, (-.06, .06))
        return {}
    return anim


def s_ships(S, T):
    """Ships knew their way: old sailing ship with honey windows glides from the left through the dark, a flash shows her the narrow mouth between two rocks; she turns gently into it."""
    oc = L.lake(.75)
    st = L.Storm(c=(1.5, 40), watt=1.3)
    E = K.empty("shp", (0, 0, 0))
    L_ = O.WOOD(1)
    n = 24
    V_ = []
    for i in range(n):
        a = -1 + 2 * i / (n - 1)
        w = .42 * (1 - abs(a) ** 3) + .02
        up = .30 * abs(a) ** 2.4
        for y_, zz in ((-w, .62), (-w * .95, .30), (-w * .5, -.05), (w * .5, -.05), (w * .95, .30), (w, .62)):
            V_.append((1.5 * a, y_, zz + up))
    o = K.mesh("shp", V_, [(6 * i + j, 6 * i + 6 + j, 6 * i + 7 + j, 6 * i + 1 + j) for i in range(n - 1) for j in range(5)], L_, E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .04
    box(O.WOOD(0), E, (0, 0, .55), (2.4, .62, .03))
    box(O.WOOD(2), E, (-1.0, 0, .84), (.70, .66, .55))
    for x in (-1.2, -.98, -.76):
        box(glow("l_shw", (1, .54, .14), 1.6), E, (x, -.34, .88), (.13, .02, .16), bevel=0)
    for x, h in ((-.45, 2.3), (.55, 2.0)):
        cyl(O.WOOD(1), E, (x, 0, .6 + h / 2), .035, h)
        for z0, z1, w in ((.95, 1.75, .62), (1.80, 2.45, .46)):
            if z1 > h + .6:
                continue
            a, v = np.meshgrid(np.linspace(-1, 1, 16), np.linspace(0, 1, 10))
            q = K.mesh("sl", np.stack([x + .04 + .20 * np.sin(v * PI) * (1 - .3 * a * a), a * w, z0 + (z1 - z0) * v], -1).reshape(-1, 3), OK.grid(16, 10), U.CREAM(), E)
            q.modifiers.new("t", "SOLIDIFY").thickness = .01
    U.skerry((-3.6, 15, -.2), 2.0, 2.4, 3)
    U.skerry((4.2, 17, -.2), 2.2, 2.0, 5)
    K.light("POINT", (-1.6, 6.8, 1.2), 26, (1, .62, .22), .1).visible_glossy = False
    K.light("AREA", (-3, 1, 5), 150, (.62, 1, .74), 2., (0, 9, 1)).visible_glossy = False

    def anim(t, lt, u):
        oc.set(t, .05)
        st.set(t, 1.1, [(.8, 1), (2.0, 3), (3.0, 0)], lt)
        k = ease(u)
        x, y = lerp(-3.6, .1, k), lerp(7.6, 11.5, k ** 1.6)
        E.location = (x, y, .02 + .05 * math.sin(1.4 * t))
        E.rotation_euler = (.05 * math.sin(1.2 * t), .02 * math.sin(1.5 * t), lerp(.05, 1.15, k))
        dolly(u, (-1.8, .2, 1.4), (1.2, -.6, 2.1), (-1.4, 9, 1.4), (.2, 14, 1.9), 21, (.05, -.05))
        return {}
    return anim


def s_name(S, T):
    """The lighthouse of Maracaibo: Ziad unrolls an old chart on the canoe's bench: on the painted lake stands a small painted lighthouse without a tower: only rays... he lifts it and the real flash fills its place."""
    oc = L.lake(.85)
    st = L.Storm(c=(1.5, 34))
    c, z = L.canoe(lamp=False), L.ziad()
    L.key(1.1, (0, 3, 1.2))
    m = L.note("s33_map.png", .62, .46)
    for a in (-1, 1):
        cyl(O.WOOD(0), m, (.335 * a, 0, 0), .020, .54)

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.1, [(.5, 2), (1.3, 0), (2.2, 4)], lt)
        s = .03 * math.sin(1.6 * t)
        c.location = (-.1, 3.3, .02 + s)
        z.location = (-.25, 3.15, .07 + s)
        k = ease(seg(u, .0, .4))
        zi(T, t, z, (.30, -.46, lerp(1.0, 1.25, k), .3, .3), (-.30, -.46, lerp(1.0, 1.25, k), .3, .3), 1, yaw=.12, pitch=lerp(.2, -.04, k), brows=.8, blink=lt - 1.1)
        m.location, m.rotation_euler = (-.25, 2.64, lerp(1.0, 1.25, k) + s), (-.12, .02 * math.sin(2 * t), 0)
        dolly(u, (.75, .35, 1.55), (.20, .45, 1.45), (.0, 3.1, 1.32), (.10, 3.1, 1.42), 21, (.05, -.04))
        return {}
    return anim


def s_mute(S, T):
    """Where is the thunder? Burghi knocks on his own ear, shakes his head: a nut rattles; holds an old ear trumpet to the sky: a big fork... silence."""
    oc = L.lake(.85)
    st = L.Storm(c=(-3, 36))
    c, b = L.canoe(lamp=False), L.burghi()
    L.key(1., (0, 3, 1.2))
    h = K.empty("trp", (0, 0, 0))
    V.lathe("trp", [(.022, 0), (.026, .14), (.045, .28), (.10, .40), (.20, .48), (.21, .485)], U.GOLD(), h, n=60)

    def anim(t, lt, u):
        oc.set(t, .04)
        st.set(t, 1.1, [(.6, 0), (1.7, 3)], lt)
        s = .03 * math.sin(1.6 * t)
        c.location = (0, 3.3, .02 + s)
        k = ease(seg(u, .35, .55))
        bu(T, t, lt, b, .05, 3.2, lerp(-.1, .25, k), z=.09 + s, look=(-.4, .5), wide=1.1, brow=-.3 + .8 * k, tilt=.22 * math.sin(16 * t) * (1 - k) * (u > .08), arms=(2.5, 1.5), blink=lt - 1.)
        h.location, h.rotation_euler = (-.40, 2.98, 1.42 + s), (.5, -lerp(.4, .95, k), 0)
        h.scale = (max(.001, seg(u, .25, .4)),) * 3
        dolly(u, (.65, .1, 1.25), (.25, -.3, 1.35), (-.1, 3.3, 1.25), (-.25, 4, 1.6), 21, (-.05, .05))
        return {}
    return anim


def s_lost(S, T):
    """The light reaches us, the sound gets lost: from the far cloud two travellers start over the water: a lemon spark is here at once; the thunder, a fat round grey wave with sleepy eyes, rolls slower, gets smaller and smaller, sinks before it arrives."""
    oc = L.lake(.85)
    st = L.Storm(c=(4.5, 34), s=.9)
    z = L.ziad((-1.05, 3.0, .10), .45)
    L.key(1.5, (-.6, 3, 1.2))
    K.light("AREA", (-1.5, .5, 3.5), 420, (1, .82, .52), 1.5, (2.5, 8, .8)).visible_glossy = False
    rf = L.raft((-1.0, 3.2, .10), 1.4, 1.4)
    rf.scale = (1, 1, .5)
    B = ball(K.pbr("l_thd", (.36, .38, .24), .9, bump=.8, bscale=5, col2=(.50, .48, .30), cscale=2), None, (0, 0, 0), 1.)
    ey = H.Eyes(B, 1.0, 1.1, gap=.34, z=.20, brow=mat("l_thb", (.07, .08, .05), .9))
    TR = W.Dots(60, (1, .82, .34), 5., "lgt")

    def anim(t, lt, u):
        oc.set(t, .035)
        st.set(t, .5, [(.35, 1), (2.6, 3)], lt)
        a = np.array((3.6, 26, 2.2))
        e = np.array((-.4, 3.1, 1.45))
        v = min(1.2, max(0, lt - .40) * 3.2)
        w = np.clip(v - np.linspace(0, .25, 60), 0, 1)[:, None]
        TR.set(a + (e - a) * w, np.linspace(.055, .005, 60) * (.02 < v < 1.19) * (.35 + .9 * (1 - w[:, 0])))
        k = seg(u, .10, .92)
        s = lerp(1.7, .16, k ** .8)
        B.location = (lerp(3.2, .75, k), lerp(11, 4.0, k), s * .75 + .30 * abs(math.sin(5 * t)) * (1 - k) - .55 * seg(u, .85, 1.))
        B.scale = (s, s, s * (1 - .10 * abs(math.sin(5 * t + .8))))
        ey.set((-.5, -.1), .75 - .35 * k, lt - 1.6, .6)
        zi(T, t, z, (.55, -.24, 1.20, .1, .8), RR, 1, yaw=.30, brows=.4, blink=lt - .9)
        dolly(u, (.3, -1.0, 1.55), (.0, -1.3, 1.6), (.8, 8, 1.35), (.4, 8, 1.2), 21, (.04, -.04))
        return {}
    return anim


def s_pan(S, T):
    """Then I make the thunder: Burghi pulls a frying pan and a ladle out of the canoe's box, tests the sound on his own cap."""
    oc = L.lake(.85)
    st = L.Storm()
    c, b = L.canoe(lamp=False), L.burghi()
    L.key(1.1, (0, 3, 1.1))
    pn, ld = pan(), P.spoon((0, 0, 0), (0, 0, 0), None, 2.6)

    def anim(t, lt, u):
        oc.set(t, .045)
        st.set(t, .8)
        s = .03 * math.sin(1.6 * t)
        c.location = (0, 3.3, .02 + s)
        k = ease(seg(u, .25, .55))
        bu(T, t, lt, b, 0, 3.2, .1, z=.09 + s, look=(.4 * (1 - k), .3 * k), wide=1.1, brow=.7, tilt=.06 * math.sin(6 * t), arms=(1.5 + .5 * k, 1.5 + .7 * k), blink=lt - .9)
        pn.location, pn.rotation_euler = (lerp(-.42, -.50, k), 2.80, lerp(.3, 1.20, k) + s), (PI / 2 - .2, 0, .2)
        ld.location, ld.rotation_euler = (.50, 2.82, lerp(.35, 1.30, k) + s + .10 * k * abs(math.sin(7 * t))), (1.2, .5, .3)
        dolly(u, (-.55, .1, 1.15), (.10, .35, 1.30), (0, 3.2, .95), (0, 3.2, 1.15), 21, (.05, -.05))
        return {}
    return anim


def pan(s=1.):
    E = K.empty("pan", (0, 0, 0))
    E.scale = (s,) * 3
    V.lathe("pan", [(0, 0), (.20, 0), (.25, .055), (.262, .06), (.255, .045), (.205, -.012), (0, -.012)], U.IRON(), E, n=70)
    K.tube("pan", [(.25, 0, .04), (.42, 0, .06), (.62, 0, .07)], .022, O.WOOD(1), E)
    return E


def s_bang(S, T):
    """Flash: bang! flash: bang! The rings of the blow run through the picture, birds rise from the reeds, Ziad's hair stands to one side, the canoe turns round itself."""
    oc = L.lake(.85)
    st = L.Storm()
    c, z, b = L.canoe(), L.ziad(), L.burghi()
    L.key(1.)
    pn, ld = pan(), P.spoon((0, 0, 0), (0, 0, 0), None, 2.6)
    RG = [ring(glow("l_snd", (1, .60, .16), .7), None, (0, 0, -5), 1., .012, (PI / 2, 0, 0)) for _ in range(5)]

    def anim(t, lt, u):
        oc.set(t, .06)
        N = [.12, .52, .92, 1.32]
        st.set(t, .9, [(a, i) for i, a in enumerate(N)], lt)
        n = lt % .40
        j = math.exp(-((n - .16) / .05) ** 2)
        L.pair(c, z, b, T, t, lt, 0, 3.6, .22 * math.sin(1.5 * lt), (.20, -.10, 1.62, .3, .9), (-.20, -.10, 1.62, .3, .9), dict(yaw=-.3, pitch=.12, tilt=.15, brows=-.8, lids=.8), look=(0, .5), wide=1.3, brow=1, arms=(1.8, 1.8 + .9 * (1 - j)), blink=9)
        X = (.05, 3.10, 1.22)
        pn.location, pn.rotation_euler = X, (PI / 2 - .2, 0, .2 + .25 * j)
        ld.location, ld.rotation_euler = (X[0] + .55 - .38 * j, 3.0, 1.45 - .16 * j), (1.2, .5 + .8 * j, .3)
        for i, r in enumerate(RG):
            q = (lt - .16 - .40 * i)
            r.location = (X[0], X[1] - .1, X[2]) if 0 < q < .7 else (0, 0, -5)
            r.scale = (.2 + 3.2 * q,) * 3 if q > 0 else (1,) * 3
        sh = .02 * j
        dolly(u, (.5, -1.3 + sh, 1.35 + sh), (.1, -1.0, 1.5), (0, 3.6, 1.2), (0, 3.8, 1.35), 20, (.06, -.06))
        return {}
    return anim


def s_near(S, T):
    """When we come nearer you will not need it: the canoe glides towards the cloud, now higher than the picture; a real thunder far away: Burghi lets the pan sink slowly."""
    oc = L.lake(.85)
    st = L.Storm(c=(0, 26), s=1.05, watt=1.2)
    c, z, b = L.canoe(), L.ziad(), L.burghi()
    L.key(.8, (0, 4, 1))
    pn = pan()

    def anim(t, lt, u):
        oc.set(t, .05)
        st.set(t, 1.2, [(.7, 2), (1.9, 1)], lt)
        y = lerp(4.2, 6.8, u)
        L.pair(c, z, b, T, t, lt, 0, y, PI / 2 - .55, (.36, -.34, 1.10, .1, .8), RR, dict(yaw=-.2, brows=.8, tilt=.05, blink=lt - .8), look=(.2, .8), wide=1.25, rot=.2, arms=(1.2, 1.4), blink=lt - 1.)
        z.rotation_euler.z = .5
        pn.location, pn.rotation_euler = (b.location.x + .45, b.location.y - .34, lerp(1.05, .55, ease(u))), (PI / 2, 0, 0)
        dolly(u, (-1.2, -.6, 1.2), (.6, -.2, .85), (.1, 8, 2.4), (.1, 9, 3.4), 20, (-.05, .05))
        return {}
    return anim
